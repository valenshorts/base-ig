"""Lo que corre solo el workflow «corto»: decide qué tema va cada día, le pone voz, lo renderiza y lo deja en la cola de las 13:00.
  python videos/corto/diario.py plan              próximos días, voces que faltan y partes para renderizar
  python videos/corto/diario.py parte T:N:A:B     renderiza los cuadros A a B de la toma N del tema T (cada parte en su máquina)
  python videos/corto/diario.py juntar            cuadros → tomas limpias → video final con rótulos y sonido
  python videos/corto/diario.py poner             los deja como publicación de las 13:00 en queue/ (si todavía no salió)
Los videos pesan: no van al repo, van a la publicación «cortos» de GitHub (Releases). En el repo quedan guion, voz, tapa y texto.
Si un día no hay video listo, sale el carrusel de siempre: nunca queda el lugar vacío."""
import datetime as dt, glob, hashlib, json, os, re, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A)); sys.path.insert(0, A); L = f'{A}/listos'; TMP = os.environ.get('CORTO_TMP', f'{R}/out/corto'); PARTE = 45
hoy = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=3)).date()
lee = lambda f, d=None: json.load(open(f, encoding='utf-8')) if os.path.exists(f) else d
sha = lambda *x: hashlib.sha1('|'.join(x).encode()).hexdigest()[:16]
def temas(): return sorted(os.path.basename(f)[:-5] for f in glob.glob(f'{A}/guiones/*.json'))
def salio(f): return 'post1' in lee(f'{R}/queue/{f}/estado.json', {})
def gh(*a, **k): return subprocess.run(['gh', *a], cwd=R, **k)


def codigo(i):
    """Las escenas de un tema tal como están escritas: si cambian, se renderiza de nuevo."""
    s = open(f'{A}/temas.py', encoding='utf-8').read()
    if i.startswith('cierre-'): q = i[7:]; return s[s.index('def _cierre('):s.index('CIERRES = ')] + re.search(rf"'{q}': (\([^)]*\))", s)[1]
    return ''.join(m[0] for m in re.finditer(rf"@toma\('{re.escape(i)}', \d+\).*?(?=\n\n\n|\Z)", s, re.S))


def version(): return re.search(r'^VERSION = (\d+)', open(f'{A}/motor.py').read(), re.M)[1]


def huellas(i):
    """(lo que obliga a renderizar, lo que obliga a volver a montar)"""
    if i.startswith('cierre-'): h = sha(codigo(i), version()); return h, h
    g = lee(f'{A}/guiones/{i}.json'); v = lee(f'{A}/voces/{i}.json', {}).get('huella', ''); t = json.dumps([[q.get('min'), q.get('cola'), q.get('cierre'), [[f.get(k) for k in ('voz', 'pausa', 'en')] for f in q['frases']]] for q in g['tomas']])
    a = sha(codigo(i), version(), v, t); return a, sha(a, json.dumps(g, sort_keys=True), *(open(f'{A}/{f}.py', encoding='utf-8').read() for f in ('montaje', 'sonido')), *(huellas('cierre-' + q['cierre'])[0] for q in g['tomas'] if q.get('cierre')))


def calendario(dias=5):
    """{fecha: tema}. Lo escrito a mano en calendario.json manda; los días que faltan toman el tema con video que hace más que no sale (30 días o más)."""
    cal = lee(f'{A}/calendario.json', {}); usados = lee(f'{R}/auto/usados.json', {}); orden = temas(); nuevo = False
    for n in range(dias + 1):
        d = hoy + dt.timedelta(days=n); f = d.isoformat()
        if f in cal: continue
        ult = dict(usados)
        for a, b in cal.items(): ult[b] = max(ult.get(b, ''), a)
        libres = [i for i in orden if ult.get(i, '') <= (d - dt.timedelta(days=30)).isoformat() and i not in [b for a, b in cal.items() if a >= hoy.isoformat()]]
        if not libres: print(f'::warning::{f}: no queda ningún tema con video sin repetir antes de 30 días. Ese día sale el carrusel: escribir más en videos/corto/guiones y temas.py.'); continue
        cal[f] = min(libres, key=lambda i: (ult.get(i, ''), orden.index(i))); nuevo = True
    if nuevo: json.dump(dict(sorted(cal.items())), open(f'{A}/calendario.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return cal


def quiere():
    """Temas que tienen que estar listos: los de los próximos días. En una rama corto/<tema>, solo ese (para mirarlo antes); corto/faltan, los que nunca se hicieron; corto/todos, todos."""
    rama = os.environ.get('GITHUB_REF_NAME', '')
    if rama == 'corto/faltan': return [i for i in temas() if not os.path.exists(f'{L}/{i}.json')]
    if rama.startswith('corto/'): return temas() if rama == 'corto/todos' else [i for i in rama[6:].split('+') if i in temas()]
    return list(dict.fromkeys(i for f, i in sorted(calendario().items()) if hoy.isoformat() <= f <= (hoy + dt.timedelta(days=6)).isoformat() and i in temas()))


def plan():
    import hacer
    T, fallas = quiere(), 0
    for i in list(T):
        if subprocess.run([sys.executable, f'{A}/hacer.py', 'voz', i]).returncode: print(f'::error::{i}: no salió la voz'); T.remove(i); fallas += 1; continue
        json.dump(hacer.tiempos(i)[0], open(f'{A}/voces/{i}.tiempos.json', 'w'))
    C = sorted({'cierre-' + q['cierre'] for i in T for q in lee(f'{A}/guiones/{i}.json')['tomas'] if q.get('cierre')}); partes = []; armar = []
    for i in C + T:
        r, m = huellas(i); e = lee(f'{L}/{i}.json', {})
        if e.get('render') != r:
            D = hacer.tiempos(i, True)[0] if i in C else lee(f'{A}/voces/{i}.tiempos.json'); g = hacer.guion(i)
            for k, q in enumerate(D['tomas']):
                if i in T and g['tomas'][k].get('cierre'): continue
                n = round(q['dur'] * hacer.FPS); c = max(1, round(n / PARTE)); partes += [f'{i}:{k + 1}:{n * a // c}:{n * (a + 1) // c}' for a in range(c)]
        if e.get('final') != m and i in T: armar.append(i)
    print('Temas:', T, '\nPartes:', len(partes), '\nPara armar:', armar); assert len(partes) <= 250, 'GitHub reparte 256 trabajos como mucho: pedir menos temas'
    open(os.environ.get('GITHUB_OUTPUT', os.devnull), 'a').write(f'partes={json.dumps(partes)}\narmar={json.dumps(armar)}\nfallas={fallas}\n')


def parte(p):
    i, n, a, b = p.split(':'); tt = f'{A}/voces/{i}.tiempos.json'
    subprocess.run([sys.executable, f'{A}/motor.py', i, n, '--sal', f'salida/{i}', '--cuadros', f'{a}:{b}'] + (['--tiempos', tt] if os.path.exists(tt) else []), check=True)


def limpias(i):
    """Junta las partes de cada toma en un video sin rótulos (sirve para cambiar textos o sonido sin renderizar otra vez)."""
    import cv2, numpy as np
    d = f'{TMP}/cuadros/{i}'; tomas = sorted({int(re.search(r'toma(\d+)', f)[1]) for f in glob.glob(f'{d}/toma*.json')}); out = []
    for n in tomas:
        J = [lee(f) for f in sorted(glob.glob(f'{d}/toma{n}.*.json'))]; assert len({j['fisica'] for j in J}) == 1, (i, n, 'la física no dio igual en todas las máquinas')
        fs = sorted(glob.glob(f'{d}/t{n}_*.jpg')); assert len(fs) == J[0]['n'], (i, n, 'faltan cuadros', len(fs), J[0]['n']); h, w = cv2.imread(fs[0]).shape[:2]
        lum = np.array([cv2.resize(cv2.imread(f), (54, 96), interpolation=cv2.INTER_AREA).astype(float).mean((0, 1)) for f in fs])   # un cuadro que salta de luz y vuelve es un error de render
        for k in range(1, len(fs) - 1):
            if abs(lum[k] - (lum[k - 1] + lum[k + 1]) / 2).max() > 5 and abs(lum[k - 1] - lum[k + 1]).max() < 2: print(f'::warning::{i} toma {n} cuadro {k}: salto de luz, se usa el anterior'); shutil.copy(fs[k - 1], fs[k])
        json.dump(J[0], open(f'{TMP}/{i}_{n}.json', 'w')); o = f'{TMP}/{i}_{n}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'{d}/t{n}_%04d.jpg', '-c:v', 'libx264', '-crf', '9', '-preset', 'medium', '-pix_fmt', 'yuv444p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], check=True); out += [o, f'{TMP}/{i}_{n}.json']
    return out


def texto(i):
    """Texto de la publicación: la pregunta del video y los datos de auto/banco.py (con su fuente)."""
    sys.path.insert(0, f'{R}/auto'); import piezas as P; from banco import TEMAS
    import hacer
    g = hacer.guion(i); t = next(x for x in TEMAS if x['id'] == g.get('tema', i)); q = P.caption_educa(t).split('\n\n'); q[0] = hacer.hablado(g['tomas'][0]['frases'][0]['voz']) + ('\n\n' + g['respuesta'] if g.get('respuesta') else '')
    q[1] = re.sub(r'^La [A-D]: (.)', lambda m: m[1].upper(), q[1]); return '\n\n'.join(q).replace('📌 Guardalo y mandáselo', '📲 Mandáselo').strip() + '\n'


def juntar():
    os.makedirs(TMP, exist_ok=True); os.makedirs(L, exist_ok=True); red = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN'); mal = 0
    if red: gh('release', 'create', 'cortos', '--title', 'Cortos de las 13:00', '--notes', 'Videos terminados y tomas sin rótulos (los usa videos/corto/diario.py).', stderr=subprocess.DEVNULL)
    for d in sorted(glob.glob(f'{TMP}/cuadros/*'), key=lambda x: 'cierre-' not in x):
        i = os.path.basename(d)
        try:
            fs = limpias(i)
            if red: gh('release', 'upload', 'cortos', *fs, '--clobber', check=True)
            json.dump({**lee(f'{L}/{i}.json', {}), 'render': huellas(i)[0]}, open(f'{L}/{i}.json', 'w'))
        except Exception as e: mal += 1; print(f'::error::{i}: {e}')
    for i in json.loads(os.environ.get('ARMAR', '[]')):
        try:
            import montaje, hacer
            r, m = huellas(i); assert lee(f'{L}/{i}.json', {}).get('render') == r, 'sin render'; g = hacer.guion(i)
            for n, q in enumerate(g['tomas']):
                b = f'cierre-{q["cierre"]}_1' if q.get('cierre') else f'{i}_{n + 1}'
                if not os.path.exists(f'{TMP}/{b}.mp4'): gh('release', 'download', 'cortos', '-p', f'{b}.*', '-D', TMP, '--clobber', check=True)
            montaje.montar(i, TMP, False, TMP); shutil.copy(f'{TMP}/{i}.jpg', f'{L}/{i}.jpg'); open(f'{L}/{i}.txt', 'w', encoding='utf-8').write(texto(i))
            if red: gh('release', 'upload', 'cortos', f'{TMP}/{i}.mp4', '--clobber', check=True)
            json.dump(dict(render=r, final=m), open(f'{L}/{i}.json', 'w'))
        except Exception as e: mal += 1; print(f'::error::{i}: {e}')
    return mal


def poner():
    cal = calendario(); usados = lee(f'{R}/auto/usados.json', {}); mal = 0
    for f, i in sorted(cal.items()):
        d = f'{R}/queue/{f}'; e = lee(f'{L}/{i}.json', {})
        if f < hoy.isoformat() or salio(f) or not os.path.exists(f'{d}/plan.json') or not e.get('final'): continue
        P = lee(f'{d}/plan.json'); it = next((x for x in P['items'] if x['id'] == 'post1'), None)
        if not it or it.get('corto') == f'{i} {e["final"]}': continue
        os.makedirs(TMP, exist_ok=True)
        if not os.path.exists(f'{TMP}/{i}.mp4') and gh('release', 'download', 'cortos', '-p', f'{i}.mp4', '-D', TMP, '--clobber').returncode: mal += 1; print(f'::error::{f} {i}: no se pudo bajar el video'); continue
        for x in it.get('imagenes', []) + ([it['portada']] if it.get('portada') else []):
            if os.path.exists(f'{d}/{x}'): os.remove(f'{d}/{x}')
        shutil.copy(f'{TMP}/{i}.mp4', f'{d}/post1.mp4'); shutil.copy(f'{L}/{i}.jpg', f'{d}/post1_1.jpg'); shutil.copy(f'{L}/{i}.txt', f'{d}/post1.txt')
        it.clear(); it.update(id='post1', tipo='reel', hora='13:00', video='post1.mp4', portada='post1_1.jpg', texto='post1.txt', corto=f'{i} {e["final"]}'); json.dump(P, open(f'{d}/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        for k in [k for k, v in usados.items() if v == f and k != i]: del usados[k]   # el carrusel que reemplaza no salió: ese tema queda libre
        usados[i] = f; print(f, '←', i)
    json.dump(usados, open(f'{R}/auto/usados.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    q = [f for f, i in cal.items() if f > hoy.isoformat()]; print('Días con video asignado:', len(q)); return mal


if __name__ == '__main__': sys.exit(1 if {'plan': plan, 'parte': parte, 'juntar': juntar, 'poner': poner}[sys.argv[1]](*sys.argv[2:]) else 0)
