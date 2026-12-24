"""Une el calendario automático (generar.py) con las placas 3D (piezas3d.py) y sus textos.
Si a una pieza le falta la escena 3D, devuelve None y sale la placa de siempre: nunca queda un día sin posteo."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import piezas3d as P3  # noqa: E402
import etiquetas as Q  # noqa: E402
from piezas import PIE, limpio  # noqa: E402
from catalogo import PRODUCTOS, COMBOS, COMPARACIONES, MAYORISTAS, CONFIANZA, CATEGORIA, MARCA  # noqa: E402
from etiquetas import pesos  # noqa: E402
import educa3d as E3  # noqa: E402
import feed  # noqa: E402

# temas de banco.py que ya tienen escenas propias
EDUCA = {'piel-pollo': P3.piel_pollo, 'scoops-2lb': P3.scoops, 'proteina-25': P3.proteina_25, 'ranking-creatinas': P3.ranking_creatinas, **E3.EDUCA2}
# Fechas en las que el calendario común no va (mes-día → post de las 19:30). Un 25 o un 1° nadie lee un posteo para dueños de gimnasio.
FECHAS = {'12-25': {'tipo': 'fecha', 'id': 'navidad'}, '12-31': {'tipo': 'fecha', 'id': 'anio_nuevo'}, '01-01': {'tipo': 'destacado', 'k': 'creatina_star_300g'}}
ESPECIAL = {'navidad': (P3.navidad, P3.h_navidad, 'Navidad: hoy comé tranquilo'), 'anio_nuevo': (P3.anio_nuevo, P3.h_anio_nuevo, 'Año nuevo: este año sí')}


def paginas(el, cual):
    """Páginas del post1 o post2 del día, o None si hay que usar la placa vieja."""
    x = el[cual]
    try:
        if x['tipo'] == 'fecha': return ESPECIAL[x['id']][0]()
        if x['tipo'] == 'educa': return EDUCA[x['tema']]() if x['tema'] in EDUCA else None
        if x['tipo'] == 'confianza': return P3.confianza(x['id'])
        if x['tipo'] == 'mayorista': return P3.mayorista(MAYORISTAS[x['i']])
        if x['tipo'] == 'combo': return P3.combo(COMBOS[x['i']])
        if x['tipo'] == 'comparacion': return P3.comparacion(*COMPARACIONES[x['i']])
        if x['tipo'] == 'destacado': return P3.producto(x['k'])
    except FileNotFoundError as e: print(f'::warning::{el["fecha"]} {cual}: {e}; sale la placa anterior', flush=True)
    return None


def render_post(el, cual, prefijo):
    pg = paginas(el, cual)
    return feed.render(pg, prefijo) if pg else None


def render_historia_producto(k, prefijo):
    try: return feed.render(P3.h_producto(k), prefijo, 1080, 1920)
    except FileNotFoundError as e: print(f'::warning::historia: {e}', flush=True); return None


def render_historia3(el, prefijo):
    x = el['post2']
    try: return feed.render(ESPECIAL[x['id']][1]() if x['tipo'] == 'fecha' else P3.h_mayorista(MAYORISTAS[el['post2']['i']]) if el['b2b'] else P3.h_adelanto(el['post2']), prefijo, 1080, 1920)
    except FileNotFoundError as e: print(f'::warning::historia3: {e}', flush=True); return None


def render_pregunta(tema, cuando, prefijo):
    """Historia de las 11:00."""
    try: h = E3.h_pregunta(tema, cuando); return feed.render(h, prefijo, 1080, 1920) if h else None
    except FileNotFoundError as e: print(f'::warning::historia1: {e}', flush=True); return None


def render_cierre(tema, prefijo):
    """Historia de las 21:30."""
    try: return feed.render(E3.h_cierre(tema), prefijo, 1080, 1920)
    except FileNotFoundError as e: print(f'::warning::historia4: {e}', flush=True); return None


# ==================== textos (no repiten las placas; terminan en pregunta)
TAG = {'creatina': '#creatina #creatinamonohidrato', 'proteina': '#proteina #whey', 'magnesio': '#magnesio #suplementos', 'omega3': '#omega3 #suplementos', 'colageno': '#colageno #suplementos', 'preentreno': '#preentreno #gym'}


def _cuenta(k):
    po, g = Q.ETIQUETA.get(k, (None, None)); pz = Q.transfer(k); cat = PRODUCTOS[k][3]
    if cat == 'creatina': return f'Trae {int(po * g / 5)} tomas de 5 g: cada una te sale {pesos(Q.por_gramo(k) * 5)}.'
    if cat == 'proteina' and po: return f'Trae {po} porciones de {g} g de proteína: cada batido te sale {pesos(pz / po)}.'
    if k == 'ena_citratomg': return f'Trae 30 porciones de 2 cápsulas, con 140 mg de magnesio elemental cada una: te sale {pesos(pz / po)} por día.'
    if k in P3.CAPS: return f'Trae {P3.CAPS[k]} cápsulas: cada una te sale {pesos(pz / P3.CAPS[k])}.'
    if po: return f'Trae {po} porciones: cada una te sale {pesos(pz / po)}.'
    return f'Cada 100 g te salen {pesos(pz / 10)}.'


def texto(el, cual):
    x = el[cual]; t = x['tipo']
    if t == 'fecha' and x['id'] == 'anio_nuevo': return f'Este año sí. (Eso dijiste en 2026.)\n\nNo hace falta arrancar con todo: con aparecer la primera semana ya le ganaste al del año pasado. 🥂\n\n{PIE}\n\n¿Qué es lo primero que vas a cumplir en 2027? 👇\n\n#felizaño #2027 #gymargentina #basesuplementos'
    if t == 'fecha': return f'Hoy comé tranquilo: una noche no te arruina nada. 🎄\n\nEl lunes te esperamos, nosotros y la creatina que dejaste atrás de los fideos.\n\n{PIE}\n\n¿Qué no puede faltar en tu mesa? 👇\n\n#felicesfiestas #navidad #gymargentina #basesuplementos'
    if t == 'educa' and x['tema'] == 'scoops-2lb': return f'La C: 30, si cada porción es de 30 g. Pero mirá la etiqueta, porque no todas las marcas usan la misma medida.\n\nCon el mismo peso, Star Whey trae 30 porciones de 30 g y ENA 100% Whey trae 25 de 36 g. Por eso conviene comparar por porción y no por pote.\n\n📲 Mandáselo al que vive preguntando cuándo se termina la whey.\n\n{PIE}\n\n¿Cuánto te dura un pote a vos? 👇\n\n#whey #proteina #gymargentina #suplementos #basesuplementos'
    if t == 'educa' and x['tema'] == 'proteina-25': return f'25 g de proteína son 4 huevos, 80 g de pechuga cocida, 280 g de lentejas cocidas, 3 vasos de leche o 1 scoop de whey.\n\nPara quienes entrenan, la ISSN sugiere entre 20 y 40 g por comida. Con esta guía lo calculás a ojo.\n\nFuentes: USDA FoodData Central, ISSN (2017) y etiqueta del producto. Valores aproximados.\n\n📌 Guardala para la próxima vez que vayas al súper.\n\n{PIE}\n\n¿Con cuál llegás vos? 👇\n\n#proteina #nutricion #gymargentina #comidasana #basesuplementos'
    if t == 'educa' and x['tema'] == 'ranking-creatinas':
        R = Q.ranking_creatinas(); return f'Hicimos la cuenta con las 10 creatinas de la web: precio dividido por las tomas de 5 g que trae cada una.\n\nLa que menos sale es {PRODUCTOS[R[0][0]][0]}: {pesos(R[0][1])} por toma. La que más, {PRODUCTOS[R[-1][0]][0]}: {pesos(R[-1][1])}.\n\nMás cara no quiere decir peor: Creapure es una materia prima alemana y la de ENA suma electrolitos. Si querés monohidrato y nada más, elegí por precio.\n\nPrecios por transferencia o efectivo.\n\n📌 Guardalo antes de comprar.\n\n{PIE}\n\n¿Cuál estás tomando? 👇\n\n#creatina #creatinamonohidrato #gymargentina #suplementos #basesuplementos'
    if t == 'destacado':
        k = x['k']; nom = PRODUCTOS[k][0]; extra = '\n\nOjo con la hora: muchos pre-entrenos traen cafeína. En un estudio de 2013, 400 mg tomados 6 horas antes de acostarse recortaron el sueño en más de una hora. Mirá la etiqueta.' if k == 'tnt_dynamite_star' else f'\n\n{P3.CLAIM[PRODUCTOS[k][3]]}'
        return f'{nom}: {pesos(Q.transfer(k))} por transferencia o efectivo.\n\n{_cuenta(k)}{extra}\n\nEn la web lo pagás con Mercado Pago a precio de lista ({pesos(Q.lista(k))}).\n\n{PIE}\n\n' + ('¿A qué hora entrenás?' if k == 'tnt_dynamite_star' else f'¿Ya probaste {PRODUCTOS[k][1]}?') + f' 👇\n\n{TAG[PRODUCTOS[k][3]]} #gymargentina #{MARCA[k].lower().replace(" ", "")} #basesuplementos'
    if t == 'combo':
        c = COMBOS[x['i']]; return f'{c["nombre"]}: {" + ".join(c["items"])} por {c["precio"]}.\n\nSon {c["ahorro"]} menos que comprando por separado, por transferencia o efectivo. En la web sale {pesos(Q.lista_combo(c["nombre"]))} con Mercado Pago, precio de lista.\n\n{PIE}\n\n¿Whey, creatina o las dos? 👇\n\n#combo #proteina #creatina #gymargentina #basesuplementos'
    if t == 'comparacion':
        a, b = COMPARACIONES[x['i']]; A, B = PRODUCTOS[a], PRODUCTOS[b]
        if (a, b) == ('ena_prot_vain', 'whey_star_2lb_vainilla'): m = f'ENA 100% Whey sale {pesos(Q.transfer(b) - Q.transfer(a))} menos, pero trae menos proteína: 500 g en todo el envase contra 750 g de Star Whey.\n\nSi hacés la cuenta, 25 g de proteína te salen {pesos(Q.por_gramo(a) * 25)} con ENA y {pesos(Q.por_gramo(b) * 25)} con Star. Las dos son buenas: depende de si mirás lo que gastás hoy o lo que te rinde.'
        else:
            (t1, t2), _, _, _, ojo = P3.CARA[(a, b)]; tit = f'{t1} {t2}'.replace('*', '').format(dif=P3._dif(a, b))
            m = f'{tit}\n\n{A[0]}, {A[2]}. {_cuenta(a)}\n\n{B[0]}, {B[2]}. {_cuenta(b)}' + (f'\n\n{ojo}' if ojo else '')
        return f'{m}\n\nPrecios por transferencia o efectivo. Porciones según las etiquetas.\n\n{PIE}\n\n¿{A[1]} o {B[1]}? 👇\n\n{TAG[A[3]]} #gymargentina #suplementos #basesuplementos'
    if t == 'confianza' and x['id'] == 'diez-off':
        k = 'creatina_star_300g'; return f'La misma Creatina Star de 300 g: {pesos(Q.lista(k))} en la web con tarjeta, {pesos(Q.transfer(k))} si pagás por transferencia o en efectivo.\n\nPara el precio con descuento, escribinos por WhatsApp con el producto, tu localidad y cómo pagás.\n\n{PIE}\n\n¿Vos cómo pagás? 👇\n\n#suplementos #creatina #gymargentina #ofertas #basesuplementos'
    return None
