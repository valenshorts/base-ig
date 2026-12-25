"""LOS CORTOS DE LAS 13:00 («el dato a escala»): un tema de auto/banco.py contado en unos 10 segundos con objetos 3D que pesan.
Guion en videos/corto/guiones/<id>.json, escenas en videos/corto/temas.py, física y cámara en motor.py.

  python videos/corto/hacer.py voz     <id>            voz de Valentín (ELEVENLABS_API_KEY). NUNCA paga dos veces el mismo guion.
  python videos/corto/hacer.py tiempos <id> [--fake]   cuánto dura cada toma
  python videos/corto/hacer.py hoja    <id> --cuadros carpeta --sal hoja.jpg       los cuadros sueltos de motor.py --hoja, con los rótulos
  python videos/corto/hacer.py montar  <id> --cuadros carpeta --sal carpeta [--fake]  cuadros + rótulos + sonido → <id>.mp4 y .jpg (la tapa)

La voz manda: primero se graba, después se renderiza cada toma con lo que dura. Los golpes que se escuchan son los de la física."""
import argparse, hashlib, importlib.util, json, math, os, re, subprocess, sys, wave
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A)); SR = 48000; FPS = 30
LIMA, NEGRO = (198, 244, 50), (11, 11, 12)
LEGAL = 'SUPLEMENTA DIETAS INSUFICIENTES. CONSULTE A SU MÉDICO Y/O FARMACÉUTICO.'


def serie():
    """El motor de la serie: corta la voz en los silencios de verdad."""
    e = importlib.util.spec_from_file_location('serie_hacer', f'{R}/videos/serie/hacer.py'); m = importlib.util.module_from_spec(e); e.loader.exec_module(m); return m


CIERRE = 2.5   # el cierre dura siempre lo mismo: se renderiza una sola vez por personaje y sirve para todos los temas
def guion(i):
    if i.startswith('cierre-'): return {'id': i, 'tomas': [{'frases': [{'voz': 'Mandáselo al que endulza todo.'}], 'min': CIERRE, 'cola': -9}]}
    g = json.load(open(f'{A}/guiones/{i}.json', encoding='utf-8'))
    return g
def frases(g): return [f for q in g['tomas'] for f in q['frases']]
def hablado(v): return re.sub(r'\{[^|}]*\|([^}]*)\}', r'\1', v).replace('*', '')


def voz(i):
    g = guion(i); texto = ' '.join(hablado(f['voz']) for f in frases(g)); d = f'{A}/voces/{i}'; sys.path.insert(0, f'{R}/videos'); import locucion as L
    h = hashlib.sha1((texto + L.VOICE_ID).encode()).hexdigest()
    if os.path.exists(d + '.json') and json.load(open(d + '.json'))['huella'] == h: print(i, 'la voz ya está, no se gasta'); return
    os.makedirs(f'{A}/voces', exist_ok=True); modelo, pal = L.tts(texto, '', '', d + '.mp3')
    json.dump({'huella': h, 'modelo': modelo, 'palabras': pal}, open(d + '.json', 'w'), ensure_ascii=False); print(i, len(texto), 'caracteres', modelo)


def tomas_de_voz(i, fake):
    g = guion(i); F = frases(g)
    if fake:
        out = []
        for f in F: w = re.sub(r'\[[^\]]*\]', '', hablado(f['voz'])).split(); du = .062 * sum(len(x) + 1 for x in w) + .12; cu = np.cumsum([0] + [len(x) + 1 for x in w]); t = np.arange(int(du * SR)) / SR; out.append((.10 * np.sin(2 * np.pi * 150 * t) * abs(np.sin(t * 13)), list(cu[:-1] / cu[-1] * du)))
        return out
    S = serie(); S.A = A; return S.tomas({'frases': F, 'personaje': {}}, i, False)


def tiempos(i, fake=False):
    """Cada toma dura lo que dura su voz (o el mínimo del guion). Los tiempos de las frases son relativos a su toma."""
    g = guion(i); V = tomas_de_voz(i, fake); k = 0; ini = 0; T = []; pistas = []
    for n, q in enumerate(g['tomas']):
        t = 0; fs = []
        for j, f in enumerate(q['frases']):
            s, w = V[k]; k += 1; du = len(s) / SR; t += f.get('pausa', .12 if j == 0 else .25)
            if q.get('cierre'):   # el cierre dura siempre 2,5 s: una frase larga arranca un poco antes del corte
                t = min(t, CIERRE - .06 - du); falta = (T[-1]['frases'][-1]['e'] + .16) - (T[-1]['dur'] + t)
                if falta > 0: x = math.ceil(falta * FPS) / FPS; T[-1]['dur'] = round(T[-1]['dur'] + x, 4); ini += x
            fs.append(dict(s=round(t, 3), e=round(t + du - .08, 3), w=[round(t + z, 3) for z in w])); pistas.append((ini + t, s)); t += du - .08
        dur = CIERRE if q.get('cierre') else round(math.ceil(max(q.get('min', 0), t + q.get('cola', .3)) * FPS) / FPS, 4); T.append(dict(ini=round(ini, 4), dur=dur, frases=fs)); ini += dur
    vz = np.zeros(int(ini * SR) + SR)
    for t, s in pistas: a = int(t * SR); vz[a:a + len(s)] += s
    return dict(id=i, tomas=T, dur=round(ini, 4)), vz[:int(ini * SR)]


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('orden'); p.add_argument('id'); p.add_argument('--fake', action='store_true'); p.add_argument('--cuadros'); p.add_argument('--sal'); p.add_argument('--rapido', action='store_true'); a = p.parse_args()
    if a.orden == 'voz': voz(a.id)
    if a.orden == 'tiempos':
        D, _ = tiempos(a.id, a.fake)
        if a.sal: json.dump(D, open(a.sal, 'w'))
        print(json.dumps(D))
    if a.orden == 'hoja':
        import montaje; montaje.hoja(a.id, a.cuadros, a.sal)
    if a.orden == 'montar':
        import montaje; montaje.montar(a.id, a.cuadros, a.fake, a.sal, a.rapido)
