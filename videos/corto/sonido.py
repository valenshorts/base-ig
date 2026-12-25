"""EL SONIDO DE LOS CORTOS: cada golpe que se ve se escucha (los momentos y la fuerza salen de la física, motor.py).
Todo fabricado acá: sin canciones ni efectos con derechos. La base es un compás suave, muy por debajo de la voz."""
import os, re, subprocess, wave
import numpy as np
from scipy.signal import butter, lfilter, sosfilt
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A)); SR = 48000
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def lee(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout; x = np.frombuffer(r, np.float32).astype(float); return x / max(abs(x).max(), 1e-6)
def banda(x, a, b, o=2): return sosfilt(butter(o, [a / (SR / 2), min(b, 23000) / (SR / 2)], 'band', output='sos'), x)
def bajos(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), output='sos'), x)
def T(d): return np.arange(int(d * SR)) / SR
def norma(x): return x / max(abs(x).max(), 1e-9)


class Efectos:
    def __init__(s, semilla=5, escala=(0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24)): s.r = np.random.default_rng(semilla); s.c = {}; s.escala = escala
    def ruido(s, d): return s.r.normal(size=int(d * SR))
    def modos(s, fs, taus, amps, d): t = T(d); return sum(a * np.sin(2 * np.pi * f * t + s.r.uniform(0, 6)) * np.exp(-t / q) for f, q, a in zip(fs, taus, amps))
    def archivo(s, n):
        if n not in s.c: s.c[n] = lee(f'{R}/videos/serie/motor/sfx/{n}.wav')
        return s.c[n]
    # ---- materiales
    def terron(s, f):   # azúcar: chasquido seco y claro
        k = s.r.uniform(.85, 1.2); d = .09; t = T(d); return norma(banda(s.ruido(d), 1800 * k, 7500) * np.exp(-t / .006) + .8 * s.modos([1750 * k, 2900 * k, 4300 * k], [.012, .008, .005], [1, .7, .4], d)) * (.25 + .75 * f)
    def lata(s, f):   # aluminio lleno: golpe grave + timbre corto
        d = .5; t = T(d); return norma(1.2 * np.sin(2 * np.pi * (62 * t + 5 * (1 - np.exp(-t * 40)))) * np.exp(-t / .07) + .55 * s.modos([870, 1390, 2260, 3180, 4700], [.05, .045, .035, .02, .012], [1, .8, .6, .4, .3], d) + .5 * banda(s.ruido(d), 900, 6000) * np.exp(-t / .008)) * f
    def golpe(s, f):   # algo pesado contra la mesa
        d = .45; t = T(d); return norma(1.3 * np.sin(2 * np.pi * (52 * t + 7 * (1 - np.exp(-t * 35)))) * np.exp(-t / .085) + .5 * bajos(s.ruido(d), 700) * np.exp(-t / .02) + .22 * banda(s.ruido(d), 1500, 5000) * np.exp(-t / .006)) * f
    def carne(s, f):   # palmada blanda
        d = .35; t = T(d); return norma(1.0 * np.sin(2 * np.pi * (70 * t + 6 * (1 - np.exp(-t * 45)))) * np.exp(-t / .05) + .9 * banda(s.ruido(d), 300, 2600) * np.exp(-t / .018)) * f
    def madera(s, f): k = s.r.uniform(.9, 1.12); d = .2; t = T(d); return norma(s.modos([410 * k, 980 * k, 1720 * k], [.03, .018, .01], [1, .5, .3], d) + .35 * banda(s.ruido(d), 800, 5000) * np.exp(-t / .005)) * f
    def plastico(s, f): k = s.r.uniform(.9, 1.12); d = .22; t = T(d); return norma(s.modos([240 * k, 620 * k, 1310 * k, 2400 * k], [.035, .022, .012, .006], [1, .7, .4, .25], d) + .3 * banda(s.ruido(d), 1000, 6000) * np.exp(-t / .005)) * f
    def vidrio(s, f): k = s.r.uniform(.94, 1.08); d = .6; return norma(s.modos([1980 * k, 3350 * k, 5210 * k, 7600 * k], [.14, .09, .05, .03], [1, .6, .35, .2], d)) * f
    def huevo(s, f): k = s.r.uniform(.9, 1.15); d = .12; t = T(d); return norma(s.modos([780 * k, 1460 * k], [.014, .009], [1, .5], d) + .4 * banda(s.ruido(d), 900, 4500) * np.exp(-t / .005)) * f
    def papel(s, f): d = .16; t = T(d); return norma(banda(s.ruido(d), 1500, 9000) * np.exp(-((t - .02) / .03) ** 2) + .4 * bajos(s.ruido(d), 400) * np.exp(-t / .03)) * f
    def grano(s, f): d = .04; t = T(d); return norma(banda(s.ruido(d), 2500, 9000) * np.exp(-t / .004)) * f
    def metal(s, f): k = s.r.uniform(.95, 1.06); d = .7; t = T(d); return norma(.9 * np.sin(2 * np.pi * (58 * t + 5 * (1 - np.exp(-t * 40)))) * np.exp(-t / .08) + .6 * s.modos([520 * k, 1130 * k, 1890 * k, 3020 * k], [.16, .12, .08, .04], [1, .7, .5, .3], d)) * f
    # ---- avisos
    def tic(s, f):   # nota de marimba que sube con la cuenta (f = 0 a 1)
        esc = s.escala; m = 67 + esc[int(round(f * (len(esc) - 1)))]; d = .35; t = T(d); q = hz(m); return .55 * (np.sin(2 * np.pi * q * t) + .28 * np.sin(2 * np.pi * q * 3.93 * t) * np.exp(-t * 34)) * np.exp(-t * 13)
    def pop(s, f): d = .12; t = T(d); return np.sin(2 * np.pi * np.cumsum(320 + 900 * np.exp(-t * 50)) / SR) * np.exp(-t / .03) * f
    def bien(s, f): d = .9; t = T(d); return (.5 * np.sin(2 * np.pi * hz(79) * t) * np.exp(-t * 5) + .5 * np.sin(2 * np.pi * hz(84) * np.maximum(t - .09, 0)) * np.exp(-np.maximum(t - .09, 0) * 5) * (t > .09)) * .6 * f
    def mal(s, f):
        d = .42; t = T(d); y = sum(np.sign(np.sin(2 * np.pi * q * t)) for q in (147, 156)) * .3; y = bajos(y, 1500) * ((t < .16) | ((t > .2) & (t < .40))); return y * f
    def zas(s, f): d = .28; t = T(d); y = s.ruido(d); a = banda(y, 500, 1800); b = banda(y, 1500, 6000); k = t / d; return norma((a * (1 - k) + b * k) * np.sin(np.pi * k) ** 1.5) * .7 * f
    def avion(s, f):   # viene hacia la cámara: crece, sube y corta
        d = .95; t = T(d); k = t / d; y = s.ruido(d); return norma((banda(y, 250, 1100) * (1 - k) + banda(y, 700, 5200) * k) * k ** 2.2 * np.minimum(1, (d - t) / .03)) * f
    def agua(s, f, d=1.0):   # chorro con burbujas
        t = T(d); y = banda(s.ruido(d), 420, 5200) * .35 * np.minimum(1, t / .06) * np.minimum(1, (d - t) / .12)
        for q in np.arange(0, d - .07, .045):
            p = s.r.uniform(380, 1150); n = T(.045); b = np.sin(2 * np.pi * np.cumsum(p * (1 + .8 * n / .045)) / SR) * np.hanning(len(n)) * .5; a = int((q + s.r.uniform(0, .03)) * SR); y[a:a + len(b)] += b[:len(y) - a]
        return norma(y) * .8 * f
    def gota(s, f): n = T(.07); p = s.r.uniform(600, 1000); return np.sin(2 * np.pi * np.cumsum(p * (1 + 1.1 * n / .07)) / SR) * np.hanning(len(n)) * f
    def riser(s, f, d=.7): t = T(d); k = t / d; return norma(banda(s.ruido(d), 600, 7000) * k ** 3 + .5 * np.sin(2 * np.pi * np.cumsum(180 + 620 * k ** 2) / SR) * k ** 2) * f
    def candado(s, f): return norma(np.concatenate([s.metal(1)[:int(.08 * SR)], s.metal(1)])) * f


# Cuatro bases, una distinta cada día (la elige «base» en el guion). Mismos timbres que la serie de las 20:30.
# raices y acordes: notas MIDI de cada compás · bajo: qué toca en cada corchea (0 raíz, 7 quinta, 12 octava, None nada) · los números de bombo, chas y toque son corcheas del compás
DO = (0, 2, 5, 7, 9, 12, 14, 17, 19, 21, 24)   # las notas que cuentan suben por la escala de la base
BASES = [
    dict(bpm=108, raices=(43, 40, 48, 38), acordes=((67, 71, 74), (67, 71, 76), (67, 72, 76), (66, 69, 74)), bajo=(0, None, 7, None, 0, None, 4, 7), bombo=(0, 4), chas=(2, 6), toque=(2, 5), escala=(0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24), swing=.012),
    dict(bpm=100, raices=(48, 43, 45, 41), acordes=((64, 67, 72), (62, 67, 71), (64, 69, 72), (65, 69, 72)), bajo=(0, None, None, 0, None, None, 7, None), bombo=(0, 4), chas=(3, 6), toque=(1, 4, 7), escala=DO, swing=0),
    dict(bpm=114, raices=(45, 41, 48, 43), acordes=((64, 69, 72), (65, 69, 72), (64, 67, 72), (62, 67, 71)), bajo=(None, 0, None, 0, None, 0, None, 12), bombo=(0, 2, 4, 6), chas=(2, 6), toque=(3, 7), escala=DO, swing=0),
    dict(bpm=94, raices=(38, 43, 48, 45), acordes=((65, 69, 72), (65, 71, 74), (64, 67, 71), (64, 67, 72)), bajo=(0, None, None, 7, 0, None, 12, None), bombo=(0, 3), chas=(2, 6), toque=(1, 4), escala=DO, swing=.06),
]


def base(dur, estilo=0, semilla=3):
    """Compás de fondo: bajo pulsado, acordes cortos y chasquidos. Va muy por debajo de la voz."""
    B = BASES[estilo % len(BASES)]; r = np.random.default_rng(semilla); n = int(dur * SR) + 2 * SR; y = np.zeros(n); b = 60 / B['bpm']
    def put(x, t, g): a = int(t * SR); j = min(n, a + len(x)); y[a:j] += x[:j - a] * g
    def cuerda(m, l=.6, br=5): f = hz(m); k = int(l * SR); p = int(SR / f); z = np.convolve(r.uniform(-1, 1, p), np.ones(br) / br, 'same'); x = np.zeros(k); x[:p] = z; a = np.zeros(p + 2); a[0] = 1; a[p] = a[p + 1] = -.498; return lfilter([1], a, x) * np.exp(-np.arange(k) / SR * 5)
    def marimba(m, l=.4): t = T(l); f = hz(m); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 30)) * np.exp(-t * 11)
    def bombo(): t = T(.26); return np.sin(2 * np.pi * (46 * t + 8 * (1 - np.exp(-t * 30)))) * np.exp(-t * 12)
    def plato(l=.05): x = r.normal(size=int(l * SR)); return norma(banda(x, 6500, 15000)) * np.exp(-T(l) / .010)
    def chas(): x = r.normal(size=int(.10 * SR)); return norma(banda(x, 1300, 5200)) * np.exp(-T(.10) / .018)
    k = 0; t = 0
    while t < dur + .3:
        c, q = k // 8 % 4, k % 8; z = t + (B['swing'] if q % 2 else 0); no = B['bajo'][q]
        if no is not None: put(cuerda(B['raices'][c] + (3 if no == 4 and B['acordes'][c][0] % 12 == (B['raices'][c] + 3) % 12 else no), .7), z, .60)
        if q in B['toque']: [put(marimba(m), z + .004 * j, .085) for j, m in enumerate(B['acordes'][c])]
        if q in B['bombo']: put(bombo(), z, .42 if len(B['bombo']) < 3 else .30)
        if q in B['chas']: put(chas(), z, .10)
        put(plato(), z, .045 if q % 2 else .022); t += b / 2; k += 1
    return y[:int(dur * SR)]


def mezclar(dur, vz, golpes, sal, estilo=0, frases=()):
    """vz: voz ya ubicada. golpes: [(segundo, efecto, fuerza[, extra])]"""
    n = int(dur * SR); E = Efectos(escala=BASES[estilo % len(BASES)]['escala']); fx = np.zeros(n + 3 * SR); vz = np.pad(vz, (0, max(0, n - len(vz))))[:n]
    VOL = dict(tic=.30, terron=.42, lata=.62, golpe=.75, carne=.62, madera=.5, plastico=.5, vidrio=.30, huevo=.45, papel=.35, grano=.25, metal=.6, pop=.34, bien=.28, mal=.30, zas=.42, avion=.55, agua=.36, gota=.3, riser=.25, candado=.5)
    for g in golpes:
        t, q, f = g[:3]; x = getattr(E, q)(f, **(g[3] if len(g) > 3 else {})) * VOL[q]; a = int(max(t, 0) * SR); j = min(len(fx), a + len(x)); fx[a:j] += x[:j - a]
    fx = fx[:n]; mu = base(dur, estilo); mu = mu / np.sqrt((mu ** 2).mean()); ev = np.clip(lfilter([.0006], [1, -.9994], abs(vz)) / .03, 0, 1); hay = np.sqrt((vz[abs(vz) > .02] ** 2).mean()) if (abs(vz) > .02).any() else .1
    r = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9); resto = mu * hay * .135 * (1 - .6 * ev) + fx * (1 - .45 * ev); g = np.ones(n)
    for p0, p1 in frases:   # la voz siempre clara: donde los golpes la tapan, bajan hasta quedar 9 dB por debajo
        q = slice(int(p0 * SR), int(p1 * SR)); d = r(vz[q]) - r(resto[q]); g[q] = np.minimum(g[q], 10 ** (min(0, d - 9) / 20)); print(f'  voz {d:.0f} dB arriba de {p0:.1f} a {p1:.1f} s' + (f' → golpes {d - 9:.0f} dB' if d < 9 else ''))
    k = np.hanning(int(.09 * SR)); x = vz + resto * np.convolve(np.pad(g, len(k), 'edge'), k / k.sum(), 'same')[len(k):-len(k)]
    f = int(.02 * SR); x[-f:] *= np.linspace(1, 0, f)
    crudo = sal + '.crudo.wav'; w = wave.open(crudo, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x / max(1, abs(x).max()), -1, 1) * 32767).astype('<i2').tobytes()); w.close()
    def lufs(a): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', a, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    g = -14.5 - lufs(crudo)
    for _ in range(4):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false', '-ar', str(SR), sal], check=True); fin = lufs(sal)
        if abs(fin + 14.5) < .25: break
        g += -14.5 - fin
    os.remove(crudo); return fin
