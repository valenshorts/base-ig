"""GENERADOR AUTOMÁTICO del contenido diario de BASE (sin Claude): lo corre GitHub Actions todos los días.

Arma las 7 piezas de cada día (2 posts, 4 historias y 1 reel) a partir de:
  auto/banco.py     temas educativos (con datos y fuentes ya verificados)
  auto/catalogo.py  productos, precios, combos, mayoristas y «confianza»
  auto/piezas.py    plantillas con el Design System de BASE (kit/lib.py) y el guion del reel (videos/)
y las deja en queue/AAAA-MM-DD/ (plan.json + JPG + MP4 + textos). Después el workflow «publicar» las sube
solas a su hora y el workflow «voz» le pone la voz de Valentín al reel (si está el secreto ELEVENLABS_API_KEY).

Uso:
  python auto/generar.py                    # hoy (si falta y son antes de las 10) y los 3 días siguientes, hora Argentina
  python auto/generar.py --fecha 2026-12-05 # un día puntual
  python auto/generar.py --dias 3           # hoy + los próximos 2
  python auto/generar.py --sin-reel         # para probar rápido (no renderiza el video)
Nunca pisa un día que ya tiene plan.json (contenido hecho a mano o ya generado).

Calendario semanal (estrategia aprobada 17/11):
  lun EDUCA + PRODUCTOS (combo) · mar EDUCA + MAYORISTAS · mié CONFIANZA + PRODUCTOS (comparación)
  jue EDUCA + PRODUCTOS (destacado) · vie EDUCA + MAYORISTAS · sáb CONFIANZA + PRODUCTOS (combo) · dom EDUCA + PRODUCTOS (destacado)
  Desde el 25/12: los días con tema en videos/corto/calendario.json, a las 13:00 va el VIDEO de ese tema (lo pone el workflow «corto»;
  el carrusel que se arma acá queda de respaldo por si el video no está) y CONFIANZA pasa a los jueves a las 19:30.
"""
import argparse, datetime as dt, json, os, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import piezas as P  # noqa: E402
import feed3d as F3  # noqa: E402  (placas 3D; si falta una escena, sale la plantilla de piezas.py)
from banco import TEMAS  # noqa: E402
from catalogo import (PRODUCTOS, COMBOS, ORDEN_PRODUCTO_DIA, ORDEN_DESTACADO, COMPARACIONES,  # noqa: E402
                      MAYORISTAS, CONFIANZA)

ART = dt.timezone(dt.timedelta(hours=-3))
USADOS = os.path.join(AQUI, 'usados.json')
TEMA = {t['id']: t for t in TEMAS}
DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']


def hoy_art():
    return dt.datetime.now(ART).date()


def elegir_temas(fecha, n, usados, excluir=(), con_post=True):
    """Los temas que nunca salieron primero (en orden del banco); después, el que hace más tiempo que no sale (≥ 30 días)."""
    lim = (fecha - dt.timedelta(days=30)).isoformat()
    cand = [t['id'] for t in TEMAS if usados.get(t['id'], '0000') < lim and t['id'] not in excluir]
    cand.sort(key=lambda i: (usados.get(i, '0000'), (i in F3.EDUCA) != con_post, [t['id'] for t in TEMAS].index(i)))   # con escena 3D: primero si ese día lleva post educativo; si no, se guardan
    if len(cand) < n:   # banco chico: repetir igual el más viejo
        resto = sorted((t['id'] for t in TEMAS if t['id'] not in cand and t['id'] not in excluir), key=lambda i: usados.get(i, '0000'))
        cand += resto
    return cand[:n]


def corto_del_dia(fecha):
    """Tema del video de las 13:00 (videos/corto/calendario.json), si ya está decidido."""
    f = os.path.join(RAIZ, 'videos', 'corto', 'calendario.json')
    return json.load(open(f, encoding='utf-8')).get(fecha.isoformat()) if os.path.exists(f) else None


def eleccion(fecha, usados, excluir=()):
    wd = fecha.weekday()
    n = fecha.toordinal()
    sem = n // 7
    educa_dia = wd in (0, 1, 3, 4, 6)
    corto = corto_del_dia(fecha)
    if corto in TEMA and corto not in excluir:
        educa_dia, tema = True, corto
    else:
        corto, tema = None, elegir_temas(fecha, 1, usados, excluir, educa_dia)[0]
    el = {'fecha': fecha.isoformat(), 'dia': DIAS[wd], 'tema': tema, **({'corto': True} if corto else {})}
    if educa_dia:
        el['post1'] = {'tipo': 'educa', 'tema': tema}
    else:
        c = CONFIANZA[(sem * 2 + (wd == 5)) % len(CONFIANZA)]
        el['post1'] = {'tipo': 'confianza', 'id': c['id']}
    if wd in (1, 4):
        el['post2'] = {'tipo': 'mayorista', 'i': (sem * 2 + (wd == 4)) % len(MAYORISTAS)}
    elif wd in (0, 5):
        el['post2'] = {'tipo': 'combo', 'i': (sem * 2 + (wd == 5)) % len(COMBOS)}
    elif wd == 2:
        el['post2'] = {'tipo': 'comparacion', 'i': sem % len(COMPARACIONES)}
    elif wd == 3 and corto:
        el['post2'] = {'tipo': 'confianza', 'id': CONFIANZA[sem % len(CONFIANZA)]['id']}
    else:
        el['post2'] = {'tipo': 'destacado', 'k': ORDEN_DESTACADO[(sem * 2 + (wd == 6)) % len(ORDEN_DESTACADO)]}
    if el['fecha'][5:] in F3.FECHAS:   # Navidad, fin de año y 1° de enero no llevan lo que tocaba
        el['post2'] = dict(F3.FECHAS[el['fecha'][5:]])
    el['producto_dia'] = ORDEN_PRODUCTO_DIA[n % len(ORDEN_PRODUCTO_DIA)]
    if el['post2'].get('k') == el['producto_dia']:
        el['producto_dia'] = ORDEN_PRODUCTO_DIA[(n + len(ORDEN_PRODUCTO_DIA) // 2) % len(ORDEN_PRODUCTO_DIA)]   # no el de mañana: salía dos días seguidos
    el['b2b'] = el['post2']['tipo'] == 'mayorista'
    return el


def titulo_post2(el):
    p = el['post2']
    if p['tipo'] == 'fecha':
        return F3.ESPECIAL[p['id']][2]
    if p['tipo'] == 'mayorista':
        return f"Para {MAYORISTAS[p['i']]['publico']}: [mayoristas]"
    if p['tipo'] == 'confianza':
        return next(c for c in CONFIANZA if c['id'] == p['id'])['titulo']
    if p['tipo'] == 'combo':
        return f"{COMBOS[p['i']]['nombre']}: [combo de la semana]"
    if p['tipo'] == 'comparacion':
        a, b = COMPARACIONES[p['i']]
        return f"{PRODUCTOS[a][1]} o [{PRODUCTOS[b][1]}]"
    return f"Producto destacado: [{PRODUCTOS[p['k']][1]}]"


def visual_post2(el):
    p = el['post2']
    if p['tipo'] == 'mayorista':
        fotos = MAYORISTAS[p['i']]['estante'][:2]
    elif p['tipo'] == 'combo':
        fotos = COMBOS[p['i']]['fotos'][:2]
    elif p['tipo'] == 'comparacion':
        fotos = list(COMPARACIONES[p['i']])
    else:
        fotos = [p.get('k') or el['producto_dia']]
    w = 420 if len(fotos) == 2 else 520
    return P.tiles([(f, '') for f in fotos], 1010, w, 440)


def cuando(el):
    """Dónde sale la respuesta de la pregunta del día."""
    if el.get('corto'):
        return 'a las 13:00 en el video'
    return 'a las 13:00 en el post' if el['post1']['tipo'] == 'educa' else 'en el reel de las 20:30'


def render_dia(el, out):
    """Renderiza todas las imágenes del día en la carpeta out (la usa también scripts/revisar.py)."""
    os.makedirs(out, exist_ok=True)
    t = TEMA[el['tema']]
    r = {}
    p1 = el['post1']
    nuevo = F3.render_post(el, 'post1', f'{out}/post1')
    if nuevo:
        r['post1'] = nuevo
    elif p1['tipo'] == 'educa':
        r['post1'] = P.post_educa(TEMA[p1['tema']], f'{out}/post1')
    else:
        r['post1'] = P.post_confianza(next(c for c in CONFIANZA if c['id'] == p1['id']), f'{out}/post1')
    p2 = el['post2']
    nuevo = F3.render_post(el, 'post2', f'{out}/post2')
    if nuevo:
        r['post2'] = nuevo
    elif p2['tipo'] == 'mayorista':
        r['post2'] = P.post_mayorista(MAYORISTAS[p2['i']], f'{out}/post2')
    elif p2['tipo'] == 'combo':
        r['post2'] = P.post_combo(COMBOS[p2['i']], f'{out}/post2')
    elif p2['tipo'] == 'comparacion':
        r['post2'] = P.post_comparacion(*COMPARACIONES[p2['i']], f'{out}/post2')
    elif p2['tipo'] == 'confianza':
        r['post2'] = P.post_confianza(next(c for c in CONFIANZA if c['id'] == p2['id']), f'{out}/post2')
    else:
        r['post2'] = P.post_destacado(p2.get('k') or el['producto_dia'], f'{out}/post2')
    sale = cuando(el)
    r['historia1'] = F3.render_pregunta(t['id'], sale, f'{out}/historia1') or P.h_pregunta(t, sale, f'{out}/historia1')
    r['historia2'] = F3.render_historia_producto(el['producto_dia'], f'{out}/historia2') or P.h_producto(el['producto_dia'], f'{out}/historia2')
    nuevo = F3.render_historia3(el, f'{out}/historia3')
    if nuevo:
        r['historia3'] = nuevo
    elif el['b2b']:
        r['historia3'] = P.h_b2b(MAYORISTAS[p2['i']], f'{out}/historia3')
    else:
        r['historia3'] = P.h_adelanto(titulo_post2(el), visual_post2(el), f'{out}/historia3')
    r['historia4'] = F3.render_cierre(t['id'], f'{out}/historia4') or P.h_cierre(t, f'{out}/historia4')
    return r


def textos(el):
    t = TEMA[el['tema']]
    p1, p2 = el['post1'], el['post2']
    tx = {}
    tx['post1'] = P.caption_educa(TEMA[p1['tema']]) if p1['tipo'] == 'educa' else \
        P.caption_confianza(next(c for c in CONFIANZA if c['id'] == p1['id']))
    if p2['tipo'] == 'mayorista':
        tx['post2'] = P.caption_mayorista(MAYORISTAS[p2['i']])
    elif p2['tipo'] == 'combo':
        tx['post2'] = P.caption_combo(COMBOS[p2['i']])
    elif p2['tipo'] == 'comparacion':
        tx['post2'] = P.caption_comparacion(*COMPARACIONES[p2['i']])
    elif p2['tipo'] == 'confianza':
        tx['post2'] = P.caption_confianza(next(c for c in CONFIANZA if c['id'] == p2['id']))
    else:
        tx['post2'] = P.caption_destacado(p2.get('k') or el['producto_dia'])
    for q in ('post1', 'post2'):   # las placas 3D traen su propio texto
        if F3.paginas(el, q):
            tx[q] = F3.texto(el, q) or tx[q]
    tx['reel'] = P.caption_reel(t)
    return tx


SCRIPT_DIA = '''"""Contenido automático del {fecha} (lo generó auto/generar.py). Renderiza todas las imágenes del día:
python {fecha}_auto.py carpeta_de_salida"""
import json, os, sys
r = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(r, 'auto')) and os.path.dirname(r) != r:
    r = os.path.dirname(r)
sys.path.insert(0, os.path.join(r, 'auto'))
from generar import render_dia
ELECCION = json.loads({js!r})
render_dia(ELECCION, sys.argv[1] if len(sys.argv) > 1 else '.')
'''


def historial(el):
    t = TEMA[el['tema']]
    p1, p2 = el['post1'], el['post2']
    d1 = f"[EDUCA] {P.limpio(t['titulo'])}" if p1['tipo'] == 'educa' else f"[CONFIANZA] {P.limpio(next(c for c in CONFIANZA if c['id'] == p1['id'])['titulo'])}"
    d2 = {'mayorista': '[MAYORISTAS]', 'combo': '[PRODUCTOS] combo', 'comparacion': '[PRODUCTOS] comparación',
          'destacado': '[PRODUCTOS] destacado', 'fecha': '[FECHA]', 'confianza': '[CONFIANZA]'}[p2['tipo']] + ' ' + P.limpio(titulo_post2(el))
    return (f"- {el['fecha']} (automático, auto/generar.py) · Post 13:00 {d1} · Post 19:30 {d2} · reel con voz «{P.limpio(t['reel']['gancho'])}» · "
            f"historias: pregunta del día, producto del día {PRODUCTOS[el['producto_dia']][1]}, "
            f"{'B2B MAYORISTA' if el['b2b'] else 'adelanto del post 19:30'}, cierre «{t['pregunta_final']}»\n")


def generar(fecha, usados, sin_reel=False, intentos=3):
    """Si la revisión automática rechaza el día, se prueba con otro tema (hasta 3 veces)."""
    malos = []
    for _ in range(intentos):
        r = generar_uno(fecha, usados, sin_reel, malos)
        if r is True:
            return True
        malos.append(r)
    return False


def generar_uno(fecha, usados, sin_reel, excluir):
    f = fecha.isoformat()
    el = eleccion(fecha, usados, excluir)
    trabajo = os.path.join(RAIZ, 'out', 'auto', f)
    shutil.rmtree(trabajo, ignore_errors=True)
    os.makedirs(trabajo)
    print(f'== {f} ({el["dia"]}): tema «{el["tema"]}» · post1 {el["post1"]["tipo"]} · post2 {el["post2"]["tipo"]}', flush=True)

    script = os.path.join(trabajo, f'{f}_auto.py')
    open(script, 'w', encoding='utf-8').write(SCRIPT_DIA.format(fecha=f, js=json.dumps(el, ensure_ascii=False)))
    img = render_dia(el, trabajo)
    for k, v in textos(el).items():
        open(os.path.join(trabajo, f'{k}.txt'), 'w', encoding='utf-8').write(v)

    items = [{'id': 'historia1', 'tipo': 'historia', 'hora': '11:00', 'imagen': img['historia1'][0]},
             {'id': 'post1', 'tipo': 'post', 'hora': '13:00', 'imagenes': img['post1'], 'texto': f'{trabajo}/post1.txt'},
             {'id': 'historia2', 'tipo': 'historia', 'hora': '15:00', 'imagen': img['historia2'][0]},
             {'id': 'historia3', 'tipo': 'historia', 'hora': '18:00', 'imagen': img['historia3'][0]},
             {'id': 'post2', 'tipo': 'post', 'hora': '19:30', 'imagenes': img['post2'], 'texto': f'{trabajo}/post2.txt'},
             {'id': 'historia4', 'tipo': 'historia', 'hora': '21:30', 'imagen': img['historia4'][0]}]
    scripts = [script]
    if not sin_reel:
        t = TEMA[el['tema']]
        fotos = [PRODUCTOS_ROT[(fecha.toordinal() + i) % len(PRODUCTOS_ROT)] for i in range(4)]
        if t.get('producto') and t['producto'] not in fotos:
            fotos[0] = t['producto']
        guion = os.path.join(trabajo, f'{f}_reel.json')
        json.dump(P.guion_reel(t, fotos), open(guion, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        mp4 = os.path.join(trabajo, 'reel.mp4')
        subprocess.run([sys.executable, os.path.join(RAIZ, 'videos', 'hacer_reel.py'), guion, '--out', mp4], check=True)
        items.append({'id': 'reel', 'tipo': 'reel', 'hora': '20:30', 'video': mp4, 'texto': f'{trabajo}/reel.txt'})
        scripts.append(guion)
    fuente = os.path.join(trabajo, 'plan_fuente.json')
    json.dump({'fecha': f, 'scripts': scripts, 'items': items}, open(fuente, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cola = os.path.join(RAIZ, 'queue', f)
    subprocess.run([sys.executable, os.path.join(RAIZ, 'scripts', 'armar.py'), '--plan', fuente], check=True)

    rv = subprocess.run([sys.executable, os.path.join(RAIZ, 'scripts', 'revisar.py'), cola], capture_output=True, text=True)
    print(rv.stdout[-3000:])
    if rv.returncode:
        print(f'❌ {f}: la revisión automática encontró errores; el día NO queda en la cola.', flush=True)
        shutil.rmtree(cola, ignore_errors=True)
        return el['tema']
    usados[el['tema']] = f
    with open(os.path.join(RAIZ, 'kit', 'historial.md'), 'a', encoding='utf-8') as h:
        h.write(historial(el))
    print(f'✅ {f} listo en la cola.', flush=True)
    return True


def vigente(cola):
    """Un día AUTOMÁTICO ya armado y todavía sin publicar se vuelve a revisar (precios del README, etc.).
    Los días hechos a mano o que ya empezaron a publicarse no se tocan nunca."""
    auto = any(n.endswith('_auto.py') for n in os.listdir(cola))
    if not auto or os.path.exists(os.path.join(cola, 'estado.json')):
        return True
    rv = subprocess.run([sys.executable, os.path.join(RAIZ, 'scripts', 'revisar.py'), cola], capture_output=True, text=True)
    if rv.returncode:
        print(rv.stdout[-1500:])
    return rv.returncode == 0


PRODUCTOS_ROT = ['whey_star_2lb_vainilla', 'creatina_star_300g', 'ena_prot_vain', 'creatina_gold_300g', 'mp_whey_brownie',
                 'ena_crea_neutra', 'platinum1kg_vainilla', 'on_creatine', 'ena_truemade_vainilla', 'pote300']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fecha', action='append', help='AAAA-MM-DD (se puede repetir)')
    ap.add_argument('--dias', type=int, default=4, help='hoy + los N-1 días siguientes (por defecto 4: siempre 3 días de margen)')
    ap.add_argument('--sin-reel', action='store_true')
    ap.add_argument('--forzar', action='store_true', help='rehacer aunque ya exista plan.json (¡pisa lo que haya!)')
    a = ap.parse_args()
    hoy = hoy_art()
    fechas = [dt.date.fromisoformat(x) for x in a.fecha] if a.fecha else [hoy + dt.timedelta(days=i) for i in range(a.dias)]
    usados = json.load(open(USADOS, encoding='utf-8')) if os.path.exists(USADOS) else {}
    fallos = 0
    for fecha in fechas:
        cola = os.path.join(RAIZ, 'queue', fecha.isoformat())
        if fecha == hoy and dt.datetime.now(ART).hour >= 10 and not a.fecha:
            if not os.path.exists(os.path.join(cola, 'plan.json')):
                print(f'{fecha}: es tarde para armar el día de hoy (saldría todo junto); se sigue con los próximos.')
            continue
        if fecha < hoy:
            continue
        if os.path.exists(os.path.join(cola, 'plan.json')) and not a.forzar:
            if vigente(cola):
                print(f'{fecha}: ya tiene contenido (plan.json), no se toca.')
                continue
            print(f'{fecha}: el contenido automático ya armado no pasa la revisión actual (¿cambiaron precios?) → se rehace.')
            shutil.rmtree(cola)
            if not generar(fecha, usados, a.sin_reel):
                fallos += 1
            json.dump(usados, open(USADOS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
            continue
        if os.path.isdir(cola) and fecha > hoy and not a.forzar:
            print(f'{fecha}: hay una carpeta a medio armar (alguien la está haciendo a mano); se espera al día mismo.')
            continue
        if os.path.isdir(cola) and a.forzar:
            shutil.rmtree(cola)
        elif os.path.isdir(cola):
            print(f'{fecha}: carpeta incompleta sin plan.json → se reemplaza por el contenido automático.')
            shutil.rmtree(cola)
        if not generar(fecha, usados, a.sin_reel):
            fallos += 1
        json.dump(usados, open(USADOS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
