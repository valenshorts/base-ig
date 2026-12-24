"""MOTOR DE LA SERIE 3D DE BASE. Un capítulo = un guion en videos/serie/capitulos/<id>.json.

  python videos/serie/hacer.py voz   <id>          genera la voz de Valentín (necesita ELEVENLABS_API_KEY). NUNCA paga dos veces el mismo guion.
  python videos/serie/hacer.py hoja  <id> [--fake] cuadros sueltos para mirar (con --fake no hace falta la voz)
  python videos/serie/hacer.py video <id>          listos/<id>.mp4 + listos/<id>.txt

En «voz»: *palabra* = verde en pantalla · {300 G|trescientos gramos} = en pantalla | se dice · [tired] = actuación, no se lee.
La voz se corta SIEMPRE en el silencio real (los tiempos de ElevenLabs v4 vienen corridos) y no lleva eco ni saturación.
"""
import base64, functools, glob, hashlib, http.server, json, os, re, subprocess, sys, tempfile, threading, wave
import numpy as np
from scipy.signal import lfilter, butter
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A)); SR = 48000; FPS = 30


def cap(i): return json.load(open(f'{A}/capitulos/{i}.json', encoding='utf-8'))
def hablado(v): return re.sub(r'\{[^|}]*\|([^}]*)\}', r'\1', v).replace('*', '')
def audio(f, sr=SR, *flt):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *flt, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).astype(float)


def tokens(v):
    """[(en pantalla, cuántas palabras habladas ocupa, verde)]"""
    v = re.sub(r'\[[^\]]*\]', '', v).strip(); out = []; verde = False
    for m in re.finditer(r'\{([^|}]*)\|([^}]*)\}(\S*)|(\S+)', v):
        s, n = (m[1] + m[3], len(m[2].split())) if m[1] is not None else (m[4], 1)
        ini = s.count('*'); on = verde or s.startswith('*') or (ini > 0)
        if ini % 2: verde = not verde
        out.append((s.replace('*', '').upper(), n, on))
    return out


def voz(i):
    c = cap(i); texto = ' '.join(hablado(f['voz']) for f in c['frases']); d = f'{A}/voces/{i}'
    sys.path.insert(0, f'{R}/videos'); import locucion as L
    h = hashlib.sha1((texto + L.VOICE_ID).encode()).hexdigest()
    if os.path.exists(d + '.json') and json.load(open(d + '.json'))['huella'] == h:
        print(i, 'la voz ya está, no se gasta'); return
    os.makedirs(f'{A}/voces', exist_ok=True); modelo, pal = L.tts(texto, '', '', d + '.mp3')
    json.dump({'huella': h, 'modelo': modelo, 'palabras': pal}, open(d + '.json', 'w'), ensure_ascii=False); print(i, len(texto), 'caracteres', modelo)


def tomas(c, i, fake):
    """Por frase: (audio, [inicio de cada palabra relativo a la frase])"""
    W = [re.sub(r'\[[^\]]*\]', '', hablado(f['voz'])).split() for f in c['frases']]
    if fake:
        out = []
        for w in W:
            du = .068 * sum(len(x) + 1 for x in w) + .15; cu = np.cumsum([0] + [len(x) + 1 for x in w]); t = np.arange(int(du * SR)) / SR
            out.append((.12 * np.sin(2 * np.pi * 150 * t) * abs(np.sin(t * 13)), list(cu[:-1] / cu[-1] * du)))
        return out
    x = audio(f'{A}/voces/{i}.mp3'); P = [p for p in json.load(open(f'{A}/voces/{i}.json'))['palabras']]
    # las indicaciones [así] pueden ocupar varias palabras: se sacan por corchetes
    lim = []; den = False
    for p in P:
        if p[0].startswith('['): den = True
        if not den: lim.append(p)
        if p[0].endswith(']'): den = False
    G = []; k = 0
    for w in W: G.append(lim[k:k + len(w)]); k += len(w)
    assert k == len(lim), (i, 'palabras', k, len(lim))
    H = SR // 100; en = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(2 * H) / (2 * H), 'same')[::H]) + 1e-6)
    sil = []; a = 0
    while a < len(en):
        b = a
        while b < len(en) and en[b] < -45: b += 1
        if b - a >= 5: sil.append((a / 100, b / 100))
        a = max(b, a + 1)
    bor = []
    for g, h in zip(G, G[1:]):
        q = [s for s in sil if s[1] > g[-1][1] + .04 and s[0] < h[0][1] + .08]
        if q: bor.append(max(q, key=lambda s: s[1] - s[0]))
        else:
            z = int((g[-1][1] + .1) * 100); y = int((h[0][1] + .05) * 100); m = (z + int(np.argmin(en[z:max(y, z + 2)]))) / 100; bor.append((m, m)); print('  ojo, sin silencio entre', g[-1][0], 'y', h[0][0])
    ini = [sil[0][1] if sil and sil[0][0] < .02 else 0] + [b[1] for b in bor]; fin = [b[0] for b in bor] + [sil[-1][0] if sil and sil[-1][1] >= len(en) / 100 - .03 else len(x) / SR]
    out = []
    for j, g in enumerate(G):
        a = max(ini[j] - .05, fin[j - 1] if j else 0); b = fin[j] + .10
        if j < len(G) - 1: b = min(b, max(fin[j], ini[j + 1] - .055))
        s = x[int(a * SR):int(b * SR)].copy(); f = int(.012 * SR); s[:f] *= np.linspace(0, 1, f); s[-3 * f:] *= np.linspace(1, 0, 3 * f)
        d = g[0][1] - ini[j]; w = [max(0, p[1] - d - ini[j]) + (ini[j] - a) for p in g]
        tono = c.get('companero', {}).get('tono', 1.3) if c['frases'][j].get('quien', 1) == 2 else c['personaje'].get('tono', 1)
        if tono != 1:
            with tempfile.TemporaryDirectory() as T:
                wv = wave.open(T + '/a.wav', 'wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((s * 32767).astype('<i2').tobytes()); wv.close()
                s = audio(T + '/a.wav', SR, '-af', f'asetrate={int(SR * tono)},aresample={SR},atempo={1 / tono:.4f}')
        q = s[abs(s) > .12 * abs(s).max()]; s *= 10 ** (c['frases'][j].get('nivel', -17.5) / 20) / np.sqrt((q ** 2).mean())
        out.append((s, w))
    return out


def tiempos(i, fake=False):
    c = cap(i); TO = tomas(c, i, fake); t = .12; F = []; X = []; ult = len(TO) - 1; vz = np.zeros(SR * 90); cie = 0; CIERRE = 2.5   # segundos justos del cartel final (Valentín, 24/12)
    for j, (f, (s, w)) in enumerate(zip(c['frases'], TO)):
        if j: t += f.get('pausa', .3)
        if j == ult: cie = t - .1
        vz[int(t * SR):int(t * SR) + len(s)] += s; e = t + len(s) / SR - .08
        F.append(dict(s=round(t, 3), e=round(e, 3), quien=f.get('quien', 1), cara=f.get('cara', 'harto'), cam=f.get('cam', 'medio'), gesto=f.get('gesto', 'quieto'),
                      mira=f.get('mira', 'cam'), ev=f.get('ev'), ev2=f.get('ev2'), abierta=f.get('abierta', False), reaccion=f.get('reaccion'), demora=f.get('demora')))
        if j < ult:
            tk = tokens(f['voz']); k = 0; T = []
            for d, n, v in tk: T.append((d, t + w[k], v)); k += n
            assert k == len(w), (f['voz'], k, len(w))
            def lineas(T):
                lin = [[]]
                for q in T:
                    if lin[-1] and len(' '.join(z[0] for z in lin[-1])) + len(q[0]) + 1 > 15: lin.append([])
                    lin[-1].append(q)
                return lin
            def grupos(lin): return [lin] if len(lin) == 3 else [lin[a:a + 2] for a in range(0, len(lin), 2)]
            if len(lineas(T)) <= 2: gr = [lineas(T)]
            else:   # frases largas: cada oración en su propio cartel, así no se parte al medio
                ora = [[]]
                for q in T:
                    ora[-1].append(q)
                    if q[0][-1] in '.?!' and q is not T[-1]: ora.append([])
                gr = [g for o in ora for g in grupos(lineas(o))]
            for a, g in enumerate(gr):
                ws = [q[1] for l in g for q in l]; fin = gr[a + 1][0][0][1] - .06 if a < len(gr) - 1 else None
                x = dict(t=ws[0] - .03, f=fin, l=[[('*' + q[0] + '*') if q[2] else q[0] for q in l] for l in g], w=ws)
                if f.get('fuente'): x['fu'] = 'Fuente: ' + f['fuente']
                X.append(x)
            X[-1]['f'] = e + .45
        t = e
    cie = max(cie, t + .28 - CIERRE)   # si la última frase es larga, el personaje arranca a decirla en cámara
    if cie - F[-1]['s'] < .5:   # …y si es un instante, se queda la toma anterior (sin corte de dos cuadros)
        for q in ('cara', 'cam', 'gesto', 'mira', 'quien'): F[-1][q] = F[-2][q]
    else:
        tk = tokens(c['frases'][ult]['voz']); w = TO[ult][1]; T = []; k = 0
        for d, n, v in tk: T.append((d, F[-1]['s'] + w[k], v)); k += n
        T = [q for q in T if q[1] < cie - .15][:3]; X.append(dict(t=T[0][1] - .03, f=cie, l=[['*' + T[0][0] + '*']] + ([[q[0] for q in T[1:]]] if T[1:] else []), w=[q[1] for q in T]))
    for a, b in zip(X, X[1:]): a['f'] = min(a['f'], b['t'] - .02)
    X[-1]['f'] = min(X[-1]['f'], cie)
    X[0]['t'] = -1; X[0]['w'] = [-1] * len(X[0]['w'])   # el primer cuadro ya tiene el gancho completo
    dur = round(cie + CIERRE, 2); n = int(dur * SR); vz = vz[:n]
    e = np.array([np.sqrt((vz[int(k * SR / FPS):int((k + 1) * SR / FPS) + 400] ** 2).mean()) for k in range(int(dur * FPS))]); e = np.clip(e / np.percentile(e[e > .01], 88), 0, 1)
    return dict(cap=c, frases=F, textos=X, cierre=round(cie, 3), dur=dur, env=[round(float(q), 3) for q in e]), vz


def mezcla(D, vz, sal):
    c = D['cap']; n = len(vz); rng = np.random.default_rng(len(c['id']) * 7 + 3); mus = np.zeros(n + SR * 4); fx = np.zeros(n + SR * 4); esc = c.get('escenario', 'alacena')
    def put(b, x, t, g=1):
        a = int(max(t, 0) * SR); j = min(len(b), a + len(x)); b[a:j] += x[:j - a] * g
    def W(f): x = audio(f'{A}/motor/sfx/{f}.wav'); return x / max(abs(x).max(), 1e-6)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def bp(x, f, q): w = 2 * np.pi * f / SR; a = np.sin(w) / (2 * q); return lfilter([a, 0, -a], [1 + a, -2 * np.cos(w), 1 - a], x)
    def pluck(f, d=.6):
        m = int(d * SR); p = int(SR / f); z = np.convolve(rng.uniform(-1, 1, p), np.ones(5) / 5, 'same'); x = np.zeros(m); x[:p] = z; a = np.zeros(p + 2); a[0] = 1; a[p] = a[p + 1] = -.498; return lfilter([1], a, x) * np.exp(-np.arange(m) / SR * 5)
    def marim(f, d=.4): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 30)) * np.exp(-t * 11)
    def hat(d=1500, k=250): return np.diff(rng.normal(size=d), prepend=0) * np.exp(-np.arange(d) / k)
    def bombo(): t = np.arange(int(.3 * SR)) / SR; return np.sin(2 * np.pi * (45 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 11)
    def silbo(a, b, d): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(a * (b / a) ** (t / d)) / SR) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .05)
    cie = D['cierre']; tr = c.get('nota', 0)
    if esc == 'navidad': bpm, baj, mel = 126, [36, None, 43, None, 41, None, 43, None], [72, 76, 79, None, 77, 76, 74, None, 72, 74, 76, 79, 77, None, 74, None]
    elif esc == 'noche': bpm, baj, mel = 88, [33, None, None, 40, 32, None, None, 39], [None, 69, None, 72, None, 71, None, None, None, 68, None, 71, None, 69, None, None]
    elif esc == 'cocina': bpm, baj, mel = 118, [40, None, 47, 40, 45, None, 46, 47], [64, None, 67, 71, None, 70, None, 67, 64, None, 71, 74, None, 73, 70, None]
    elif esc == 'bano': bpm, baj, mel = 116, [43, None, 50, None, 45, None, 50, 47], [67, None, 71, 74, None, 72, 71, None, 69, None, 72, 76, None, 74, None, None]
    elif esc == 'playa': bpm, baj, mel = 124, [48, None, 43, None, 45, None, 43, 45], [72, None, 76, 79, None, 81, 79, None, 77, None, 76, 74, None, 72, 74, None]
    elif esc == 'aeropuerto': bpm, baj, mel = 104, [40, None, 40, 41, None, 40, 39, None], [64, None, None, 65, None, 64, None, None, 67, None, None, 68, None, 67, None, None]
    else: bpm, baj, mel = 112, [38, None, 45, None, 38, None, 44, 43], [62, 65, None, 69, 68, None, 65, None, 62, 65, 69, 74, 73, None, 68, None]
    b = 60 / bpm; t = 0; k = 0
    while t < cie - .1:
        if baj[k % 8]: put(mus, pluck(hz(baj[k % 8] + tr), .7), t, .55)
        if mel[k % 16] and t > 1.8:
            if esc == 'bano': m_ = hz(mel[k % 16] + 12 + tr); put(mus, silbo(m_ * .96, m_, .27), t, .042)   # alguien silba en la ducha
            else: put(mus, marim(hz(mel[k % 16] + tr)), t, .10)
        if esc in ('navidad', 'playa'): put(mus, hat(2600, 700), t, .03)
        elif k % 2 and t > 5: put(mus, hat(), t, .02)
        t += b / 2; k += 1
    t = cie; k = 0; be = 60 / 124
    while t < D['dur'] - .2:
        put(mus, bombo(), t, .62); put(mus, hat(1800, 300), t + be / 2, .05); put(mus, pluck(hz([38, 38, 41, 43][k % 4]), .4), t + be / 2, .6)
        put(mus, marim(hz([62, 65, 69, 74][k % 4])), t, .12); put(mus, marim(hz([69, 74, 77, 81][k % 4])), t + be / 2, .09); t += be; k += 1
    F = D['frases']; put(fx, W('hit'), 0, .28)
    def ruido(d, a, b_): q = lfilter(*butter(2, [a / (SR / 2), b_ / (SR / 2)], 'band'), rng.normal(size=int(d * SR))); return q / max(abs(q).max(), 1e-6)
    if esc == 'playa':   # olas de fondo, van y vienen
        m_ = int(cie * SR); tt = np.arange(m_) / SR; put(fx, ruido(cie, 180, 2600)[:m_] * (.35 + .65 * (.5 + .5 * np.sin(2 * np.pi * tt / 4.3 - 1)) ** 2) * np.minimum(1, (cie - tt) / .2), 0, .085)
    if esc == 'aeropuerto':   # aviso de altavoz
        for q, m in enumerate((76, 72)): put(fx, marim(hz(m), 1.1), .35 + q * .38, .16)
    for a, f in zip([None] + F, F):
        s = f['s']
        if a and a['cam'] != f['cam'] and s < cie - .2: put(fx, W('whoosh'), s - .36, .15)
        for v in (f['ev'], f['ev2']):
            if v == 'tapa': put(fx, W('pop'), s - .1, .4); put(fx, bombo(), s + 1.45, .3)
            if v == 'arana': put(fx, silbo(1500, 520, .7), f['e'] + .05, .09)
            if v == 'entra': put(fx, W('pop'), s - .22, .3)
            if v == 'luz': put(fx, W('creak'), s - .5, .3)
            if v == 'oscuro': put(fx, W('thud'), s - .3, .5)
            if v == 'mano': put(fx, W('whoosh'), s, .2); put(fx, W('box'), s + .62 * max(1.6, f['e'] - s), .25)
            if v == 'manoadentro': put(fx, W('whoosh'), s - .3, .25)
            if v == 'golpe': put(fx, W('thud'), s - .1, .5)
            if v == 'flash':   # obturador: dos clics
                for q, g_ in ((0, .5), (.085, .34)): put(fx, ruido(.05, 1800, 9000) * np.exp(-np.arange(int(.05 * SR)) / SR * 90), s + (f.get('demora') or .2) - .02 + q, g_)
            if v == 'sacude':
                for q in np.arange(s, f['e'] + .15, .1): put(fx, ruido(.11, 350, 3200) * np.hanning(int(.11 * SR)), q, .2)
            if v == 'confeti': put(fx, W('pop'), s - .05, .5); put(fx, silbo(420, 1250, .28), s, .1); put(fx, silbo(1250, 700, .35), s + .3, .08)
            if v == 'brillo': put(fx, W('ding'), s + (f.get('demora') or .25), .42)
            if v == 'vela': put(fx, ruido(.35, 700, 5000) * np.exp(-np.arange(int(.35 * SR)) / SR * 11), s - .12, .3)
            if v == 'agua':   # chorro + burbujas
                d_ = f['e'] - s + .45; m_ = int(d_ * SR); tt = np.arange(m_) / SR; put(fx, ruido(d_, 420, 5200)[:m_] * np.minimum(1, tt / .08) * np.minimum(1, (d_ - tt) / .15), s - .12, .13)
                for q in np.arange(s, s + d_ - .1, .055): p_ = rng.uniform(380, 1050); put(fx, silbo(p_, p_ * 1.7, .045), q + rng.uniform(0, .03), .05)
            if v == 'trombon':
                for q, (m, d) in enumerate([(62, .24), (61, .24), (60, .24), (59, .6)]):
                    m_ = int(d * SR); tt = np.arange(m_) / SR; z = 2 * ((np.cumsum(hz(m - 12) * (1 + (.018 * np.sin(2 * np.pi * 5.5 * tt) if q == 3 else 0 * tt))) / SR) % 1) - 1
                    put(mus, (bp(z, 520, 2) + .5 * bp(z, 1200, 3)) * np.minimum(1, tt / .03) * np.minimum(1, (d - tt) / .06), f['e'] + .08 + q * .25, .26)
    put(fx, W('hit'), cie - .05, .2); put(fx, W('ding'), cie + .6, .2); put(fx, W('whoosh'), D['dur'] - .42, .22)
    mus, fx = mus[:n], fx[:n]; ev = np.clip(lfilter([.0006], [1, -.9994], abs(vz)) / .03, 0, 1)
    x = vz + mus / abs(mus).max() * .26 * (1 - .8 * ev) + fx * .75 * (1 - .45 * ev); f = int(.25 * SR); x[-f:] *= np.linspace(1, 0, f)
    for j, q in enumerate(F):
        a, b_ = int(q['s'] * SR), int(q['e'] * SR); r = lambda z: 20 * np.log10(np.sqrt((z[a:b_] ** 2).mean()) + 1e-9); dif = r(vz) - r(x - vz)
        if dif < 6: print(f'  ojo: frase {j + 1}, la voz está solo {dif:.0f} dB arriba')
    crudo = sal + '.crudo.wav'; w = wave.open(crudo, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
    def lufs(a): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', a, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    g = -14.5 - lufs(crudo)   # el limitador baja un poco el volumen: se mide el resultado y se corrige, así todos los capítulos suenan igual
    for _ in range(4):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false', '-ar', str(SR), sal], check=True); fin = lufs(sal)
        if abs(fin + 14.5) < .25: break
        g += -14.5 - fin
    print(f'  volumen {fin:.1f} LUFS'); os.remove(crudo)


class Srv(http.server.SimpleHTTPRequestHandler):
    D = None
    def log_message(self, *a): pass
    def do_GET(self):
        p = self.path.split('?')[0]
        if p == '/t.json':
            b = json.dumps(Srv.D, ensure_ascii=False).encode(); self.send_response(200); self.send_header('Content-Type', 'application/json'); self.end_headers(); self.wfile.write(b); return
        return super().do_GET()
    def translate_path(self, p):
        p = p.split('?')[0]
        for a, b in (('/assets/', f'{R}/kit/assets/'), ('/fonts/', f'{R}/videos/fonts/'), ('/node_modules/', os.environ.get('SERIE_NODE', f'{A}/motor/node_modules') + '/')):
            if p.startswith(a): return b + p[len(a):]
        return f'{A}/motor{p}'


def filmar(D, cuadros, dst, puerto):
    from playwright.sync_api import sync_playwright
    FU = [['M9', '/fonts/Montserrat-900.ttf', 'normal'], ['M8', '/fonts/Montserrat-800.ttf', 'normal'], ['AB', '/fonts/ArchivoBlack.ttf', 'normal']]
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); g = b.new_page(viewport={'width': 1080, 'height': 1920}); err = []
        g.on('console', lambda m: print('js', m.text[:300]) if m.type == 'error' else None); g.on('response', lambda r: print(r.status, r.url) if r.status >= 400 else None); g.on('pageerror', lambda e: (err.append(str(e)), print('ERR', e))); g.add_init_script('window.FUENTES=' + json.dumps(FU)); g.goto(f'http://localhost:{puerto}/index.html'); g.wait_for_function('window.listo', timeout=120000)
        for k in cuadros:
            d = g.evaluate("t=>{cuadro(t);return document.getElementById('o').toDataURL('image/jpeg',.94)}", k / FPS); open(f'{dst}/{k:05d}.jpg', 'wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
        if err: raise SystemExit('error en la escena')


def servir(D):
    Srv.D = D; s = http.server.ThreadingHTTPServer(('localhost', 0), Srv); threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_address[1]


def hoja(i, fake, sal=None):
    from PIL import Image
    D, _ = tiempos(i, fake); pt = servir(D); T = [0]
    for f in D['frases'][:-1]: T += [f['s'] + .55 * (f['e'] - f['s']), f['e'] - .02]
    T = sorted({int(q * FPS) for q in T + [D['dur'] - .3]}); d = tempfile.mkdtemp(); filmar(D, T, d, pt); fs = sorted(glob.glob(d + '/*.jpg')); n = 9
    im = Image.new('RGB', (220 * n, 391 * ((len(fs) + n - 1) // n)))
    for a, f in enumerate(fs): im.paste(Image.open(f).resize((220, 391)), (a % n * 220, a // n * 391))
    sal = sal or f'{A}/listos/{i}_hoja.jpg'; os.makedirs(os.path.dirname(sal), exist_ok=True); im.save(sal, quality=86); print(sal, D['dur'], 's')


def video(i):
    D, vz = tiempos(i); os.makedirs(f'{A}/listos', exist_ok=True); d = tempfile.mkdtemp(); pt = servir(D); n = int(D['dur'] * FPS); k = os.cpu_count() or 2
    mezcla(D, vz, d + '/son.wav'); hijos = []
    for a in range(k):
        q = os.fork()
        if q == 0:
            try: filmar(D, range(n * a // k, n * (a + 1) // k), d, pt); os._exit(0)
            except BaseException as e: print(e); os._exit(1)
        hijos.append(q)
    if any(os.waitpid(q, 0)[1] for q in hijos): raise SystemExit('falló el render')
    assert len(glob.glob(d + '/*.jpg')) == n
    # Instagram lo baja de jsDelivr, que no sirve archivos de más de 20 MB
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', d + '/%05d.jpg', '-i', d + '/son.wav', '-c:v', 'libx264', '-crf', '20', '-maxrate', '4400k', '-bufsize', '8800k', '-preset', 'slow',
                    '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{A}/listos/{i}.mp4'], check=True)
    mb = os.path.getsize(f'{A}/listos/{i}.mp4') / 1e6; assert mb < 19.5, f'pesa {mb:.1f} MB'; open(f'{A}/listos/{i}.txt', 'w', encoding='utf-8').write(D['cap']['texto'].strip() + '\n'); print(i, D['dur'], 's', round(mb, 1), 'MB')


if __name__ == '__main__':
    o, i = sys.argv[1:3]; {'voz': lambda: voz(i), 'hoja': lambda: hoja(i, '--fake' in sys.argv), 'video': lambda: video(i)}[o]()
