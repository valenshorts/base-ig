"""Lo que corre todos los días el workflow «serie»: voz → video → cola.
  python videos/serie/diario.py producir   genera voz y video de los capítulos del calendario que falten (de hoy en adelante)
  python videos/serie/diario.py poner      los pone como reel de su día en queue/ (solo si el reel todavía no salió)
  python videos/serie/diario.py historias  duelos, capturas e historietas (videos/serie/historias/piezas.json)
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


PIE = """\n\n🛒 Catálogo completo en la web, link en la bio\n💬 Consultas por WhatsApp al 11 2178-9431 (solo mensajes, no llamadas)\n\nSUPLEMENTA DIETAS INSUFICIENTES. CONSULTE A SU MÉDICO Y/O FARMACÉUTICO.\n\n¿A quién etiquetás? 👇\n\n#humorgym #gymargentina #gymbro #suplementos #basesuplementos"""


def historias():
    """Cambia la historia de las 11:00 y la de las 21:30 por un duelo o una captura, y algunos post de las 13:00 por una historieta.
    (Esas dos historias hablaban del reel automático, que ya no es el de las 20:30.) Lo que ya salió no se toca."""
    H = f'{A}/historias'; P = json.load(open(f'{H}/piezas.json', encoding='utf-8')); R0 = P['rotar']
    for d in sorted(glob.glob(f'{R}/queue/20*')):
        f = os.path.basename(d)
        if f < hoy or not os.path.exists(f'{d}/plan.json'): continue
        q = dict(P['dias'].get(f, {})); n = datetime.date.fromisoformat(f).toordinal()
        plan = json.load(open(f'{d}/plan.json', encoding='utf-8'))
        if f >= R0['desde']:   # con 6 y 5 piezas se repetían cada 5 días: se alternan con la pregunta del día y el cierre en 3D (auto/educa3d.py)
            wd = (n - 1) % 7; historieta = 'post1' in q; semana = (n - 1) // 7
            if wd in (2, 5) or historieta: q.setdefault('historia1', R0['historia1'][(semana * 2 + 4 + {2: 0, 5: 1}.get(wd, 3)) % len(R0['historia1'])])   # los otros días, la pregunta anuncia el posteo de las 13:00
            if n % 2 == 0: q.setdefault('historia4', R0['historia4'][(n // 2 + 4) % len(R0['historia4'])])
        est = json.load(open(f'{d}/estado.json', encoding='utf-8')) if os.path.exists(f'{d}/estado.json') else {}; cambio = False
        for it in plan['items']:
            z = q.get(it['id'])
            if not z or it['id'] in est or it.get('serie') == z: continue
            tipo, k = z.split(':'); ext = 'mp4' if tipo == 'captura' else 'jpg'; o = f'{H}/listas/{tipo}_{k}.{ext}'
            if not os.path.exists(o): print(f'::warning::{f} {it["id"]}: falta {o}, queda la pieza automática'); continue
            if tipo == 'historieta':
                for x in it['imagenes']: os.remove(f'{d}/{x}')
                it['imagenes'] = [f'{it["id"]}_1.jpg']; shutil.copy(o, f'{d}/{it["id"]}_1.jpg'); open(f'{d}/{it["texto"]}', 'w', encoding='utf-8').write(P['historietas'][k]['texto'] + PIE)
            else:
                for c in ('imagen', 'video'):
                    x = it.pop(c, None)
                    if x and os.path.exists(f'{d}/{x}'): os.remove(f'{d}/{x}')
                n1 = f'{it["id"]}.{ext}'; it['video' if ext == 'mp4' else 'imagen'] = n1; shutil.copy(o, f'{d}/{n1}')
            it['serie'] = z; cambio = True; print(f, it['id'], '←', z)
        if cambio: json.dump(plan, open(f'{d}/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__': sys.exit(1 if {'producir': producir, 'poner': poner, 'historias': historias}[sys.argv[1]]() else 0)
