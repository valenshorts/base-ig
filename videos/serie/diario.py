"""Lo que corre todos los días el workflow «serie»: voz → video → cola.
  python videos/serie/diario.py voces      genera las voces que falten (de hoy en adelante) y anota qué capítulos hay que renderizar
  python videos/serie/diario.py uno <id>   video + hoja de un capítulo
  python videos/serie/diario.py producir   lo mismo pero todo seguido, para usar a mano
  python videos/serie/diario.py poner      los pone como reel de su día en queue/ (solo si el reel todavía no salió)
  python videos/serie/diario.py historias  duelos, capturas e historietas (videos/serie/historias/piezas.json)
Si se terminan los capítulos escritos, la serie se repite sola (completar): el reel automático viejo solo sale si falla el render.
"""
import datetime, glob, hashlib, json, os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A))
hoy = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).date().isoformat()
ESCRITOS = json.load(open(f'{A}/calendario.json', encoding='utf-8'))
ATADOS = {'nochebuena', 'lunes', 'findeano', 'primero', 'viniste', 'rosca'}   # hablan de una fecha: no se repiten


def completar(cal, hasta):
    """Red de seguridad (Valentín, 24/12: «para que no vuelva el reel animado de antes»): los días sin capítulo escrito repiten la serie.
    Va siempre el que hace más tiempo que salió, con 14 días de aire como mínimo. No gasta voz: ya está guardada."""
    cal = dict(cal); usado = {}; d = datetime.date.fromisoformat(min(cal))
    while d.isoformat() <= hasta:
        f = d.isoformat()
        if f not in cal:
            libres = sorted((u, i) for i, u in usado.items() if i not in ATADOS and (d - datetime.date.fromisoformat(u)).days >= 14)
            if libres: cal[f] = libres[0][1]
        if f in cal: usado[cal[f]] = f
        d += datetime.timedelta(days=1)
    return cal


CAL = completar(ESCRITOS, (datetime.date.fromisoformat(hoy) + datetime.timedelta(days=4)).isoformat())


def huella(i): return hashlib.sha1(b''.join(open(f, 'rb').read() for f in (f'{A}/capitulos/{i}.json', f'{A}/motor/main.js', f'{A}/hacer.py'))).hexdigest()
def lee(f): return open(f, encoding='utf-8').read().strip() if os.path.exists(f) else ''
def salio(f): e = f'{R}/queue/{f}/estado.json'; return os.path.exists(e) and 'reel' in json.load(open(e, encoding='utf-8'))


def faltan(): return [(f, i) for f, i in sorted(CAL.items()) if f >= hoy and not salio(f) and not (lee(f'{A}/listos/{i}.huella') == huella(i) and os.path.exists(f'{A}/listos/{i}.mp4'))]


def voces():
    """Primer paso del workflow: las voces que faltan (nunca paga dos veces el mismo guion) y la lista de capítulos para renderizar."""
    lista, fallas = [], 0
    for f, i in faltan():
        if subprocess.run([sys.executable, f'{A}/hacer.py', 'voz', i]).returncode: fallas += 1; print(f'::error::{f} {i}: no salió la voz')
        else: lista.append(i)
    open(os.environ.get('GITHUB_OUTPUT', os.devnull), 'a').write(f'faltan={json.dumps(lista)}\nfallas={fallas}\n'); print('Para renderizar:', lista or 'nada')


def uno(i):
    """Un capítulo entero: video + hoja de cuadros + huella (cada uno corre en su propia máquina)."""
    for o in ('video', 'hoja'): subprocess.run([sys.executable, f'{A}/hacer.py', o, i], check=True)
    if subprocess.run([sys.executable, f'{A}/tapa.py', i]).returncode: print(f'::warning::{i}: no salió la tapa, el reel usa su primer cuadro')
    open(f'{A}/listos/{i}.huella', 'w').write(huella(i))


def producir():
    """Todo seguido en una sola máquina (para usar a mano; el workflow reparte con «voces» y «uno»)."""
    mal = 0
    for f, i in faltan():
        try: subprocess.run([sys.executable, f'{A}/hacer.py', 'voz', i], check=True); uno(i)
        except subprocess.CalledProcessError as e: mal += 1; print(f'::error::{f} {i}: {e}')
    return mal


def poner():
    pendientes = {i for f, i in CAL.items() if f >= hoy and not salio(f)}
    for x in glob.glob(f'{A}/listos/*.mp4') + glob.glob(f'{A}/listos/*_hoja.jpg'):   # lo que ya salió no ocupa lugar
        if os.path.basename(x).replace('_hoja.jpg', '').replace('.mp4', '') not in pendientes: os.remove(x)
    for f, i in sorted(CAL.items()):
        d = f'{R}/queue/{f}'
        if f < hoy or salio(f): continue
        h = lee(f'{A}/listos/{i}.huella')
        if not os.path.exists(f'{d}/plan.json') or not h or lee(f'{d}/serie.ok') == f'{i} {h}': continue
        shutil.copy(f'{A}/listos/{i}.mp4', f'{d}/reel.mp4'); shutil.copy(f'{A}/listos/{i}.txt', f'{d}/reel.txt')
        open(f'{d}/voz.ok', 'w').write('serie 3D (ya trae la voz de Valentín)\n'); open(f'{d}/serie.ok', 'w').write(f'{i} {h}\n'); print(f, '←', i)
    tapas(); quedan = [f for f in ESCRITOS if f > hoy]; print('Capítulos nuevos por salir:', len(quedan))
    if len(quedan) < 3: print('::warning::Quedan menos de 3 capítulos nuevos de la serie: escribir más en videos/serie/capitulos y sumarlos a calendario.json (mientras tanto se repiten los viejos)')


def tapas():
    """Regla de Valentín (25/12): todos los videos salen con miniatura. Copia listos/<id>_tapa.jpg a la cola y la anota en plan.json."""
    for f, i in sorted(CAL.items()):
        d = f'{R}/queue/{f}'; o = f'{A}/listos/{i}_tapa.jpg'
        if f < hoy or salio(f) or not lee(f'{d}/serie.ok').startswith(i + ' '): continue
        if not os.path.exists(o): print(f'::warning::{f} {i}: el reel va sin tapa propia (python videos/serie/tapa.py {i})'); continue
        plan = json.load(open(f'{d}/plan.json', encoding='utf-8')); it = next((x for x in plan['items'] if x['id'] == 'reel'), None)
        if not it: continue
        shutil.copy(o, f'{d}/reel_tapa.jpg')
        if it.get('portada') != 'reel_tapa.jpg': it['portada'] = 'reel_tapa.jpg'; json.dump(plan, open(f'{d}/plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(f, 'tapa ←', i)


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
            if not z or it['id'] in est or it.get('serie') == z or it.get('corto'): continue   # el video de las 13:00 manda sobre la historieta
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


if __name__ == '__main__': sys.exit(1 if {'voces': voces, 'uno': uno, 'producir': producir, 'poner': poner, 'historias': historias}[sys.argv[1]](*sys.argv[2:]) else 0)
