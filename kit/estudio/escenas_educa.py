"""ESCENAS DE BASE EDUCA, segunda tanda (24/12/2026): los temas de auto/banco.py que todavía salían con la plantilla vieja.
Una familia de escenas por tema: portada (la pregunta, sin adelantar la respuesta), la respuesta a la vista y el dato que vale la pena mandar.
Las cantidades están a escala siempre que se comparan entre sí (1 unidad = 5 cm). Precios y números que puedan cambiar: nunca acá."""
from personajes import *
from objetos import *
from objetos2 import *
from registro import escena, frente
GES['mitin_izq'] = (2.3, .55, .9, -1.0)   # la mano de la izquierda de la foto, arriba


# ---- el set se arma al final (las luces oscuras se enlazan a los objetos que ya existen)
def _claro(color=LIMA, h=4.4, z=2.35, lente=74, x=0, k=1.0, d=17): ciclorama(color); luces('claro', k); camara((x, -d, h), (x, 0, z), lente)
def _oscuro(h=3.4, z=2.35, lente=74, x=0, k=1.18, foco=(0, 0, 2), contra=LIMA, c='#2f2f31', espejo=.6, d=17, **q): ciclorama(c, espejo=espejo); luces('oscuro', k, foco, contra=contra, **q); camara((x, -d, h), (x, 0, z), lente)
def _letras(t, tam, pos=(0, .8, 0), color=LIMA, m=None, prof=.85, y=0, esp=.93): return texto3d(t, tam, m or mat(color, .34, coat=.3), (0, y, 0), G(pos), prof=prof, bisel=.065, esp=esp)
def _base(x, y, r=1.0, h=.4, c='#141416'): pedestal((x, y, 0), r, h, c); return h


# ==================== CIERRES (mandalo, guardalo, comentá): sirven para cualquier tema
@escena()
def c_mandar_creatina():
    p = (-1.25, .2, 0); personaje('creatina', p, giro=.22, cara='feliz', gesto='mitin', mira='der_arriba', esc=1.02); avion((1.78, -.9, 2.98), giro=.45, esc=.80, incl=.34, cab=.60, color=NEGRO); estela([(.62, -.4, 1.80), (1.05, -.6, 1.30), (1.80, -.8, 1.25), (2.05, -.9, 1.80), (1.45, -.9, 2.05), (1.30, -.9, 2.45)], color='#ffffff', r=.045); _claro(LIMA, 4.4, 2.55)


@escena()
def c_mandar_prote():
    p = (1.25, .2, 0); personaje('proteina', p, giro=-.2, cara='picaro', gesto='mitin_izq', mira='izq', esc=1.05); avion((-1.80, -.9, 2.98), giro=math.pi - .45, esc=.80, incl=-.34, cab=.55); estela([(-.68, -.4, 1.80), (-1.1, -.6, 1.30), (-1.85, -.8, 1.25), (-2.1, -.9, 1.80), (-1.5, -.9, 2.05), (-1.35, -.9, 2.45)], color=NEGRO, r=.045); _claro(HUESO, 4.4, 2.55)


@escena()
def c_mandar_pre():
    p = (-1.25, .2, 0); personaje('pre', p, giro=.22, cara='risa', gesto='mitin', mira='der', esc=1.02); avion((1.78, -.9, 2.98), giro=.45, esc=.80, incl=.34, cab=.60); estela([(.62, -.4, 1.80), (1.05, -.6, 1.30), (1.80, -.8, 1.25), (2.05, -.9, 1.80), (1.45, -.9, 2.05), (1.30, -.9, 2.45)], color='#ffffff', r=.045); _oscuro(3.4, 2.5)


@escena()
def c_guardar_magnesio():
    marcador((1.35, .1, 0), giro=-.2, esc=1.24, color=NEGRO); personaje('magnesio', (-1.05, -.3, 0), giro=.25, cara='feliz', gesto='senala', mira='der', esc=1.0); _claro(LIMA, 4.2, 2.45)


@escena()
def c_guardar_shaker():
    marcador((-1.3, .1, 0), giro=.2, esc=1.24); personaje('shaker', (1.2, -.5, 0), giro=-.25, cara='feliz', gesto='pulgar', mira='izq_arriba', esc=.92); _oscuro(3.2, 2.45)


@escena()
def c_comentar():
    """Los cinco de la serie: la pregunta final."""
    for q, x, y, e, c, ge, gi in (('shaker', -2.38, .6, .70, 'feliz', 'quieto', .15), ('magnesio', 2.38, .6, .76, 'feliz', 'quieto', -.15), ('proteina', -1.22, -.3, .74, 'picaro', 'quieto', .08), ('creatina', 1.20, -.3, .74, 'orgullo', 'quieto', -.08), ('pre', 0, .7, .76, 'risa', 'brazos', 0)): personaje(q, (x, y, 0), giro=gi, cara=c, gesto=ge, esc=e)
    _claro(HUESO, 4.2, 2.15, 74)


@escena()
def c_globo_prote(): personaje('proteina', (-1.0, .2, 0), giro=.16, cara='picaro', gesto='mitin', mira='der_arriba', esc=1.05); globo3d((1.72, -.4, 2.12), giro=-.18, esc=.72, color=NEGRO, tinta=LIMA); _claro(LIMA, 4.2, 2.45)


@escena()
def c_globo_magnesio(): personaje('magnesio', (1.05, .2, 0), giro=-.16, cara='feliz', gesto='mitin_izq', mira='izq_arriba', esc=1.05); globo3d((-1.68, -.4, 2.12), giro=.18, esc=.72, color=LIMA, tinta=NEGRO, pico=1); _oscuro(3.4, 2.45)


@escena()
def c_cactus():
    """Vos no sos un cactus."""
    cactus((-.25, 0, 0), esc=.80, cara='orgullo', mira='der'); agua((1.85, -.9, 0), r=.58, h=1.95); _claro(HUESO, 4.2, 2.70)


# ==================== CALORÍAS POR GRAMO: torres de bloques, 1 bloque = 1 kcal
def _torres(filas, lado=.36, ancho=.80, paso=1.75, color=NEGRO):
    n = len(filas)
    for i, (k, pone) in enumerate(filas): x = (i - (n - 1) / 2) * paso; z = torre((x, 0, 0), k, color, lado=lado, gap=.045, ancho=ancho); pone((x, 0, z))


@escena()
def torres_grasa():
    """Proteína 4 · carbohidratos 4 · grasa 9."""
    _torres([(4, lambda p: pechuga(p, giro=.3, esc=.62)), (4, lambda p: pan((p[0], p[1], p[2]), 'blanco', giro=.25, esc=.42)), (9, lambda p: manteca(p, .52, giro=.5))], lado=.305, ancho=1.05, paso=1.95); _claro(LIMA, 4.6, 2.12)


@escena()
def torres_alcohol():
    """Proteína 4 · carbohidratos 4 · alcohol 7 · grasa 9."""
    _torres([(4, lambda p: pechuga(p, giro=.3, esc=.50)), (4, lambda p: pan(p, 'blanco', giro=.25, esc=.36)), (7, lambda p: cerveza(p, esc=.30)), (9, lambda p: manteca(p, .46, giro=.5))], lado=.305, ancho=.92, paso=1.48); _claro(LIMA, 4.6, 2.12)


# ==================== ACTIVIDAD POR SEMANA
@escena(mascara=True)
def mov_portada():
    a = cronometro((-.72, .7, 0), '?', '', r=1.42, giro=.10); p = (1.55, -.2, 0); b = personaje('pre', p, giro=-.30, cara='grito', gesto='fuerza', mira='izq_arriba', esc=.76); c = vincha(p, -.30, .76); d = [gota((2.55, -.3, 2.35), .32), gota((2.82, -.3, 1.95), .24), gota((.70, -.4, 2.45), .28)]; frente(a, b, c, *d); _claro(LIMA, 4.2, 2.62)


@escena()
def mov_cinco():
    """30 minutos por día, 5 días; sábado y domingo, descanso."""
    q = dias((0, 0, 0), (0, 1, 2, 3, 4), lado=.76, paso=.83, apagado='#ffffff', tinta_off='#b9b9b2')
    for i in range(5): cronometro(q[i], '30', '', r=.375, parte=.5, giro=0)   # botones en proporción
    p = (q[5][0] + .42, .15, .76); reposera((p[0], .1, .76), giro=-.25, esc=.34, c1=NEGRO); _claro(HUESO, 3.2, 1.30, 78)


@escena()
def mov_168():
    """Las 168 horas de la semana: 7 días × 24 horas en una pared. En lima, 2 y media."""
    of, me, on = mat('#4a4a50', .5, coat=.2), mat('#5a5a61', .5, coat=.2), mat(LIMA, .35, coat=.3, emi=1.0); g = G((0, 0, 0)); ti = mat('#ffffff', .5)
    for d in range(7):
        x = (d - 3) * .82; texto3d('LMMJVSD'[d], .32, ti, (x, 4.72, .1), g, prof=.03, bisel=.005)
        for h in range(24):
            y = 4.50 - h * .176; a = d == 2 and h in (17, 18, 19)
            if a and h == 19: caja(.36, .130, .62, on, (x - .19, y, .16), g, bisel=.03); caja(.36, .130, .30, of, (x + .19, y, 0), g, bisel=.03)
            else: caja(.74, .130, .62 if a else .30, on if a else (of if (d + h) % 2 else me), (x, y, .16 if a else 0), g, bisel=.03)
    _oscuro(3.6, 3.45, 74, foco=(0, 0, 2.6), k=1.35)


# ==================== FUERZA POR SEMANA
@escena(mascara=True)
def fza_portada(): a = pesa_rusa((0, .2, 0), giro=.12, esc=1.95); frente(a); _claro(HUESO, 4.0, 2.72)


@escena()
def fza_semana():
    q = dias((0, 0, 0), (1, 4), lado=.76, paso=.83, encendido=NEGRO, apagado='#ffffff', tinta_on=LIMA, tinta_off='#b9b9b2'); mancuerna((q[1][0], 0, .76), giro=.45, esc=.62); pesa_rusa((q[4][0], 0, .76), giro=.3, esc=.62); _claro(LIMA, 3.6, 1.55, 78)


@escena()
def fza_conque():
    """Pesas, bandas o tu propio peso."""
    pesa_rusa((-2.05, 0, 0), giro=.3, esc=.95); banda((-.10, .1, 0), .78, .40, parada=True, giro=.55); banda((.32, -.55, 0), .48, .32, color='#ffffff', giro=.2); colchoneta((2.0, .5, 0), giro=.12, esc=.92); _oscuro(3.8, 1.35, 76, foco=(0, 0, 1))


# ==================== FRUTAS Y VERDURAS
@escena(mascara=True)
def fru_portada():
    o = [sandia((-1.20, 1.2, 0), giro=.12, esc=1.0), brocoli((2.0, 1.0, 0), esc=1.15), manzana((.62, .1, 0), esc=1.14), banana((-1.55, -.9, .42), giro=.10, incl=-.12, esc=.74), naranja((2.0, -.75, 0), esc=.95), tomate((.55, -1.25, 0), esc=.92)]; frente(*o); _claro(HUESO, 5.4, 2.42)


@escena()
def fru_balanza():
    """5 porciones de 80 g: 400 g."""
    balanza((0, 0, 0), '400 g', esc=1.30, w=3.7, plato_r=1.65); z = .75; manzana((-1.05, .45, z), esc=.86); naranja((.95, .55, z), esc=.86); tomate((1.15, -.75, z), esc=.80); banana((-.55, -1.05, z + .78), giro=.15, incl=-.10, esc=.66); brocoli((.05, .95, z), esc=.86); _oscuro(4.6, 1.95, 74, contra='#fff6e6')


@escena()
def fru_cinco():
    """Cinco porciones de unos 80 g, en un exhibidor de dos escalones."""
    m = mat('#141416', .42, coat=.2); g = G((0, 0, 0)); caja(6.0, 2.15, 1.8, m, (0, 1.075, -.9), g, bisel=.05); caja(6.0, .34, 1.8, m, (0, .17, .92), g, bisel=.05)
    for x, z, y, h in ((-1.95, 2.15, .85, lambda p: manzana(p, esc=.92)), (0, 2.15, .85, lambda p: naranja(p, esc=1.0)), (1.95, 2.15, .85, lambda p: tomate(p, esc=1.02)), (-1.45, .34, -.95, lambda p: banana((p[0], p[1], p[2] + .24), incl=-.04, giro=.08, esc=.70)), (1.45, .34, -.95, lambda p: (brocoli((p[0] - .55, p[1], p[2]), esc=.66), brocoli((p[0] + .55, p[1] - .1, p[2]), esc=.62, giro=.8)))): h((x, y, z))
    _claro(LIMA, 3.8, 2.05, 76)


@escena()
def fru_papa():
    """La papa y la batata no cuentan."""
    g = papa_cruda((-1.02, .1, 0), esc=1.36); cara3d(g, (0, 1.42, .64), .80, 'triste', 'der_abajo', parpado='#A97C3E', ceja='#5A3B14', boca='#4A2E10'); brazos3d(g, .74, 1.0, .15, 'quieto', .92); h = batata((1.72, .3, 0), esc=1.28); cara3d(h, (0, 1.55, .42), .66, 'harto', 'izq', parpado='#7E2F45', ceja='#3E1220', boca='#3E1220'); brazos3d(h, .50, 1.05, .12, 'cintura', .90); _claro(HUESO, 4.0, 2.35)


# ==================== PROTEÍNA POR COMIDA
@escena(mascara=True)
def por_portada():
    a = plato((0, .2, 0), 2.15, '#ffffff'); b = texto3d('?', 3.3, mat(NEGRO, .30, coat=.4), (0, 0, 0), G((0, .5, .16)), prof=.9, bisel=.07); c = tenedor((-2.62, -.6, .12), incl=.04, esc=.92); d = cuchillo((2.60, -.6, .12), incl=-.04, esc=.92); frente(a, b, c, d); _claro(LIMA, 5.0, 2.45)


@escena()
def por_pechugas():
    """20 g = 65 g de pechuga cocida; 40 g = 130 g (dos de esas)."""
    e = .933 * 1.16
    for x in (-1.68, 1.68): plato((x, 0, 0), 1.60, '#f3f3f1')
    pechuga((-1.80, 0, .12), giro=.4, esc=e * 1.05); pechuga((1.52, .66, .12), giro=.4, esc=e * .98); pechuga((1.60, -.62, .12), giro=.4, esc=e * .98, color='#E3AE70'); _oscuro(10.5, .55, 74, foco=(0, 0, .5), contra='#fff6e6', k=1.35)


@escena()
def por_reparto():
    """Cada 3 o 4 horas, a lo largo del día."""
    for i, h in enumerate((8, 12, 16, 20)):
        x = (i - 1.5) * 1.52; r = reloj_pared((x, .9, 1.50), h, 0, r=.60); plato((x, -.6, 0), .72, '#ffffff')
        for o in r.children_recursive: o.visible_shadow = False   # colgados: sin manchas de sombra en el fondo
        (lambda x: [huevo((x + d, -.6, .42), c, 0, .1, esc=.60) for d, c in ((-.24, '#D79B6B'), (.24, '#E3B188'))], lambda x: pechuga((x - .1, -.6, .10), giro=.3, esc=.56), lambda x: shaker((x, -.6, .08), giro=.3, esc=.42), lambda x: (lambda g: (bowl((0, 0, 0), 1.38, 1.0, padre=g), lentejas((0, 0, 0), 1.22, .84, 620, padre=g)))(G((x, -.6, .06), 0, .42)))[i](x)
    _claro(HUESO, 4.4, 1.60, 78)


# ==================== LENTEJAS
@escena(mascara=True)
def len_portada(): a = olla((0, .2, 0), 2.05, 1.62); b = lentejas((0, .2, 0), 1.96, 1.46, 2400); c = hojas((.55, -.2, 1.62), 5, .9, '#5E7F3A'); frente(a, b, c); _claro(HUESO, 7.0, 1.82)


@escena()
def len_nueve(): _letras('9 g', 3.7, (0, 1.2, 1.35)); bowl((0, -.8, 0), 1.75, 1.22); lentejas((0, -.8, 0), 1.64, 1.04, 1700); _oscuro(3.8, 2.05)


@escena()
def len_agua():
    """100 g secas → unos 270 g cocidas: la misma proteína repartida en más peso."""
    bowl((-1.95, 0, 0), 1.0, .74, '#141416'); lentejas((-1.95, 0, 0), .92, .62, 600, color='#C08A50'); bowl((1.28, .1, 0), 1.60, 1.16, '#141416'); lentejas((1.28, .1, 0), 1.50, .98, 1400)
    for x, z, e in ((-.62, 2.35, .72), (-.18, 1.85, .56), (-.80, 1.62, .44)): gota((x, -.8, z), e)
    _claro(LIMA, 5.6, 1.62)


# ==================== AGUA POR DÍA
@escena()
def agua_portada():
    """1 · 2,5 · 5 · 8 litros, a escala entre sí."""
    k = .515
    for x, r, h, c in ((-2.45, .84, 5.4, .36), (-1.28, 1.20, 6.5, .40), (.34, 1.52, 7.3, .46), (2.12, 1.80, 8.2, .50)): botella((x, 0, 0), r=r * k * .92, h=h * k * .92, cuello=c * k, tapa=NEGRO)
    _claro(LIMA, 3.6, 2.35)


@escena()
def agua_vasos():
    """10 vasos de 250 ml = 2,5 L; 8 vasos = 2 L."""
    for i in range(10): agua(((i - 4.5) * .60, .9, 1.62), r=.255, h=.95)
    for i in range(8): agua(((i - 4.5) * .60, -.9, 0), r=.255, h=.95)
    caja(6.3, .14, .8, mat('#1b1b1e', .4, coat=.2), (0, 1.55, 0), G((0, .9, 0)), bisel=.03); _oscuro(3.4, 1.75, 76, foco=(0, 0, 1.4), contra='#e8f6ff')


@escena()
def agua_comida():
    """De los 10 vasos, 2 o 3 vienen en la comida."""
    for i in range(7): agua(((i % 5 - 2) * 1.20, 1.6 if i < 5 else -1.5, 0), r=.44, h=1.5)
    sandia((.10, -1.5, 0), giro=-.1, esc=.44); tomate((1.28, -1.5, 0), esc=.72); naranja((2.34, -1.5, .23), cortada=True, cab=.95, esc=.66); _claro(LIMA, 6.4, .95, 74)


# ==================== AZÚCAR
def _terron_cara(pos, esc=1.0, cara='picaro', mira='cam', gesto=None, giro=0):
    g = G(pos, giro, esc); caja(1.9, 1.9, 1.9, mat('#ffffff', .85, bump=.9, bump_esc=30, sss=.2, sss_col='#ffffff'), (0, .95, 0), g, bisel=.16, seg=6); cara3d(g, (0, 1.12, .93), .84, cara, mira, parpado='#d9d9d4', ceja=NEGRO, boca=NEGRO, abre=.05, zb=.05)
    if gesto: brazos3d(g, .95, 1.0, .1, gesto, .95)
    return g


@escena(mascara=True)
def azu_portada():
    a = polvo((0, .8, 0), 2.75, 1.35); b = _terron_cara((-.55, .4, 1.0), 1.02, 'picaro', 'der', 'cintura', .12); c = [terron((x, y, z), .62, gi) for x, y, z, gi in ((2.05, -.9, 0, .3), (2.6, -.2, .0, .9), (-2.45, -1.0, 0, .6), (1.75, .1, .55, .1))]; frente(a, b, *c); _claro(LIMA, 4.4, 2.35)


@escena()
def azu_terrones():
    """50 g = 12 terrones de 4 g y medio."""
    k = .92
    for i in range(12): terron(((i % 4 - 1.5) * 1.22, 0 + (1 - i // 4) * 1.25, 0), k, giro=(random.random() - .5) * .25)
    g = G((1.83, -2.42, 0), .1); caja(k * .5, k, k, mat('#ffffff', .85, bump=.8, bump_esc=95, sss=.2, sss_col='#ffffff'), (0, k / 2, 0), g, bisel=.03); _oscuro(8.2, .55, 76, foco=(0, 0, 0), contra='#ffffff')


@escena()
def azu_lata():
    """Una lata de gaseosa: hasta 40 g (10 terrones de 4 g)."""
    lata_bebida((-1.65, 0, 0), giro=.12, esc=1.36); k = .74
    for f in range(4):
        for i in range(4 - f): terron((1.42 + (i - (3 - f) / 2) * k * 1.06, 0, f * k), k, giro=(random.random() - .5) * .14)
    _claro(HUESO, 3.8, 1.95)


@escena()
def azu_jugo():
    """El jugo cuenta como azúcar libre; la fruta entera, no."""
    for x in (-1.65, 1.65): pedestal((x, 0, 0), 1.28, .36, '#141416')
    v = vaso((-1.65, 0, .36), '#FFA51F', .84, r=.86, h=2.75, emi=.30); naranja((1.65, 0, .36), esc=1.62); _claro(LIMA, 3.8, 1.95)


# ==================== SAL
@escena(mascara=True)
def sal_portada(): a = salero((0, .3, 0), esc=1.10, cara='picaro', gesto='cintura', mira='der'); frente(a); _oscuro(3.6, 2.52, contra='#ffffff')


@escena()
def sal_cucharadita():
    cuchara((-1.15, 0, .30), giro=.42, esc=2.05, contenido='#ffffff', largo=2.3, monte=.24); _claro(LIMA, 6.0, .95)


@escena()
def sal_inocente():
    """3 de cada 4 gramos no salen del salero."""
    p = (1.95, .3, 0); salero(p, esc=.86, cara='feliz', gesto='cintura', mira='cam', giro=-.15); halo(p, -.15, .86, y=4.05); salame((-1.55, 1.5, 0), giro=.15, esc=.90); queso((-1.45, -1.55, 0), giro=.55, esc=.92); pan((-.05, .9, 0), 'blanco', giro=.12, esc=.86); _claro(HUESO, 5.0, 2.05)


# ==================== ALCOHOL
@escena(mascara=True)
def alc_portada(): a = cerveza((0, .2, 0), esc=1.18, cara='picaro', gesto='cintura', mira='der'); frente(a); _oscuro(3.4, 2.48, foco=(0, 0, 2), contra='#ffd58a')


@escena()
def alc_siete(): _letras('7', 4.7, (-1.62, .8, 0), color=NEGRO, prof=1.1); cerveza((.98, -.9, 0), esc=.93, cara='susto', gesto='encoge', mira='izq_arriba', giro=-.25); _claro(HUESO, 4.0, 2.05)


# ==================== GRASA
@escena(mascara=True)
def gra_portada():
    """1 g de manteca, a escala con la balanza: un cubito de 1 cm."""
    a = balanza((0, 0, 0), '1 g', esc=1.32, w=3.5); b = manteca((0, .16, .77), .272, giro=.5); frente(a, b); _claro(LIMA, 4.6, 1.72)


@escena()
def gra_nueve():
    m = mat('#F7D56E', .28, coat=.45, sss=.35, sss_col='#ffd060', bump=.12, bump_esc=5); _letras('9', 5.4, (0, .6, 0), m=m, prof=1.25); esfera(1.0, m, (0, 0, .2), G((0, 0, 0)), (2.2, .07, 1.1), seg=80); esfera(.5, m, (1.75, 0, 1.3), G((0, 0, 0)), (1.2, .10, .8), seg=48); _oscuro(3.6, 1.95, contra='#fff0c0')


# ==================== ACEITE
@escena(mascara=True)
def ace_portada(): a = aceite((-1.75, 1.2, 0), giro=.15, esc=.56); b = cuchara((-.35, -.9, .10), giro=.35, esc=1.70, contenido='aceite', largo=2.3); frente(a, b); _claro(HUESO, 5.2, 2.25)


@escena()
def ace_banana():
    """120 kcal contra 105."""
    for x in (-1.72, 1.72): pedestal((x, 0, 0), 1.42, .40, '#141416')
    cuchara((-2.10, 0, .42), giro=.30, esc=1.05, contenido='aceite', largo=1.75); banana((1.72, 0, .70), giro=.10, incl=-.05, esc=.84); _claro(LIMA, 4.8, 1.50)


@escena()
def ace_ojo():
    """A ojo es fácil servirse el doble."""
    bowl((-1.05, -.4, 0), 1.55, 1.05, '#141416'); hojas((-1.05, -.4, .95), 17, 1.35, abre=2.0); tomate((-.45, -.55, .80), esc=.55); tomate((-1.75, -.65, .82), esc=.46); personaje('shaker', (1.95, .9, 0), giro=-.25, cara='duerme', gesto='senala_izq', esc=.96)
    aceite((1.35, -.4, 4.15), incl=1.95, esc=.62, tapa=False); tubo([P3(q) for q in ((-1.42, -.4, 3.05), (-1.62, -.4, 2.75), (-1.66, -.4, 2.0), (-1.66, -.4, 1.05))], .085, mat('#E5AE14', .05, coat=1, emi=.35), G((0, 0, 0))); _claro(HUESO, 4.4, 2.50, d=18.6)


# ==================== BANANA
@escena(mascara=True)
def ban_portada(): a = banana((0, 0, 1.75), giro=.06, incl=-.10, esc=1.55); frente(a); _oscuro(3.6, 2.35, foco=(0, 0, 1.8), contra='#fff6c0')


@escena()
def ban_27(): _letras('27 g', 2.95, (0, 1.0, 1.55), color=NEGRO); banana((.10, -1.4, .52), giro=.06, incl=-.08, esc=1.18); _claro(HUESO, 4.0, 2.22)


@escena()
def ban_tamanos():
    """Chica 101 g · mediana 118 g · grande 136 g (USDA), a escala."""
    for g_, z in ((136, 2.72), (118, 1.42), (101, .16)): banana((-.75, 0, z + .32), incl=-.03, giro=.05, esc=(g_ / 118) ** (1 / 3) * .92)
    _oscuro(2.9, 2.60, foco=(0, 0, 1.8), contra='#fff6c0')


# ==================== PAPA O BATATA
def _papa(pos, esc, cara, mira, gesto=None, guantes=None, giro=0):
    g = papa_cruda(pos, esc=esc, giro=giro); cara3d(g, (0, 1.42, .64), .80, cara, mira, parpado='#A97C3E', ceja='#5A3B14', boca='#4A2E10')
    if gesto: brazos3d(g, .74, 1.0, .2, gesto, .95, guantes=guantes)
    return g


def _batata(pos, esc, cara, mira, gesto=None, guantes=None, giro=0):
    g = batata(pos, esc=esc, giro=giro); cara3d(g, (0, 1.55, .42), .66, cara, mira, parpado='#7E2F45', ceja='#3E1220', boca='#3E1220')
    if gesto: brazos3d(g, .50, 1.05, .15, gesto, .95, guantes=guantes)
    return g


@escena()
def pap_portada(): ring((0, .4, .75), w=6.3); GES['guardia'] = (1.05, .75, 1.25, 1.75); _papa((-1.25, 0, .75), 1.12, 'enojo', 'der', 'guardia', '#C1272D', .18); GES['guardia2'] = (.75, 1.05, 1.75, 1.25); _batata((1.32, 0, .75), 1.14, 'picaro', 'izq', 'guardia2', '#1E6FB8', -.18); _claro(LIMA, 4.2, 2.50)


@escena()
def pap_balanza(): g, a, b = balanza_platos((0, .3, 0), -.055, 1.0, L=1.95, H=4.05, r=1.18, caida=2.45); _papa(a, .80, 'susto', 'der'); _batata(b, .80, 'susto', 'izq'); _claro(HUESO, 4.0, 2.78)


@escena()
def pap_fritas():
    """Hervida ≈ 86 kcal; frita ≈ 312 kcal (cada 100 g)."""
    plato((-1.62, 0, 0), 1.52, '#f3f3f1'); papa((-2.05, .15, .12), 1.75, .3, '#F1D98A', asada=False); papa((-1.10, -.40, .12), 1.45, 1.6, '#EED27C', asada=False); fritas((1.72, .1, 0), giro=-.12, esc=.95, color='#C1272D', n=34); _oscuro(4.6, 1.80, contra='#fff0c8', k=1.3)


# ==================== PAN INTEGRAL
def _pan(pos, tipo, esc, cara, mira, gesto, giro=0):
    g = pan(pos, tipo, giro=giro, esc=esc); c = ('#D9C49A', '#8A5A2A', '#7A4A20') if tipo == 'blanco' else ('#8F6232', '#3E2208', '#3E2208'); cara3d(g, (0, 1.28, .17), .82, cara, mira, parpado=c[0], ceja=c[1], boca=c[2], abre=.04, zb=.03); brazos3d(g, .92, .95, 0, gesto, .92); return g


@escena()
def pan_portada(): _pan((-1.50, 0, 0), 'blanco', 1.08, 'desprecio', 'der', 'cintura', .15); _pan((1.50, 0, 0), 'integral', 1.08, 'orgullo', 'izq', 'cintura', -.15); _claro(LIMA, 3.8, 2.42)


@escena()
def pan_kcal():
    """265 y 250 kcal: las columnas están a escala."""
    m = mat(LIMA, .36, coat=.3); g = G((0, 0, 0))
    for x, h, t in ((-1.55, 2.65, 'blanco'), (1.55, 2.50, 'integral')): caja(2.1, h, 1.5, m, (x, h / 2, 0), g, bisel=.05); pan((x, 0, h), t, esc=.74, giro=.12 if x < 0 else -.12)
    _oscuro(3.6, 2.62)


@escena()
def pan_fibra():
    """Fibra: 2,4 g contra 6 g. Una espiga = 1 g."""
    for i, x in enumerate((-2.62, -2.10)): espiga((x, 0, 0), esc=.72, incl=(-.05, .03)[i])
    espiga((-1.62, 0, 0), esc=.72, parte=.62, incl=.05)
    for i in range(6): espiga((.02 + i * .52, (i % 2) * .25, 0), esc=.72, incl=(i - 2.5) * .035)
    _claro(HUESO, 3.4, 1.85)


# ==================== FIBRA
@escena(mascara=True)
def fib_portada():
    o = [espiga((x, 1.2, 0), incl=i, esc=e) for x, i, e in ((-1.45, .06, .74), (-1.05, -.05, .68), (1.15, .05, .68), (1.55, -.06, .74))] + [bowl((0, .2, 0), 1.35, .98), lentejas((0, .2, 0), 1.26, .82, 1100), manzana((-1.85, -.9, 0), esc=.95), pan((1.75, -.6, 0), 'integral', giro=-.2, esc=.78), banana((-.05, -1.8, .56), giro=.05, incl=-.05, esc=.68)]; frente(*o); _claro(LIMA, 5.2, 2.38)


@escena()
def fib_dia():
    """200 g de lentejas + 1 manzana + 1 banana + 1 rodaja de pan integral ≈ 25 g. Los rótulos van debajo de cada estante."""
    m = mat('#2a2a2f', .42, coat=.25); g = G((0, 0, 0)); caja(6.0, .14, 1.5, m, (0, 2.13, -.3), g, bisel=.04); caja(6.0, .14, 1.5, m, (0, .07, -.3), g, bisel=.04)
    bowl((-1.5, .3, 2.20), 1.02, .74, '#ffffff'); lentejas((-1.5, .3, 2.20), .95, .76, 760); manzana((1.5, .3, 2.20), esc=.80); banana((-1.5, .1, .38), incl=-.04, giro=.08, esc=.70); pan((1.5, .2, .14), 'integral', giro=-.1, esc=.52); _oscuro(3.4, 2.12, 74, foco=(0, 0, 1.8), contra='#fff6e6', k=1.35)


# ==================== MÚSCULO Y GRASA (el lado del cubo sale de la densidad: 1,06 y 0,9 g/ml)
@escena()
def mus_portada(): bloque((-1.55, 0, 0), '1 KG', mat_musculo(), 2.25, giro=.16); bloque((1.55, 0, 0), '1 KG', mat_grasa(), 2.38, giro=-.16, tinta=NEGRO); _claro(LIMA, 4.2, 2.15)


@escena()
def mus_balanza(): g, a, b = balanza_platos((0, .3, 0), 0, 1.0, L=1.92, H=3.45, r=1.12, caida=1.98); bloque(a, '1 KG', mat_musculo(), 1.18, giro=.1); bloque(b, '1 KG', mat_grasa(), 1.246, giro=-.1, tinta=NEGRO); _oscuro(3.8, 2.72)


@escena()
def mus_volumen():
    """943 ml contra 1.111 ml: 18 % más de lugar. Los dos cubos están a escala real entre sí."""
    k = 1.18; bloque((-1.60, 0, 0), '', mat_musculo(), 1.962 * k); bloque((1.55, 0, 0), '', mat_grasa(), 2.071 * k, tinta=NEGRO); _claro(HUESO, 3.6, 1.78)


# ==================== CARGA DE CREATINA
@escena(mascara=True)
def car_portada(): a = carretilla((-.72, -.6, 0), esc=.84); p = (2.02, .8, 0); b = personaje('creatina', p, giro=-.35, cara='harto', gesto='quieto', mira='izq', esc=.96); frente(a, b); _claro(LIMA, 4.4, 2.55)


@escena()
def car_una(): personaje('creatina', (-1.05, .3, 0), giro=.15, cara='orgullo', gesto='cintura', mira='der_abajo', esc=1.10); scoop((1.55, -1.3, 0), '#ffffff', giro=.5, esc=1.22); _oscuro(3.4, 2.30)


@escena()
def car_28():
    """28 tomas: 1 por día durante 4 semanas, o 4 por día durante una. La misma cantidad."""
    for g0 in (-1, 1):
        for f in range(7):
            for c in range(4): scoop((g0 * 1.68 + (c - 1.5) * .74 - .10, 2.75 - f * 1.16, 0), '#ffffff', giro=.42, esc=.375, color=NEGRO, detalle=False)
    _claro(LIMA, 13.5, .20, 74)


# ==================== CREATINA LOS DÍAS DE DESCANSO
@escena()
def des_portada():
    sombrilla((-2.0, 1.7, 0), incl=.10, esc=.78); g = G((.35, 0, 0), .32); reposera((0, 0, 0), padre=g, esc=1.05); i = grupo((0, .98, .28), g, (-.42, 0, 0)); personaje('creatina', (0, 0, 0), padre=i, cara='feliz', gesto='quieto', esc=.92); lentes((0, 0, 0), padre=grupo((0, 0, 0), i, (0, 0, 0), .92)); vaso((2.35, -1.2, 0), '#FFA51F', r=.46, h=1.5, emi=.3); _claro(HUESO, 4.0, 2.55)


@escena()
def des_semana():
    """La toma, los 7 días. Las pesas, cuando toque."""
    q = dias((0, .6, 0), range(7), lado=.76, paso=.83)
    for i in range(7): scoop((q[i][0] - .10, .55, .76), '#ffffff', giro=.5, esc=.40, color='#ffffff', detalle=False)
    for i in (0, 1, 3, 4): pesa_rusa((q[i][0] * .84, -2.7, 0), '#F1F0EA', giro=.3, esc=.44)   # .84: están más cerca, así quedan debajo de su día
    _oscuro(6.4, .75, 78, foco=(0, 0, .5), k=1.3)


@escena()
def des_hora():
    for x, h, m in ((-1.98, 7, 0), (0, 14, 0), (1.98, 22, 0)): reloj_pared((x, .3, 1.35), h, m, r=.84); scoop((x - .22, -.9, 0), '#ffffff', giro=.5, esc=.66)
    _claro(LIMA, 4.2, 1.72, 76)


# ==================== MONOHIDRATO
@escena(mascara=True)
def mono_portada(): p = (-.75, .5, .0); a = personaje('creatina', p, giro=.12, cara='pensando', gesto='cintura', mira='der_abajo', esc=1.12, ficha=dict(sub='¿CUÁL?')); b = birrete(p, .12, 1.12); papeles((1.95, -.9, 0), 34, giro=.35, esc=1.05); frente(a, b); _claro(HUESO, 4.4, 2.50)


@escena()
def mono_pilas():
    """Ilustración: la mayoría de los estudios son con monohidrato."""
    z = papeles((-1.55, .2, 0), 37, giro=.12, esc=1.0); p = (-1.55, .2, z); personaje('creatina', p, giro=.08, cara='orgullo', gesto='cintura', esc=.52); birrete(p, .08, .52)
    for i, (x, y, n) in enumerate(((.55, 1.2, 7), (2.35, 1.2, 5), (1.45, -.7, 4))): papeles((x, y, 0), n, giro=.2 - i * .2, esc=.80)
    _claro(LIMA, 4.6, 2.30)


@escena()
def mono_etiqueta(): producto('ena_crea_neutra', 3.55, (-1.45, 0, .01)); producto('creatina_star_300g', 3.45, (1.45, 0, .01)); _oscuro(2.8, 2.50, 72)


# ==================== ¿SOLO CON AGUA?
@escena()
def con_portada():
    pedestal((0, 1.6, 0), 1.45, .95, '#141416'); personaje('creatina', (0, 1.6, .95), cara='pensando', gesto='encoge', mira='abajo', esc=1.0)
    agua((-2.28, -1.5, 0), r=.48, h=1.65); vaso((-.76, -1.9, 0), '#FFA51F', r=.48, h=1.65, emi=.3); vaso((.76, -1.9, 0), r=.48, h=1.65, emi=.3); shaker((2.25, -1.5, 0), giro=.3, esc=.62); _claro(LIMA, 4.6, 2.14)


@escena()
def con_vasos():
    for x, f in ((-2.28, lambda p: agua(p, r=.56, h=2.0)), (-.76, lambda p: vaso(p, '#FFA51F', r=.56, h=2.0, emi=.35)), (.76, lambda p: vaso(p, r=.56, h=2.0, emi=.45)), (2.28, lambda p: shaker(p, giro=.3, esc=.80))): pedestal((x, 0, 0), .72, .30, '#1b1b1e'); f((x, 0, .30))
    _oscuro(3.4, 2.02, 76, contra='#ffffff')


# ==================== ¿ES UN ANABÓLICO? (la rueda de reconocimiento)
@escena()
def ana_portada(): pared_rueda(x=-2.75, alto=(1, 2, 3, 4)); p = (0, .1, 0); personaje('creatina', p, cara='susto', gesto='abraza', esc=1.10); cartel((0, -1.35, .02), pinta(1400, 520, '#0B0B0C', [('ACUSADA', .36, .38, LIMA), ('SER UN ANABÓLICO', .76, .18, '#fff', 'Montserrat-900.ttf')]), 2.75, 1.02); _claro(HUESO, 3.8, 2.38)


@escena()
def ana_inocente(): p = (.42, .3, 0); personaje('creatina', p, cara='risa', gesto='brazos', esc=1.12); halo(p, 0, 1.12); cartel((-1.95, -.9, .02), pinta(1400, 560, '#0B0B0C', [('ACUSADA', .5, .40, '#8a8a90')]), 1.75, .70, cab=-1.25, giro=.35); _claro(LIMA, 4.0, 2.55)


@escena()
def ana_pruebas():
    """Prueba 1: la carne. Prueba 2: el pescado."""
    m = mat(LIMA, .45, coat=.15); caja(6.0, 1.95, 1.9, mat('#1f1f23', .42, coat=.25), (0, .975, -1.0), G((0, 0, 0)), bisel=.05)
    for i, (x, y, z) in enumerate(((1.95, .35, 1.95), (-2.25, -1.5, 0))): c = grupo((0, 0, 0), G((x, y, z), 0), (-.22, 0, 0)); caja(.95, 1.10, .05, m, (0, .55, 0), c, bisel=.02); texto3d(str(i + 1), .92, mat(NEGRO, .5), (0, .24, .03), c, prof=.03, bisel=.006)
    bife((-.55, 1.25, 2.53), giro=.2, esc=1.16, cab=.80); pescado((.42, -1.4, .78), 'salmon', 3.9, giro=.05); _oscuro(4.6, 1.95, 74, foco=(0, 0, 1.4), contra='#fff0f0', k=1.3)


# ==================== ¿DÓNDE HAY CREATINA?
@escena()
def com_portada():
    for x, f in ((-2.22, lambda p: bife((p[0] + .02, p[1] + .1, p[2] + .02), giro=.35, esc=.58, cab=.55)), (-.74, lambda p: manzana(p, esc=.84)), (.74, lambda p: brocoli(p, esc=.78)), (2.22, lambda p: (bowl(p, .68, .48, '#ffffff'), granos(p, .62, .37, 560)))): z = .95; caja(1.36, z, 1.36, mat('#141416', .42, coat=.2), (x, z / 2, 0), G((0, 0, 0)), bisel=.04); f((x, 0, z))
    _claro(LIMA, 4.6, 1.90)


@escena()
def com_bife(): plato((0, 0, 0), 2.75, '#f3f3f1', oval=1.05); bife((-.05, 0, .20), giro=.25, esc=1.75); hojas((1.95, -1.35, .25), 8, 1.0); _oscuro(8.0, .85, 74, contra='#fff0e6')


@escena()
def com_5g():
    """5 g de creatina: más de 1 kg de carne cruda (5 bifes de 225 g) o 1 medida."""
    for i in range(5): bife((-1.15 + (random.random() - .5) * .25, (random.random() - .5) * .2, i * .54), giro=2.6 + i * .55, esc=1.26)
    scoop((1.85, -.2, 0), '#ffffff', giro=.5, esc=.78); _claro(HUESO, 4.6, 1.72)


# ==================== WHEY: ¿SOLO PARA HOMBRES?
@escena(mascara=True)
def hom_portada(): p = (0, .2, 0); a = personaje('proteina', p, cara='picaro', gesto='cintura', mira='der', esc=1.30); b = bigote(p, 0, 1.30, ancho=1.25, y=1.34); frente(a, b); _claro(LIMA, 4.0, 2.55)


@escena()
def hom_todos():
    p = (0, -.4, 0); personaje('proteina', p, cara='risa', gesto='cintura', esc=1.06); q = (-2.05, .9, 0); personaje('magnesio', q, giro=.2, cara='feliz', gesto='quieto', mira='der', esc=.94); r = (2.05, .9, 0); personaje('shaker', r, giro=-.2, cara='feliz', gesto='quieto', mira='izq', esc=.92); g = G((1.75, -1.55, .16), .3, .85, cab=-1.25); bigote((0, 0, 0), padre=g, y=0, z=0, ancho=1.1); _claro(HUESO, 4.4, 2.30)


# ==================== PESCADO GRASO
@escena()
def pes_portada():
    """Cuatro pescados, uno por opción."""
    for x, z, k in ((-1.52, 3.05, 'caballa'), (1.52, 3.05, 'merluza'), (-1.52, 1.18, 'lenguado'), (1.52, 1.18, 'bacalao')): caja(2.86, 1.70, .10, mat('#141416', .5, coat=.15), (x, z, -.42), G((0, 0, 0)), bisel=.03); pescado((x - (.16 if k != 'lenguado' else .12), 0, z), k, 2.38)
    _claro(HUESO, 2.7, 2.35)


@escena(mascara=True)
def pes_caballa(): a = pescado((-.32, 0, 1.98), 'caballa', 5.15, incl=.06); frente(a); limon((2.0, -.7, .52), giro=.2, incl=.35, cab=1.05, esc=1.0); capsula_gel((-2.0, -.9, 0), giro=.3, esc=1.0); capsula_gel((-1.2, -1.2, 0), giro=-.4, esc=1.0); capsula_gel((-1.75, -1.6, 0), giro=.1, esc=1.0); _claro(LIMA, 4.0, 2.30)


@escena()
def pes_grupos():
    """Grasos (caballa, salmón) y magros (merluza, bacalao), en dos columnas."""
    for x, ks in ((-1.55, ('caballa', 'salmon')), (1.55, ('merluza', 'bacalao'))):
        for i, k in enumerate(ks): pescado((x - .16, 0, 3.08 - i * 1.90), k, 2.42)
    _oscuro(2.9, 2.30, foco=(0, 0, 2.2), contra='#e8f6ff')


# ==================== MAGNESIO
@escena(mascara=True)
def mag_portada(): a = personaje('magnesio', (0, .2, 0), cara='pensando', gesto='encoge', mira='der_arriba', esc=1.28); frente(a); _claro(LIMA, 4.0, 2.55)


@escena()
def mag_fuerza():
    p = (0, .2, 0); personaje('magnesio', p, cara='grito', gesto='fuerza', esc=1.06)
    for s in (-1, 1): h = mano(p, 'fuerza', s, 0, 1.06, .92); mancuerna((h[0], h[1] - .1, h[2] - .31), giro=0, esc=.64)
    _oscuro(3.2, 2.48)


@escena()
def mag_comida():
    """Semillas de zapallo, almendras y porotos negros (NIH: 156, 80 y 60 mg de magnesio)."""
    r_, h_, al = .93, .72, .62
    for x, f in ((-2.02, lambda p: granos(p, r_ * .85, al + .02, 420, ('#8FA85A', '#7C9648', '#A2B96C'), (.62, .30, 1.25), .115, '#6E8440')), (0, lambda p: almendras(p, r_ * .84, al, 64)), (2.02, lambda p: granos(p, r_ * .84, al + .02, 210, ('#1D1719', '#2A2123', '#141012'), (.62, .52, 1.05), .155, '#171214', rug=.22))): bowl((x, 0, 0), r_, h_, '#141416' if x < 1 else '#ffffff'); f((x, 0, 0))
    _claro(HUESO, 7.0, .55)


# ==================== BEBIDAS VEGETALES
def _cartones(y=0, esc=.85, paso=1.50):
    for i, (tx, c) in enumerate((('SOJA', '#6FA32E'), ('COCO', '#2A8FA8'), ('AVENA', '#C98A2B'), ('ARROZ', '#7A5BB0'))): carton(((i - 1.5) * paso, y, 0), tx, c, giro=(1.5 - i) * .08, esc=esc)


@escena()
def veg_portada(): _cartones(); _claro(HUESO, 3.8, 2.15)


@escena()
def veg_barras():
    """Proteína cada 100 ml: soja ≈ 3 g; coco, avena y arroz, 1 g o menos. Un bloque = 1 g."""
    for i, (tx, c, n) in enumerate((('SOJA', '#6FA32E', 3), ('COCO', '#2A8FA8', .25), ('AVENA', '#C98A2B', 1), ('ARROZ', '#7A5BB0', .3))): x = (i - 1.5) * 1.55; z = torre((x, 0, 0), n, LIMA, lado=.50, gap=.05, ancho=1.18); carton((x, 0, z), tx, c, giro=(1.5 - i) * .08, esc=.46)
    _oscuro(3.0, 2.05, 76)


# ==================== ATÚN
@escena(mascara=True)
def atu_portada(): g = G((0, .1, 0), 0, 2.4); a = lata((0, 0, 0), 'ATÚN', 'AL NATURAL', '#1E6FB8', padre=g); b = tenedor((1.72, .3, 4.55), incl=math.pi - .42, esc=.92); frente(a, b); _claro(HUESO, 6.2, 1.95)


@escena()
def atu_scoop():
    """100 g escurridos ≈ 1 medida de whey (20 a 25 g de proteína)."""
    for x in (-1.72, 1.72): pedestal((x, 0, 0), 1.38, .42, '#141416')
    lata((-1.72, 0, .42), 'ATÚN', 'AL NATURAL', '#1E6FB8', r=1.12, h=.95); scoop((1.40, 0, .42), giro=.5, esc=1.28); _claro(LIMA, 4.8, 1.55)


@escena()
def atu_usos(): lata((-1.9, .4, 0), 'ATÚN', 'AL NATURAL', '#1E6FB8', r=1.05, h=.88); pan((.2, .9, 0), 'integral', giro=.15, esc=.95); pan((.55, .4, 0), 'integral', giro=.10, esc=.95); tomate((2.3, .1, 0), esc=.92); hojas((1.75, -1.4, .02), 11, 1.3); limon((-.3, -1.6, .50), giro=.2, incl=.35, cab=1.05, esc=.95); _oscuro(4.8, 1.40, contra='#fff6e6')


# ==================== DESHIDRATACIÓN
@escena(mascara=True)
def hid_portada():
    p = (-.55, .3, 0); a = personaje('shaker', p, giro=.12, cara='grito', gesto='encoge', esc=1.06); b = vincha(p, .12, 1.06, y=2.36, r=.965); gs = [gota((x, -1.0, z), e) for x, z, e in ((-2.05, 3.0, .42), (-2.35, 2.2, .52), (.95, 3.1, .46), (1.2, 2.35, .36), (-1.9, 1.45, .34))]; c = botella((2.12, -.4, 0), r=.62, h=3.0, liquido=None, tapa=NEGRO); frente(a, b, c, *gs); _claro(LIMA, 4.0, 2.55)


@escena()
def hid_botella():
    """El 2 % de 70 kg: 1,4 kg, casi una botella de litro y medio."""
    _letras('2%', 3.5, (-.90, 1.3, 0)); botella((2.0, -.6, 0), r=.72, h=3.55, nivel=.88, tapa='#ffffff'); _oscuro(3.4, 2.42)


@escena()
def hid_pesate():
    """Pesate antes y después: 70,0 → 68,6."""
    for x, t, c, ge in ((-1.68, '70,0', 'feliz', 'cintura'), (1.68, '68,6', 'harto', 'quieto')): balanza_bano((x, 0, 0), t, esc=.95, w=2.9); p = (x, .12, .32); personaje('shaker', p, giro=.1 if x < 0 else -.1, cara=c, gesto=ge, esc=.82); vincha(p, .1 if x < 0 else -.1, .82, y=2.36, r=.965)
    gota((.42, -.9, 1.9), .40); gota((2.95, -.9, 2.25), .34); gota((.62, -.9, 2.75), .30); _claro(HUESO, 4.0, 1.92)


# ==================== SUEÑO
@escena()
def sue_portada(): personaje('creatina', (0, .75, .25), cara='susto', mira='der_arriba', sin_brazos=True, esc=1.0); cama((0, 0, 0), esc=.98); reloj((1.62, 1.75, 3.36), '03:47', esc=.80); _oscuro(3.8, 2.75, 74, c='#1d1e27', espejo=.5, glow=.3)


@escena()
def sue_siete(): _letras('7', 5.3, (1.05, .9, 0), prof=1.2); g = G((-1.38, -.2, 0), .15); i = grupo((0, 0, 0), g, (0, 0, -.16)); personaje('creatina', (0, 0, 0), padre=i, cara='duerme', gesto='quieto', esc=.96); zetas((-2.45, .3, 2.95), tams=(.26, .34, .44)); _oscuro(3.4, 2.52, c='#1d1e27', espejo=.5, glow=.4)


@escena()
def sue_horario():
    """23:30 → 06:30: 7 horas. El celu, afuera."""
    reloj_pared((-1.62, .3, .35), 23, 30, r=1.22); reloj_pared((1.62, .3, .35), 6, 30, r=1.22); luna((-1.62, .3, 3.36), .38, color='#0B0B0C', emi=0); q = grupo((1.62, 3.36, -.3)); so = mat(NEGRO, .5); esfera(.22, so, (0, 0, 0), q, (1, 1, .5))
    for k in range(8): a = k / 8 * 6.283; capsula(.038, .12, so, (.38 * math.cos(a), .38 * math.sin(a), 0), q, (0, 0, a - math.pi / 2))
    _claro(LIMA, 3.6, 2.35)


# ==================== ¿LA PROTEÍNA ENGORDA?
@escena(mascara=True)
def eng_portada(): a = balanza_bano((0, .3, 0), '???', esc=1.08, w=3.3); p = (0, .45, .355); b = personaje('proteina', p, cara='susto', gesto='encoge', mira='abajo', esc=1.0); frente(a, b); _claro(HUESO, 4.2, 2.28)


@escena()
def eng_dia():
    """Lo que cuenta es el total del día, no un alimento."""
    plato((0, 0, 0), 2.85, '#f3f3f1', oval=1.02); pechuga((-1.05, .75, .20), giro=.4, esc=1.35); huevo((1.55, 1.0, .80), '#D79B6B', .3, .1, esc=1.15); pan((.45, 1.35, .18), 'blanco', giro=.15, esc=.80); banana((.95, -.85, .52), incl=-.05, giro=.1, esc=.70); manteca((-1.95, -.35, .20), .56, .4); scoop((-.95, -1.10, .20), giro=.4, esc=.82); tomate((2.15, .05, .2), esc=.70); _oscuro(7.6, .85, contra='#fff6e6', k=1.3)