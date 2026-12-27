"""ARMA EL CORTO: cuadros de Blender + rótulos (Montserrat 900, como los posteos) + sonido → mp4, tapa y texto."""
import glob, json, os, re, subprocess, sys, tempfile
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import hacer, sonido
A, R, FPS = hacer.A, hacer.R, hacer.FPS; W, H = 1080, 1920
LIMA, NEGRO, BLANCO = (198, 244, 50), (11, 11, 12), (255, 255, 255)
F9, F8, F7, AB = (f'{R}/videos/fonts/{n}.ttf' for n in ('Montserrat-900', 'Montserrat-800', 'Montserrat-700', 'ArchivoBlack'))
_f = {}
def fu(r, s):
    r = r if os.path.exists(r) else F8
    if (r, s) not in _f: _f[(r, s)] = ImageFont.truetype(r, s)
    return _f[(r, s)]


def letras(tx, r, s, col, tr=-.035):
    """Una línea con interletrado apretado y pares ajustados → (imagen RGBA, ancho, alto de mayúscula)."""
    f = fu(r, s); xs = []; x = 0
    for i, c in enumerate(tx): xs.append(x); x += (f.getlength(tx[i:i + 2]) - f.getlength(tx[i + 1]) if i + 1 < len(tx) else f.getlength(c)) + tr * s
    an = int(x - tr * s) + 2; m = int(s * .3); im = Image.new('RGBA', (an + 2 * m, int(s * 1.5)), col + (0,)); d = ImageDraw.Draw(im)
    for c, q in zip(tx, xs): d.text((m + q, s * 1.12), c, font=f, fill=col + (255,), anchor='ls')
    return im, an, m, int(s * 1.12)


def ancho(tx, r, s, tr=-.035): f = fu(r, 200); return sum((f.getlength(tx[i:i + 2]) - f.getlength(tx[i + 1]) if i + 1 < len(tx) else f.getlength(c)) / 200 + tr for i, c in enumerate(tx)) * s


class Capa:
    """Un rótulo ya dibujado que entra, se queda y se va."""
    def __init__(s, im, x, y, de, a, entra='golpe', ancla=None): s.im = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA); s.im[..., :3] = cv2.multiply(s.im[..., :3], cv2.merge([s.im[..., 3]] * 3), scale=1 / 255); s.x, s.y, s.de, s.a, s.entra, s.ancla = x, y, de, a, entra, ancla
    def pinta(s, fr, t, corr=(0, 0)):
        if not (s.de - 1e-6 <= t < s.a - 1e-6): return
        u = (t - s.de) * FPS; v = (s.a - t) * FPS; k = 1; al = 1; dy = 0
        if s.entra == 'golpe' and u < 7: q = u / 7; k = 1 + .34 * (1 - q) ** 3 - .05 * np.sin(np.pi * q) * (q > .4); al = min(1, (u + 1) / 3)
        if s.entra == 'pop' and u < 8: q = u / 8; k = max(.02, 1 + 2 ** (-8 * q) * np.sin((q * 8 - .75) * 2.1)); al = min(1, (u + 1) / 2)
        if s.entra == 'sube' and u < 7: q = 1 - u / 7; dy = 46 * q ** 3; al = min(1, (u + 1) / 5)
        if s.a < 1e8 and v < 4: al *= max(0, v / 4); dy -= 18 * (1 - v / 4)
        im = s.im; h, w = im.shape[:2]; cx, cy = s.x + corr[0], s.y + corr[1] + dy
        if abs(k - 1) > .002: im = cv2.resize(im, (max(1, int(w * k)), max(1, int(h * k))), interpolation=cv2.INTER_LINEAR); h, w = im.shape[:2]
        x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2)); a, b, c, d = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
        if c <= a or d <= b: return
        im = im[b - y0:d - y0, a - x0:c - x0]
        if al < .995: im = cv2.convertScaleAbs(im, alpha=al)
        z = fr[b:d, a:c]; inv = cv2.merge([255 - im[..., 3]] * 3); fr[b:d, a:c] = cv2.add(cv2.multiply(z, inv, scale=1 / 255), im[..., :3])


def colores(fondo):
    """(letra, acento, caja, letra de la caja)"""
    return (BLANCO, LIMA, LIMA, NEGRO) if fondo == 'negro' else (NEGRO, NEGRO, NEGRO, LIMA)


def aire(tx):
    """Lugar de más que piden las tildes (arriba) y los signos que bajan del renglón (abajo), en altos de letra."""
    tx = tx.upper(); return .13 if re.search('[ÁÉÍÓÚÑÜ]', tx) else 0, .08 if re.search('[¿Q,;]', tx) else 0


def renglon(tx, s, fondo):
    """«[caja]», «*acento*» o texto común → imagen centrada en su caja."""
    c, ac, ca, tc = colores(fondo); caja = tx.startswith('['); tx = tx.strip('[]').upper()
    if caja:
        im, an, m, ba = letras(tx, F9, s, tc); px = int(s * .17); arr, aba = (int(s * (.13 + q)) for q in aire(tx)); al = int(s * .70); o = Image.new('RGBA', (an + 2 * px, al + arr + aba), ca + (255,)); o.paste(im, (px - m, arr + al - ba), im); return o
    partes = re.split(r'(\*[^*]+\*)', tx); ims = []; x = 0
    for p in partes:
        if not p: continue
        im, an, m, ba = letras(p.strip('*'), F9, s, ac if p[0] == '*' else c); ims.append((im, x - m)); x += an - .035 * s
    o = Image.new('RGBA', (int(x + .035 * s) + 4, int(s * 1.30)), c + (0,))   # alto de sobra: que no se corten las tildes
    for im, q in ims: k = Image.new('RGBA', o.size, c + (0,)); k.paste(im, (int(q) + 2, int(s * .96) - ba)); o = Image.alpha_composite(o, k)
    return o


def titulo(lineas, y, fondo, de, a, max_=150, w=936, entra='golpe', paso=.066, tiempos=None):
    """Renglones centrados, cada uno lo más grande que entra. Con `tiempos`, cada renglón aparece cuando se lo dice."""
    out = []
    for i, l in enumerate(lineas):
        tx, m = l if isinstance(l, (list, tuple)) else (l, max_); li = tx.strip('[]').replace('*', '').upper(); caja = tx.startswith('['); s = int(min(m, w / (ancho(li, F9, 1) + (.34 if caja else 0)))); im = renglon(tx, s, fondo); arr, aba = aire(tx); alto = s * .70 + (s * (.26 + arr + aba) if caja else 0)
        y += s * (.06 if caja else .6 * arr) if i else 0; out.append(Capa(im, W / 2, y + alto / 2 + (0 if caja else s * -.0), tiempos[i] if tiempos else de + (i * paso if de > 0 else 0), a, entra)); y += alto + s * .235
    return out, y


def nota(tx, x, y, de, a, fondo, s=34, w=900, peso=F8, entra='sube', al=1.25):
    """Aclaración en minúscula, centrada, con corte de línea."""
    c = colores(fondo)[0]; f = fu(peso, s); L = [[]]
    for p in tx.split():
        if L[-1] and f.getlength(' '.join(L[-1] + [p])) > w: L.append([])
        L[-1].append(p)
    im = Image.new('RGBA', (w + 20, int(len(L) * s * al + s * .5)), c + (0,)); d = ImageDraw.Draw(im)
    for i, l in enumerate(L): d.text(((w + 20) / 2, s * .95 + i * s * al), ' '.join(l), font=f, fill=c + (255,), anchor='ms')
    return Capa(im, x, y + im.height / 2, de, a, entra)


def rotulo(tx, det, x, y, de, a, fondo, s=64, color=None, ancla=None, entra='pop', caja=None):
    """Dato pegado a un objeto: número grande y aclaración abajo."""
    c = color or colores(fondo)[0]; im, an, m, ba = letras(tx, F9, s, c); n = [q for q in (det or '').split('|') if q]; f = fu(F8, int(s * .46) if s > 60 else 28); wt = int(max([an] + [f.getlength(q) for q in n])) + 24; g = int(s * .11) if n and re.search('[gjpqy,]', tx) else 0; h = int(s * .95 + g + len(n) * f.size * 1.18 + 8)   # g: que la cola de la «g» no pise la aclaración
    o = Image.new('RGBA', (wt, h), c + (0,)); o.paste(im, (int((wt - an) / 2 - m), int(s * .80) - ba), im); d = ImageDraw.Draw(o)
    for i, q in enumerate(n): d.text((wt / 2, s * .95 + g + f.size * (.86 + i * 1.18)), q, font=f, fill=c + (255,), anchor='ms')
    y += g / 2
    if caja: k = Image.new('RGBA', (wt + 28, h + 22), caja + (255,)); k.paste(o, (14, 14), o); o = k
    return Capa(o, x, y, de, a, entra, ancla)


def marca(fondo):
    """Logo, usuario y leyenda legal: igual que en la serie de las 20:30."""
    c = colores(fondo)[0]; o = Image.new('RGBA', (W, 240), c + (0,)); d = ImageDraw.Draw(o); lo = LIMA if fondo == 'negro' else NEGRO; ba = NEGRO if fondo == 'negro' else LIMA
    d.rectangle((72, 120, 123, 171), fill=lo + (255,)); d.rectangle((84, 153, 111, 160), fill=ba + (255,)); d.text((138, 153), 'BASE', font=fu(AB, 46), fill=c + (255,), anchor='ls')
    x = 140
    for q in 'SUPLEMENTOS': d.text((x, 171), q, font=fu(F8, 13), fill=(LIMA if fondo == 'negro' else NEGRO) + (255,), anchor='ls'); x += fu(F8, 13).getlength(q) + 2.6
    d.text((1008, 154), '@basesuplementos.ar', font=fu(F7, 25), fill=c + (225,), anchor='rs'); d.text((W / 2, 213), hacer.LEGAL, font=fu(F7, 18), fill=c + (215,), anchor='ms'); return Capa(o, W / 2, 120, -1, 1e9, None)


def seg(q, fr, dur):
    """«ya», 1.2, «f1», «f0+.3» (frase 0 más 0,3), «fin0», «p0.3» (palabra 3 de la frase 0)."""
    if isinstance(q, (int, float)): return float(q)
    if q == 'ya': return 0.
    if q == 'fin': return 1e9
    m = re.match(r'(fin|f|p)(\d+)(?:\.(\d+))?([+-][\d.]+)?$', q); k = fr[int(m[2])]; b = k['w'][int(m[3])] if m[1] == 'p' else k['e'] if m[1] == 'fin' else k['s']; return b + float(m[4] or 0)


def capas(q, T, J, num=0):
    """Los rótulos de una toma (q = su parte del guion, T = sus tiempos, J = datos de Blender)."""
    fo = q.get('fondo', 'lima'); out = []; fr = T['frases']; y = 310
    for r in q.get('rotulos', []):
        de, a = seg(r.get('en', 'ya'), fr, T['dur']), seg(r.get('hasta', 'fin'), fr, T['dur']); k = r.get('fondo', fo)
        if 'tit' in r:
            ti = [seg(z, fr, 0) for z in r['sinc']] if r.get('sinc') else None; c, y = titulo(r['tit'], r.get('y', 310), k, de, a, r.get('max', 150), tiempos=ti); out += c
        elif 'nota' in r: out.append(nota(r['nota'], r.get('x', W / 2), r.get('y', y + 8), de, a, k, r.get('s', 36), r.get('w', 900)))
        elif 'dato' in r: out.append(rotulo(r['dato'], r.get('det'), r.get('x', 0), r.get('y', 0), de, a, k, r.get('s', 64), {'lima': LIMA, 'negro': NEGRO, 'blanco': BLANCO}.get(r.get('color')), r.get('ancla'), r.get('entra', 'pop'), {'lima': LIMA, 'negro': NEGRO}.get(r.get('caja'))))
    if num == 0:
        for c in out:
            if c.de <= 0: c.entra = None   # el primer cuadro ya tiene el gancho completo
    if q.get('fuente'): out.append(nota('Fuente: ' + q['fuente'], W / 2, 217, 0, 1e9, fo, 19, 940, F7, None, 1.2))   # termina en 236: en la grilla (3:4) la tapa se corta en 240
    return [marca(fo)] + out


def hoja(i, cuadros, sal, ancho=235):
    """Cuadros sueltos (motor.py --hoja) con los rótulos puestos, para mirar rápido."""
    g = hacer.guion(i); D, _ = hacer.tiempos(i, True); F = []
    for k, (q, T) in enumerate(zip(g['tomas'], D['tomas'])):
        d, z = (f'{cuadros}/../cierre-{q["cierre"]}', 1) if q.get('cierre') else (cuadros, k + 1); J = json.load(open(f'{d}/toma{z}.json')); C = capas(q, T, J, k)
        for f in sorted(glob.glob(f'{d}/t{z}_*.jpg')):
            n = int(f[-8:-4]); fr = cv2.resize(cv2.imread(f), (W, H), interpolation=cv2.INTER_CUBIC)
            for c in C:
                if not (q.get('tapa_desde') and n >= J['n'] - q['tapa_desde']): c.pinta(fr, n / FPS, tuple(J['anclas'][c.ancla][min(n, J['n'] - 1)]) if c.ancla else (0, 0))
            F.append(cv2.resize(fr, (ancho, ancho * 16 // 9), interpolation=cv2.INTER_AREA))
    n = 7; h = ancho * 16 // 9; im = np.zeros((((len(F) + n - 1) // n) * (h + 4), n * (ancho + 4), 3), np.uint8) + 120
    for a, x in enumerate(F): im[a // n * (h + 4):a // n * (h + 4) + h, a % n * (ancho + 4):a % n * (ancho + 4) + ancho] = x
    cv2.imwrite(sal, im, [cv2.IMWRITE_JPEG_QUALITY, 88])


class Cuadros:
    """Los cuadros de una toma, uno atrás del otro: de una toma limpia (<tema>_<n>.mp4) o de los JPG sueltos."""
    def __init__(s, d, i, q, n):
        b = f'cierre-{q["cierre"]}' if q.get('cierre') else i; z = 1 if q.get('cierre') else n + 1; m = f'{d}/{b}_{z}'; s.k = 0; s.v = None
        if os.path.exists(m + '.mp4'): s.v = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', m + '.mp4', '-vf', f'scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:in_range=tv', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); s.J = json.load(open(m + '.json'))
        else: s.d = f'{d}/{b}/t{z}_'; s.J = json.load(open(f'{d}/{b}/toma{z}.json'))
    def lee(s):
        if s.v: return np.frombuffer(s.v.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).copy()
        fr = cv2.imread(f'{s.d}{s.k:04d}.jpg'); s.k += 1; return fr if fr.shape[1] == W else cv2.resize(fr, (W, H), interpolation=cv2.INTER_CUBIC)


def montar(i, cuadros, fake=False, sal=None, hoja=False):
    g = hacer.guion(i); D, vz = hacer.tiempos(i, fake); sal = sal or f'{A}/listos'; os.makedirs(sal, exist_ok=True); gol = []; tmp = tempfile.mkdtemp(); n = 0
    V = [Cuadros(cuadros, i, q, k) for k, q in enumerate(g['tomas'])]; J = [v.J for v in V]
    for k, (q, T) in enumerate(zip(g['tomas'], D['tomas'])):
        assert J[k]['n'] == round(T['dur'] * FPS), (i, 'la toma', k + 1, 'se renderizó con otra duración'); gol += [[round(e[0] + T['ini'], 3)] + e[1:] for e in J[k]['ev']]
        gol += [[round(seg(z[0], T['frases'], T['dur']) + T['ini'], 3)] + z[1:] for z in q.get('sonidos', [])]
    vol = sonido.mezclar(D['dur'], vz, gol, f'{tmp}/son.wav', g.get('base', 0), [(T['ini'] + f['s'], T['ini'] + f['e']) for T in D['tomas'] for f in T['frases']]); mp4 = f'{sal}/{i}.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{tmp}/son.wav', '-c:v', 'libx264', '-crf', '18', '-maxrate', '9000k', '-bufsize', '16000k', '-preset', 'slow' if not hoja else 'veryfast', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', mp4], stdin=subprocess.PIPE)
    tapa = g.get('tapa', 1.0); hechos = []
    for k, (q, T) in enumerate(zip(g['tomas'], D['tomas'])):
        C = capas(q, T, J[k], k); N = J[k]['n']
        for f in range(N):
            fr = V[k].lee()
            if k and f < 6: z = 1 + .055 * (1 - f / 6) ** 2; M = np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]); fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            tapado = q.get('tapa_desde') is not None and f >= N - q['tapa_desde']   # el avión pasa por delante de todo
            for c in C:
                if tapado: break
                c.pinta(fr, f / FPS, tuple(J[k]['anclas'][c.ancla][f]) if c.ancla else (0, 0))
            p.stdin.write(fr.tobytes())
            if n == int(tapa * FPS): cv2.imwrite(f'{sal}/{i}.jpg', fr, [cv2.IMWRITE_JPEG_QUALITY, 93])
            n += 1
    p.stdin.close(); assert p.wait() == 0; mb = os.path.getsize(mp4) / 1e6; print(i, D['dur'], 's', round(mb, 1), 'MB', f'{vol:.1f} LUFS', len(gol), 'golpes')
    assert mb < 19.5, 'jsDelivr no sirve archivos de más de 20 MB'
