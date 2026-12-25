"""LAS ESCENAS DE LOS CORTOS: una función por toma. Las cantidades que se comparan están a escala, igual que en los posteos."""
from motor import *   # noqa: F401,F403
from motor import toma


# ==================== AZÚCAR
@toma('azucar-dia', 1)
def _(t):
    """La lata cae, llueven 10 terrones de 4 g (hasta 40 g). A escala: lata de 12,2 cm, terrón de 1,6 cm."""
    L = lata_bebida((-1.30, .3, 0), giro=.20, esc=2.0); t.cae(L, .05, 11, giro=.16, sfx='lata'); k = .66
    C = [terron((0, 0, 0), k) for _ in range(10)]; [brilla(c, .14) for c in C]; a, b = .95, t.f[1]['s'] - .30; en = [a + (b - a) * (i / 9) ** .92 for i in range(10)]
    t.lluvia(C, en, lambda i: (1.35 + .55 * math.sin(i * 2.4), -1.25 + .55 * math.cos(i * 1.7), 9.6), quietos=[L], giro=7, vel=6, corral=(-2.35, 2.4, -2.7, .6), pica=.2)
    N = t.cuenta(range(1, 11), [e + .24 for e in en], pos=(1.62, 1.3, 1.66), tam=4.0, ancho=2.72); t.salta(L, t.f[1]['s'], .42, .05); t.salta(N[-1], t.f[1]['s'], .55)
    t.claro(LIMA); t.cam((-.15, -17, 5.4), (0, 0, 3.05), (.1, -15.6, 4.8), (.05, 0, 2.85), 53)


@toma('azucar-dia', 2)
def _(t):
    """Los 10 de la lata apilados; el tope son 12 y medio: quedan 2 y medio. Misma escala que la toma 1."""
    k = .42; x = 1.35; L = lata_bebida((-1.22, .2, 0), giro=.2, esc=1.27); h = lambda i: .14 + i * k; base(x, 0, .88, .14, '#141416'); a = .05
    for i in range(10): c = terron((x + .022 * math.sin(i * 5), .02 * math.cos(i * 3), h(i)), k * .985, .12 * math.sin(i * 7)); brilla(c, .16); t.cae(c, a + .28 + i * .07, 11, bot=.05, aplasta=.12, fuerza=.18, sfx='terron')
    e = t.f[0]['e']; ve = mat(LIMA, .5, bump=.5, bump_esc=95, emi=.12)
    for i in range(3):
        g = G((x, 0, h(10 + i)), .1 * (i - 1)); al = k * .985 if i < 2 else k * .49; caja(k * .985, al, k * .985, ve, (0, al / 2, 0), g, bisel=.028, seg=3); t.cae(g, e - .50 + i * .17, 9, bot=.12, aplasta=.2, fuerza=.45, sfx='terron')
    t.salta(L, t.f[1]['s'] + .05, .35, .06); t.ancla('tope', (x - k * .5, 0, h(11.1))); t.ancla('lata', (x - k * .5, 0, h(8.4)))
    t.oscuro(1.3, contra='#ffffff'); t.cam((0, -17, 4.2), (0, 0, 3.35), (.05, -16, 3.9), (.05, 0, 3.25), 53)


# ==================== SAL
@toma('sal-dia', 1)
def _(t):
    """Menos de 5 g por día: menos de una cucharadita."""
    cu = cuchara((-1.05, -.4, .02), giro=.30, esc=2.35, largo=2.2); t.cae(cu, .14, 11, giro=.25, sfx='metal', fuerza=.8); a, b = .75, t.f[1]['s'] + .05
    s = salero((1.30, -.4, 4.15), esc=.80, incl=2.05); t.desde(s, .30, .38, (4.5, 2.0, 0), (0, 0, -1.2)); t.anima(s, lambda x: ((0, .10 * math.sin((x - a) * 34) * lim((x - a) / .1) * lim((b - x) / .1), 0), (0, 0, .05 * math.sin((x - a) * 34 + 1) * lim((x - a) / .1) * lim((b - x) / .1)), (1, 1, 1)))
    t.mueve(s, b + .10, .40, (4.5, 2.2, 0), (0, 0, -1.0), curva=ent3); m = mat('#ffffff', .9, emi=.2); chorro(t, (-1.0, -.4, 2.75), (-1.05, -.4, .75), a, b, 170, .045, m, .10, abre=.32, cada=5)
    p = polvo((-1.05, -.4, .36), 1.16, .92, '#ffffff', oval=1.26); t.anima(p, lambda x: ((0, 0, 0), (0, 0, 0), (.35 + .65 * sal3((x - a - .1) / (b - a)), max(suav((x - a - .1) / (b - a)), 1e-3), .35 + .65 * sal3((x - a - .1) / (b - a)))))
    t.salta(cu, t.f[1]['s'], .30, .02); t.salta(p, t.f[1]['s'], .30, .02); t.claro(LIMA); t.cam((0, -16, 7.6), (0, 0, 2.35), (-.25, -14.6, 6.8), (-.2, 0, 2.05), 58)


@toma('sal-dia', 2)
def _(t):
    """3 de cada 4 gramos no salen del salero (OPS/OMS, 2025): vienen en procesados."""
    e_ = 1.20; g = salero((0, 1.3, 0), esc=e_, cara='orgullo', gesto='quieto', mira='cam'); P = Actor(t, g, esc=e_, gesto='quieto'); ha = halo((0, 1.3, 0), 0, e_, y=4.0); w = t.f[0]['w']
    C = [(salame((-1.70, -.5, 0), giro=.15, esc=1.02), .30, 'carne'), (queso((1.72, -.6, 0), giro=-.45, esc=1.06), .62, 'golpe'), (pan((.05, -2.1, 0), 'blanco', giro=.12, esc=.88), .94, 'carne')]
    for q, d, s in C: t.cae(q, d, 11, giro=.2, sfx=s, fuerza=.75); t.salta(g, d, .16)
    P.pose(t.f[0]['e'] - .7, .22, 'encoge', sal3); P.mira(.3, .2, -.10, -.08); P.mira(.62, .2, .20, 0); P.mira(1.3, .25, -.10, .08); P.parpadea(1.75); t.pop(ha, t.f[0]['e'] - .55, sfx='bien', fuerza=.8); t.vive(ha, .05, .8)
    t.claro(HUESO); t.cam((0, -17, 5.6), (0, 0, 2.75), (0, -15.8, 5.0), (0, 0, 2.7), 53)


# ==================== LENTEJAS
@toma('lentejas', 1)
def _(t):
    """25 g de proteína cada 100 g, pero secas."""
    N = letras('25 g', 3.15, (0, 1.5, 1.35), color=NEGRO, prof=.9); t.cae(N.parent, .14, 11, giro=.1); b = bowl((0, -.9, 0), 1.85, 1.30); a, z = .45, t.f[1]['s']; L = lentejas((0, -.9, 0), 1.74, 1.10, 1700)
    t.anima(L, lambda x: (lambda k: ((0, -.80 * (1 - k), 0), (0, 0, 0), (.62 + .38 * k ** .6, 1, .62 + .38 * k ** .6)))(suav((x - a) / (z - a)))); t.ver(L, a - .02); chorro(t, (.1, -.9, 9.6), (0, -.9, 1.0), a - .45, z - .15, 420, .125, mat('#9A6332', .45, coat=.3), .16, (1, .42, 1), .55, cada=4)
    t.salta(N.parent, z, .45, .05); t.salta(b, z, .12); t.salta(L, z, .12); t.claro(LIMA); t.cam((0, -17, 5.6), (0, 0, 2.75), (0, -15.7, 5.1), (0, 0, 2.65), 53)


@toma('lentejas', 2)
def _(t):
    """Cocidas: 9 g cada 100. 100 g secas rinden unos 270 g cocidas: la diferencia es agua."""
    e = t.f[0]['w'][2] - .02; V = letras('25 g', 3.15, (0, 1.5, 1.35), prof=.9).parent; N = letras('9 g', 3.6, (0, 1.5, 1.35), prof=.9).parent; t.anima(V, lambda x: ((9.5 * ent3((x - e + .03) / .45), 1.4 * math.sin(math.pi * lim((x - e + .03) / .45)), 0), (0, 0, -1.5 * suav((x - e + .03) / .45)), (1, 1, 1)))
    t.cae(N, e, 11, giro=-.15, bot=.22); bowl((0, -.9, 0), 1.85, 1.30, color='#e9e7e0'); L = lentejas((0, -.9, 0), 1.74, 1.10, 1700, color='#8A5A2C'); a = t.f[1]['s'] - .15; b = t.f[1]['e']
    hilo(t, (.05, -.9, 9.8), (0, -.9, 1.30), a - .15, b, .15, mat_agua(), fuerza=.9)
    for i, (ra, al) in enumerate(((1.62, .13), (1.36, .25), (1.02, .36), (.62, .45))): M = lentejas((0, -.9, 0), ra, 1.06, int(900 * ra * ra / 2.6), color='#8A5A2C'); t.anima(M, lambda x, al=al: ((0, -.30 + (.30 + al) * suav((x - a - .25) / (b - a)), 0), (0, 0, 0), (1, 1, 1)))
    E = [G((0, 0, 0), nombre='caida') for _ in range(26)]; ml = mat('#8A5A2C', .42, coat=.35); [esfera(.12, ml, (0, .05, 0), q, (1, .42, 1), seg=18) for q in E]
    t.lluvia(E, [a + .45 + (b - a) * i / 26 for i in range(26)], lambda i: (1.35 * math.cos(i * 2.4), -.9 + 1.2 * math.sin(i * 2.4) - .3, 1.62), forma='HULL', giro=5, empuje=lambda i: (3.4 * math.cos(i * 2.4), 3.2 * math.sin(i * 2.4) - 1.4, 4.5), pica=.25, sfx='grano', fuerza=.8, corral=(-2.9, 2.9, -3.6, 2.5))
    t.oscuro(1.25, contra='#fff1dc'); t.cam((0, -17, 5.6), (0, 0, 2.75), (0, -15.7, 5.1), (0, 0, 2.65), 53)


# ==================== AGUA
def _diez(t, y0=1.0, y1=-1.0):
    caja(6.4, .16, 1.25, mat('#17171a', .4, coat=.2), (0, 2.42, 0), G((0, y0, 0)), bisel=.04); return [agua(((i % 5 - 2) * 1.20, y0 if i < 5 else y1, 2.50 if i < 5 else 0), r=.47, h=1.72) for i in range(10)]


@toma('agua-dia', 1)
def _(t):
    """2,5 litros los hombres y 2 las mujeres: 10 y 8 vasos de 250 ml, contando toda el agua del día (EFSA)."""
    V = _diez(t); a, b = .35, t.f[1]['s'] - .05; c = (b - a) / 10
    for i, v in enumerate(V): llena(t, v, a + i * c, c * 1.5, sfx=.55); t.ev.append((round(a + (i + 1) * c + .06, 3), 'tic', round(i / 9, 3))); t.salta(v, a + (i + 1) * c + .06, .10)
    w = t.f[1]['w']; [t.salta(v, w[0] + .02 * i, .30) for i, v in enumerate(V)]; [t.salta(v, w[3] + .02 * i, .30) for i, v in enumerate(V[:8])]; [llena(t, v, w[3] - .05, .45, 1., 0.02, sfx=.3) for v in V[8:]]
    t.ancla('v10', (2.40, -1.0, 1.86)); t.ancla('v8', (0, -1.0, 1.86)); t.claro(LIMA); t.cam((0, -17, 5.2), (0, 0, 2.85), (0, -16.0, 4.9), (0, 0, 2.8), 53)


@toma('agua-dia', 2)
def _(t):
    """Entre el 20 y el 30 % del agua del día llega con los alimentos (EFSA): 2 o 3 vasos de los 10."""
    V = _diez(t); e = t.f[0]['w'][-3] - .05
    for k, (i, f, s) in enumerate(((7, lambda p: sandia(p, giro=-.1, esc=.62), 'carne'), (8, lambda p: tomate(p, esc=.92), 'carne'), (9, lambda p: naranja((p[0], p[1], p[2] + .30), cortada=True, cab=.95, esc=.86), 'carne'))):
        x = (i % 5 - 2) * 1.20; d = e + k * .22; t.mueve(V[i], d - .20, .34, (.6 * (k - .4), -6.5, 6.5), (1.4, 0, -.7 * (k - 1)), curva=ent3); q = f((x + (.12 if k == 0 else .1 * k), -1.05, 0)); t.cae(q, d + .12, 12, giro=.3, sfx=s, fuerza=.6, bot=.25)
    t.ancla('com', (1.35, -1.0, 1.75)); t.oscuro(1.2, contra='#e8f6ff'); t.cam((0, -17, 5.2), (0, 0, 3.05), (.1, -16.0, 4.8), (.1, 0, 3.0), 53)


# ==================== FRUTAS Y VERDURAS
@toma('frutas-dia', 1)
def _(t):
    """5 porciones de 80 g: 400 g."""
    z = .75; a, b = .45, t.f[1]['s'] - .02; c = (b - a) / 4.6; F = [(manzana((-1.05, .45, z), esc=.92), 'golpe'), (naranja((.98, .55, z), esc=.92), 'golpe'), (tomate((1.15, -.80, z), esc=.86), 'carne'), (brocoli((-.05, 1.05, z), esc=1.12), 'madera'), (banana((-.55, -1.05, z + .80), giro=.15, incl=-.10, esc=.72), 'carne')]
    B = balanza_viva(t, (0, 0, 0), ['0 g', '80 g', '160 g', '240 g', '320 g', '400 g'], [0] + [a + i * c + .04 for i in range(5)], esc=1.30, w=3.7, plato_r=1.65)
    for i, (f, s) in enumerate(F): d = a + i * c; t.cae(f, d, 11, giro=.35 * (-1) ** i, sfx=s, fuerza=.6, bot=.22); t.ev.append((round(d + .05, 3), 'tic', i / 5)); [t.salta(q, d + .01, .07) for q, _ in F[:i]]
    w = t.f[1]['s']; [t.salta(q, w, .34, .05 * (-1) ** i) for i, (q, _) in enumerate(F)]; t.claro(HUESO); t.cam((0, -16.5, 7.4), (0, 0, 2.30), (0, -14.9, 6.6), (0, 0, 2.10), 56)


@toma('frutas-dia', 2)
def _(t):
    """La papa es almidón: no cuenta (OMS)."""
    w = t.f[-1]['s']; balanza_viva(t, (0, 0, 0), ['0 g', '¿?', 'NO'], [0, .40, w + .05], esc=1.30, w=3.7, plato_r=1.65); g = papa_cruda((0, .1, .75), esc=1.45); cf = cara3d(g, (0, 1.42, .64), .80, 'risa', 'cam', parpado='#A97C3E', ceja='#5A3B14', boca='#4A2E10'); brazos3d(g, .74, 1.0, .15, 'brazos', .92)
    P = Actor(t, g, gesto='brazos', esc=1.28); ct = cara3d(g, (0, 1.42, .64), .80, 'triste', 'abajo', parpado='#A97C3E', ceja='#5A3B14', boca='#4A2E10'); t.ver(cf, 0, w + .08); t.ver(ct, w + .08); t.cae(g, .35, 11, giro=.3, bot=.25, sfx='golpe'); P.parpadea(.75); t.ev.append((w + .05, 'mal', .9)); P.pose(w, .16, 'encoge', sal3); P.mira(w, .15, 0, -.10); e = w + .62
    t.anima(g, lambda x: ((4.6 * lim((x - e) / .6), 1.6 * math.sin(math.pi * lim((x - e) / .42) * .5) * (1 if x > e else 0) - 9 * ent3((x - e - .1) / .62), 1.0 * lim((x - e) / .5)), (0, 0, -2.6 * lim((x - e) / .7)), (1, 1, 1))); t.ev.append((e, 'zas', .8))
    t.claro(LIMA); t.cam((0, -16.5, 6.4), (0, 0, 2.75), (0, -15.3, 5.8), (0, 0, 2.6), 53)


# ==================== ACEITE
def _sube(t, gs, alto, en, dur): [t.anima(g, lambda x: ((0, alto * suav((x - en) / dur), 0), (0, 0, 0), (1, 1, 1))) for g in gs]


@toma('aceite-cucharada', 1)
def _(t):
    """Banana mediana ≈105 kcal; cucharada sopera de aceite ≈120 kcal. La altura de las columnas es proporcional."""
    m = mat('#141416', .4, coat=.25); k = 3.0 / 120; w = t.f[1]['s']; C = []
    for x, kc in ((-1.52, 105), (1.52, 120)): H = kc * k; g = G((x, 0, -H + .42)); caja(2.35, H, 1.9, m, (0, H / 2, 0), g, bisel=.05); C.append((g, H - .42, kc))
    b = banana((-1.52, 0, .80), giro=.12, incl=-.06, esc=.74); s = cuchara((1.16, -.1, .44), giro=.25, esc=1.50, largo=1.3, contenido='aceite'); ac = mat('#E5AE14', .06, coat=1, emi=.45); hilo(t, (1.24, -.1, 10.5), (1.18, -.1, .72), .55, w - .75, .07, ac, fuerza=.5); t.cae(b, .14, 11, giro=.3, sfx='carne', fuerza=.6); t.cae(s, .32, 11, giro=-.2, sfx='metal', fuerza=.6)
    a = w - .55; v = 3.0 / .95   # las dos suben a la misma velocidad: gana la que llega más arriba
    for (g, h, kc), o, x in zip(C, (b, s), (-1.52, 1.52)): fn = lambda z, h=h: ((0, min(max(z - a, 0) * v, h), 0), (0, 0, 0), (1, 1, 1)); t.anima(g, fn); t.anima(o, fn); t.golpe(a + h / v, .35, 'madera', False); t.salta(o, a + h / v, .22); t.ancla('b' if kc == 105 else 'a', (x, -.95, .55))
    t.ev.append((a, 'riser', .7, {'d': .95})); t.claro(LIMA); t.cam((0, -16.4, 5.4), (0, 0, 2.60), (0, -15.4, 5.0), (0, 0, 2.60), 54)


@toma('aceite-cucharada', 2)
def _(t):
    """A ojo: el doble. Dos cucharadas ≈240 kcal."""
    B = aceite((2.52, .4, 4.42), esc=.80, incl=2.02, tapa=False); t.desde(B, .02, .34, (4, 2, 0), (0, 0, -1.1)); t.vive(B, .04, 1.6); a, z = .30, t.f[0]['e'] - .1; m = mat('#E5AE14', .06, coat=1, emi=.45)
    x0 = -1.45; hilo(t, (x0 + .34, .4, 2.72), (x0, .4, .40), a, z, .085, m, fuerza=.7)
    c1 = cuchara((x0, .4, .02), giro=.16, esc=1.75, largo=2.4, contenido='aceite'); c2 = cuchara((x0 + .15, -1.9, .02), giro=.10, esc=1.75, largo=2.4, contenido='aceite'); t.desde(c2, .75, .40, (-6, 0, 0)); t.ev.append((.80, 'zas', .6)); t.ev.append((1.12, 'metal', .35))
    t.ancla('dos', (1.35, -2.4, .9)); t.oscuro(1.25, contra='#ffe7a8'); t.cam((0, -16.4, 6.8), (0, 0, 2.55), (0, -15.2, 6.2), (0, 0, 2.4), 53)


# ==================== ALCOHOL
@toma('kcal-alcohol', 1)
def _(t):
    """Proteína 4 · carbohidratos 4 · alcohol 7 · grasa 9 (kcal por gramo). Un bloque = 1 kcal."""
    a, b = .50, t.f[1]['s'] - .05; c = (b - a) / 9; la, ga = .375, .045
    for i, (n, pone) in enumerate(((4, lambda p: pechuga((p[0] - .13, p[1], p[2]), giro=.3, esc=.58)), (4, lambda p: pan(p, 'blanco', giro=.25, esc=.50)), (7, lambda p: cerveza(p, esc=.42)), (9, lambda p: manteca(p, .66, giro=.5)))):
        x = (i - 1.5) * 1.47; g = G((x, 0, 0), nombre='torre'); on = mat(NEGRO, .36, coat=.3) if n != 7 else mat('#17171a', .36, coat=.3); [caja(1.12, la, 1.0, on, (0, la / 2 + j * (la + ga), 0), g, bisel=.05, seg=5) for j in range(n)]; o = pone((x, 0, n * (la + ga)))
        for q in (g, o): escalones(t, q, n, a, c, la + ga)
        if n == 7: li = G((x, 0, 0), nombre='viva'); mv = mat('#E79A12', .3, coat=.4, emi=.35); [caja(1.14, la + .01, 1.02, mv, (0, la / 2 + j * (la + ga), 0), li, bisel=.05, seg=5) for j in range(n)]; t.ver(li, t.f[1]['s']); t.salta(o, t.f[1]['s'], .5)
        t.ancla(f'k{i}', (x, -.6, 0))
    for j in range(9): t.ev.append((round(a + j * c + .03, 3), 'tic', j / 9)); t.ev.append((round(a + j * c + .02, 3), 'madera', .5))
    t.claro(LIMA); t.cam((0, -17, 5.0), (0, 0, 2.62), (0, -16.2, 4.7), (0, 0, 2.60), 55)


@toma('kcal-alcohol', 2)
def _(t):
    """Es solo el alcohol: lo que se mezcla se suma aparte."""
    g = cerveza((-.88, .3, 0), esc=1.30, cara='susto', gesto='quieto', mira='der', giro=.12); P = Actor(t, g, esc=1.22, gesto='quieto'); L = lata_bebida((1.55, -.4, 0), giro=-.15, esc=1.35); e = t.f[0]['w'][1]; t.cae(L, e, 11, giro=-.2, sfx='lata'); t.salta(g, e, .30, .06); P.pose(e - .02, .14, 'encoge', sal3); P.mira(e - .3, .15, -.05, .10); P.mira(e, .1, .08, -.12); P.parpadea(.35, e + .9); t.vive(g, .012, 1.0)
    t.oscuro(1.2, contra='#ffd58a'); t.cam((0, -17, 4.4), (0, 0, 2.95), (0, -15.8, 4.1), (0, 0, 2.8), 53)


# ==================== PROTEÍNA POR COMIDA
@toma('proteina-porcion', 1)
def _(t):
    """20 g = 65 g de pechuga cocida; 40 g = 130 g."""
    e = 1.24; A_, B_ = (-.80, 2.10), (.80, -1.85); [plato((x, y, 0), 2.0, '#cfcfcb') for x, y in (A_, B_)]; a = .30; w = t.f[1]['w']
    q = [(pechuga((A_[0] - .12, A_[1] - .42, .14), giro=.4, esc=e), a), (pechuga((B_[0] - .22, B_[1] + .42, .14), giro=.4, esc=e), a + .55), (pechuga((B_[0] - .12, B_[1] - .88, .14), giro=.4, esc=e, color='#E3AE70'), a + .95)]
    for o, d in q: t.cae(o, d, 10, giro=.3, bot=.14, aplasta=.22, sfx='carne', fuerza=.85)
    t.salta(q[0][0], w[1], .5, .1); [t.salta(o, w[3], .5, .1) for o, _ in q[1:]]; t.ancla('a', (A_[0] + 2.95, A_[1] - .1, 0)); t.ancla('b', (B_[0] - 2.95, B_[1] - .2, 0))
    t.oscuro(1.15, foco=(0, 0, .5), contra='#fff6e6'); t.cam((0, -11.6, 13.2), (0, 1.15, 0), (0, -10.9, 12.5), (0, 1.1, 0), 53)


@toma('proteina-porcion', 2)
def _(t):
    """Cada 3 o 4 horas, a lo largo del día (ISSN)."""
    caja(6.2, .16, 2.1, mat('#17171a', .4, coat=.2), (0, 2.52, 0), G((0, 1.0, 0)), bisel=.04); a, b = .15, t.f[0]['e'] - .7
    for i, h in enumerate((8, 12, 16, 20)):
        x, y, z = (-1.55, 1.55)[i % 2], (1.0, -.9)[i // 2], (2.60, 0)[i // 2]; d = a + (b - a) * i / 3; r = reloj_pared((x - .72, y + .55, z + .10), h, 0, r=.58); p = plato((x + .45, y - .2, z), .92, '#ffffff'); pos = (x + .45, y - .2, z)
        o = [lambda: [huevo((pos[0] + q, pos[1], z + .46), c, 0, .1, esc=.72) for q, c in ((-.30, '#D79B6B'), (.30, '#E3B188'))], lambda: [pechuga((pos[0] - .12, pos[1], z + .12), giro=.3, esc=.70)], lambda: [shaker((pos[0], pos[1], z + .08), giro=.3, esc=.50)], lambda: [(lambda g: (bowl((0, 0, 0), 1.38, 1.0, padre=g), lentejas((0, 0, 0), 1.22, .84, 620, padre=g), g)[2])(G((pos[0], pos[1], z + .06), 0, .52))]][i]()
        t.pop(r, d, sfx='pop'); t.pop(p, d + .06, sfx=None); [t.cae(q, d + .44, 12, giro=.2, bot=.2, sfx=('huevo', 'carne', 'plastico', 'madera')[i], fuerza=.55) for q in o]
    t.claro(HUESO); t.cam((0, -17, 5.6), (0, 0, 2.95), (0, -16, 5.2), (0, 0, 2.85), 53)


# ==================== ACTIVIDAD POR SEMANA
@toma('actividad-semana', 1)
def _(t):
    """Las 168 horas de la semana (7 días × 24) y las 2 y media que pide la OMS, en lima. Cuando se prenden, el resto se apaga."""
    cl, cl2, of, of2, on = mat('#e4e4e8', .5, coat=.2), mat('#c4c4cb', .5, coat=.2), mat('#3c3c42', .5, coat=.2), mat('#46464d', .5, coat=.2), mat(LIMA, .35, coat=.3, emi=1.1); ti = mat('#ffffff', .5, emi=.3); w = t.f[2]['s']; pa = .192
    for d in range(7):
        x = (d - 3) * .86; l = G((x, .1, 4.86)); texto3d('LMMJVSD'[d], .36, ti, (0, 0, 0), l, prof=.03, bisel=.005); t.pop(l, .02 + d * .03, sfx=None)
        for h in range(24):
            a = d == 2 and h in (14, 15, 16); e = .04 + (h * .030 + d * .05); fa = h * .42 + d * .55
            for q, (m, de, ha) in enumerate(((cl if (d + h) % 2 else cl2, 0, w), (of if (d + h) % 2 else of2, w, 1e9))):
                g = G((x, 0, 4.60 - h * pa), nombre='hora'); o = caja(.78, .150, .34, m, (0, 0, 0), g, bisel=.03); t.ver(o, de, ha)
                if q == 0: t.pop(g, e, .30, sfx=None)
                t.anima(g, lambda z, fa=fa: ((0, 0, .20 * math.sin(z * 5.2 - fa) * lim((z - 1.1) / .4) * lim((w + .15 - z) / .3)), (0, 0, 0), (1, 1, 1)))
            if a: k = G((x - (.20 if h == 16 else 0), .0, 4.60 - h * pa), nombre='viva'); caja(.78 if h < 16 else .38, .165, .5, on, (0, 0, 0), k, bisel=.03); t.pop(k, w + (h - 14) * .16, .4, sfx='tic', fuerza=(.4, .7, 1)[h - 14]); t.mueve(k, w + (h - 14) * .16, .3, (0, 0, .55), esc=1.25)
    [t.ev.append((round(.04 + i * .032, 3), 'plastico', .28)) for i in range(0, 32)]; t.ev += [(w - .02, 'zas', .5), (w + .45, 'bien', .9)]; t.oscuro(1.15, foco=(0, 0, 2.6)); t.cam((.7, -17, 3.9), (0, 0, 2.95), (-.5, -15.9, 3.6), (-.1, 0, 2.80), 53)


@toma('actividad-semana', 2)
def _(t):
    """30 minutos, 5 días: 150 minutos. Caminar rápido también cuenta."""
    caja(6.4, .16, 1.2, mat('#17171a', .4, coat=.2), (0, 2.72, 0), G((0, 1.3, 0)), bisel=.04); w = t.f[0]['w']; a = .20; c = .20; en = {i: a + i * c for i in range(5)}; q = semana(t, (0, 1.3, 2.80), en, lado=.78, paso=.86, encendido=NEGRO, tinta_on=LIMA, apagado='#ffffff', tinta_off='#b9b9b2')
    for i in range(5): r = cronometro(q[i], '30', '', r=.385, parte=.5); t.cae(r, en[i], 6, bot=.2, sfx='plastico', fuerza=.6); t.ev.append((round(en[i] + .03, 3), 'tic', i / 5))
    P = Actor(t, 'pre', (0, -.9, 0), giro=.0, cara='feliz', gesto='fuerza', esc=.88); vincha((0, 0, 0), padre=P.g); f = t.f[1]['s']
    [t.salta(P.g, .15 + k * .30, .26, .10 * (-1) ** k) for k in range(int((t.dur - .3) / .30))]; [P.pose(.15 + k * .30, .14, (1.75, .9, 1.25, 1.6) if k % 2 else (.9, 1.75, 1.6, 1.25)) for k in range(int((t.dur - .3) / .30))]
    t.claro(HUESO); t.cam((0, -17, 4.8), (0, 0, 2.95), (0, -15.9, 4.5), (0, 0, 2.85), 53)


# ==================== FUERZA POR SEMANA
@toma('fuerza-semana', 1)
def _(t):
    """2 días o más por semana (OMS)."""
    w = t.f[1]['s']; en = {1: w - .02, 4: w + .34}; q = semana(t, (0, 0, 0), en, lado=.80, paso=.90, encendido=NEGRO, tinta_on=LIMA, apagado='#ffffff', tinta_off='#b9b9b2'); [t.ancla(f'd{i}', q[i]) for i in range(7)]
    a = pesa_rusa((q[1][0], 0, .80), giro=.3, esc=1.02); b = pesa_rusa((q[4][0], 0, .80), giro=-.2, esc=1.02); t.cae(a, w, 10, giro=.12, bot=.12, fuerza=1.3, sfx='metal'); t.cae(b, w + .36, 10, giro=-.12, bot=.12, fuerza=1.3, sfx='metal')
    S = [o for o in bpy.data.objects if o.parent and o.parent.name.startswith('dias')]   # la semana entra de a un día y tiembla con cada golpe
    for o in S:
        i = int(round((o.location.x) / .90)) + 3; e = .02 + .07 * i; t.anima(o, lambda x, e=e: ((0, 5 * (1 - sal3((x - e) / .30)), 0), (0, 0, 0), (1, 1, 1))); [t.salta(o, z + .02 * abs(i - c), .20) for c, z in ((1, w), (4, w + .36)) if i != c]; [t.salta(o, z + .07 * i, .34) for z in (1.05, 1.85) if z + .9 < w]
    [t.ev.append((round(.24 + .07 * i, 3), 'madera', .5)) for i in range(7)]; t.claro(LIMA); t.cam((0, -17.0, 4.8), (0, 0, 2.60), (0, -16.3, 4.5), (0, 0, 2.50), 53)


@toma('fuerza-semana', 2)
def _(t):
    """Pesas, bandas o tu propio peso."""
    w = t.f[0]['w']; a = pesa_rusa((-1.75, .9, 0), giro=.3, esc=1.22); b = banda((1.75, .9, 0), 1.10, .46, parada=True, giro=-.5); colchoneta((-.1, -1.5, 0), giro=math.pi / 2 - .15, esc=1.05) if False else None; P = Actor(t, 'proteina', (0, -1.3, 0), giro=0, cara='orgullo', gesto='quieto', esc=.92)
    t.cae(a, .13, 10, giro=.15, bot=.12, fuerza=1.2, sfx='metal'); t.cae(b, w[2] + .10, 11, giro=.4, bot=.45, fuerza=.4, sfx='plastico'); t.cae(P.g, w[4] + .05, 10, giro=.1, bot=.16, fuerza=.9, sfx='golpe'); P.pose(w[4] + .25, .22, 'fuerza', elas); P.parpadea(w[4] + .75)
    t.oscuro(1.25, foco=(0, 0, 1.5)); t.cam((0, -17, 5.0), (0, 0, 2.75), (0, -15.6, 4.6), (0, 0, 2.6), 53)


# ==================== EL CIERRE: siempre dura 2,5 segundos y sirve para todos los temas (se renderiza una sola vez por personaje)
def _cierre(t, quien, fondo, avion_col=LIMA, lado=1):
    """Tira el avioncito a la cámara: tapa todo el cuadro y el video vuelve a empezar."""
    s = lado; P = Actor(t, quien, (-1.05 * s, .3, 0), giro=.20 * s, cara='picaro', gesto='quieto', esc=1.28); a = .62
    if s > 0: atras, adel = (.45, 2.75, .5, -.5), (.9, 1.35, .8, .15)
    else: atras, adel = (2.75, .45, -.5, .5), (1.35, .9, .15, .8)
    P.gesto = list(GES['quieto']); P.pose(.05, .30, atras); P.pose(a - .06, .13, adel, sal3); t.salta(P.g, a - .12, .28, -.10 * s); t.vive(P.g, .012, 1.1); P.parpadea(.28, 1.55); P.mira(a, .2, .06 * s, .06); P.mira(1.35, .3, -.06 * s, -.05)
    v = avion((0, 0, 0), color=avion_col, esc=.72); brilla(v, .62)
    t.vuelo = (v, P.manos[1 if s > 0 else 0], a, [(.26, (2.0 * s, 5.2, .4)), (.55, (1.5 * s, 6.7, -1.6)), (.90, (-1.0 * s, 6.3, -1.2)), (1.22, (-1.3 * s, 4.9, 3.2)), (1.50, (-.35 * s, 3.9, 9.2)), (1.77, (0, 3.45, 15.72))], (.9 * s, .35, .25))
    t.ev += [(a - .02, 'zas', .8), (a + 1.0, 'avion', 1.0)]
    (t.claro if fondo in (LIMA, HUESO) else t.oscuro)(*((fondo,) if fondo in (LIMA, HUESO) else ())); t.cam((0, -17, 4.0), (0, 0, 2.95), (0, -16.4, 3.8), (0, 0, 2.95), 53)


CIERRES = {'creatina': ('creatina', NEGRO, LIMA, 1), 'pre': ('pre', NEGRO, LIMA, -1), 'proteina': ('proteina', LIMA, HUESO, -1), 'shaker': ('shaker', LIMA, NEGRO, 1), 'magnesio': ('magnesio', HUESO, LIMA, 1)}   # personaje, fondo, color del avión (= el fondo con el que arranca el tema), lado
for _q in CIERRES: toma('cierre-' + _q, 1)(lambda t, q=_q: _cierre(t, *CIERRES[q]))
