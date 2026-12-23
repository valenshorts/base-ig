"""Los personajes de la serie (los mismos de videos/serie/motor/main.js: medidas, colores y caras) hechos para foto fija en Blender."""
import math, os
from PIL import Image, ImageDraw, ImageFont
from base3d import *

FICHA = {
    'creatina': dict(tipo='pote', nombre='CREATINA', sub='MONOHIDRATO · 300 G', color='#1b1b1e', tapa='#C6F432', tapa2='#B4DE2C', fondo='#C6F432', tinta='#17171a', parpado='#33333a', ceja='#C6F432', boca='#f4f4f1', contenido='#f4f4f1', brazo='#17171a'),
    'proteina': dict(tipo='pote', nombre='PROTEÍNA', sub='WHEY · 2 LB', color='#f4f4f1', tapa='#17171a', tapa2='#26262b', fondo='#17171a', tinta='#C6F432', parpado='#b9b9b2', ceja='#17171a', boca='#17171a', contenido='#f0dfb8', brazo='#17171a'),
    'magnesio': dict(tipo='frasco', nombre='MAGNESIO', sub='60 CÁPSULAS', color='#6d45a8', tapa='#f6f5f0', tapa2='#e9e8e2', fondo='#C6F432', tinta='#17171a', parpado='#5a3a86', ceja='#C6F432', boca='#f4f4f1', brazo='#17171a'),
    'pre': dict(tipo='pote', nombre='PRE', sub='ENTRENO', color='#c1272d', tapa='#17171a', tapa2='#26262b', fondo='#17171a', tinta='#ffffff', parpado='#8d1a20', ceja='#17171a', boca='#f4f4f1', contenido='#ff8a3d', brazo='#17171a'),
    'shaker': dict(tipo='shaker', nombre='', color='#9fb0bb', parpado='#6d7a84', ceja='#C6F432', boca='#f4f4f1', brazo='#17171a'),
}
# cara: (apertura del ojo, inclinación de cejas, asimetría, boca)
CARA = dict(harto=(.45, -.1, 0, 't'), enojo=(.5, -.34, 0, 't'), desprecio=(.46, -.12, .5, 't'), feliz=(.99, .2, 0, 'f'), susto=(1.15, .4, 0, 'o'), triste=(.42, .34, 0, 't'),
            orgullo=(.6, .12, 0, 'f'), picaro=(.5, -.1, .5, 'f'), serio=(.62, -.05, 0, 't'), asco=(.4, -.25, .4, 't'), dormido=(.0, .1, 0, 't'), grito=(1.1, -.3, 0, 'O'), risa=(.99, .25, 0, 'R'))
# gesto: (hombro izq, hombro der, codo izq, codo der) desde el punto de vista de quien mira
GES = dict(quieto=(.25, .25, .35, .35), senala=(.25, 1.8, .35, .5), senala_izq=(1.8, .25, .5, .35), brazos=(2.2, 2.2, .5, .5), encoge=(1.0, 1.0, 1.3, 1.3), cintura=(.95, .95, -1.7, -1.7),
           saluda=(.25, 2.5, .35, .4), stop=(1.5, 1.5, 1.0, 1.0), abraza=(1.35, 1.35, .25, .25), pulgar=(.25, 1.15, .35, 1.5), cruzado=(.55, .55, -1.2, -1.2))
MIRA = dict(cam=(0, 0), der=(.13, 0), izq=(-.13, 0), arriba=(0, .12), abajo=(0, -.1), der_abajo=(.1, -.08), izq_abajo=(-.1, -.08), der_arriba=(.1, .1), izq_arriba=(-.1, .1))


def etiqueta(c, r, h, sal):
    W = 3072; H = round(W * h / (2 * math.pi * r)); im = Image.new('RGB', (W, H), c['fondo']); d = ImageDraw.Draw(im); s = 200
    F = lambda n, t: ImageFont.truetype(os.path.join(FUENTES, n), t)
    while d.textlength(c['nombre'], font=F('ArchivoBlack.ttf', s)) > W * .40: s -= 4
    d.text((W / 2, H * (.42 if c.get('sub') else .52)), c['nombre'], font=F('ArchivoBlack.ttf', s), fill=c['tinta'], anchor='mm')
    if c.get('sub'): d.text((W / 2, H * .79), c['sub'], font=F('Montserrat-900.ttf', 69), fill=c['tinta'], anchor='mm')
    im.save(sal); return sal


def personaje(quien, pos=(0, 0, 0), giro=0, esc=1, cara='harto', gesto='quieto', mira='cam', tapa=0, polvo=False, padre=None, cabeceo=0, sin_brazos=False, incl=0, ficha=None):
    """pos en coordenadas de Blender (x, profundidad, altura). giro en radianes (positivo = mira a su izquierda / derecha de la foto).
    tapa: 0 cerrada, 1 abierta y corrida."""
    c = dict(FICHA[quien], **(ficha or {})); G = grupo((pos[0], pos[2], -pos[1]), padre, (0, giro, incl), esc, nombre=quien); T = c['tipo']
    r, yT, yc = 1, 2.5, 1.72
    cuerpo = mat(c['color'], .34, coat=.25, bump=.015, bump_esc=180); park = mat(c['parpado'], .42, coat=.15)
    ta = grupo((0, 0, 0), G)
    def et(y, h, rr=None):
        rr = rr or r + .008; return envuelto(rr, h, mat_img(etiqueta(c, rr, h, f'{TMP}/et_{quien}.png'), .42, coat=.12), y, G)
    if T == 'pote':
        torno(redondo(1, 2.5, .14, 14), cuerpo, (0, 1.25, 0), G); et(.82, .62)
        mt, mt2 = mat(c['tapa'], .38, coat=.2), mat(c['tapa2'], .4, coat=.15); torno(redondo(1.07, .42, .08, 12), mt, (0, .17, 0), ta)
        torno([(0, 0), (.80, 0), (.84, .012), (.88, 0)], mt2, (0, .382, 0), ta)
        for i in range(56):
            a = i / 56 * 2 * math.pi; caja(.052, .27, .05, mt2 if i % 1 == 0 else mt, (math.cos(a) * 1.068, .16, math.sin(a) * 1.068), ta, (0, -a, 0), .018, 3)
        if tapa: esfera(.95, mat(c.get('contenido', '#f4f4f1'), .95, bump=.5, bump_esc=60), (0, 2.38, 0), G, (1, .22, 1))
        if polvo:
            import random as R; p = mat('#b3a793', 1, bump=.5)
            torno([(0, 0), (1.0, 0), (1.03, .02), (.9, .05), (0, .06)], p, (0, .38, 0), ta)
            for i in range(18): a, q = R.random() * 6.283, R.random() * .8; esfera(.05 + R.random() * .08, p, (math.cos(a) * q, .43, math.sin(a) * q), ta, (1, .45, 1), seg=20)
    if T == 'frasco':
        r, yT, yc = .92, 2.55, 1.62; torno(redondo(.92, 2.2, .28, 14), cuerpo, (0, 1.1, 0), G); et(.8, .6); torno(redondo(.6, .35, .05), cuerpo, (0, 2.3, 0), G)
        mt, mt2 = mat(c['tapa'], .4, coat=.2), mat(c['tapa2'], .45); torno(redondo(.7, .52, .07, 12), mt, (0, .12, 0), ta)
        for i in range(40): a = i / 40 * 2 * math.pi; caja(.045, .36, .04, mt2, (math.cos(a) * .70, .12, math.sin(a) * .70), ta, (0, -a, 0), .015, 3)
    if T == 'shaker':
        r, yT, yc = .95, 2.75, 1.75; torno([(0, 0), (.74, 0), (.79, .03), (.82, .09), (1.0, 2.62), (1.01, 2.75), (.9, 2.75)], mat(c['color'], .2, coat=.35), (0, 0, 0), G)
        neg = mat('#17181b', .4, coat=.2); torno(redondo(1.1, .5, .1, 12), neg, (0, .1, 0), ta); torno(redondo(.4, .42, .08, 12), mat(LIMA, .35, coat=.2), (.35, .5, .2), ta)
        arco(.42, .07, math.pi, neg, (-.35, .33, 0), ta)
        for k in range(5): caja(.34 if k % 2 else .2, .022, .012, mat('#5f6d77', .5), (0, .45 + k * .26 - .1, .845 + k * .021), G, (-.07, 0, 0), .005, 2) if False else None
    ta.location = (-1.0 * tapa, yT + .5 * tapa, 0); ta.rotation_euler = (0, 0, .95 * tapa)
    # ---- cara
    ab, ce, asi, bo = CARA[cara]; mx, my = MIRA[mira]; z0 = r - .14; ca = grupo((0, yc, z0 - .86), G, (cabeceo, 0, 0)); bl = mat('#ffffff', .12, coat=.6, sss=.05); ng = mat('#0b0b0c', .08, coat=.8); mc = mat(c['ceja'], .4, coat=.15)
    for i, s in enumerate((-1, 1)):
        e = grupo((s * .37, .12, .86), ca, (0, s * .3, 0)); a0 = max(0, min(1.2, ab - (asi * .2 if i == 1 else 0))); av = a0 if a0 > 1 else 0 if a0 < .06 else a0 ** .42; gr = 1 + .6 * max(0, min(1, av - 1))
        esfera(.33, bl, (0, 0, 0), e, (gr, gr, .6)); pu = grupo((mx + (.02 if i == 0 else -.02), my, 0), e)
        if av > .02: esfera(.15, ng, (0, 0, .13), pu, (1, 1, .5), seg=40); esfera(.045, mat('#ffffff', .3, emi=1), (.05, .06, .2), pu, seg=20)
        if av < 1.05:
            m = lambda a, b, k: a + (b - a) * max(0, min(1, k))
            esfera(.366, park, (0, 0, 0), e, (1, 1, .66), (m(1.45, -.55, av), 0, 0), corte=(0, math.pi / 2)); esfera(.362, park, (0, 0, 0), e, (1, 1, .66), (m(-.25, .45, av), 0, 0), corte=(math.pi / 2, math.pi))
        capsula(.05, .36, mc, (0, .47 + max(0, min(1, ce)) * .2 + (asi * .16 if i == 0 else 0) - (.75 - min(av, .75)) * .1 + (.1 if av > 1 else 0), .16), e, (0, 0, math.pi / 2 - s * ce))
    rc = mat(c['boca'], .45)
    if bo == 't': arco(.2, .028, 2.1, rc, (0, -.5, .985), ca, math.pi / 2 - 1.05)
    if bo == 'f': arco(.22, .028, 2.1, rc, (0, -.28, .985), ca, -math.pi / 2 - 1.05)
    if bo == 'o': esfera(.2, mat('#5d1420', .5), (0, -.4, .95), ca, (.7, .8, .35)); esfera(.11, mat('#e0637a', .5), (0, -.47, .99), ca, (1, .5, .5))
    if bo == 'O': esfera(.24, mat('#4a0f19', .5), (0, -.42, .93), ca, (1.05, 1.0, .35)); esfera(.15, mat('#e0637a', .5), (0, -.54, .985), ca, (1, .5, .4)); caja(.26, .06, .05, mat('#ffffff', .3), (0, -.235, 1.0), ca, bisel=.02)
    if bo == 'R': esfera(.27, mat('#4a0f19', .5), (0, -.30, .93), ca, (1.05, 1.0, .3), corte=(math.pi / 2, math.pi)); esfera(.15, mat('#e0637a', .5), (0, -.47, .975), ca, (1, .5, .4)); caja(.46, .055, .05, mat('#ffffff', .3), (0, -.325, .985), ca, bisel=.02)
    # ---- brazos
    if not sin_brazos:
        g = GES[gesto]; bm = mat(c['brazo'], .4, coat=.1); gu = mat('#ffffff', .55)
        for i, s in enumerate((-1, 1)):
            h = grupo((s * r, 1.15, .15), G, (-.18, 0, s * g[i])); capsula(.075, .55, bm, (0, -.33, 0), h); co = grupo((0, -.65, 0), h, (0, 0, s * g[2 + i])); esfera(.078, bm, (0, 0, 0), co, seg=24); capsula(.07, .45, bm, (0, -.27, 0), co)
            mn = grupo((0, -.6, 0), co); esfera(.17, gu, (0, 0, 0), mn, (1, 1, .85), seg=40); torno([(.085, -.03), (.105, 0), (.085, .03)], gu, (0, .15, 0), mn, 32)
            if gesto == 'pulgar' and i == 1: capsula(.062, .2, gu, (-s * .02, .2, .05), grupo((0, 0, 0), mn, (0, 0, math.pi * .0 + s * 2.0)))
            for k in range(3): capsula(.052, .13, gu, ((k - 1) * .1, -.18, 0), mn, (0, 0, (k - 1) * .25))
            capsula(.052, .1, gu, (-s * .17, -.05, .04), mn, (0, 0, -s))
    return G
