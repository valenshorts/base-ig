"""Datos leídos de la ETIQUETA de cada producto (la foto de kit/assets) y precio de lista (Mercado Pago) de la web.
Con esto se calcula solo cuánto sale cada porción: si cambia un precio en catalogo.py o en la web, cambian las placas."""
import json, os, re
from catalogo import PRODUCTOS, COMBOS, COMPARACIONES
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = json.load(open(os.path.join(RAIZ, 'web', 'netlify', 'functions', 'catalogo.json'), encoding='utf-8'))

# clave: (porciones por envase, gramos de proteína o creatina por porción)   ← None si la etiqueta de la foto no lo dice
ETIQUETA = {
    'ena_prot_vain': (25, 20), 'ena_truemade_vainilla': (30, 25), 'whey_star_2lb_vainilla': (30, 25), 'platinum1kg_vainilla': (30, 25), 'on_gs_choc': (10, 24), 'mp_whey_brownie': (None, None),
    'creatina_star_300g': (60, 5), 'creatina_gold_300g': (60, 5), 'gold_creapure200': (40, 5), 'ena_crea_neutra': (60, 5), 'pote300': (60, 5), 'pote500': (100, 5), 'star_crea1kg': (200, 5), 'gold_crea1kg': (200, 5),
    'on_creatine': (93, 3), 'ena_creaelec_bluelemon': (45, 5), 'ena_citratomg': (30, None), 'collagen': (20, None), 'tnt_dynamite_star': (30, None),
}
# clave → número de producto en la web (precio de lista)
WEB_ID = {'ena_prot_vain': 82, 'ena_truemade_vainilla': 64, 'whey_star_2lb_vainilla': 61, 'platinum1kg_vainilla': 62, 'on_gs_choc': 105, 'mp_whey_brownie': 58, 'creatina_star_300g': 68, 'creatina_gold_300g': 34,
          'gold_creapure200': 33, 'ena_crea_neutra': 83, 'pote300': 2, 'pote500': 3, 'star_crea1kg': 4, 'gold_crea1kg': 35, 'on_creatine': 104, 'ena_creaelec_bluelemon': 84, 'star_citratomg': 9, 'ena_citratomg': 24,
          'magnesio_glicinato_gold': 40, 'ena_omega3': 29, 'gold_omega3': 51, 'collagen': 71, 'tnt_dynamite_star': 78}
WEB_COMBO = {'Combo Star': 'combo-star', 'Combo ENA': 'combo-ena', 'Combo Gold': 'combo-gold', '2× Creatina Star': 'combo-2x-creatina'}

pesos = lambda n: '$' + f'{round(n):,}'.replace(',', '.')
num = lambda s: int(re.sub(r'\D', '', s))


def transfer(k): return num(PRODUCTOS[k][2])
def lista(k): return WEB['productos'][str(WEB_ID[k])]['precio']
def lista_combo(n): return WEB['combos'][WEB_COMBO[n]]['precio']
def por_porcion(k): return transfer(k) / ETIQUETA[k][0]
def por_gramo(k): p, g = ETIQUETA[k]; return transfer(k) / (p * g)


def ranking_creatinas():
    """[(clave, precio de cada toma de 5 g, tomas que trae)] de menor a mayor."""
    c = [k for k, v in PRODUCTOS.items() if v[3] == 'creatina' and ETIQUETA.get(k, (None, None))[1]]
    return sorted(((k, por_gramo(k) * 5, int(ETIQUETA[k][0] * ETIQUETA[k][1] / 5)) for k in c), key=lambda q: q[1])


def precios_calculados():
    """Todos los precios que pueden aparecer en una placa además de los del README (los usa scripts/revisar.py)."""
    s = {lista(k) for k in WEB_ID} | {lista_combo(n) for n in WEB_COMBO} | {round(q[1]) for q in ranking_creatinas()}
    for k, (p, g) in ETIQUETA.items():
        if p: s.add(round(por_porcion(k)))
        if p and g: s |= {round(por_gramo(k) * 25), round(por_gramo(k) * 5)}
    s |= {lista(k) - transfer(k) for k in WEB_ID} | {lista_combo(c['nombre']) - num(c['precio']) for c in COMBOS}
    for k, n in (('star_citratomg', 60), ('ena_citratomg', 60), ('magnesio_glicinato_gold', 60), ('ena_omega3', 60), ('gold_omega3', 30)): s.add(round(transfer(k) / n))
    s |= {round(transfer('mp_whey_brownie') / 10), round(transfer('platinum1kg_vainilla') / 9.07), round(num(next(c['precio'] for c in COMBOS if c['nombre'] == '2× Creatina Star')) / 120)}
    s |= {abs(transfer(a) - transfer(b)) for a, b in COMPARACIONES}
    return {pesos(x) for x in s}


if __name__ == '__main__':
    for k in WEB_ID: print(f'{PRODUCTOS[k][0]:38s} transf {pesos(transfer(k)):>9s} · lista {pesos(lista(k)):>9s} · {100 * (1 - transfer(k) / lista(k)):4.1f} %')
    print(*[(PRODUCTOS[k][1], pesos(v), n) for k, v, n in ranking_creatinas()], sep='\n')
