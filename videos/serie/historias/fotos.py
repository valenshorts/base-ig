"""Fotos de los personajes para historias e historietas: python videos/serie/historias/fotos.py [nombre ...]  → fotos/<nombre>.jpg
Cada foto: (nombre, capítulo del que salen los personajes, escenario, actuación, segundo, cámara, hacia dónde mira la cámara)"""
import base64, json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A)); pedidas = sys.argv[1:]; sys.argv = ['x', 'x', 'x']
import hacer as H
from playwright.sync_api import sync_playwright
F = lambda **k: dict(dict(s=1, e=3, quien=1, cara='harto', cam='medio', gesto='quieto', mira='cam', ev=None, ev2=None, abierta=False, reaccion=None), **k)
UNO = ([0, 2.6, 13.2], [0, 2.45, 0]); DOS = ([.72, 2.4, 13.4], [.72, 2.5, 0]); CUA = ([0, 2.3, 9.2], [0, 1.8, 0]); CUA2 = ([.72, 2.4, 12.4], [.72, 1.9, 0])
CR, WH, SH, MA, PR = 'unpoquito', 'nochebuena', 'shaker', 'magnesio', 'preentreno'
J = [
 # duelos (de cuerpo entero, con lugar arriba para el título)
 ('d_arana', CR, 'alacena', [F(cara='desprecio', mira='der', gesto='senala', ev='arana', s=.2)], 2.2, ([.5, 2.5, 12.6], [.5, 2.5, 0])),
 ('d_moho', SH, 'cocina', [F(cara='asco', mira='der', gesto='encoge'), F(s=1.1, quien=2, cara='feliz', gesto='saluda')], 2.2, DOS),
 ('d_mesa', WH, 'navidad', [F(cara='enojo', gesto='cintura', mira='der'), F(s=1.1, quien=2, cara='picaro', gesto='cintura')], 2.2, DOS),
 ('d_cocina', WH, 'cocina', [F(cara='desprecio', gesto='senala', mira='der'), F(s=1.1, quien=2, cara='feliz', gesto='saluda')], 2.2, DOS),
 ('d_pan', WH, 'navidad', [F(cara='serio', mira='der'), F(s=1.1, quien=2, cara='orgullo', gesto='cintura')], 2.2, ([1.95, 2.5, 11.4], [1.95, 2.35, 0])),
 ('d_magnesio', MA, 'alacena', [F(cara='desprecio', gesto='encoge')], 2.2, UNO),
 ('d_pre', PR, 'noche', [F(cara='susto', gesto='brazos')], 2.2, UNO),
 ('d_whey', 'scoop', 'gimnasio', [F(cara='picaro', gesto='cintura')], 2.2, UNO),
 ('d_scoop', 'scoop', 'cocina', [F(cara='susto', gesto='brazos', mira='arriba', ev='tapa', ev2='manoadentro', abierta=True, s=.6)], 2.4, UNO),
 ('d_gym', CR, 'gimnasio', [F(cara='desprecio', gesto='cintura')], 2.2, UNO),
 ('d_crea', CR, 'cocina', [F(cara='picaro', gesto='encoge')], 2.2, UNO),
 ('d_triste', CR, 'alacena', [F(cara='triste', gesto='encoge')], 2.2, UNO),
 ('d_ano', CR, 'navidad', [F(cara='feliz', gesto='saluda')], 2.2, UNO),
 # historieta del shaker
 ('s1', SH, 'cocina', [F(cara='harto')], 2.2, CUA), ('s2', SH, 'cocina', [F(cara='susto', gesto='brazos')], 2.2, CUA),
 ('s3', SH, 'cocina', [F(cara='susto', mira='der'), F(s=1.1, quien=2, cara='feliz', gesto='saluda')], 2.2, CUA2),
 ('s4', SH, 'cocina', [F(cara='desprecio', gesto='senala', mira='der'), F(s=1.1, quien=2, cara='triste')], 2.2, CUA2),
 # historieta del que pide un poquito
 ('p1', CR, 'gimnasio', [F(cara='desprecio', mira='der')], 2.2, CUA), ('p2', CR, 'gimnasio', [F(cara='harto', gesto='encoge')], 2.2, CUA),
 ('p3', CR, 'gimnasio', [F(cara='susto', mira='arriba', gesto='brazos', ev='tapa', ev2='manoadentro', abierta=True, s=.6)], 2.4, ([0, 2.7, 10.6], [0, 2.3, 0])),
 ('p4', CR, 'gimnasio', [F(cara='enojo', gesto='senala')], 2.2, CUA),
 # historieta del pre-entreno
 ('n1', PR, 'noche', [F(cara='dormido')], 2.2, CUA), ('n2', PR, 'noche', [F(cara='susto', gesto='brazos')], 2.2, CUA),
 ('n3', PR, 'noche', [F(cara='serio', gesto='stop')], 2.2, CUA), ('n4', PR, 'noche', [F(cara='harto', gesto='encoge')], 2.2, CUA)]
FU = [['M9', '/fonts/Montserrat-900.ttf', 'normal'], ['M8', '/fonts/Montserrat-800.ttf', 'normal'], ['AB', '/fonts/ArchivoBlack.ttf', 'normal']]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for n, i, esc, fr, t, (po, lo) in J:
        if pedidas and n not in pedidas: continue
        o = H.cap(i); c = dict(id='x', titulo='', texto='', cierre=dict(lineas=[''], palabra='', productos=[]), escenario=esc, personaje=o['personaje'])
        for k in ('moscas', 'nube'):
            if k in o: c[k] = o[k]
        if len({f['quien'] for f in fr}) > 1: c['companero'] = {k: v for k, v in o['companero'].items() if k != 'sale'}
        g = b.new_page(viewport=dict(width=1080, height=1920)); g.on('pageerror', lambda e: print('ERROR', n, e))
        g.add_init_script('window.FUENTES=' + json.dumps(FU)); g.goto(f"http://localhost:{H.servir(dict(cap=c, frases=fr, textos=[], cierre=99, dur=99, env=[0] * 3000))}/index.html"); g.wait_for_function('window.listo', timeout=60000)
        open(f'{A}/fotos/{n}.jpg', 'wb').write(base64.b64decode(g.evaluate('([t,p,l])=>limpio(t,p,l)', [t, po, lo]).split(',')[1])); g.close(); print(n, end=' ', flush=True)
    b.close()
