"""ESCENAS del feed. Cada función arma un set completo; `python kit/estudio/escenas.py nombre [nombre…] [--pct 100] [--muestras 72]`
deja kit/banco3d/<nombre>.jpg y, si la escena usa letras detrás del objeto, <nombre>_m.png (silueta del frente).
`python kit/estudio/escenas.py --lista` muestra todas. No se dibujan precios ni textos que puedan cambiar: eso lo pone auto/ encima."""
import argparse, hashlib, inspect, math, os, random, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from personajes import *
from objetos import *
BANCO = os.path.join(RAIZ, 'kit', 'banco3d')
from registro import E, escena, frente  # noqa: E402


# ==================== LA PIEL DEL POLLO
def _fuente_pollo(x=0, y=0, esc=1.0, giro=.42, piel=True, guarnicion=True):
    a = plato((x, y, 0), 2.75 * esc, oval=1.12); b = pollo_asado((x - .05, y + .35 * esc, .1 * esc), giro=giro, esc=1.12 * esc, piel=piel); c = []
    if guarnicion:
        c = [papa((x + q[0] * esc, y + q[1] * esc, .13 * esc), .85 * esc, q[2]) for q in ((-2.15, -1.05, .3), (-1.45, -1.75, 1.4), (1.9, -1.35, 2.2), (2.45, -.45, .8))] + [hojas((x + .35 * esc, y - 1.95 * esc, .13 * esc), 9, 1.0 * esc)]
    return [a, b] + c


@escena(mascara=True)
def pollo_portada():
    ciclorama(LIMA); frente(*_fuente_pollo()); luces('claro'); camara((0, -16, 5.4), (0, 0, 2.05), 74)


@escena()
def pollo_respuesta():
    ciclorama('#2f2f31', espejo=.6); texto3d('+32', 5.0, mat(LIMA, .34, coat=.3), (0, .35, -.6), G((0, 0, 0)), prof=.9, bisel=.07, esp=.93)
    personaje('proteina', (2.35, -3.4, 0), giro=-.38, esc=.56, cara='susto', gesto='brazos', mira='izq_arriba'); _fuente_pollo(-1.75, -3.6, .47, .5, guarnicion=False)
    luces('oscuro', 1.25); camara((0, -17, 4.2), (0, 0, 1.36), 66)


@escena()
def pollo_grasa():
    """3,6 g y 7,8 g de grasa a escala entre sí (densidad de la manteca ~0,91 g/ml)."""
    ciclorama(HUESO); k = 1.14
    for x, g in ((-1.62, 3.6), (1.55, 7.8)): pedestal((x, 0, 0), 1.32, .42, '#1a1a1d'); manteca((x, 0, .42), (g / .91) ** (1 / 3) * k, giro=.5)
    luces('claro'); camara((0, -17, 5.0), (0, 0, 1.86), 74)


@escena()
def pollo_cierre():
    """¿Quién se comió la piel?"""
    ciclorama(LIMA); _fuente_pollo(.1, -3.3, .52, .42, piel=False, guarnicion=False)
    personaje('proteina', (-1.72, .6, 0), giro=.26, cara='enojo', gesto='senala', mira='der', esc=1.0); personaje('creatina', (1.75, .8, 0), giro=.12, cara='picaro', gesto='encoge', mira='der_arriba', esc=1.0)
    luces('claro'); camara((0, -18, 5.4), (0, 0, 1.62), 74)


# ==================== PRODUCTOS (la foto real en el set gris; el nombre en letras 3D atrás)
def hero(clave, letras, alto=4.3, x=0, extra=None, camz=2.6, mira=3.0, lente=70, ancho=7.35, tam=None, tapa=.24, max_tam=3.9):
    """Producto real + palabra gigante flotando atrás (el producto le pisa solo la parte de abajo). Sale en 1080×1920: el post usa el centro (4:5) y la historia todo. Letras sin astillas (v2)."""
    ciclorama('#2f2f31', espejo=.7); g = G((0, 2.0, 0)); o = texto3d(letras, 1, mat(LIMA, .36, coat=.3), (0, 0, 0), g, prof=.62, bisel=.05, esp=.95); bpy.context.view_layer.update(); tam = tam or min(max_tam, ancho / o.dimensions.x)
    n = letras.count('\n') + 1; o.data.size = tam; o.data.space_line = .82; cap = .70 * tam; o.location.y = alto + .30 - cap * tapa + (n - 1) * .82 * tam * 1.0
    p = producto(clave, alto, (x, -.6, .01))
    if extra: extra()
    luces('oscuro', 1.1, (0, 0, 2.2)); camara((0, -17, camz), (0, 0, mira), lente * 1350 / 1920); return p


@escena(h=1920)
def p_tnt():
    hero('tnt_dynamite_star', 'TNT', extra=lambda: mecha([(-1.2, -1.0, .06), (-2.2, -1.5, .06), (-3.0, -2.3, .06), (-1.7, -3.0, .06), (-.4, -2.75, .06), (.7, -3.1, .06), (1.9, -2.9, .06), (2.75, -2.35, .10)]))


@escena()
def tnt_cuenta():
    """30 porciones = 30 entrenamientos (5 filas de 6)."""
    ciclorama(LIMA)
    for i in range(5):
        for j in range(6): pesa_rusa(((j - 2.5) * 1.27, 2.9 - i * 1.62, 0), giro=(random.random() - .5) * .7, esc=.68)
    luces('claro'); camara((0, -17, 12), (0, .38, 0), 66)


@escena()
def tnt_noche():
    ciclorama('#1d1e27', espejo=.6); personaje('pre', (-.75, 0, 0), giro=.1, cara='susto', gesto='brazos'); reloj((2.05, -.5, 0), '23:00', giro=-.35, esc=.95)
    luces('oscuro', 1.0); camara((.25, -17, 2.9), (.3, 0, 1.78), 76)


# ==================== CUÁNTOS SCOOPS TRAE UNA WHEY DE 2 LB
@escena(mascara=True)
def scoops_portada():
    ciclorama(HUESO); a = personaje('proteina', (-1.2, .9, 0), giro=.12, cara='picaro', gesto='cintura', mira='der_abajo', tapa=0, esc=1.12); b = scoop((1.62, -2.3, 0), giro=.75, esc=1.5)
    frente(a, b); luces('claro'); camara((0, -17, 4.6), (0, 0, 2.35), 74)


@escena()
def scoops_respuesta():
    """30 scoops: 5 × 6."""
    ciclorama(LIMA)
    for i in range(6):
        for j in range(5): scoop(((j - 2) * 1.62 - .22, 4.0 - i * 1.72, 0), giro=.42 + (random.random() - .5) * .10, esc=.74)
    luces('claro'); camara((0, -17, 14.5), (.05, .72, 0), 64)


@escena()
def scoops_ojo():
    """Mismo peso, distinta porción: Star 30, ENA 25 (etiquetas)."""
    ciclorama('#2f2f31', espejo=.6); pedestal((-1.95, 0, 0), 1.7, .32, '#1b1b1e'); pedestal((1.95, 0, 0), 1.7, .32, '#1b1b1e'); producto('whey_star_2lb_vainilla', 3.3, (-1.95, -.2, .32)); producto('ena_prot_vain', 3.5, (1.95, -.2, .32))
    luces('oscuro', 1.1, (0, 0, 2)); camara((0, -17, 2.9), (0, 0, 2.02), 72)


@escena()
def scoops_cierre():
    """Rastro de polvo hasta el sospechoso."""
    ciclorama(HUESO); personaje('proteina', (-1.0, .4, 0), giro=.2, cara='susto', gesto='brazos', mira='der', tapa=1, esc=.96); m = mat('#F0DFB8', .96, bump=.5, bump_esc=50)
    for i in range(150): k = random.random(); x = -.2 + k * 4.2; o = esfera(.03 + random.random() ** 3 * .10, m, (x, .02, 1.5 + math.sin(k * 5) * .5 + (random.random() - .5) * .75), G((0, 0, 0)), (1, .55, 1), seg=12)
    g = scoop((1.75, -2.6, .42), giro=2.5, esc=.95, incl=-1.45); personaje('pre', (3.55, -.5, 0), giro=-.42, cara='picaro', gesto='quieto', mira='izq', esc=1.0, incl=.05); luces('claro'); camara((.35, -18, 4.6), (.35, 0, 2.1), 74)


# ==================== MAYORISTAS
def _gondola(filas, x=0, y=0, w=6.6, hs=(0.55, 3.05, 5.55), prof=1.7, cartel='SUPLEMENTOS', fondo_luz=False):
    g = G((x, y, 0), nombre='gondola'); me = mat('#141416', .45, .5); ta = mat('#1d1d20', .55, coat=.1); led = mat(LIMA, .5, emi=5.5); H = hs[-1] + 2.75
    for s in (-1, 1): caja(.14, H, prof, me, (s * (w / 2 + .07), H / 2, 0), g, bisel=.02)
    caja(w, H, .08, mat('#202024', .8), (0, H / 2, -prof / 2), g, bisel=.01); caja(w + .28, .5, prof, me, (0, .25, 0), g, bisel=.02)
    for h, f in zip(hs, filas):
        caja(w, .10, prof, ta, (0, h - .05, 0), g, bisel=.015); caja(w, .16, .05, me, (0, h - .06, prof / 2 + .02), g, bisel=.01); caja(w - .1, .035, .035, led, (0, h - .17, prof / 2 - .02), g, bisel=.005)
        tot = sum(q[1] for q in f); xx = -w / 2 + .12; paso = (w - .24) / len(f)
        for i, (k, al) in enumerate(f):
            cx = -w / 2 + .12 + paso * (i + .5)
            for d in (1, 0): producto(k, al, (x + cx + (.05 if d else 0), y - prof / 2 + .42 + d * .72, h), brillo=None if not d else .06)
    if not cartel: return g
    caja(w + .28, .95, .5, mat(LIMA, .5, emi=1.15), (0, H + .3, prof / 2 - .5), g, bisel=.02); texto3d(cartel, .62, mat(NEGRO, .5), (0, H + .08, prof / 2 - .23), g, prof=.04, bisel=.008, esp=1.02); return g


@escena()
def gondola_gym():
    ciclorama('#2f2f31', espejo=.6, fondo=9)
    _gondola([[('ena_creaelec_bluelemon', 1.75), ('on_gs_choc', 2.02), ('tnt_dynamite_star', 1.62), ('ena_omega3', 1.6), ('star_citratomg', 1.6)], [('creatina_star_300g', 1.9), ('ena_crea_neutra', 1.9), ('creatina_gold_300g', 1.92), ('gold_creapure200', 1.85)], [('whey_star_2lb_vainilla', 2.12), ('ena_prot_vain', 2.18), ('platinum1kg_vainilla', 2.2), ('ena_truemade_vainilla', 2.18)]], 0, 1.2)
    pesa_rusa((-4.0, -1.0, 0), giro=.3, esc=.95); mancuerna((3.6, -1.7, 0), giro=-.5, esc=1.0)
    luces('oscuro', 1.1, (0, 1, 4), glow=.7, gris=.55); luz('AREA', (0, -9, 9), (0, 1, 4), 950, '#ffffff', 5); camara((0, -24, 5.6), (0, 0, 6.85), 60)


@escena()
def gondola_cerca():
    ciclorama('#2f2f31', espejo=.6, fondo=9)
    _gondola([[('tnt_dynamite_star', 1.75), ('tnt_dynamite_star', 1.75), ('star_citratomg', 1.7), ('ena_omega3', 1.72)], [('creatina_star_300g', 1.95), ('ena_crea_neutra', 1.95), ('creatina_gold_300g', 1.98), ('gold_creapure200', 1.9)], [('whey_star_2lb_vainilla', 2.12), ('ena_prot_vain', 2.18), ('platinum1kg_vainilla', 2.2), ('ena_truemade_vainilla', 2.18)]], 0, 1.2, cartel='')
    luces('oscuro', 1.1, (0, 1, 4), glow=.7, gris=.5); luz('AREA', (-3, -10, 8), (0, 1, 4), 1100, '#ffffff', 5); camara((-4.9, -17.5, 5.2), (.1, 0, 5.5), 60)


@escena()
def gondola_dietetica():
    ciclorama('#2f2f31', espejo=.6, fondo=9)
    _gondola([[('collagen', 1.75), ('collagen', 1.75), ('ena_creaelec_bluelemon', 1.75), ('pote300', 1.72)], [('creatina_star_300g', 1.9), ('ena_crea_neutra', 1.9), ('ena_prot_vain', 2.12), ('whey_star_2lb_vainilla', 2.05)], [('star_citratomg', 1.95), ('ena_citratomg', 1.95), ('magnesio_glicinato_gold', 1.98), ('ena_omega3', 1.98), ('gold_omega3', 1.95)]], 0, 1.2)
    luces('oscuro', 1.1, (0, 1, 4), glow=.7, gris=.55); luz('AREA', (0, -9, 9), (0, 1, 4), 950, '#ffffff', 5); camara((0, -24, 5.6), (0, 0, 6.85), 60)


# ==================== COMBOS
def _combo(a, b, letras='COMBO', altos=(4.05, 3.55)):
    """b = clave de producto, o None: va un shaker (la foto de la whey Gold no se usa)."""
    ciclorama('#2f2f31', espejo=.7); g = G((0, 2.2, 0)); o = texto3d(letras, 1, mat(LIMA, .36, coat=.3), (0, 0, 0), g, prof=.62, bisel=.05, esp=.95); bpy.context.view_layer.update(); tam = 7.0 / o.dimensions.x; o.data.size = tam; o.location.y = altos[0] + .62 - .70 * tam * .22
    producto(a, altos[0], (-1.55, -.3, .01)); producto(b, altos[1], (1.62, -.85, .01)) if b else shaker((1.72, -.85, .01), giro=.2, esc=1.2)
    luces('oscuro', 1.1, (0, 0, 2.2)); camara((0, -17, 2.6), (0, 0, 3.0), 70 * 1350 / 1920)


@escena(h=1920)
def combo_ena(): _combo('ena_prot_vain', 'ena_crea_neutra')


@escena()
def combo_dura():
    """Los pedestales son negros y altos: arriba va el número en lima."""
    ciclorama(LIMA)
    for x in (-1.95, 1.95): caja(3.05, 1.72, 2.2, mat('#141416', .42, coat=.2), (x, .86, 0), G((0, 0, 0)), bisel=.04)
    shaker((-1.95, 0, 1.72), giro=.2, esc=.92); scoop((1.55, -.1, 1.72), '#ffffff', giro=.42, esc=1.5); luces('claro'); camara((0, -17, 3.7), (0, 0, 3.36), 70)


# ==================== CARA A CARA
@escena()
def vs_whey():
    ciclorama('#2f2f31', espejo=.7); producto('ena_prot_vain', 4.1, (-1.98, -.3, .01)); producto('whey_star_2lb_vainilla', 3.75, (1.85, -.3, .01)); luces('oscuro', 1.1, (0, 0, 2)); camara((0, -17, 2.7), (0, 0, 3.12), 68)


@escena()
def pote_o_bolsa():
    """Misma Star, mismos 300 g: bolsa y pote."""
    ciclorama('#2f2f31', espejo=.7); producto('creatina_star_300g', 3.75, (-1.9, -.3, .01)); producto('pote300', 3.2, (1.86, -.3, .01)); luces('oscuro', 1.1, (0, 0, 2)); camara((0, -17, 2.7), (0, 0, 2.62), 70)


# ==================== 10 % OFF
@escena()
def diez_portada():
    ciclorama(LIMA); m = mat('#111113', .28, coat=.5); texto3d('10%', 4.25, m, (0, 2.72, 0), G((0, .8, 0)), prof=.95, bisel=.07, esp=.93); texto3d('OFF', 3.4, m, (0, 0, 0), G((0, .8, 0)), prof=.95, bisel=.07, esp=.95)
    personaje('creatina', (-2.3, -2.6, 0), giro=.25, cara='feliz', gesto='brazos', mira='der_arriba', esc=.58); personaje('proteina', (2.3, -2.7, 0), giro=-.25, cara='picaro', gesto='pulgar', mira='izq', esc=.58)
    luces('claro'); camara((0, -18, 4.2), (0, 0, 3.28), 64)


@escena(h=1920)
def solo_creatina_star():
    ciclorama('#2f2f31', espejo=.7); producto('creatina_star_300g', 4.7, (0, -.4, .01)); luces('oscuro', 1.12, (0, 0, 2.2)); camara((0, -17, 2.6), (0, 0, 2.75), 70 * 1350 / 1920)


# ==================== ASÍ SE VEN 25 G DE PROTEÍNA (todo a la misma escala: 1 unidad = 5 cm)
def _cuatro_huevos(x=0, y=0, esc=1.0):
    r = []
    for i, (c, inc, gi) in enumerate((('#D79B6B', .10, 0), ('#E3B188', -.08, .4), ('#CF8F5E', .06, 1.0), ('#EAC7A6', -.10, 2.0))): r.append(huevo((x + (i - 1.5) * 1.06 * esc, y + (i % 2) * .18 * esc, .56 * esc), c, gi, inc, esc=esc))
    return r


@escena(mascara=True)
def prot25_portada():
    ciclorama(LIMA); a = bowl((-1.75, 1.0, 0), 1.35, .98); l = lentejas((-1.75, 1.0, 0)); v = [vaso((2.42, -1.7, 0), r=.6, h=2.1, emi=.3)]; pl = plato((1.25, 1.3, 0), 1.6); pe = pechuga((1.2, 1.3, .1), giro=.45, esc=1.3)
    h = [huevo((-2.75, -1.35, .43), '#D79B6B', .5, 1.35), huevo((-1.75, -2.05, .43), '#EAC7A6', 1.9, 1.35), huevo((-1.35, -.95, .56), '#CF8F5E', 0, .06)]; sc = scoop((.35, -2.5, 0), giro=.75, esc=1.05)
    frente(a, l, *v, pl, pe, *h, sc); luces('claro'); camara((0, -17, 6.6), (0, 0, 2.02), 70)


@escena(mascara=True)
def prot25_huevos():
    ciclorama(HUESO); frente(*_cuatro_huevos(0, 0, 1.55)); luces('claro'); camara((0, -17, 4.0), (0, 0, 2.0), 72)


@escena(mascara=True)
def prot25_pechuga():
    ciclorama('#2f2f31', espejo=.6); a = plato((0, 0, 0), 3.0, '#f3f3f1'); b = pechuga((-.1, 0, .16), giro=.42, esc=2.35); c = hojas((1.6, -.9, .2), 8, 1.2); e = limon((-1.75, -1.25, .52), giro=.2, incl=.35, cab=1.1, esc=1.15); frente(a, b, c, e); luces('oscuro', 1.25, contra='#fff6e6'); camara((0, -16, 8.0), (0, 0, .98), 74)


@escena(mascara=True)
def prot25_lentejas():
    ciclorama(LIMA); a = bowl((0, 0, 0), 2.75, 1.95); b = lentejas((0, 0, 0), 2.5, 1.62, 3400); frente(a, b); luces('claro'); camara((0, -16, 7.2), (0, 0, 1.75), 74)


@escena(mascara=True)
def prot25_leche():
    ciclorama('#2f2f31', espejo=.7); frente(*[vaso(((i - 1) * 2.12, (.0, -.55, 0)[i], 0), r=.95, h=3.2, emi=.60) for i in range(3)]); luces('oscuro', 1.2); camara((0, -17, 4.4), (0, 0, 2.55), 74)


@escena(mascara=True)
def prot25_scoop():
    ciclorama(HUESO); frente(scoop((-.55, 0, 0), giro=.42, esc=2.65)); luces('claro'); camara((0, -17, 5.6), (0, 0, 2.62), 74)


@escena()
def prot25_cierre():
    ciclorama(LIMA); personaje('proteina', (-1.0, .4, 0), giro=.1, cara='orgullo', gesto='cintura', esc=1.12); personaje('creatina', (2.15, -.9, 0), giro=-.22, cara='desprecio', gesto='quieto', mira='izq', esc=.86); luces('claro'); camara((0.25, -18, 4.2), (.25, 0, 2.55), 74)


# ==================== RANKING (podio vacío: los productos los pone auto/ según el precio de hoy)
@escena()
def podio():
    ciclorama(LIMA); m = '#141416'; g = G((0, 0, 0)); 
    for x, h in ((0, 1.95), (-2.35, 1.35), (2.35, .85)): caja(2.3, h, 2.3, mat(m, .4, coat=.25), (x, h / 2, 0), g, bisel=.03)
    for x, h, n in ((0, 1.95, '1'), (-2.35, 1.35, '2'), (2.35, .85, '3')): texto3d(n, min(1.25, h * .95), mat(LIMA, .4, coat=.2), (x, h / 2 - min(1.25, h * .95) * .35, 1.16), g, prof=.06, bisel=.012)
    luces('claro'); camara((0, -17, 3.6), (0, 0, 2.95), 68)


# ==================== NAVIDAD
def gorro(pos, giro=0, esc=1.0, incl=0, cab=0):
    g = G(pos, giro, esc, None, incl, cab, 'gorro'); ro = mat('#C4182B', .9, bump=.3, bump_esc=70); bl = mat('#ffffff', .95, bump=.9, bump_esc=30)
    a = [(0, 0), (.02, .55), (.16, 1.05), (.46, 1.42), (.86, 1.50)]; tubo([(x, y, 0) for x, y in a], 1.0, ro, g, radios=[.80, .62, .40, .20, .08], res=14); esfera(.21, bl, (.95, 1.44, 0), g); o = torno([(.74, -.17), (.93, -.15), (1.0, 0), (.93, .15), (.74, .17)], bl, (0, .02, 0), g, 72); rugoso(o, .05, .12); return g


def pan_dulce(pos, giro=0, esc=1.0, cara=None):
    """El pan dulce de la serie, sin cara (de utilería)."""
    g = G(pos, giro, esc, nombre='pandulce'); pa = mat('#C79A68', .9, bump=.2); torno([(0, 0), (.90, 0), (.93, .03), (1.0, 1.7), (.9, 1.7)], pa, (0, 0, 0), g)
    for i in range(44): a = i / 44 * 2 * math.pi; caja(.07, 1.68, .05, mat('#B58655', .9) if i % 2 else pa, (math.cos(a) * .975, .85, math.sin(a) * .975), g, (0, -a, 0), .015, 2)
    d = esfera(1.17, mat_piel('#C98140', '#9A5523', '#6E3714', .45, 1.6), (0, 1.86, 0), g, (1, .74, 1)); rugoso(d, .06, .4); h = esfera(1.0, mat('#ffffff', .3, coat=.6), (0, 2.02, 0), g, (1, .76, 1), corte=(0, .92)); rugoso(h, .05, .3)
    for i in range(24): a, q = random.random() * 6.283, .25 + random.random() * .55; esfera(.095, mat(('#D62839', '#2F9E44', '#F08C00')[i % 3], .25, coat=.6, sss=.2), (math.cos(a) * q, 2.78 - q * q * .46, math.sin(a) * q), g, seg=20)
    return g


@escena(h=1920)
def navidad():
    """Una noche no te arruina nada: proteína y creatina con gorro, y el pan dulce en el medio."""
    ciclorama('#A5161F', limpio=.55); pan_dulce((0, -1.5, 0), .4, .92)
    personaje('proteina', (-2.05, .5, 0), giro=.24, cara='feliz', gesto='brazos', mira='der_abajo', esc=.98); gorro((-2.05, .5, 2.92), .2, .98, incl=.08)
    personaje('creatina', (2.05, .5, 0), giro=-.24, cara='feliz', gesto='brazos', mira='izq_abajo', esc=.98); gorro((2.05, .5, 2.92), math.pi - .2, .98, incl=-.08)
    col = ['#FF5D5D', '#FFD54A', '#7BD8FF', LIMA, '#FF9AE3']
    for f, (z0, am) in enumerate(((7.78, .5), )):
        pts = [(x, 5.6, z0 - am * abs(math.sin((x + 8) * .75))) for x in [i * .32 - 8 for i in range(51)]]; tubo([P3(q) for q in pts], .022, mat('#3a0508', .6), G((0, 0, 0)))
        for i, q in enumerate(pts[::2]): esfera(.15, mat(col[i % 5], .4, emi=3.2), P3((q[0], q[1] - .05, q[2] - .2)), G((0, 0, 0)), (1, 1.25, 1), seg=24)
    luces('claro', .95); camara((0, -18, 3.9), (0, 0, 2.75), 72 * 1350 / 1920)


def bonete(pos, color, pompon, giro=0, esc=1.0, incl=0):
    g = G(pos, giro, esc, None, incl, 0, 'bonete'); torno([(0, 1.45), (.03, 1.42), (.62, .03), (.60, 0), (0, 0)], mat(color, .45, coat=.3), (0, 0, 0), g, 72); o = esfera(.19, mat(pompon, .95, bump=.8, bump_esc=30), (0, 1.5, 0), g); rugoso(o, .05, .12)
    for k in range(3): r_ = .62 * (1 - (.12 + k * .27) / 1.45 * .98); torno([(r_ - .02, -.04), (r_ + .012, -.04), (r_ - .02, .05)], mat(pompon, .5), (0, .16 + k * .39, 0), g, 72)
    return g


@escena(h=1920)
def anio_nuevo():
    """31/12: este año sí."""
    ciclorama('#2f2f31', espejo=.7); texto3d('2027', 2.85, mat(LIMA, .36, coat=.3), (0, 3.02, 0), G((0, 1.6, 0)), prof=.75, bisel=.06, esp=.93)
    personaje('proteina', (-1.55, -1.0, 0), giro=.2, cara='feliz', gesto='brazos', mira='der_arriba', esc=.76); bonete((-1.55, -1.0, 2.315), '#ffffff', LIMA, 0, .8, .06); personaje('creatina', (1.6, -1.0, 0), giro=-.2, cara='picaro', gesto='cintura', mira='cam', esc=.76); bonete((1.6, -1.0, 2.315), LIMA, '#ffffff', 0, .8, -.08)
    cs = [mat(c, .4, coat=.3) for c in (LIMA, '#ffffff', '#FFD54A', '#7BD8FF')]
    for i in range(130):
        x, z = (random.random() - .5) * 9.5, (random.random() ** 1.0) * 9.5; piso = i % 3 == 0; y = -3.4 + random.random() * 4.2 if piso else -.1 + random.random() * 3.4; o = caja(.17, .015, .10, cs[i % 4], (0, 0, 0), G((x, y, .02 if piso else z), giro=random.random() * 6), bisel=.002)
        if not piso: o.rotation_euler = (random.random() * 3, random.random() * 3, random.random() * 3)
    luces('oscuro', 1.15, (0, 0, 2.2)); camara((0, -17, 2.8), (0, 0, 2.95), 70 * 1350 / 1920)


# ==================== FONDOS VACÍOS (para tablas, chats y «dos formas de pedirlo»)
@escena()
def set_oscuro(): ciclorama('#2f2f31', espejo=.7); caja(.01, .01, .01, mat(LIMA), (0, -5, 0), G((0, 0, 0)), bisel=0); luces('oscuro', 1.1, (0, 0, 2.2)); camara((0, -17, 2.6), (0, 0, 3.0), 70)


@escena()
def set_hueso(): ciclorama(HUESO); luces('claro'); camara((0, -17, 4), (0, 0, 2.3), 74)


@escena()
def set_lima(): ciclorama(LIMA); luces('claro'); camara((0, -17, 4), (0, 0, 2.3), 74)


# ==================== TODOS LOS PRODUCTOS (portada de cada uno: 1080×1920, sirve para post y para historia)
def pastilla(pos, giro=0, incl=math.pi / 2, tipo='capsula', esc=1.0, color='#F6F6F2', color2=None):
    g = G(pos, giro, esc, None, incl, nombre='pastilla')
    if tipo == 'perla': capsula(.17, .26, mat('#EE9C16', .10, coat=.9, trans=.35, sss=.35, sss_col='#ffb020', emi=.12), (0, 0, 0), g)
    else: capsula(.135, .36, mat(color, .22, coat=.6), (0, 0, 0), g); torno([(.137, 0), (.145, .01), (.145, .19), (.137, .20)], mat(color2 or color, .22, coat=.6), (0, 0, 0), g, 40)
    return g


def _pastillas(tipo, n, x0, y0, dx, dy, **k):
    for i in range(n): pastilla((x0 + (random.random() - .5) * dx, y0 + (random.random() - .5) * dy, .17 if tipo == 'perla' else .145), random.random() * 3.1, tipo=tipo, **k)


_medida = lambda c: (lambda: scoop((2.55, -2.35, 0), c, giro=.9, esc=.92))
PRODUCTO = {   # clave: (letras de atrás, utilería)
    'ena_prot_vain': ('WHEY', _medida('#F3E3C2')), 'whey_star_2lb_vainilla': ('WHEY', _medida('#F3E3C2')), 'platinum1kg_vainilla': ('PLATINUM', _medida('#F3E3C2')), 'ena_truemade_vainilla': ('TRUEMADE', _medida('#F3E3C2')), 'on_gs_choc': ('WHEY', _medida('#8A5B3C')), 'mp_whey_brownie': ('IMPACT', _medida('#8A5B3C')),
    'creatina_star_300g': ('CREATINA', _medida('#ffffff')), 'creatina_gold_300g': ('CREATINA', _medida('#ffffff')), 'gold_creapure200': ('CREAPURE', _medida('#ffffff')), 'ena_crea_neutra': ('CREATINA', _medida('#ffffff')), 'pote300': ('CREATINA', _medida('#ffffff')), 'pote500': ('500 G', _medida('#ffffff')), 'star_crea1kg': ('1 KILO', _medida('#ffffff')), 'gold_crea1kg': ('1 KILO', _medida('#ffffff')), 'on_creatine': ('CREATINA', _medida('#ffffff')), 'ena_creaelec_bluelemon': ('CREATINA', _medida('#DDF0F7')),
    'star_citratomg': ('MAGNESIO', lambda: _pastillas('capsula', 11, 2.5, -2.3, 1.7, 1.5)), 'ena_citratomg': ('MAGNESIO', lambda: _pastillas('capsula', 11, 2.5, -2.3, 1.7, 1.5)), 'magnesio_glicinato_gold': ('GLICINATO', lambda: _pastillas('capsula', 11, 2.5, -2.3, 1.7, 1.5)),
    'ena_omega3': ('OMEGA 3', lambda: _pastillas('perla', 11, 2.5, -2.3, 1.7, 1.5)), 'gold_omega3': ('OMEGA 3', lambda: _pastillas('perla', 11, 2.5, -2.3, 1.7, 1.5)), 'collagen': ('COLÁGENO', _medida('#F3C9CF')),
}
for _k, (_l, _x) in PRODUCTO.items(): E['p_' + _k] = ((lambda k=_k, l=_l, x=_x: hero(k, l, extra=x)), dict(mascara=False, w=1080, h=1920, clave=f'{_k}|{_l}'))


# ==================== LA CUENTA (el número lo pone auto/)
@escena()
def cuenta_creatina():
    ciclorama(LIMA); personaje('creatina', (-1.45, .7, 0), giro=.18, cara='orgullo', gesto='cintura', mira='der_abajo', esc=1.05); scoop((1.55, -1.7, 0), '#ffffff', giro=.7, esc=1.5); luces('claro'); camara((0, -17, 4.4), (0, 0, 3.05), 74)


@escena()
def cuenta_whey():
    ciclorama(LIMA); personaje('proteina', (-1.45, .7, 0), giro=.18, cara='orgullo', gesto='cintura', mira='der', esc=1.05); shaker((1.75, -1.0, 0), giro=.2, esc=.98); luces('claro'); camara((0, -17, 4.4), (0, 0, 3.05), 74)


@escena()
def cuenta_magnesio():
    ciclorama(LIMA); personaje('magnesio', (-1.2, .5, 0), giro=.16, cara='orgullo', gesto='cintura', mira='der_abajo', esc=1.1); _pastillas('capsula', 34, 1.9, -1.4, 3.0, 2.6, esc=1.15); luces('claro'); camara((0, -17, 5.0), (0, 0, 2.85), 74)


@escena()
def cuenta_omega():
    ciclorama(LIMA); a = bowl((-.2, 0, 0), 2.05, 1.35)
    for i in range(170): q = math.sqrt(random.random()) * 1.72; w = random.random() * 6.283; pastilla((-.2 + q * math.cos(w), q * math.sin(w), 1.08 + random.random() * .42 + .25 * (1 - q / 1.8)), random.random() * 3, 1.0 + random.random() * .9, 'perla', 1.15)
    _pastillas('perla', 9, 2.0, -2.2, 2.0, 1.2, esc=1.15); luces('claro'); camara((0, -17, 6.6), (0, 0, 2.35), 74)


@escena()
def cuenta_colageno():
    ciclorama(LIMA); vaso((-1.35, .3, 0), '#F0A9B4', r=.98, h=3.3, emi=.25); scoop((1.35, -1.2, 0), '#F3C9CF', giro=.7, esc=1.6); luces('claro'); camara((0, -17, 4.6), (0, 0, 2.95), 74)


# ==================== COMBOS Y COMPARACIONES
@escena(h=1920)
def combo_star(): _combo('whey_star_2lb_vainilla', 'creatina_star_300g', altos=(4.0, 3.45))


@escena(h=1920)
def combo_2x():
    ciclorama('#2f2f31', espejo=.7); g = G((0, 2.2, 0)); texto3d('2 × 1', 1, mat(LIMA), (0, -60, 0), g)
    o = texto3d('DOS', 1, mat(LIMA, .36, coat=.3), (0, 0, 0), g, prof=.62, bisel=.05, esp=.95); o.data.size = 3.5; o.location.y = 3.95 + .62 - .70 * 3.5 * .22
    producto('creatina_star_300g', 3.95, (1.45, .5, .01)); producto('creatina_star_300g', 3.95, (-1.45, -.5, .01)); luces('oscuro', 1.1, (0, 0, 2.2)); camara((0, -17, 2.6), (0, 0, 3.0), 70 * 1350 / 1920)


@escena(h=1920)
def combo_gold(): _combo('creatina_gold_300g', None, altos=(3.95, 0))


VS = [('ena_prot_vain', 'whey_star_2lb_vainilla'), ('creatina_star_300g', 'creatina_gold_300g'), ('star_citratomg', 'ena_citratomg'), ('ena_omega3', 'gold_omega3'), ('gold_creapure200', 'on_creatine'), ('mp_whey_brownie', 'platinum1kg_vainilla'),
      ('gold_crea1kg', 'star_crea1kg'), ('ena_truemade_vainilla', 'on_gs_choc'), ('ena_crea_neutra', 'ena_creaelec_bluelemon'), ('star_citratomg', 'magnesio_glicinato_gold')]


def _vs(a, b):
    from PIL import Image
    r = [Image.open(next(q for q in (f'{ASSETS}/hd/{k}.png', f'{ASSETS}/{k}.png') if os.path.exists(q))).size for k in (a, b)]; al = [min(4.1, 3.05 * h / w) for w, h in r]
    ciclorama('#2f2f31', espejo=.7); producto(a, al[0], (-1.98, -.3, .01)); producto(b, al[1], (1.95, -.3, .01)); luces('oscuro', 1.1, (0, 0, 2)); camara((0, -17, 2.7), (0, 0, 3.12), 68)


for _a, _b in VS[1:]: E[f'vs_{_a}__{_b}'] = ((lambda a=_a, b=_b: _vs(a, b)), dict(mascara=False, w=1080, h=1350, clave=f'{_a}|{_b}'))


# ==================== CONFIANZA
def _caja_base(giro=-.32, W=4.2, H=2.35, P=3.0):
    """Caja de cartón abierta con el logo de BASE."""
    from PIL import Image, ImageDraw, ImageFont
    g = G((0, 0, 0), giro=giro); ca = mat('#C89B66', .85, bump=.12, bump_esc=90, var=.06, var_esc=8); e = .07
    for s_ in (-1, 1): caja(e, H, P, ca, (s_ * W / 2, H / 2, 0), g, bisel=.01); caja(W, H, e, ca, (0, H / 2, s_ * P / 2), g, bisel=.01)
    caja(W, e, P, ca, (0, .04, 0), g, bisel=.01)
    for s_ in (-1, 1): t_ = grupo((s_ * W / 2, H, 0), g, (0, 0, s_ * -.62)); caja(1.5, e, P, ca, (s_ * .75, 0, 0), t_, bisel=.01)
    im = Image.new('RGBA', (1200, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle((40, 60, 340, 360), fill='#0B0B0C'); d.rectangle((123, 268, 257, 302), fill='#C89B66'); d.text((390, 55), 'BASE', font=ImageFont.truetype(f'{FUENTES}/ArchivoBlack.ttf', 230), fill='#0B0B0C'); d.text((400, 312), 'S U P L E M E N T O S', font=ImageFont.truetype(f'{FUENTES}/Montserrat-900.ttf', 52), fill='#0B0B0C'); im.save(f'{TMP}/logo_caja.png'); plano_img(f'{TMP}/logo_caja.png', .95, (0, .62, P / 2 + e / 2 + .012), g, rug=.9, spec=.1); return g


@escena()
def envios_caja():
    """La proteína asomando de una caja de BASE."""
    ciclorama(HUESO); _caja_base(); personaje('proteina', (-.15, .1, 1.15), giro=-.05, cara='feliz', gesto='brazos', mira='cam', esc=.98); luces('claro'); camara((0, -18, 5.2), (0, 0, 2.95), 72)


@escena()
def caja_revende():
    """Mayoristas, revendedores: la caja llena."""
    ciclorama('#2f2f31', espejo=.6); _caja_base(-.22, 5.0, 2.0, 3.1)
    for k, x, y, al, z in (('ena_prot_vain', -1.62, .75, 2.95, 1.62), ('whey_star_2lb_vainilla', .08, .95, 2.85, 1.72), ('platinum1kg_vainilla', 1.68, .95, 2.9, 1.62), ('creatina_gold_300g', -.78, -.35, 2.05, 1.32), ('tnt_dynamite_star', .92, -.45, 1.85, 1.34)): producto(k, al, (x, y, z))
    luces('oscuro', 1.2, (0, 0, 2.6), glow=.45, contra='#fff6e6'); luz('AREA', (0, -10, 8), (0, 0, 2.5), 500, '#ffffff', 5); camara((0, -19, 5.0), (0, 0, 3.75), 70)


@escena()
def piso_gym():
    """Mayoristas, entrenadores: lo que preguntan los alumnos, entre los fierros."""
    ciclorama('#2f2f31', espejo=.6); producto('ena_prot_vain', 3.45, (-1.45, .3, .01)); producto('creatina_star_300g', 3.0, (.55, -.35, .01)); producto('tnt_dynamite_star', 2.45, (2.32, .15, .01))
    pesa_rusa((-3.05, -1.0, 0), giro=.3, esc=1.05); mancuerna((1.55, -2.7, 0), giro=-.35, esc=1.0); mancuerna((-1.35, -2.5, 0), giro=.45, esc=.8)
    luces('oscuro', 1.15, (0, 0, 2)); camara((0, -18, 3.6), (0, 0, 3.05), 68)


@escena()
def marcas_5():
    ciclorama('#2f2f31', espejo=.7)
    for k, x, y, al in (('ena_prot_vain', -2.75, .6, 3.3), ('on_gs_choc', 2.8, .6, 3.2), ('mp_whey_brownie', 1.38, .1, 3.2), ('creatina_gold_300g', -1.38, .1, 3.05), ('creatina_star_300g', 0, -.8, 3.15)): producto(k, al, (x, y, .01))
    luces('oscuro', 1.1, (0, 0, 2)); camara((0, -17, 2.7), (0, 0, 2.62), 62)


import escenas_educa  # noqa: E402,F401  (segunda tanda: se registran solas en E)


def huella(n):
    """Cambia solo si cambia la escena → en GitHub se renderiza nada más que lo nuevo."""
    f, k = E[n]
    if k.get('clave'): x = k['clave'] + inspect.getsource(hero if n.startswith('p_') else _vs)
    elif f.__module__ == 'escenas_educa': x = inspect.getsource(f) + ''.join(inspect.getsource(g) for q, g in vars(escenas_educa).items() if q[0] == '_' and callable(g) and getattr(g, '__module__', '') == 'escenas_educa' and re.search(rf'\b{q}\(', inspect.getsource(f)))
    else: x = inspect.getsource(f) + ''.join(inspect.getsource(g) for q, g in (('_fuente_pollo', _fuente_pollo), ('hero(', hero), ('_combo(', _combo), ('_gondola(', _gondola)) if q in inspect.getsource(f))
    return hashlib.sha1(x.encode()).hexdigest()[:12]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('nombres', nargs='*'); ap.add_argument('--pct', type=int, default=100); ap.add_argument('--muestras', type=int, default=96); ap.add_argument('--sal', default=BANCO); ap.add_argument('--lista', action='store_true')
    ap.add_argument('--faltan', action='store_true', help='solo las que no están en el banco o cambiaron'); ap.add_argument('--parte', default='0/1', help='i/n: para repartir entre varias máquinas')
    a = ap.parse_args(); os.makedirs(a.sal, exist_ok=True)
    if a.lista: print(' '.join(E)); return
    from PIL import Image
    ns = a.nombres or list(E); ok = lambda n: (lambda q: open(q).read() if os.path.exists(q) else '')(f'{BANCO}/huellas/{n}') == huella(n) and os.path.exists(f'{BANCO}/{n}.jpg')
    if a.faltan: ns = [n for n in ns if not ok(n)]
    i, m = map(int, a.parte.split('/')); ns = ns[i::m]; print('a renderizar:', ns, flush=True)
    for n in ns:
        f, k = E[n]; t = time.time(); limpiar(); f(); crudo = f'{TMP}/{n}.png'; render(crudo, k['w'], k['h'], a.muestras, a.pct, exposicion=k.get('expo', 0)); Image.open(crudo).convert('RGB').save(f'{a.sal}/{n}.jpg', quality=92, subsampling=0)
        if k['mascara']: mascara(f'{a.sal}/{n}_m.png', visibles=True, w=k['w'], h=k['h'], pct=a.pct)
        if a.pct == 100: os.makedirs(f'{a.sal}/huellas', exist_ok=True); open(f'{a.sal}/huellas/{n}', 'w').write(huella(n))
        print(n, round(time.time() - t, 1), 's', flush=True)


if __name__ == '__main__': main()
