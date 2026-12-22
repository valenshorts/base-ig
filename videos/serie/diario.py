"""Lo que corre todos los días el workflow «serie»: voz → video → cola.
  python videos/serie/diario.py producir   genera voz y video de los capítulos del calendario que falten (de hoy en adelante)
  python videos/serie/diario.py poner      los pone como reel de su día en queue/ (solo si el reel todavía no salió)
Si un capítulo falla o no hay capítulo para un día, ese día sale el reel automático de siempre: nunca queda sin reel.
"""
import datetime, glob, hashlib, json, os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A))
hoy = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).date().isoformat()
CAL = json.load(open(f'{A}/calendario.json', encoding='utf-8'))


def huella(i): return hashlib.sha1(b''.join(open(f, 'rb').read() for f in (f'{A}/capitulos/{i}.json', f'{A}/motor/main.js', f'{A}/hacer.py'))).hexdigest()
def lee(f): return open(f, encoding='utf-8').read().strip() if os.path.exists(f) else ''
def salio(f): e = f'{R}/queue/{f}/estado.json'; return os.path.exists(e) and 'reel' in json.load(open(e, encoding='utf-8'))


def producir():
    mal = 0
    for f, i in sorted(CAL.items()):
        if f < hoy or salio(f): continue
        if lee(f'{A}/listos/{i}.huella') == huella(i) and os.path.exists(f'{A}/listos/{i}.mp4'): print(f, i, 'ya está listo'); continue
        try:
            for o in ('voz', 'video', 'hoja'): subprocess.run([sys.executable, f'{A}/hacer.py', o, i], check=True)
            open(f'{A}/listos/{i}.huella', 'w').write(huella(i))
        except subprocess.CalledProcessError as e: mal += 1; print(f'::error::{f} {i}: {e}')
    return mal


def poner():
    for f, i in sorted(CAL.items()):
        d = f'{R}/queue/{f}'
        if f < hoy or salio(f):
            for x in glob.glob(f'{A}/listos/{i}.mp4') + glob.glob(f'{A}/listos/{i}_hoja.jpg'): os.remove(x)
            continue
        h = lee(f'{A}/listos/{i}.huella')
        if not os.path.exists(f'{d}/plan.json') or not h or lee(f'{d}/serie.ok') == f'{i} {h}': continue
        shutil.copy(f'{A}/listos/{i}.mp4', f'{d}/reel.mp4'); shutil.copy(f'{A}/listos/{i}.txt', f'{d}/reel.txt')
        open(f'{d}/voz.ok', 'w').write('serie 3D (ya trae la voz de Valentín)\n'); open(f'{d}/serie.ok', 'w').write(f'{i} {h}\n'); print(f, '←', i)
    quedan = [f for f in CAL if f > hoy]; print('Capítulos por salir:', len(quedan))
    if len(quedan) < 3: print('::warning::Quedan menos de 3 capítulos de la serie: escribir más en videos/serie/capitulos y sumarlos a calendario.json')


if __name__ == '__main__': sys.exit(1 if {'producir': producir, 'poner': poner}[sys.argv[1]]() else 0)
