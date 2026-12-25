"""Qué se ve en cada pieza publicada, en palabras y con los productos: lo lee el asesor de Instagram.

Cuando alguien contesta una historia («¿cuánto valen los 4 juntos?»), Instagram solo avisa el número de la historia.
scripts/publicar.py guarda esto al lado de ese número en queue/AAAA-MM-DD/estado.json y el bot sabe de qué le hablan.
Los productos van con su id de la tienda (web/public/index.html); los combos, con «combo-…».

  python auto/contexto.py 2026-12-24            muestra las piezas de un día
  python auto/contexto.py 2026-12-24 --guardar  completa el estado.json de un día ya publicado
"""
import glob
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from banco import TEMAS  # noqa: E402
from catalogo import PRODUCTOS, COMBOS, COMPARACIONES, MAYORISTAS, CONFIANZA  # noqa: E402
from etiquetas import WEB_ID, WEB_COMBO  # noqa: E402

TEMA = {t['id']: t for t in TEMAS}
SERIE = os.path.join(RAIZ, 'videos', 'serie')
CORTO = os.path.join(RAIZ, 'videos', 'corto', 'guiones')
OTRAS = {'on_gold_standard': 'on_gs_choc'}   # misma foto con otro nombre
PROTA = {'PRE': 'el pre-entreno', 'PRE-ENTRENO': 'el pre-entreno'}


def limpio(s):
    s = re.sub(r'<br\s*/?>', ' ', str(s or ''))
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|[\[\]*]', '', s)).strip()


def web(claves):
    r = []
    for k in claves:
        i = WEB_ID.get(OTRAS.get(k, k))
        if i and str(i) not in r:
            r.append(str(i))
    return r


def nombres(claves):
    return ', '.join(PRODUCTOS[OTRAS.get(k, k)][0] for k in claves if OTRAS.get(k, k) in PRODUCTOS)


def eleccion(d):
    """Lo que eligió el generador ese día (está escrito en el script AAAA-MM-DD_auto.py)."""
    for f in glob.glob(os.path.join(d, '*_auto.py')):
        m = re.search(r"ELECCION = json\.loads\((.+)\)\s*$", open(f, encoding='utf-8').read(), re.M)
        if m:
            import ast
            return json.loads(ast.literal_eval(m.group(1)))
    return None


def de_la_serie(z):
    P = json.load(open(os.path.join(SERIE, 'historias', 'piezas.json'), encoding='utf-8'))
    tipo, k = z.split(':')
    if tipo == 'duelo':
        x = P['duelos'][k]
        return f"un juego con los personajes de la serie: «{limpio(x['t'])}: 1 {x['a']}, 2 {x['b']}». Pide que contesten 1 o 2.", []
    if tipo == 'captura':
        x = P['capturas'][k]
        return f"un juego que pasa rápido para frenar con el dedo: «{limpio(x['t'])}». Puede tocar: " + '; '.join(c[1] for c in x['c']) + f". Pide «{x['p'].removeprefix('y ')}».", []
    x = P['historietas'][k]
    return f"una historieta de la serie: «{limpio(x['t'])}». Termina: «{x['pie']}».", []


def del_corto(z):
    """El video de las 13:00 (videos/corto)."""
    i = z.split()[0]
    g = json.load(open(os.path.join(CORTO, f'{i}.json'), encoding='utf-8'))
    dice = ' '.join(re.sub(r'\{[^|}]*\|([^}]*)\}', r'\1', f['voz']).replace('*', '') for q in g['tomas'] for f in q['frases'])
    t = TEMA.get(g.get('tema', i), {})
    return f"un video corto en 3D con un dato. Dice: «{dice}» La fuente: {t.get('fuente', '')}.", web([t['producto']]) if t.get('producto') else []


def post2(el):
    p = el['post2']
    if p['tipo'] == 'confianza':
        c = next(x for x in CONFIANZA if x['id'] == p['id'])
        return f"{limpio(c['titulo'])}. " + ' '.join(f'{f[1]}: {f[2]}' for f in c.get('filas', [])), web(c.get('tiles', []))
    if p['tipo'] == 'mayorista':
        m = MAYORISTAS[p['i']]
        return f"venta por mayor para {m['publico']}. En el estante se ven: {nombres(m['estante'])}. No tiene precios.", web(m['estante'])
    if p['tipo'] == 'combo':
        c = COMBOS[p['i']]
        return f"{c['nombre']}: {' + '.join(c['items'])} por {c['precio']}.", [WEB_COMBO[c['nombre']]]
    if p['tipo'] == 'comparacion':
        par = COMPARACIONES[p['i']]
        return f"comparación entre {PRODUCTOS[par[0]][0]} y {PRODUCTOS[par[1]][0]}.", web(par)
    if p['tipo'] == 'destacado':
        return f"producto destacado: {PRODUCTOS[p['k']][0]}, {PRODUCTOS[p['k']][2]}.", web([p['k']])
    return 'un saludo por las fiestas, sin productos.', []


def describir(d, item):
    """(qué muestra, ids de la tienda) de una pieza de plan.json. Si no se puede saber, devuelve None."""
    if item.get('corto'):
        return del_corto(item['corto'])
    if item.get('serie'):
        return de_la_serie(item['serie'])
    iid = item['id']
    if iid == 'reel' and os.path.exists(os.path.join(d, 'serie.ok')):
        cap = open(os.path.join(d, 'serie.ok'), encoding='utf-8').read().split()[0]
        c = json.load(open(os.path.join(SERIE, 'capitulos', f'{cap}.json'), encoding='utf-8'))
        prod = [x[0] for x in c['cierre'].get('productos', [])]
        cuento = re.split(r'\n\n(?:🛒|📲|✈️|🏷️|💸)', c.get('texto', ''))[0]
        return f"un capítulo de la serie de humor «{c['titulo']}», con {PROTA.get(c['personaje'].get('nombre'), c['personaje'].get('nombre', 'los personajes').lower())} de protagonista. Al final se ven con precio: {nombres(prod)}. Texto: {limpio(cuento)[:220]}", web(prod)
    el = eleccion(d)
    if not el:
        return None
    t = TEMA.get(el['tema'], {})
    preg = limpio(t.get('titulo'))
    if iid in ('historia1', 'historia4', 'reel') or (iid == 'post1' and el['post1']['tipo'] == 'educa'):
        extra = f" La respuesta: {limpio(t.get('caption', '').split(chr(10))[0])}" if t.get('caption') else ''
        return f"la pregunta del día: «{preg}».{extra}", web([t['producto']]) if t.get('producto') else []
    if iid == 'post1':
        c = next(x for x in CONFIANZA if x['id'] == el['post1']['id'])
        return f"{limpio(c['titulo'])}. " + ' '.join(f'{f[1]}: {f[2]}' for f in c.get('filas', [])), web(c.get('tiles', []))
    if iid == 'historia2':
        k = el['producto_dia']
        return f"producto del día: {PRODUCTOS[k][0]}, {PRODUCTOS[k][2]} por transferencia o efectivo.", web([k])
    if iid in ('historia3', 'post2'):
        m, ids = post2(el)
        return (m if iid == 'post2' or el['b2b'] else f'el adelanto del posteo de las 19:30: {m}'), ids
    return None


def para_estado(d, item):
    """Lo que se guarda en estado.json. Nunca puede frenar una publicación."""
    try:
        r = describir(d, item)
        return {'muestra': r[0], 'productos': r[1], **({'tipo': 'reel'} if item.get('corto') else {})} if r else {}
    except Exception as e:  # noqa: BLE001
        print(f'  (no se pudo describir {item.get("id")} para el asesor: {e})')
        return {}


if __name__ == '__main__':
    d = os.path.join(RAIZ, 'queue', sys.argv[1])
    plan = json.load(open(os.path.join(d, 'plan.json'), encoding='utf-8'))
    ruta = os.path.join(d, 'estado.json')
    est = json.load(open(ruta, encoding='utf-8')) if os.path.exists(ruta) else {}
    for it in plan['items']:
        x = para_estado(d, it)
        print(f"{it['hora']} {it['id']}: {x.get('muestra')} {x.get('productos')}")
        if '--guardar' in sys.argv and it['id'] in est and est[it['id']].get('id'):
            est[it['id']].update(x)
    if '--guardar' in sys.argv and est:
        json.dump(est, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
