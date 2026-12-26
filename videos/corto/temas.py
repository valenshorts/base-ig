"""LAS ESCENAS DE LOS CORTOS: una función por toma. Las cantidades que se comparan están a escala, igual que en los posteos."""
from motor import *   # noqa: F401,F403
from motor import toma, _papa, _batata, _pan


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
    cu = cuchara((-1.05, -.4, .02), giro=.30, esc=2.35, largo=2.2); t.cae(cu, .04, 11, giro=.25, sfx='metal', fuerza=.8); a, b = .75, t.f[1]['s'] + .05
    s = salero((1.30, -.4, 4.15), esc=.80, incl=2.05); t.desde(s, .30, .38, (4.5, 2.0, 0), (0, 0, -1.2)); t.anima(s, lambda x: ((0, .10 * math.sin((x - a) * 34) * lim((x - a) / .1) * lim((b - x) / .1), 0), (0, 0, .05 * math.sin((x - a) * 34 + 1) * lim((x - a) / .1) * lim((b - x) / .1)), (1, 1, 1)))
    t.mueve(s, b + .10, .40, (4.5, 2.2, 0), (0, 0, -1.0), curva=ent3); m = mat('#ffffff', .9, emi=.2); chorro(t, (-1.0, -.4, 2.75), (-1.05, -.4, .75), a, b, 170, .045, m, .10, abre=.32, cada=5)
    p = polvo((-1.05, -.4, .36), 1.16, .92, '#ffffff', oval=1.26); t.ver(p, a + .05); t.anima(p, lambda x: ((0, 0, 0), (0, 0, 0), (.35 + .65 * sal3((x - a - .1) / (b - a)), max(suav((x - a - .1) / (b - a)), 1e-3), .35 + .65 * sal3((x - a - .1) / (b - a)))))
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
    for i, (n, pone) in enumerate(((4, lambda p: pechuga((p[0] - .13, p[1], p[2]), giro=.35, esc=.62)), (4, lambda p: pan(p, 'blanco', giro=.25, esc=.50)), (7, lambda p: cerveza(p, esc=.42)), (9, lambda p: manteca(p, .66, giro=.5)))):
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
    e = 1.20; A_, B_ = (-.80, 1.30), (.80, -2.45); [plato((x, y, 0), 2.0, '#cfcfcb') for x, y in (A_, B_)]; a = .30; w = t.f[1]['w']
    q = [(pechuga((A_[0] - .12, A_[1] - .42, .14), giro=.4, esc=e), a), (pechuga((B_[0] - .22, B_[1] + .42, .14), giro=.4, esc=e), a + .55), (pechuga((B_[0] - .12, B_[1] - .88, .14), giro=.4, esc=e, color='#E3AE70'), a + .95)]
    for o, d in q: t.cae(o, d, 10, giro=.3, bot=.14, aplasta=.22, sfx='carne', fuerza=.85)
    t.salta(q[0][0], w[1], .5, .1); [t.salta(o, w[3], .5, .1) for o, _ in q[1:]]; t.ancla('a', (A_[0] + 2.95, A_[1] - .1, 0)); t.ancla('b', (B_[0] - 2.95, B_[1] - .2, 0))
    t.oscuro(1.15, foco=(0, 0, .5), contra='#fff6e6'); t.cam((0, -12.3, 13.2), (0, .55, 0), (0, -11.6, 12.5), (0, .5, 0), 53)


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
        x = (d - 3) * .86; l = G((x, .1, 4.86)); texto3d('LMMJVSD'[d], .36, ti, (0, 0, 0), l, prof=.03, bisel=.005); t.pop(l, -.5 + d * .03, sfx=None)
        for h in range(24):
            a = d == 2 and h in (14, 15, 16); e = -.62 + (h * .030 + d * .05); fa = h * .42 + d * .55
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


# ==================== CREATINA: LA CARGA
@toma('carga-creatina', 1)
def _(t):
    """La carga (unas 4 tomas por día) es opcional: con una de 3 a 5 g alcanza (ISSN, 2017)."""
    w = t.f[1]['s']; S = []; se = ((-7, 3, 1), (7, 3.4, 0), None, (6.5, 2.2, 2.5))
    for i, (x, y) in enumerate(((-1.75, 1.3), (1.15, 1.3), (-1.75, -1.3), (1.15, -1.3))): s = scoop((x, y, 0), '#ffffff', giro=.80, esc=1.70); t.cae(s, .06 + i * .24, 11, giro=.25 * (-1) ** i, sfx='plastico', fuerza=.9); S.append(s)
    for i in (0, 1, 3): t.mueve(S[i], w - .02 + i * .04, .45, se[i], (0, 0, 2.6 if i == 0 else -2.6), curva=ent3)
    t.ev += [(w, 'zas', .9), (w + .42, 'bien', .9)]; t.mueve(S[2], w + .12, .40, (1.05, 0, -1.2), esc=1.62, curva=elas); t.salta(S[2], w + .75, .30, .04)
    t.claro(LIMA); t.cam((0, -16.4, 7.4), (0, 0, 2.05), (0, -15.2, 6.7), (0, 0, 1.95), 53)


@toma('carga-creatina', 2)
def _(t):
    """Con carga, 5 a 7 días; sin carga, unas 4 semanas: las dos llegan al mismo nivel."""
    e = t.f[0]['e']; a = .22; m = mat('#ffffff', .9, emi=.2)
    for n, (x, du) in enumerate(((-1.55, .55), (1.55, max(e - a - .10, 1.2)))): base(x, 0, 1.40, .28, '#141416'); v = agua((x, 0, .28), r=1.10, h=3.6, tinte=LIMA); llena(t, v, a, du, sfx=.6 if n == 0 else .35); chorro(t, (x, 0, 9.5), (x, 0, 1.4), a - .35, a + du - .40, int(70 * du + 50), .085, m, .13, abre=.28, cada=6); t.salta(v, e + .02, .22); t.ancla('con' if n == 0 else 'sin', (x, -1.45, 0))
    t.ev += [(a + .55, 'tic', .5), (e, 'bien', .8)]; t.oscuro(1.2, foco=(0, 0, 1.8)); t.cam((0, -17, 4.6), (0, 0, 2.75), (0, -16.0, 4.3), (0, 0, 2.70), 53)


# ==================== CREATINA LOS DÍAS DE DESCANSO
@toma('creatina-descanso', 1)
def _(t):
    """Una toma por día, los 7 días: entrenes (con pesa) o no (ISSN, 2017)."""
    w = t.f[1]['s']; caja(6.4, .16, 1.9, mat('#17171a', .4, coat=.2), (0, 2.42, 0), G((0, 1.1, 0)), bisel=.04); la = 1.20; ne, bl, li, gr = mat(NEGRO, .38, coat=.25), mat('#ffffff', .45, coat=.15), mat(LIMA, .5), mat('#b9b9b2', .5)
    for i, c in enumerate('LMMJVSD'):
        x, y, z = ((i - 1.5) * 1.52, 1.1, 2.50) if i < 4 else ((i - 5) * 1.72, -.9, 0); ent = i in (0, 1, 3, 4); d = w + .05 + i * .11
        def cubo(m, ti): g = G((x, y, z), nombre='dia'); caja(la, la, la, m, (0, la / 2, 0), g, bisel=.07, seg=5); texto3d(c, la * .74, ti, (0, la * .235, la / 2 + .004), g, prof=.03, bisel=.006); return g
        on = cubo(ne, li); t.salta(on, d, .12)
        if ent: t.desde(on, .02 + i * .05, .30, (0, 6, 0)); m = mancuerna((x, y, z + la), giro=.45, esc=.78); t.cae(m, .34 + i * .10, 11, giro=.3, bot=.2, sfx='metal', fuerza=.6); t.mueve(m, d - .22, .30, (0, 9, 2), (0, 0, 1.2 * (-1) ** i), curva=ent3)
        else: of = cubo(bl, gr); t.desde(of, .02 + i * .05, .30, (0, 6, 0)); t.ver(of, 0, d); t.ver(on, d); t.salta(of, 1.2 + .06 * i, .20)
        s = scoop((x - .24, y, z + la), '#ffffff', giro=.80, esc=.86, detalle=False); t.cae(s, d, 11, giro=.2, bot=.25, sfx='plastico', fuerza=.6); t.ev.append((round(d + .03, 3), 'tic', i / 6))
    [t.ev.append((round(.30 + i * .05, 3), 'madera', .4)) for i in range(7)]; t.claro(HUESO); t.cam((0, -17, 5.4), (0, 0, 3.12), (0, -16.3, 5.0), (0, 0, 3.05), 53)


@toma('creatina-descanso', 2)
def _(t):
    """Lo que suma es mantener llenas las reservas, no la hora."""
    e = t.f[0]['w'][2]; c = cronometro((0, 1.2, .35), '', '', r=1.62, aguja=0.0, color='#26262b'); t.anima(aguja_de(c), lambda x: ((0, 0, 0), (0, 0, -2 * math.pi * 4.6 * (max(x, 0) / t.dur) ** 1.5), (1, 1, 1))); s = scoop((-.45, -2.0, 0), '#ffffff', giro=.55, esc=1.40); t.cae(s, e, 11, giro=.2, bot=.22, sfx='plastico', fuerza=1.1); t.salta(c, e + .02, .22)
    [t.ev.append((round(.1 + i * .16, 3), 'madera', .25)) for i in range(int((t.dur - .2) / .16))]; t.oscuro(1.25, foco=(0, 0, 1.8)); t.cam((0, -17, 5.0), (0, 0, 2.85), (0, -15.8, 4.6), (0, 0, 2.70), 53)


# ==================== CALORÍAS DE LA GRASA
@toma('kcal-grasa', 1)
def _(t):
    """Proteína 4 · grasa 9 (kcal por gramo, FAO). Un bloque = 1 kcal."""
    w = t.f[1]['s']; a, b = .50, w - .05; c = (b - a) / 9; la, ga = .33, .04
    for x, n, pone in ((-1.52, 4, lambda p: pechuga((p[0] - .22, p[1], p[2]), giro=.3, esc=.95)), (1.52, 9, lambda p: manteca(p, .82, giro=.5))):
        def pila(m, k=0): g = G((x, 0, 0), nombre='torre'); [caja(1.95 + k, la + k, 1.55 + k, m, (0, la / 2 + j * (la + ga), 0), g, bisel=.05, seg=5) for j in range(n)]; return g
        g = pila(mat(NEGRO, .36, coat=.3)); o = pone((x, 0, n * (la + ga))); [escalones(t, q, n, a, c, la + ga) for q in (g, o)]; t.ancla(f'k{n}', (x, -.9, 0))
        if n == 9: v = pila(mat('#F7D978', .32, coat=.4, emi=.25), .012); t.ver(v, w); t.salta(o, w, .45)
    for j in range(9): t.ev += [(round(a + j * c + .03, 3), 'tic', j / 9), (round(a + j * c + .02, 3), 'madera', .5)]
    t.claro(LIMA); t.cam((0, -17, 5.0), (0, 0, 2.62), (0, -16.2, 4.7), (0, 0, 2.60), 54)


@toma('kcal-grasa', 2)
def _(t):
    """1 gramo = 9 kcal."""
    w = t.f[0]['w'][4]; balanza_viva(t, (0, 0, 0), ['0 g', '1 g', '9 KCAL'], [0, .26, w], esc=1.42, w=3.7, plato_r=1.65); m = manteca((0, .15, .83), 1.55, giro=.45); t.cae(m, .22, 11, giro=.25, bot=.2, aplasta=.16, sfx='carne', fuerza=1); t.salta(m, w, .60, .12); t.ev.append((w, 'bien', .9))
    t.oscuro(1.2, contra='#fff1c8'); t.cam((0, -16.6, 6.6), (0, 0, 2.55), (0, -15.4, 6.0), (0, 0, 2.40), 54)


# ==================== ¿LA PROTEÍNA ENGORDA?
@toma('proteina-engorda', 1)
def _(t):
    """Ningún alimento engorda solo."""
    w = t.f[1]['s']; e = 1.22; p = (0, .35, .33 * e); balanza_viva(t, (0, .2, 0), ['0,0', '7,4', '23,1', '41,8', '66,0', '82,5', '97,3', '???', 'NO'], [0, .26, .42, .58, .74, .90, 1.06, 1.30, w + .06], bano=True, esc=e, w=3.4)
    A1 = Actor(t, 'proteina', p, cara='susto', gesto='encoge', mira='abajo', esc=1.12); B1 = Actor(t, 'proteina', p, cara='orgullo', gesto='cintura', esc=1.12); t.cae(A1.g, .20, 11, giro=.2, bot=.2, fuerza=1, sfx='golpe'); t.salta(A1.g, 1.30, .22, .05); t.ver(A1.g, 0, w + .06); t.ver(B1.g, w + .06); t.salta(B1.g, w - .06, .50); B1.parpadea(w + .75)
    [t.ev.append((round(.26 + .16 * i, 3), 'tic', i / 7)) for i in range(6)]; t.ev += [(1.30, 'mal', .5), (w + .06, 'bien', .9)]; t.claro(HUESO); t.cam((0, -17, 4.8), (0, 0, 2.70), (0, -15.7, 4.4), (0, 0, 2.60), 53)


@toma('proteina-engorda', 2)
def _(t):
    """Lo que cuenta es el total del día."""
    plato((0, .1, 0), 2.85, '#f3f3f1', oval=1.02); F = [(pechuga((-1.05, .85, .20), giro=.4, esc=1.35), 'carne'), (pan((.60, 1.45, .18), 'blanco', giro=.12, esc=.86), 'papel'), (huevo((1.75, .85, .80), '#D79B6B', .3, .1, esc=1.15), 'huevo'), (tomate((2.05, -.30, .2), esc=.78), 'carne'), (banana((.35, -.65, .54), incl=-.05, giro=.1, esc=.74), 'carne'), (scoop((-1.55, -1.05, .20), giro=.45, esc=.90), 'plastico')]; a = .10; b = t.f[0]['e'] - .35
    for i, (q, s) in enumerate(F): d = a + (b - a) * i / 5; t.cae(q, d, 12, giro=.35 * (-1) ** i, sfx=s, fuerza=.8, bot=.22); t.ev.append((round(d + .02, 3), 'tic', i / 5))
    [t.salta(q, b + .30 + .03 * i, .26) for i, (q, _) in enumerate(F)]; t.claro(LIMA); t.cam((0, -14.2, 11.2), (0, .55, .55), (0, -13.4, 10.5), (0, .55, .5), 53)


# ==================== ATÚN
@toma('atun', 1)
def _(t):
    """100 g escurridos ≈ 1 medida de whey (20 a 25 g de proteína)."""
    w = t.f[1]['w']; g = G((-1.45, .1, 0), .10, 1.30); lata((0, 0, 0), 'ATÚN', 'AL NATURAL', '#1E6FB8', padre=g, r=1.12, h=.98); t.cae(g, .06, 11, giro=.2, sfx='lata', fuerza=1.1); [t.salta(g, z, .26, .05 * (-1) ** i) for i, z in enumerate((1.0, 1.7)) if z + .5 < w[0]]
    e = w[5]; kz = lambda x: 1 - suav((x - e + .42) / .36); t.anima(g, lambda x: ((1.45 * kz(x), 0, 0), (0, 0, 0), (1 + .55 * kz(x),) * 3)); i_ = G((.55, -.4, .62)); m = mat(NEGRO, .36, coat=.3); [caja(.72, .20, .34, m, (0, y, 0), i_, bisel=.04) for y in (0, .38)]; t.pop(i_, e - .10); s = scoop((2.0, -.1, 0), '#F3E3C2', giro=.95, esc=1.42); t.cae(s, e + .12, 11, giro=-.25, bot=.25, sfx='plastico', fuerza=1.1); t.salta(g, w[0], .40, .05); t.ancla('a', (-1.45, -1.6, 0)); t.ancla('s', (2.0, -1.2, 0))
    t.claro(LIMA); t.cam((0, -16.6, 6.6), (0, 0, 2.30), (0, -15.5, 6.0), (0, 0, 2.15), 53)


@toma('atun', 2)
def _(t):
    """El peso que vale es el del atún escurrido."""
    g = G((1.15, .2, 2.95), 0, 1.55); lata((0, 0, 0), 'ATÚN', 'AL NATURAL', '#1E6FB8', padre=g, r=1.0, h=.86); t.desde(g, .02, .36, (3.5, 3.0, 0)); t.mueve(g, .34, .34, (0, 0, 0), (0, 0, 1.28)); a, z = .60, t.f[0]['e'] + .02; t.vive(g, .05, 2.2, giro=.015); hilo(t, (-.20, .2, 2.30), (-.80, .2, .42), a, z, .13, mat_agua(), fuerza=1.0)
    bowl((-1.10, .2, 0), 1.35, .95, '#e9e7e0'); v = G((-1.10, .2, .10)); torno([(1.18, 0), (.6, .02), (0, .02)][::-1], mat_agua(), (0, 0, 0), v, 64); t.anima(v, lambda x: ((0, .66 * suav((x - a - .1) / (z - a)), 0), (0, 0, 0), (.62 + .38 * suav((x - a - .1) / (z - a)),) * 3)); t.ver(v, a + .2)
    t.oscuro(1.25, contra='#e8f6ff'); t.cam((0, -17, 5.4), (0, 0, 2.70), (0, -15.8, 5.0), (0, 0, 2.55), 53)


# ==================== DESHIDRATACIÓN
def _corre(t, P, hasta, paso=.30, alto=.24): [t.salta(P.g, .12 + k * paso, alto, .09 * (-1) ** k) for k in range(int(hasta / paso))]; [P.pose(.12 + k * paso, .14, (1.75, .9, 1.25, 1.6) if k % 2 else (.9, 1.75, 1.6, 1.25)) for k in range(int(hasta / paso))]


@toma('deshidratacion', 1)
def _(t):
    """El 2 % de 70 kg: 1,4 kg de agua (ACSM, 2007). La botella se vacía mientras transpira."""
    w, z = t.f[1]['s'], t.f[1]['e']; p = (-1.15, .2, 0); P = Actor(t, 'pre', p, giro=.12, cara='grito', gesto='fuerza', esc=1.16); vincha((0, 0, 0), padre=P.g); _corre(t, P, z - .1); B = botella((1.90, -.2, 0), r=.88, h=3.85, nivel=.90, tapa=NEGRO); l = next(o for o in B.children if o.type == 'MESH' and o.data.materials[0].name.startswith('agua')); t.crece(l, .35, z - .45, 1, 1.0, .05, curva=lim); t.salta(B, z - .05, .25)
    salpica(t, lambda i: (p[0] + (1.0 if i % 2 else -1.0), p[1] - .5, 2.7), int(9 * z), .25, z - .1, tam=.12); t.ancla('b', (1.90, -.2, 2.2)); t.claro(LIMA); t.cam((0, -17, 4.8), (0, 0, 2.70), (0, -15.8, 4.4), (0, 0, 2.60), 53)


@toma('deshidratacion', 2)
def _(t):
    """Pesate antes y después: 70,0 → 68,6. La diferencia es casi todo agua."""
    e = t.f[0]['w'][3]; z = t.f[0]['e'] - .2; e_ = 1.22; p = (0, .35, .33 * e_); V = ['70,0', '69,8', '69,5', '69,3', '69,0', '68,8', '68,6']; balanza_viva(t, (0, .2, 0), V, [0] + [e + (z - e) * i / 5 for i in range(6)], bano=True, esc=e_, w=3.4); P = Actor(t, 'pre', p, cara='harto', gesto='quieto', esc=1.10); vincha((0, 0, 0), padre=P.g); t.cae(P.g, .10, 11, giro=.15, bot=.2, sfx='golpe', fuerza=1); P.mira(e - .1, .2, 0, -.12); P.parpadea(.7); P.pose(z, .2, 'encoge', sal3)
    [t.ev.append((round(e + (z - e) * i / 5, 3), 'tic', 1 - i / 6)) for i in range(6)]; salpica(t, lambda i: (p[0] + (1.0 if i % 2 else -1.0), p[1] - .5, 2.6), int(7 * (z - e) + 6), e - .2, z + .2, tam=.12); t.claro(HUESO); t.cam((0, -17, 4.8), (0, 0, 2.70), (0, -15.7, 4.4), (0, 0, 2.60), 53)


# ==================== SUEÑO
@toma('sueno', 1)
def _(t):
    """De 23:30 a 6:30: 7 horas (AASM y SRS, 2015)."""
    w = t.f[1]['s']; e_ = 1.12; C = cama((-.15, .5, 0), esc=e_); P = personaje('magnesio', (-.15, 1.35, .30), cara='duerme', sin_brazos=True, esc=1.08); re = lambda x: ((0, .05 * math.sin(2 * math.pi * x / 2.1), 0), (0, 0, 0), (1, 1 + .022 * math.sin(2 * math.pi * x / 2.1), 1)); t.anima(P, re)
    H = ['23:30', '00:30', '01:30', '02:30', '03:30', '04:30', '05:30', '06:30']; a = .55; b = w - .05; en = [0] + [a + (b - a) * i / 6 for i in range(7)]; r = reloj_vivo(t, (-1.62, -2.7, 0), H, en, giro=.18, esc=1.22); [t.ev.append((round(x, 3), 'tic', i / 7)) for i, x in enumerate(en[1:])]; [t.salta(r, x, .07) for x in en[1:]]
    N = letras('7', 3.9, (1.30, -2.6, 0), prof=1.0).parent; t.cae(N, w, 11, giro=.2, bot=.25, fuerza=1.2, sfx='golpe'); t.salta(C, w + .02, .08); t.salta(P, w + .02, .12)
    for k in range(5): q = G((1.0 + .1 * k, .9, 3.55)); texto3d('Z', .42 + .06 * (k % 3), mat('#ffffff', .4, emi=.4), (0, 0, 0), q, prof=.10, bisel=.012); s0 = .15 + k * .75; t.anima(q, lambda x, s0=s0: ((.55 * lim((x - s0) / 1.3) + .12 * math.sin(5 * (x - s0)), 0.75 * lim((x - s0) / 1.3), 0), (0, 0, -.25 * math.sin(4 * (x - s0))), (max(1e-4, min(1, (x - s0) / .2) * lim((s0 + 1.3 - x) / .3)) if 0 < x - s0 < 1.3 else 1e-4,) * 3))
    t.oscuro(1.15, c='#1d1e27', espejo=.5, glow=.4, foco=(0, 0, 1.8)); t.cam((0, -17, 5.6), (0, 0, 2.55), (0, -15.8, 5.1), (0, 0, 2.45), 53)


@toma('sueno', 2)
def _(t):
    """Siempre el mismo horario: 23:30 y 6:30."""
    e = t.f[0]['w'][-2]; a = reloj_pared((-1.60, .3, .25), 23, 30, r=1.42); b = reloj_pared((1.60, .3, .25), 6, 30, r=1.42); t.cae(a, .12, 11, giro=.25, sfx='madera', fuerza=1); t.cae(b, max(.5, e - .15), 11, giro=-.25, sfx='madera', fuerza=1); [t.salta(q, e + .35, .30, .06) for q in (a, b)]
    t.ancla('a', (-1.60, 0, 0)); t.ancla('b', (1.60, 0, 0)); t.claro(LIMA); t.cam((0, -17, 4.2), (0, 0, 2.45), (0, -15.8, 3.9), (0, 0, 2.35), 53)


# ==================== MONOHIDRATO
@toma('monohidrato', 1)
def _(t):
    """Ilustración: la mayor parte de los estudios sobre creatina se hizo con monohidrato (ISSN, 2017)."""
    w = t.f[1]['s']; e_ = 1.42
    for i, (x, n) in enumerate(((-1.52, 64), (1.55, 7))):
        g = G((x, 0, 0), nombre='pila'); papeles((0, 0, 0), n, giro=.08 * (-1) ** i, esc=e_, padre=g); al = n * .045 * e_ + .03; pr = .48
        t.anima(g, lambda x_, al=al, pr=pr, i=i: ((0, -al - .05 + (pr + .05) * suav((x_ - .06 - .16 * i) / .35) + (al - pr) * (sal3((x_ - w + .10) / .75) if i == 0 else suav((x_ - .06 - .16 * i) / .35)), 0), (0, 0, 0), (1, 1, 1))); t.ev.append((round(.2 + .16 * i, 3), 'papel', .9)); t.ancla(f'p{i}', (x, -1.6, 0)); [t.salta(g, z + .09 * i, .22) for z in (1.0, 1.6) if z + .7 < w]
        if i: t.salta(g, w + .62, .20)
    t.ev += [(w - .12, 'riser', .9, {'d': .78})] + [(round(w + .05 * k, 3), 'papel', .7) for k in range(12)] + [(w + .66, 'bien', .8)]; t.claro(HUESO); t.cam((0, -17, 5.6), (0, 0, 2.60), (0, -15.9, 5.1), (0, 0, 2.55), 53)


@toma('monohidrato', 2)
def _(t):
    """Producto real: que la etiqueta diga monohidrato."""
    e = t.f[0]['w'][3] if len(t.f[0]['w']) > 3 else .8; p = producto('creatina_star_300g', 3.85, (0, .3, .01)); t.cae(p, .12, 11, giro=.10, bot=.18, sfx='plastico', fuerza=1.1); l = lupa((.45, -2.2, 1.78), giro=0, incl=-.55, esc=.90); t.desde(l, .35, .65, (5.5, -1.5, 0), (0, 0, -.8)); t.anima(l, lambda x: ((-.45 * math.sin(2.1 * (x - 1)) * lim((x - 1) / .3), .20 * math.sin(3.3 * (x - 1)) * lim((x - 1) / .3), 0), (0, 0, 0), (1, 1, 1))); t.ev += [(.36, 'zas', .7), (e + .2, 'bien', .7)]
    t.oscuro(1.25); t.cam((0, -17, 3.4), (0, 0, 2.85), (0, -15.6, 3.1), (0, 0, 2.70), 53)


# ==================== CREATINA: CON QUÉ SE TOMA
@toma('creatina-con-que', 1)
def _(t):
    """Agua, jugo, leche o batido: da igual (ISSN, 2017)."""
    w = t.f[1]['s']; caja(6.2, 1.45, 2.4, mat('#141416', .5, coat=.15), (0, .725, 0), G((0, 2.3, 0)), bisel=.04); A1 = agua((-1.45, -1.0, 0), r=.80, h=2.55); t.salta(A1, w - .04, .35); t.anima(A1, lambda x: (lambda k: ((1.45 * k, 0, 0), (0, 0, 0), (1 + .10 * k,) * 3))(1 - suav((x - w + .12) / .34))); m = mat('#ffffff', .9, emi=.2)
    s = scoop((.80, -1.0, 3.62), '#ffffff', giro=.15, esc=.98, incl=.80); t.vive(s, .05, 2.4, giro=.03); t.mueve(s, w - .30, .36, (4.5, 3, 0), curva=ent3); chorro(t, (.10, -1.0, 3.72), (0, -1.0, 1.95), .05, w - .30, 200, .06, m, .08, abre=.16, cada=5)
    for i, (q, so) in enumerate(((vaso((-1.45, 2.1, 1.45), '#FFA51F', r=.80, h=2.55, emi=.35), 'vidrio'), (vaso((1.45, 2.1, 1.45), r=.80, h=2.55, emi=.40), 'vidrio'), (shaker((1.45, -1.0, 0), giro=.3, esc=.92), 'plastico'))): d = w + .10 + i * .17; t.cae(q, d, 11, giro=.2 * (-1) ** i, bot=.18, sfx=so, fuerza=.9); t.golpe(d, .7, 'golpe', False); t.ev.append((round(d + .03, 3), 'tic', (i + 1) / 4))
    t.claro(LIMA); t.cam((0, -17.0, 6.4), (0, 0, 2.75), (0, -16.4, 5.9), (0, 0, 2.72), 53)


@toma('creatina-con-que', 2)
def _(t):
    """Lo que cuenta es tomarla todos los días."""
    P = Actor(t, 'creatina', (-.55, .3, 0), giro=.12, cara='feliz', gesto='quieto', esc=1.30); g = shaker((0, 0, 0), giro=.3, esc=.62); P.pose(.05, .25, (.45, 2.05, .5, .75)); f = 5.2; z = t.f[0]['e'] - .25
    t.anima(P.hombros[1], lambda x: ((0, 0, 0), (0, 0, .26 * math.sin(2 * math.pi * f * x) * lim((x - .3) / .1) * lim((z - x) / .15)), (1, 1, 1))); P.agarra(g, 1, (0, -.75, .15), lambda x: (0, .3, -.22 * math.sin(2 * math.pi * f * x + .6) * lim((x - .3) / .1) * lim((z - x) / .15))); t.vive(P.g, .015, 2.6, giro=.012); P.parpadea(.55, 1.7); t.salta(P.g, z, .32, .05)
    [t.ev.append((round(.32 + i / f / 2, 3), 'plastico', .35)) for i in range(int((z - .4) * f * 2))]; t.ev.append((z + .08, 'bien', .9)); t.oscuro(1.2); t.cam((0, -17, 4.2), (.25, 0, 2.95), (0, -15.7, 3.9), (.25, 0, 2.80), 53)


# ==================== ¿ES UN ANABÓLICO?
@toma('creatina-anabolico', 1)
def _(t):
    """No es una hormona ni un anabólico (Antonio y col., JISSN 2021)."""
    w = t.f[1]['s']; pared_rueda(x=-2.55, alto=(1, 2, 3, 4)); p = (0, .1, 0); A1 = Actor(t, 'creatina', p, cara='susto', gesto='quieto', esc=1.30); B1 = Actor(t, 'creatina', p, cara='risa', gesto='brazos', esc=1.30); t.ver(A1.g, 0, w); t.ver(B1.g, w); A1.mira(.6, .15, -.10, 0); A1.mira(1.0, .2, .20, 0); A1.mira(1.5, .2, -.10, .02); t.salta(B1.g, w - .02, .62, .06)
    c = cartel((0, -1.70, .02), pinta(1400, 520, '#0B0B0C', [('ACUSADA', .36, .38, LIMA), ('DE SER UN ANABÓLICO', .76, .165, '#fff', 'Montserrat-900.ttf')]), 2.95, 1.10); t.cae(c, .16, 11, giro=.25, bot=.15, sfx='madera', fuerza=1); t.mueve(c, w, .45, (.30, .05, 1.3), (-1.42, .30, 0), curva=ent3); ha = halo(p, 0, 1.30, y=3.10); q = mat('#F5A800', .35, emi=1.1); [o.data.materials.__setitem__(0, q) for o in ha.children]; t.pop(ha, w + .22, sfx='bien', fuerza=.9); t.vive(ha, .05, .9)
    t.ev += [(.02, 'pop', .5), (w + .43, 'madera', .8)]; t.claro(HUESO); t.cam((0, -17, 4.2), (0, 0, 3.05), (0, -16.0, 3.9), (0, 0, 3.02), 53)


@toma('creatina-anabolico', 2)
def _(t):
    """Está en las carnes y los pescados, y tu cuerpo la fabrica."""
    w = t.f[0]['w']; pedestal((0, 1.3, 0), 2.2, .95, '#141416'); pedestal((0, -1.55, 0), 2.45, .28, '#141416'); b = bife((-.05, 1.3, .98), giro=.2, esc=1.55, cab=.42); f = pescado((-.15, -1.6, .62), 'salmon', 4.6, giro=.05); i, j = [next(k for k, q in enumerate(t.pal) if q.startswith(z)) for z in ('carne', 'pescado')]
    t.cae(b, max(.35, w[i] - .02), 11, giro=.2, bot=.16, aplasta=.16, sfx='carne', fuerza=1); t.cae(f, w[j] - .02, 11, giro=-.2, bot=.2, aplasta=.12, sfx='carne', fuerza=1); t.salta(b, w[j], .14); t.claro(LIMA); t.cam((0, -17, 6.2), (0, 0, 2.35), (0, -15.8, 5.6), (0, 0, 2.20), 53)


# ==================== CREATINA EN LA COMIDA
@toma('creatina-comida', 1)
def _(t):
    """Hasta 2 g de creatina cada 450 g de carne cruda (ISSN, 2017): 5 g son 1.125 g, o sea 5 bifes de 225 g."""
    a, b = .30, t.f[1]['s'] - .05; c = (b - a) / 4.5; e = 1.42; B = balanza_viva(t, (0, 0, 0), ['0 g', '225 g', '450 g', '675 g', '900 g', '1.125 g'], [0] + [a + i * c + .04 for i in range(5)], esc=e, w=3.7, plato_r=1.65); S = []
    for i in range(5): q = bife((.10 * math.sin(i * 2.3), .15 + .08 * math.cos(i * 1.9), .84 + i * .56), giro=2.6 + i * .55, esc=1.32); t.cae(q, a + i * c, 12, giro=.25 * (-1) ** i, bot=.12, aplasta=.22, sfx='carne', fuerza=1); [t.salta(z, a + i * c + .01, .06) for z in S]; S.append(q); t.ev.append((round(a + i * c + .04, 3), 'tic', i / 4))
    w = t.f[1]['s']; [t.salta(z, w + .02 * i, .30 + .05 * i, .03 * (-1) ** i) for i, z in enumerate(S)]; t.claro(LIMA); t.cam((0, -17, 6.8), (0, 0, 2.60), (0, -15.8, 6.2), (0, 0, 2.50), 53)


@toma('creatina-comida', 2)
def _(t):
    """5 g: una medida."""
    e = 1.42; balanza_viva(t, (0, 0, 0), ['0 g', '5 g'], [0, .24], esc=e, w=3.7, plato_r=1.65); s = scoop((-.45, .1, .84), '#ffffff', LIMA, giro=.42, esc=1.75); t.cae(s, .20, 12, giro=.2, bot=.24, sfx='plastico', fuerza=1.4); t.salta(s, t.f[0]['e'] - .12, .30, .04); m = mat('#ffffff', .9, emi=.2); salpica(t, lambda i: (-.45 + .6 * math.cos(i), .1, 2.4), 26, .20, .30, m, .05, (2.4, 3.6), sfx=None)
    t.oscuro(1.2, foco=(0, 0, 1.6)); t.cam((0, -16.6, 6.6), (0, 0, 2.55), (0, -15.4, 6.0), (0, 0, 2.45), 53)


# ==================== ¿SOLO PARA HOMBRES?
@toma('whey-hombres', 1)
def _(t):
    """El mismo nutriente para cualquiera: se le cae el bigote."""
    w = t.f[1]['s']; p = (0, .2, 0); P = Actor(t, 'proteina', p, cara='picaro', gesto='cintura', esc=1.30); t.cae(P.g, .08, 11, giro=.12, bot=.2, sfx='golpe', fuerza=1); b = bigote((0, 0, 0), padre=P.g, y=1.34, ancho=1.25); t.anima(b, lambda x: ((0, .02 * math.sin(30 * x) * lim((x - 1.0) / .1) * lim((w - x) / .1), 0), (0, 0, .10 * math.sin(26 * x) * lim((x - 1.0) / .1) * lim((w - x) / .1)), (1, 1, 1)))
    t.anima(b, lambda x: (lambda u: ((.25 * math.sin(6 * u) * math.exp(-5 * u), -min(.5 * 9 * u * u, 1.24), .75 * lim(u / .45)), (-1.35 * lim(u / .5), 0, .5 * math.sin(7 * u) * math.exp(-4.5 * u)), (1, 1, 1)))(max(x - w, 0))); t.ev += [(w, 'pop', .9), (w + .52, 'plastico', .5)]; P.mira(w + .15, .2, .04, -.12); P.mira(w + 1.0, .2, -.04, .12); P.parpadea(.7, w + .8); P.pose(w + .5, .25, 'encoge', sal3); t.salta(P.g, w + .5, .30)
    t.claro(LIMA); t.cam((0, -17, 4.2), (0, 0, 2.90), (0, -16.0, 3.9), (0, 0, 2.85), 53)


@toma('whey-hombres', 2)
def _(t):
    """Contribuye a aumentar y mantener la masa muscular (EFSA), seas quien seas."""
    caja(6.4, 1.55, 2.4, mat('#141416', .5, coat=.15), (0, .775, 0), G((0, 2.2, 0)), bisel=.04); L = [('magnesio', (-1.50, 2.1, 1.55), .16, 1.0), ('shaker', (1.50, 2.1, 1.55), -.16, .92), ('proteina', (0, -.9, 0), 0, .92)]; z = t.f[0]['e']
    for i, (q, p, g, e) in enumerate(L):
        P = Actor(t, q, p, giro=g, cara='feliz', gesto='quieto', esc=e); t.cae(P.g, .12 + i * .20, 11, giro=.15 * (-1) ** i, bot=.2, sfx='golpe', fuerza=.8); P.pose(.45 + i * .25, .20, 'fuerza', elas); P.parpadea(1.3 + .3 * i)
        [t.salta(P.g, 1.35 + i * .10 + k * .42, .20, .05 * (-1) ** k) for k in range(int(max(0, z - 1.4) / .42))]
    t.claro(HUESO); t.cam((0, -17, 5.0), (0, 0, 2.75), (0, -16.2, 4.6), (0, 0, 2.72), 53)


# ==================== PESCADO GRASO
@toma('pescado-graso', 1)
def _(t):
    """Caballa (grasa) o merluza (magra), USDA."""
    w = t.f[1]['s']; m = mat('#141416', .5, coat=.15)
    for z in (2.55, .35): caja(5.9, .16, 2.0, m, (0, z, 0), G((0, .25, 0)), bisel=.03)
    a = pescado((-.25, 0, 3.30), 'caballa', 4.7); b = pescado((-.25, 0, 1.10), 'merluza', 4.7); t.ancla('c', (1.0, -.75, 2.47)); t.ancla('m', (1.0, -.75, .27)); t.desde(a, .02, .40, (-8, 0, 0)); t.desde(b, .30, .40, (8, 0, 0)); t.ev += [(.04, 'zas', .8), (.32, 'zas', .8)]; [t.anima(q, lambda x, f=f: ((0, .03 * math.sin(5 * x + f), 0), (0, 0, .02 * math.sin(7 * x + f)), (1, 1, 1))) for q, f in ((a, 0), (b, 2))]
    t.mueve(b, w - .05, .45, (9, -1, 1.5), (0, 0, -.8), curva=ent3); t.salta(a, w, .35, .06); C = [capsula_gel((0, 0, 0), giro=i, esc=.95) for i in range(12)]; t.lluvia(C, [w + .10 + i * .055 for i in range(12)], lambda i: (1.9 * math.sin(i * 2.2), -1.3 + .5 * math.cos(i * 1.7), 9.8), forma='HULL', giro=8, vel=8, corral=(-2.6, 2.6, -3.2, -.3), sfx='plastico', fuerza=.4, pica=.35)
    t.ev.append((w, 'bien', .8)); t.claro(HUESO); t.cam((0, -17, 4.4), (0, 0, 2.62), (0, -16.4, 4.1), (0, 0, 2.60), 53)


@toma('pescado-graso', 2)
def _(t):
    """Los grasos son los que traen omega 3 (EPA y DHA)."""
    f = pescado((-.25, .3, 2.05), 'salmon', 5.3, incl=.05); t.desde(f, .02, .40, (-8, .5, 0)); t.anima(f, lambda x: ((0, .07 * math.sin(4.2 * x), 0), (0, 0, .04 * math.sin(5.6 * x)), (1, 1, 1))); C = [capsula_gel((0, 0, 0), giro=i, esc=1.05) for i in range(26)]; a, z = .45, t.f[0]['e'] - .1
    t.lluvia(C, [a + (z - a) * i / 26 for i in range(26)], lambda i: (2.1 * math.sin(i * 2.2), -1.5 + .7 * math.cos(i * 1.7), 9.8), forma='HULL', giro=8, vel=8, corral=(-2.7, 2.7, -3.3, -.4), sfx='plastico', fuerza=.4, pica=.35); t.ev.append((.04, 'zas', .8)); t.oscuro(1.25, contra='#ffd58a'); t.cam((0, -17, 5.0), (0, 0, 2.70), (0, -15.8, 4.6), (0, 0, 2.55), 53)


# ==================== MAGNESIO
@toma('magnesio-para-que', 1)
def _(t):
    """Contribuye al funcionamiento normal de los músculos (EFSA)."""
    w = t.f[1]['s']; p = (-.80, .2, 0); A1 = Actor(t, 'magnesio', p, cara='grito', gesto=(.62, .62, .12, .12), esc=1.30); B1 = Actor(t, 'magnesio', p, cara='feliz', gesto='quieto', esc=1.30); t.ver(A1.g, 0, w); t.ver(B1.g, w); ti = lambda x: .06 * math.sin(41 * x) * lim((x - .35) / .2) * lim((w - x) / .1)
    # la pesa no se mueve del piso hasta la respuesta: después sube con una mano
    m = mancuerna((0, 0, 0), esc=1.12); g = G((-.80, -1.25, 0)); m.parent = g; m.location = (0, 0, 0); t.anima(g, lambda x: ((0, .55 * max(0, ti(x)), 0), (0, 0, ti(x)), (1, 1, 1))); t.ver(g, 0, w); t.anima(A1.g, lambda x: ((0, 0, 0), (0, 0, .35 * ti(x)), (1, 1 - .06 * lim((x - .3) / .3) * lim((w - x) / .1), 1)))
    n = mancuerna((0, 0, 0), esc=.92); t.ver(n, w); f = 1.45; z = t.f[1]['e']; k = lambda x: .5 - .5 * math.cos(2 * math.pi * f * max(0, x - w - .30)); B1.pose(w - .02, .20, (.95, 2.30, -1.7, .30), sal3); t.anima(B1.hombros[1], lambda x: ((0, 0, 0), (0, 0, -.55 * k(x)), (1, 1, 1))); B1.agarra(n, 1, (0, -.46, .06), lambda x: (0, -.25, .10 * math.sin(9 * x))); B1.parpadea(w + .6, w + 1.9); t.salta(B1.g, w + .02, .30, .04); A1.parpadea(.8)
    t.ev += [(.02, 'metal', .7), (w - .06, 'zas', .9), (w + .16, 'bien', .9)] + [(round(w + .30 + (i + .5) / f, 3), 'metal', .35) for i in range(int((t.dur - w - .5) * f))]; t.claro(LIMA); t.cam((0, -17, 4.4), (0, 0, 2.80), (0, -16.0, 4.1), (0, 0, 2.75), 53)


@toma('magnesio-para-que', 2)
def _(t):
    """Semillas de zapallo 156 mg, almendras 80 mg, porotos negros 60 mg (NIH)."""
    w = t.f[0]['w']; r_, h_, al = 1.00, .76, .66; I = [next(k for k, q in enumerate(t.pal) if q.startswith(z)) for z in ('semilla', 'almendra', 'poroto')]
    for i, (y, f) in enumerate(zip((2.45, 0, -2.45), (lambda p: granos(p, r_ * .85, al + .02, 380, ('#8FA85A', '#7C9648', '#A2B96C'), (.62, .30, 1.25), .13, '#6E8440'), lambda p: almendras(p, r_ * .84, al, 52), lambda p: granos(p, r_ * .84, al + .02, 210, ('#1D1719', '#2A2123', '#141012'), (.62, .52, 1.05), .17, '#171214', rug=.22)))): b = bowl((-1.25, y, 0), r_, h_, '#141416' if i < 2 else '#ffffff'); c = f((-1.25, y, 0)); d = .06 if i == 0 else w[I[i]] - .04; [t.cae(q, d, 13, giro=.1, bot=.14, sfx=s, fuerza=.9) for q, s in ((b, 'madera'), (c, 'grano'))]; t.ancla(f'm{i}', (1.30, y, .55)); t.ev.append((round(d + .03, 3), 'tic', i / 3))
    t.claro(HUESO); t.cam((0, -11.4, 13.6), (0, 1.35, 0), (0, -10.9, 13.0), (0, 1.30, 0), 53)


# ==================== BANANA
@toma('banana-carbos', 1)
def _(t):
    """Una mediana (118 g sin cáscara): 27 g de carbohidratos (USDA). Un cubo = 1 g."""
    w = t.f[1]['s']; b = apoya(banana((0, .1, 1), giro=.06, incl=-.08, esc=1.36)); t.cae(b, .05, 11, giro=.35, bot=.18, sfx='carne', fuerza=1); t.salta(b, 1.15, .28, .08); m = [mat(LIMA, .36, coat=.3), mat('#B4DE2C', .36, coat=.3)]; C = [G((0, 0, 0)) for _ in range(27)]; [caja(.44, .44, .44, m[i % 2], (0, .22, 0), g, bisel=.05, seg=4) for i, g in enumerate(C)]; a, z = w - .16, w + .74; en = [a + (z - a) * (i / 26) ** .9 for i in range(27)]
    t.lluvia(C, en, lambda i: (1.75 * math.sin(i * 2.4), -1.55 + .45 * math.cos(i * 1.7), 9.6), quietos=[b], giro=7, vel=8, corral=(-2.55, 2.55, -2.9, 1.2), pica=.2, sfx='madera', fuerza=.35); N = t.cuenta([f'{k} g' for k in range(1, 28)], [e + .20 for e in en], pos=(0, 2.0, 2.45), tam=3.0, ancho=4.2, color=LIMA); t.salta(N[-1], en[-1] + .24, .40); t.ev.append((en[-1] + .30, 'bien', .8))
    t.oscuro(1.2, foco=(0, 0, 1.6), contra='#fff6c0'); t.cam((0, -17, 5.6), (0, 0, 2.55), (0, -16.0, 5.1), (0, 0, 2.50), 53)


@toma('banana-carbos', 2)
def _(t):
    """Chica 101 g → 23 g · mediana 118 g → 27 g · grande 136 g → 31 g (USDA). A escala."""
    w = t.f[0]['w']; z0 = .30
    for i, (g_, z, d) in enumerate(((101, 3.45, .10), (118, 1.85, .50), (136, .20, .92))):
        e = (g_ / 118) ** (1 / 3) * 1.14; b = banana((-.92, 0, z + .32), incl=-.03, giro=.05, esc=e); t.desde(b, d - .12, .38, (-7, 0, 0), (0, 0, .5)); t.ev += [(d - .10, 'zas', .6), (round(d + .22, 3), 'tic', i / 3)]; t.anima(b, lambda x, i=i: ((0, .04 * math.sin(3 * x + i), 0), (0, 0, 0), (1, 1, 1))); t.ancla(f'b{i}', (2.05, 0, z + .25))
        if i != 1: t.salta(b, w[3 if i == 0 else -1] if len(w) > 5 else d + 1, .22, .05)
    t.claro(LIMA); t.cam((0, -17, 4.0), (0, 0, 2.85), (0, -16.2, 3.8), (0, 0, 2.80), 53)


# ==================== PAPA O BATATA
@toma('papa-batata', 1)
def _(t):
    """Hervidas y sin cáscara, cada 100 g: papa 86 kcal, batata 76 kcal (USDA)."""
    w = t.f[1]['s']; ring((0, .4, .75), w=6.3); GES['guardia'] = (1.05, .75, 1.25, 1.75); GES['guardia2'] = (.75, 1.05, 1.75, 1.25); P = []
    for f, x, c1, c2, ge, gu, gi, s in ((_papa, -1.28, 'enojo', 'susto', 'guardia', '#C1272D', .18, 1), (_batata, 1.34, 'picaro', 'susto', 'guardia2', '#1E6FB8', -.18, -1)):
        a = f((x, 0, .75), 1.22, c1, 'der' if s > 0 else 'izq', ge, gu, gi); b = f((x, 0, .75), 1.22, c2, 'cam', 'encoge', gu, gi * .5); t.ver(a, 0, w); t.ver(b, w); t.desde(a, 0, .35, (-s * 5, 0, 0)); [t.salta(a, .40 + k * .34 + (.17 if s < 0 else 0), .16, .08 * s) for k in range(int((w - .7) / .34))]; t.salta(b, w - .02, .34); t.ancla('p' if s > 0 else 'b', (x, -.2, 3.75 if s > 0 else 4.0))
    [t.ev.append((round(.42 + k * .17, 3), 'carne', .35)) for k in range(int((w - .7) / .17))]; t.ev += [(.03, 'zas', .7), (w - .02, 'candado', .6)]; t.claro(LIMA); t.cam((0, -17, 4.8), (0, 0, 2.95), (0, -15.9, 4.5), (0, 0, 2.80), 53)


@toma('papa-batata', 2)
def _(t):
    """100 g de papa: hervida ≈ 86 kcal, frita ≈ 312 kcal (USDA)."""
    w = t.f[0]['w']; i = next(k for k, q in enumerate(t.pal) if q.startswith('frita')); a = [plato((-1.62, .3, 0), 1.50, '#d9d9d6'), papa((-2.02, .45, .12), 1.75, .3, '#F1D98A', asada=False), papa((-1.10, -.10, .12), 1.45, 1.6, '#EED27C', asada=False)]
    for k, q in enumerate(a): t.cae(q, .10 + .10 * k, 11, giro=.1, bot=.16, sfx=('vidrio', 'carne', 'carne')[k], fuerza=.8)
    f = fritas((1.52, -.1, 0), giro=-.12, esc=1.06, color='#F4F4F1', n=34); t.cae(f, w[i] - .04, 11, giro=.25, bot=.2, sfx='papel', fuerza=1.2); t.golpe(w[i] - .04, .9, 'golpe'); t.salta(f, w[i] + .55, .25, .05); t.ancla('h', (-1.62, -1.4, 0)); t.ancla('f', (1.52, -1.4, 0)); t.oscuro(1.25, contra='#fff0c8'); t.cam((0, -17, 5.8), (0, 0, 2.45), (0, -15.8, 5.3), (0, 0, 2.30), 53)


# ==================== 25 GRAMOS DE PROTEÍNA EN HUEVOS
@toma('proteina-25', 1)
def _(t):
    """Un huevo grande tiene 6,3 g de proteína: con cuatro son 25 g (USDA)."""
    h = huevera((-.95, -.7, 0), (2, 2)); h.scale = (1.42,) * 3; t.cae(h, .02, 11, bot=.12, sfx='papel', fuerza=.8); a, b = .42, t.f[1]['s'] - .14; en = [a + (b - a) * i / 3 for i in range(4)]; H = []
    for i, ((x, y), c) in enumerate(zip(((-1, 1), (1, 1), (-1, -1), (1, -1)), ('#D79B6B', '#EAC7A6', '#CF8F5E', '#E0AE83'))): q = huevo((-.95 + x * .725, -.7 + y * .725, 1.06), c, giro=i, esc=1.42); t.cae(q, en[i], 12, giro=.2 * (-1) ** i, bot=.10, aplasta=.05, sfx='huevo', fuerza=.9); H.append(q)
    N = t.cuenta(['0 g', '6 g', '12 g', '19 g', '25 g'], [.12] + [e + .05 for e in en], pos=(.75, 1.9, 2.35), tam=3.1, ancho=4.0); w = t.f[1]['s']; [t.salta(q, w + .03 * i, .30, .05 * (-1) ** i) for i, q in enumerate(H)]; t.salta(N[-1], w, .45); t.ev.append((w + .02, 'bien', .8)); t.claro(LIMA); t.cam((0, -17, 6.6), (0, 0, 2.55), (0, -15.8, 6.0), (0, 0, 2.45), 53)


@toma('proteina-25', 2)
def _(t):
    """80 g de pechuga cocida también son 25 g de proteína (USDA)."""
    e = 1.42; d = max(.25, t.f[0]['w'][2] - .1); balanza_viva(t, (0, 0, 0), ['0 g', '80 g'], [0, d + .04], esc=e, w=3.7, plato_r=1.65); p = pechuga((-.22, .05, .88), giro=.4, esc=1.78); t.cae(p, d, 12, giro=.25, bot=.18, aplasta=.18, sfx='carne', fuerza=1.3); t.salta(p, t.f[0]['e'] - .10, .30, .05); v = hojas((.95, -.75, .86), 8, .85); t.cae(v, d + .10, 11, giro=.3, bot=.1, sfx='papel', fuerza=.4)
    t.oscuro(1.25, foco=(0, 0, 1.6), contra='#fff6e6'); t.cam((0, -15.8, 8.6), (0, 0, 2.35), (0, -14.8, 8.0), (0, 0, 2.25), 53)


# ==================== CUÁNTOS SCOOPS TRAE UN POTE
@toma('scoops-2lb', 1)
def _(t):
    """907 g de a 30 g: unas 30 medidas. Caen las 30."""
    p = producto('whey_star_2lb_vainilla', 3.9, (-1.15, .9, 0)); t.cae(p, .03, 11, giro=.08, bot=.12, aplasta=.05, sfx='papel', fuerza=1.3); C = [scoop((0, 0, 0), None, giro=0, esc=.74, detalle=False) for _ in range(30)]; a, b = .62, t.f[1]['s'] - .22; en = [a + (b - a) * (i / 29) ** .95 for i in range(30)]
    t.lluvia(C, en, lambda i: (.35 + 1.75 * math.sin(i * 2.4), -1.7 + .75 * math.cos(i * 1.7), 9.8), forma='HULL', quietos=[p], giro=7, vel=7, corral=(-2.75, 2.75, -3.5, .3), pica=.2, sfx='plastico', fuerza=.30); w = t.f[1]['s']; N = t.cuenta(range(1, 31), [e + .22 for e in en], pos=(1.62, 1.6, 2.55), tam=3.2, ancho=2.45); t.salta(N[-1], w, .5); t.salta(p, w, .32, .05); t.ev.append((w + .02, 'bien', .8))
    t.claro(HUESO); t.cam((0, -17, 6.0), (0, 0, 2.55), (0, -15.9, 5.4), (0, 0, 2.45), 53)


@toma('scoops-2lb', 2)
def _(t):
    """2 libras son 907 g."""
    e = 1.42; balanza_viva(t, (0, 0, 0), ['0 g', '907 g'], [0, .28], esc=e, w=3.7, plato_r=1.65); p = producto('whey_star_2lb_vainilla', 3.1, (0, .15, .86)); t.cae(p, .22, 12, giro=.08, bot=.12, aplasta=.06, sfx='papel', fuerza=1.4); t.golpe(.22, .8, 'golpe', False); t.salta(p, t.f[0]['e'] - .10, .28, .04)
    t.oscuro(1.2, foco=(0, 0, 1.8)); t.cam((0, -17, 6.0), (0, 0, 2.75), (0, -15.9, 5.5), (0, 0, 2.65), 53)


# ==================== FIBRA POR DÍA
@toma('fibra-dia', 1)
def _(t):
    """25 g por día (EFSA, 2010). Una espiga = 1 g. El número aparece recién con la respuesta: así la tapa no muestra una cuenta por la mitad."""
    a, b = .20, t.f[1]['s'] - .12; en = [-1] * 6 + [a + (b - a) * (i / 18) ** .95 for i in range(19)]; O = sorted(((i, j) for j in range(5) for i in range(5)), key=lambda q: (q[1] % 2, (q[0] * 3 + q[1] * 2) % 5, q[1]))
    for k, (i, j) in enumerate(O): x = (i - 2) * 1.02 + (.25 if j % 2 else -.25); q = espiga((x, 1.7 - j * .95, 0), giro=k, esc=.70, incl=.07 * math.sin(k * 2.1)); t.pop(q, en[k], .34, sfx='grano' if en[k] >= 0 else None, fuerza=.35); t.vive(q, .0, 1.6, fase=k, giro=.025); t.salta(q, t.f[1]['s'] + .012 * k, .30, .03 * (-1) ** k)
    N = t.cuenta(['25 g'], [t.f[1]['s']], pos=(0, 3.4, 4.12), tam=2.1, ancho=3.4, color=LIMA); t.salta(N[-1], t.f[1]['s'], .35); t.ev.append((t.f[1]['s'] + .02, 'bien', .8)); t.oscuro(1.3, foco=(0, 0, 2), contra='#fff0c8'); t.cam((0, -17, 6.2), (0, 0, 3.30), (0, -16.4, 5.7), (0, 0, 3.28), 53)


@toma('fibra-dia', 2)
def _(t):
    """Manzana con cáscara 4,4 g, 200 g de lentejas cocidas 16 g, rodaja de pan integral 2 g (USDA)."""
    w = t.f[0]['w']; I = [next(k for k, q in enumerate(t.pal) if q.startswith(z)) for z in ('fruta', 'legumbre', 'integral')]; Y = (2.55, 0, -2.45); m = apoya(manzana((-1.25, Y[0], 0), giro=.3, esc=.98)); b = bowl((-1.25, Y[1], 0), 1.06, .78); l = lentejas((-1.25, Y[1], 0), .99, .66, 820); p = apoya(pan((-1.25, Y[2] - .35, 0), 'integral', giro=.10, esc=.84, cab=-.95)); d = [.06] + [w[i] - .05 for i in I[1:]]
    for q, e, so in ((m, d[0], 'golpe'), (b, d[1], 'madera'), (l, d[1], 'grano'), (p, d[2], 'papel')): t.cae(q, e, 13, giro=.12, bot=.16, sfx=so, fuerza=1)
    for k, y in enumerate(Y): t.ancla(f'f{k}', (1.30, y, .45)); t.ev.append((round(d[k] + .03, 3), 'tic', k / 3))
    t.claro(HUESO); t.cam((0, -11.4, 13.6), (0, 1.35, 0), (0, -10.9, 13.0), (0, 1.30, 0), 53)


# ==================== PAN INTEGRAL
@toma('pan-integral', 1)
def _(t):
    """Blanco 265 kcal, integral 250 kcal cada 100 g (USDA). Las columnas están a escala."""
    w = t.f[1]['s']; k = lambda x: 1 - (1 - .24) * (1 - suav((x - .35) / (w - .55))); m = mat(NEGRO, .36, coat=.3)
    for x, h, tp, c1, c2, mi, gi, s in ((-1.48, 1.855, 'blanco', 'desprecio', 'susto', 'der', .15, -1), (1.48, 1.75, 'integral', 'orgullo', 'susto', 'izq', -.15, 1)):
        c = G((x, 0, 0)); caja(2.15, h, 1.5, m, (0, h / 2, 0), c, bisel=.05); t.anima(c, lambda x: ((0, 0, 0), (0, 0, 0), (1, k(x), 1)))
        for cara, a, b in ((c1, 0, w), (c2, w, 1e9)): q = _pan((x, 0, h), tp, .92, cara, mi if a == 0 else 'cam', 'cintura' if a == 0 else 'encoge', gi); t.ver(q, a, b); t.anima(q, lambda x, h=h: ((0, h * (k(x) - 1), 0), (0, 0, .03 * math.sin(6 * x + s)), (1, 1, 1))); t.salta(q, w - .02, .34)
        t.ancla('b' if s < 0 else 'i', (x, -.78, h / 2))
    t.ev += [(.35 + i * .20, 'tic', i / 9) for i in range(int((w - .6) / .20))] + [(w - .02, 'candado', .7)]; t.claro(LIMA); t.cam((0, -17, 5.0), (0, 0, 2.62), (0, -16.2, 4.6), (0, 0, 2.58), 53)


@toma('pan-integral', 2)
def _(t):
    """Fibra cada 100 g: blanco 2,4 g, integral 6 g (USDA). Una espiga = 1 g."""
    z = t.f[0]['e']; L = [(-2.45, 0, 1), (-1.93, .2, 1), (-1.45, 0, .62)] + [(.02 + i * .50, (i % 2) * .30, 1) for i in range(6)]
    for i, (x, y, p) in enumerate(L): e = .10 + i * .11 if i < 3 else .62 + (i - 3) * .15; q = espiga((x, y, 0), giro=.3 * math.sin(i * 2), esc=.80, parte=p, incl=.04 * math.sin(i * 2)); t.cae(q, e, 11, giro=.15, bot=.10, sfx='madera', fuerza=.55); t.salta(q, z - .1 + .02 * i, .25, .04) if i > 2 else None; t.ev.append((round(e + .02, 3), 'tic', i / 9))
    t.ancla('b', (-1.95, -1.0, 0)); t.ancla('i', (1.27, -1.0, 0)); t.oscuro(1.3, foco=(0, 0, 1.8), contra='#fff0c8'); t.cam((0, -17, 5.2), (0, 0, 2.45), (0, -15.9, 4.7), (0, 0, 2.35), 53)


# ==================== LA PIEL DEL POLLO
@toma('piel-pollo', 1)
def _(t):
    """Pechuga asada: 165 kcal sin piel, 197 con piel, cada 100 g (USDA)."""
    w = t.f[1]['s']; a = plato((0, -.4, 0), 2.45, oval=1.12); P = [pollo_asado((-.05, -.1, .10), giro=.42, esc=1.02, piel=k) for k in (True, False)]; [t.cae(q, .04, 11, giro=.12, bot=.16, sfx=s, fuerza=1) for q, s in ((a, 'vidrio'), (P[0], 'carne'))]; n = [t.anima(q, lambda x: ((0, .9 * math.sin(math.pi * lim((x - w + .28) / .56)), 0), (0, 2 * math.pi * suav((x - w + .28) / .56), 0), (1, 1, 1))) for q in P]; t.ver(P[0], 0, w); t.ver(P[1], w); t.salta(P[0], 1.0, .22, .06)
    N = letras('+32', 3.4, (0, 2.6, 2.62), prof=.9, color=NEGRO).parent; t.cae(N, w + .08, 11, giro=.12, bot=.2, fuerza=1.1, sfx='golpe'); t.ev += [(w - .20, 'zas', .8), (w + .26, 'carne', .8), (w + .34, 'bien', .6)]; t.claro(LIMA); t.cam((0, -17, 5.8), (0, 0, 2.65), (0, -16.2, 5.4), (0, 0, 2.62), 53)


@toma('piel-pollo', 2)
def _(t):
    """Grasa cada 100 g: 3,6 g sin piel, 7,8 g con piel (USDA). Los cubos están a escala."""
    w = t.f[0]['w']; k = 1.06
    for x, g, d, n in ((-1.58, 3.6, .14, 's'), (1.32, 7.8, max(.7, w[-1] - .12), 'c')): pe = pedestal((x, 0, 0), 1.30, .50, '#141416'); q = manteca((x, 0, .52), (g / .91) ** (1 / 3) * k, giro=.5); t.cae(q, d, 12, giro=.2, bot=.20, aplasta=.16, sfx='golpe', fuerza=1.1); t.ancla(n, (x, -1.32, 0)); t.ev.append((round(d + .03, 3), 'tic', .3 if n == 's' else .8))
    t.claro(HUESO); t.cam((0, -17, 5.4), (0, 0, 2.30), (0, -15.8, 5.0), (0, 0, 2.20), 53)


# ==================== MÚSCULO Y GRASA
@toma('musculo-grasa', 1)
def _(t):
    """Un kilo es un kilo: la balanza termina derecha."""
    w = t.f[1]['s']; d1, d2 = .10, .95; ang = lambda x: (-.17 * suav((x - d1) / .16) * (1 - suav((x - d2) / .20)) + .13 * math.sin(4.6 * (x - d2)) * math.exp(-.55 * (x - d2)) * lim((x - d2) / .2)) * (1 - suav((x - w + .15) / .30))
    g, a, b, mov = balanza_dos(t, (0, .3, 0), ang); A1 = bloque(a, '1 KG', mat_musculo(), 1.18, giro=.1); B1 = bloque(b, '1 KG', mat_grasa(), 1.246, giro=-.1, tinta=NEGRO); t.anima(A1, mov[-1]); t.anima(B1, mov[1]); t.cae(A1, d1, 11, bot=.10, aplasta=.10, sfx='carne', fuerza=1.2); t.cae(B1, d2, 11, bot=.10, aplasta=.10, sfx='carne', fuerza=1.2)
    t.ev += [(d1 + .04, 'metal', .8), (d2 + .04, 'metal', .8), (w, 'bien', .9)]; t.oscuro(1.25, foco=(0, 0, 2.2)); t.cam((0, -17, 4.6), (0, 0, 2.70), (0, -15.9, 4.3), (0, 0, 2.62), 53)


@toma('musculo-grasa', 2)
def _(t):
    """1 kg ocupa 943 ml de músculo o 1.111 ml de grasa (1,06 y 0,9 g/ml). Los cubos están a escala."""
    k = 1.20; z = t.f[0]['e']; A1 = bloque((-1.48, 0, 0), '', mat_musculo(), 1.962 * k); B1 = bloque((1.48, 0, 0), '', mat_grasa(), 2.071 * k, tinta=NEGRO); t.cae(A1, .10, 12, giro=.15, bot=.14, aplasta=.14, sfx='carne', fuerza=1.3); t.cae(B1, .55, 12, giro=-.15, bot=.18, aplasta=.18, sfx='carne', fuerza=1.3); t.salta(A1, z - .1, .30, .05); t.ancla('m', (-1.48, -1.3, 0)); t.ancla('g', (1.48, -1.3, 0))
    t.claro(HUESO); t.cam((0, -17, 5.0), (0, 0, 2.35), (0, -16.0, 4.6), (0, 0, 2.28), 53)


# ==================== BEBIDAS VEGETALES
VEG = (('SOJA', '#6FA32E', 3), ('COCO', '#2A8FA8', .25), ('AVENA', '#C98A2B', 1), ('ARROZ', '#7A5BB0', .3))
@toma('bebida-vegetal', 1)
def _(t):
    """La de soja es la vegetal con más proteína (USDA)."""
    w = t.f[1]['s']; P = ((-1.42, -.9, 0), (1.42, -.9, 0), (-1.42, 1.9, 1.35), (1.42, 1.9, 1.35)); caja(6.0, 1.33, 2.2, mat('#141416', .5, coat=.15), (0, .665, 0), G((0, 2.0, 0)), bisel=.04)
    for i, ((tx, c, n), p) in enumerate(zip([VEG[k] for k in (1, 0, 2, 3)], P)):
        q = carton(p, tx, c, giro=-.10 * (1 if p[0] > 0 else -1), esc=.74); t.cae(q, .02 + i * .10, 11, giro=.12 * (-1) ** i, bot=.12, aplasta=.05, sfx='papel', fuerza=.7); t.salta(q, 1.0 + i * .22, .30, .06 * (-1) ** i)
        if tx == 'SOJA': t.mueve(q, w - .06, .34, (-1.42, .05, 1.2), (0, .10, 0), 1.42, elas)
        else: t.mueve(q, w - .06, .30, (-6 if p[0] < 0 else 6, .3, 0), (0, 0, .7 if p[0] < 0 else -.7), curva=ent3)
    t.ev += [(w - .05, 'zas', 1), (w + .10, 'bien', .9)]; t.claro(HUESO); t.cam((0, -17, 5.2), (0, 0, 2.75), (0, -16.2, 4.8), (0, 0, 2.70), 53)


@toma('bebida-vegetal', 2)
def _(t):
    """Proteína cada 100 ml: soja ≈ 3 g; coco, avena y arroz, 1 g o menos (USDA). Un bloque = 1 g."""
    la, ga = .60, .05; m = mat(LIMA, .36, coat=.3); z = t.f[0]['e']
    for i, (tx, c, n) in enumerate(VEG):
        x = (i - 1.5) * 1.42; g = G((x, 0, 0)); y = 0; r = n
        while r > .01: h = la * min(1, r); caja(1.10, h, 1.10, m, (0, y + h / 2, 0), g, bisel=min(.05, h * .3), seg=5); y += h + ga; r -= 1
        q = carton((x, 0, y), tx, c, giro=(1.5 - i) * .06, esc=.50); d = .10 + i * .10
        for o in (g, q): escalones(t, o, max(1, round(n)), d, .16, (la + ga) if n >= 1 else y); t.salta(o, z - .1, .28, .04) if i == 0 else None
        t.ancla(f'v{i}', (x, -.7, 0))
    t.oscuro(1.3, foco=(0, 0, 1.6)); t.cam((0, -17, 5.0), (0, 0, 2.45), (0, -16.0, 4.6), (0, 0, 2.38), 53)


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


CIERRES = {'creatina': ('creatina', NEGRO, LIMA, 1), 'pre': ('pre', NEGRO, LIMA, -1), 'proteina': ('proteina', LIMA, HUESO, -1), 'shaker': ('shaker', LIMA, NEGRO, 1), 'magnesio': ('magnesio', HUESO, LIMA, 1),
           'creatina-hueso': ('creatina', HUESO, LIMA, 1), 'pre-hueso': ('pre', HUESO, LIMA, -1), 'proteina-negro': ('proteina', NEGRO, HUESO, -1), 'shaker-hueso': ('shaker', HUESO, NEGRO, 1), 'magnesio-negro': ('magnesio', NEGRO, LIMA, 1)}   # personaje, fondo, color del avión (= el fondo con el que arranca el tema), lado
for _q in CIERRES: toma('cierre-' + _q, 1)(lambda t, q=_q: _cierre(t, *CIERRES[q]))
