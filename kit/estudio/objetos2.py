"""Objetos 3D, segunda tanda: lo que hace falta para los temas de BASE EDUCA (frutas, panes, pescados, botellas, balanzas, relojes…).
Misma escala que objetos.py: 1 unidad = 5 cm. Los objetos pueden llevar cara y brazos (cara3d / brazos3d), igual que los personajes de la serie."""
from objetos import *
from personajes import CARA, GES, MIRA
from PIL import Image, ImageDraw, ImageFont
F_ = lambda n, t: ImageFont.truetype(f'{FUENTES}/{n}', int(t))
_n = [0]


def tmp(nombre): _n[0] += 1; return f'{TMP}/{nombre}_{_n[0]}.png'


def mez(a, b, k):
    """Mezcla dos colores (hex) y devuelve lineal."""
    k = max(0, min(1, k)); a, b = lin(a) if isinstance(a, str) else a, lin(b) if isinstance(b, str) else b; return tuple(x + (y - x) * k for x, y in zip(a, b))


def mat_vc(rug=.5, coat=0, metal=0, sss=0, sss_col=None, bump=0, bump_esc=40, var=0, var_esc=3, emi=0, spec=.5):
    """Material que toma el color de cada vértice (atributo «col») con una variación suave."""
    m = mat('#ffffff', rug, metal, coat, sss, bump=bump, bump_esc=bump_esc, sss_col=sss_col, spec=spec); nt = m.node_tree; b = nt.nodes['Principled BSDF']; a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'col'; s = a.outputs['Color']
    if var:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = var_esc; n.inputs['Detail'].default_value = 7; r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = .32, .7; e[0].color = (1 - var,) * 3 + (1,); e[1].color = (1, 1, 1, 1)
        x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs['Factor'].default_value = 1; nt.links.new(n.outputs['Fac'], r.inputs[0]); nt.links.new(s, x.inputs[6]); nt.links.new(r.outputs[0], x.inputs[7]); s = x.outputs[2]
    nt.links.new(s, b.inputs['Base Color'])
    if emi: nt.links.new(s, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emi
    return m


def sup(f, col=None, m=None, nu=60, nv=48, padre=None, pos=(0, 0, 0), rot=(0, 0, 0), esc=1, cerrada=True, nombre='sup'):
    """Superficie paramétrica: f(u, v) → (x, y, z), col(u, v) → color. u recorre, v da la vuelta."""
    vs, cs, fs = [], [], []; k = nv if cerrada else nv + 1
    for i in range(nu + 1):
        for j in range(k): u, v = i / nu, j / nv; vs.append(f(u, v)); cs.append((lambda c: lin(c) if isinstance(c, str) else c)(col(u, v)) if col else None)
    for i in range(nu):
        for j in range(nv): a, b = j, (j + 1) % k; fs.append((i * k + a, i * k + b, (i + 1) * k + b, (i + 1) * k + a))
    me = bpy.data.meshes.new(nombre); me.from_pydata(vs, [], fs); me.update()
    if col:
        a = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT')
        for i, c in enumerate(cs): a.data[i].color = c
    o = _pon_(me, m, pos, padre, rot, esc, nombre)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); return o


def _pon_(me, m, pos, padre, rot=(0, 0, 0), esc=1, nombre='o', suave=True):
    o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o)
    if m: me.materials.append(m)
    if suave: me.shade_smooth()
    o.parent = padre; o.location = pos; o.rotation_euler = rot; o.scale = (esc,) * 3 if not hasattr(esc, '__len__') else esc; return o


def plancha(pts, grosor, m, padre=None, pos=(0, 0, 0), rot=(0, 0, 0), bisel=.02, esc=1, seg=3):
    """Silueta plana (x, y) con espesor: colas de pescado, íconos, hojas de papel."""
    k = len(pts); z = grosor / 2; me = bpy.data.meshes.new('plancha'); me.from_pydata([(x, y, z) for x, y in pts] + [(x, y, -z) for x, y in pts], [], [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)]); me.update()
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = _pon_(me, m, pos, padre, rot, esc, 'plancha')
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = .6
    o.modifiers.new('n', 'WEIGHTED_NORMAL'); return o


def imagen(ruta, w, h, padre, pos=(0, 0, 0), rot=(0, 0, 0), rug=.45, emi=0, coat=0, alfa=False):
    """Rectángulo con una imagen (pantallas, etiquetas, carteles), centrado en pos."""
    me = bpy.data.meshes.new('img'); me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new()
    for k, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): u.data[k].uv = q
    return _pon_(me, mat_img(ruta, rug, coat=coat, emi=emi, alfa=alfa), pos, padre, rot, suave=False)


def pinta(w, h, fondo, textos, sal=None):
    """Imagen con textos centrados: [(texto, y 0-1, tamaño relativo al alto, color, fuente)]"""
    im = Image.new('RGB', (w, h), fondo); d = ImageDraw.Draw(im)
    for tx, y, s, c, *f in textos:
        n = f[0] if f else 'ArchivoBlack.ttf'; q = h * s
        while d.textlength(tx, font=F_(n, q)) > w * .92: q *= .96
        d.text((w / 2, h * y), tx, font=F_(n, q), fill=c, anchor='mm')
    sal = sal or tmp('pinta'); im.save(sal); return sal


# ---------- caras y brazos para cualquier objeto
def cara3d(padre, pos=(0, 1.7, .86), esc=1, cara='feliz', mira='cam', parpado='#33333a', ceja=NEGRO, boca=NEGRO, giro=0, cab=0, abre=.3, zb=.125, incl=0):
    """La misma cara de los personajes. pos = centro de los ojos sobre la superficie; zb = cuánto sobresale la boca (superficie curva)."""
    ab, ce, asi, bo = CARA[cara]; mx, my = MIRA[mira]; ca = grupo(pos, padre, (cab, giro, incl), esc, 'cara'); bl = mat('#ffffff', .12, coat=.6, sss=.05); ng = mat('#0b0b0c', .08, coat=.8); mc = mat(ceja, .4, coat=.15); park = mat(parpado, .42, coat=.15)
    for i, s in enumerate((-1, 1)):
        e = grupo((s * .37, .12, 0), ca, (0, s * abre, 0)); a0 = max(0, min(1.2, ab - (asi * .2 if i == 1 else 0))); av = a0 if a0 > 1 else 0 if a0 < .06 else a0 ** .42; gr = 1 + .6 * max(0, min(1, av - 1))
        esfera(.33, bl, (0, 0, 0), e, (gr, gr, .6)); pu = grupo((mx + (.02 if i == 0 else -.02), my, 0), e)
        if av > .02: esfera(.15, ng, (0, 0, .13), pu, (1, 1, .5), seg=40); esfera(.045, mat('#ffffff', .3, emi=1), (.05, .06, .2), pu, seg=20)
        if av < 1.05: q = lambda a, b, k: a + (b - a) * max(0, min(1, k)); esfera(.366, park, (0, 0, 0), e, (1, 1, .66), (q(1.45, -.55, av), 0, 0), corte=(0, math.pi / 2)); esfera(.362, park, (0, 0, 0), e, (1, 1, .66), (q(-.25, .45, av), 0, 0), corte=(math.pi / 2, math.pi))
        if ceja: capsula(.05, .36, mc, (0, .47 + max(0, min(1, ce)) * .2 + (asi * .16 if i == 0 else 0) - (.75 - min(av, .75)) * .1 + (.1 if av > 1 else 0), .16), e, (0, 0, math.pi / 2 - s * ce))
    rc = mat(boca, .45); z = zb
    if bo == 't': arco(.2, .028, 2.1, rc, (0, -.5, z), ca, math.pi / 2 - 1.05)
    if bo == 'f': arco(.22, .028, 2.1, rc, (0, -.28, z), ca, -math.pi / 2 - 1.05)
    if bo == 'o': esfera(.2, mat('#5d1420', .5), (0, -.4, z - .035), ca, (.7, .8, .35)); esfera(.11, mat('#e0637a', .5), (0, -.47, z + .005), ca, (1, .5, .5))
    if bo == 'O': esfera(.24, mat('#4a0f19', .5), (0, -.42, z - .055), ca, (1.05, 1.0, .35)); esfera(.15, mat('#e0637a', .5), (0, -.54, z), ca, (1, .5, .4)); caja(.26, .06, .05, mat('#ffffff', .3), (0, -.235, z + .015), ca, bisel=.02)
    if bo == 'R': esfera(.27, mat('#4a0f19', .5), (0, -.30, z - .055), ca, (1.05, 1.0, .3), corte=(math.pi / 2, math.pi)); esfera(.15, mat('#e0637a', .5), (0, -.47, z - .01), ca, (1, .5, .4)); caja(.46, .055, .05, mat('#ffffff', .3), (0, -.325, z), ca, bisel=.02)
    return ca


def brazos3d(padre, r=1.0, y=1.15, z=.15, gesto='quieto', esc=1, color='#17171a', guantes=None):
    """Brazos con guantes blancos; guantes='#C1272D' → de boxeo."""
    g = GES[gesto] if isinstance(gesto, str) else gesto; bm = mat(color, .4, coat=.1); gu = mat('#ffffff', .55); bx = mat(guantes, .28, coat=.5) if guantes else None
    for i, s in enumerate((-1, 1)):
        h = grupo((s * r, y, z), padre, (-.18, 0, s * g[i]), esc); capsula(.075, .55, bm, (0, -.33, 0), h); co = grupo((0, -.65, 0), h, (0, 0, s * g[2 + i])); esfera(.078, bm, (0, 0, 0), co, seg=24); capsula(.07, .45, bm, (0, -.27, 0), co); mn = grupo((0, -.6, 0), co)
        if bx: esfera(.33, bx, (0, -.16, .04), mn, (1, 1.12, .95), seg=40); esfera(.15, bx, (-s * .26, -.02, .12), mn, (1, 1.3, 1), seg=28); torno([(.17, -.1), (.21, -.08), (.21, .1), (.17, .12)], mat('#ffffff', .5), (0, .14, 0), mn, 40); continue
        esfera(.17, gu, (0, 0, 0), mn, (1, 1, .85), seg=40); torno([(.085, -.03), (.105, 0), (.085, .03)], gu, (0, .15, 0), mn, 32)
        for k in range(3): capsula(.052, .13, gu, ((k - 1) * .1, -.18, 0), mn, (0, 0, (k - 1) * .25))
        capsula(.052, .1, gu, (-s * .17, -.05, .04), mn, (0, 0, -s))


# ---------- frutas y verduras
def banana(pos, giro=0, esc=1, padre=None, incl=0, cab=0, R=2.35, ang=1.5, r=.40):
    """Banana mediana: 18 cm. Apoyada como una sonrisa; incl la rota en el plano de la foto."""
    g = G(pos, giro, esc, padre, incl, cab, 'banana'); w = lambda u: r * (1 - abs(2 * u - 1) ** 3.4) ** .55 * (1 - .10 * u) + (.10 if u < .06 or u > .94 else 0) * 0 + .085
    def f(u, v):
        a = (u - .5) * ang; t = 2 * math.pi * v; q = w(u) * (1 + .035 * math.cos(5 * t)) if 0 < u < 1 else 0; c, s = math.cos(t) * q, math.sin(t) * q
        return ((R - c) * math.sin(a), R - (R - c) * math.cos(a), s)
    def col(u, v):
        if u < .045: return mez('#3A2A14', '#6B5422', u / .045)
        if u > .93: return mez('#8A8A2A', '#4A3A18', (u - .93) / .07)
        c = mez('#A9B83A', '#F8CF2B', (u - .045) / .13) if u < .175 else mez('#F8CF2B', '#B7BC3C', (u - .80) / .13) if u > .80 else lin('#F8CF2B'); e = abs(((v * 5) % 1) - .5) * 2; return mez(c, '#D9A81C', max(0, e - .80) * 1.6)
    sup(f, col, mat_vc(.42, coat=.25, sss=.12, sss_col='#ffd24a', var=.10, var_esc=5), 90, 60, g); return g


def manzana(pos, giro=0, esc=1, padre=None, color='#C81E28', c2='#F0B63A', incl=0):
    g = G(pos, giro, esc, padre, incl, nombre='manzana'); P = [(0, .16), (.16, .10), (.36, .03), (.56, .12), (.74, .42), (.82, .80), (.78, 1.12), (.62, 1.36), (.40, 1.44), (.20, 1.36), (.08, 1.22), (0, 1.18)]
    def f(u, v):
        x = u * (len(P) - 1); i = min(int(x), len(P) - 2); k = x - i; p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; h = lambda a, b, c, d: .5 * (2 * b + (c - a) * k + (2 * a - 5 * b + 4 * c - d) * k * k + (3 * b - a - 3 * c + d) * k ** 3); t = 2 * math.pi * v; r = max(0, h(p0[0], p1[0], p2[0], p3[0])) * (1 + .018 * math.cos(5 * t) * (1 if u < .35 or u > .7 else .4)); return (r * math.cos(t), h(p0[1], p1[1], p2[1], p3[1]), r * math.sin(t))
    col = lambda u, v: mez(mez(color, c2, max(0, (u - .74) * 2.6) * (.55 + .45 * math.sin(v * 80) * math.sin(v * 33))), '#6C8A2A', max(0, (u - .90) * 7)); sup(f, col, mat_vc(.24, coat=.55, sss=.08, sss_col='#ff5040', var=.18, var_esc=6), 60, 90, g)
    tubo([(0, 1.18, 0), (.02, 1.38, 0), (.08, 1.58, .02), (.16, 1.74, .02)], .035, mat('#5A3B1E', .8), g); esfera(.24, mat('#4F9A35', .42, coat=.25, var=.2, var_esc=6), (.42, 1.68, .04), g, (1.35, .12, .62), (0, .2, .35), 32); return g


def naranja(pos, giro=0, esc=1, padre=None, cortada=False, incl=0, cab=0):
    g = G(pos, giro, esc, padre, incl, cab, 'naranja'); m = mat('#F58A12', .42, coat=.25, bump=.55, bump_esc=46, sss=.1, sss_col='#ff8a20')
    if not cortada: esfera(.76, m, (0, .74, 0), g, (1, .97, 1), seg=80); torno([(.0, .0), (.07, .015), (.10, 0)], mat('#4F7A2A', .6), (.08, 1.465, .1), g, 12); return g
    torno([(0, -.74), (.3, -.68), (.55, -.51), (.71, -.24), (.76, 0)], m, (0, .74, 0), g, 80); torno([(.76, 0), (.75, .012), (.70, .014), (0, .014)], mat('#FFF3DC', .55), (0, .74, 0), g, 80); pu = mat('#FF9D22', .18, coat=.6, sss=.3, sss_col='#ffb040')
    for i in range(10): a = (i + .5) / 10 * 2 * math.pi; q = grupo((0, .755, 0), g, (0, a, 0)); esfera(.17, pu, (0, 0, .37), q, (.98, .12, 1.72), seg=26)
    return g


def tomate(pos, giro=0, esc=1, padre=None, incl=0):
    g = G(pos, giro, esc, padre, incl, nombre='tomate')
    def f(u, v): a = u * math.pi; t = 2 * math.pi * v; r = .72 * math.sin(a) ** .92 * (1 + .035 * math.cos(6 * t) * math.sin(a) ** .5 * (1 if u > .4 else .3)); return (r * math.cos(t), .58 - .58 * math.cos(a) - (.10 * math.exp(-(r / .2) ** 2) if u > .5 else -.03 * math.exp(-(r / .2) ** 2)), r * math.sin(t))
    sup(f, None, mat('#D9221C', .16, coat=.7, sss=.12, sss_col='#ff4020', var=.12, var_esc=2), 48, 72, g); v = mat('#3F8A2C', .55, var=.2)
    for i in range(6): a = i / 6 * 2 * math.pi; q = grupo((0, 1.075, 0), g, (0, a, 0)); esfera(.12, v, (0, .02, .24), q, (.62, .16, 2.0), (.12, 0, 0), 24)
    tubo([(0, 1.06, 0), (.02, 1.2, 0), (.07, 1.32, .02)], .04, v, g); return g


def zanahoria(pos, giro=0, esc=1, padre=None, incl=0, cab=0, largo=3.0):
    """Acostada a lo largo de x: punta a la izquierda, hojas a la derecha."""
    g = G(pos, giro, esc, padre, incl, cab, 'zanahoria')
    def f(u, v): t = 2 * math.pi * v; r = (.03 + .36 * u ** .62) * (1 if u < .93 else max(0, 1 - ((u - .93) / .07) ** 2) ** .5) * (1 + .03 * math.sin(u * 70) + .02 * math.sin(u * 31 + 1)); return ((u - .5) * largo, .36 + r * math.cos(t), r * math.sin(t))
    sup(f, lambda u, v: mez('#F0791A', '#C95408', .5 + .5 * math.sin(u * 70)) if math.sin(u * 70) < -.75 else lin('#F2801E'), mat_vc(.42, coat=.25, sss=.12, sss_col='#ff8030', var=.12, var_esc=5), 110, 36, g); v = mat('#4C9A34', .5, var=.25)
    for i in range(9): a = (i / 8 - .5) * 1.1; tubo([(largo / 2 - .05, .36, 0), (largo / 2 + .4, .42 + a * .3, a * .35), (largo / 2 + .95 + random.random() * .3, .5 + a * .85 + random.random() * .2, a * .7)], .045, v, g); 
    for i in range(16): esfera(.10, v, (largo / 2 + .55 + random.random() * .75, .45 + (random.random() - .5) * .9, (random.random() - .5) * .8), g, (1.6, .5, .8), (random.random() * 3, 0, random.random() * 2), 14)
    return g


def brocoli(pos, giro=0, esc=1, padre=None, incl=0, cab=0):
    g = G(pos, giro, esc, padre, incl, cab, 'brocoli'); ta = mat('#9CC46A', .55, sss=.15, var=.15); v = [mat(c, .75, bump=1.0, bump_esc=34, var=.35, var_esc=7) for c in ('#2F6B2A', '#37792F', '#27592A')]; metabola([(0, .45, 0, .32, .62, .30), (-.38, .95, .05, .20, .46, .2, .7), (.38, .95, .05, .20, .46, .2, -.7), (0, 1.0, .3, .2, .4, .2, 0, .5)], ta, g, .05)
    for i, (x, y, z, r) in enumerate(((0, 1.62, 0, .50), (-.52, 1.40, .10, .42), (.52, 1.40, .08, .42), (-.24, 1.38, .46, .38), (.28, 1.40, .46, .38), (0, 1.35, -.45, .4), (-.80, 1.14, -.05, .27), (.80, 1.14, -.02, .27))):
        o = esfera(r, v[i % 3], (x, y, z), g, seg=60); rugoso(o, r * .34, r * .26, 'CLOUDS')
    return g


def sandia(pos, giro=0, esc=1, padre=None, incl=0, R=1.75, grosor=.52):
    """Tajada (medio disco) parada sobre la cáscara."""
    g = G(pos, giro, esc, padre, incl, nombre='sandia'); arc = lambda r, n=40: [(r * math.cos(math.pi + i / n * math.pi), r * math.sin(math.pi + i / n * math.pi)) for i in range(n + 1)]; y = R + .02
    plancha(arc(R * .845), grosor * 1.0, mat('#E8323C', .32, coat=.35, sss=.25, sss_col='#ff4040', bump=.3, bump_esc=26, var=.10), g, (0, y, 0), bisel=.02)
    for r0, r1, c in ((R * .845, R * .90, '#F6F3D6'), (R * .90, R, '#2E7D32')): plancha(arc(r1) + arc(r0)[::-1], grosor * 1.0, mat(c, .4, coat=.3, var=.18 if c != '#F6F3D6' else 0, var_esc=4), g, (0, y, 0), bisel=.012)
    se = mat('#1B1512', .3, coat=.5)
    for i in range(11): a = math.pi + (i + .5) / 11 * math.pi; r = R * (.62 if i % 2 else .42); esfera(.075, se, (r * math.cos(a), y + r * math.sin(a), grosor / 2 + .005), g, (.72, 1.25, .5), (0, 0, a + math.pi / 2), 20)
    return g


def batata(pos, giro=0, esc=1, padre=None, incl=0, cab=0):
    g = G(pos, giro, esc, padre, incl, cab, 'batata')
    def f(u, v): t = 2 * math.pi * v; a = u * math.pi; r = .50 * math.sin(a) ** .78 * (1 + .10 * math.sin(u * 7 + 1) + .06 * math.sin(3 * t + u * 5)); return (r * math.cos(t) + .10 * math.sin(u * 5), .05 + (1 - math.cos(a)) * 1.12, r * math.sin(t))
    sup(f, lambda u, v: mez('#A8485C', '#7E2F45', .5 + .5 * math.sin(u * 60 + math.sin(v * 12) * 2) if math.sin(u * 60 + math.sin(v * 12) * 2) < -.8 else 0), mat_vc(.62, coat=.1, bump=.5, bump_esc=18, var=.28, var_esc=4), 90, 60, g); return g


def papa_cruda(pos, giro=0, esc=1, padre=None, incl=0, cab=0):
    """Parada, para que pueda ser personaje."""
    g = G(pos, giro, esc, padre, incl, cab, 'papa'); m = mat('#D2A45E', .7, bump=.5, bump_esc=20, var=.22, var_esc=3)
    def f(u, v): t = 2 * math.pi * v; a = u * math.pi; r = .80 * math.sin(a) ** .9 * (1 + .05 * math.sin(2 * t + 1) + .04 * math.sin(3 * t + u * 6)); return (r * math.cos(t), .02 + (1 - math.cos(a)) * 1.04, r * math.sin(t) * .88)
    sup(f, None, m, 60, 60, g); o = mat('#9A6E34', .8)
    for a, y, r in ((.9, 1.7, .05), (-.8, .5, .06), (.7, .55, .045), (2.4, 1.2, .06), (-1.1, 1.55, .04)): esfera(r, o, (.74 * math.sin(a) * math.sin(math.acos(1 - y / 1.04)) , y, .70 * math.cos(a) * math.sin(math.acos(1 - y / 1.04))), g, (1.4, .6, .5), seg=16)
    return g


def almendras(pos, r=1.2, alto=.8, n=70, padre=None):
    g = G(pos, padre=padre, nombre='almendras'); m = [mat(c, .55, bump=.6, bump_esc=30, var=.2) for c in ('#A9683A', '#96582E', '#B97846')]
    for i in range(n): q = math.sqrt(random.random()) * r * .9; a = random.random() * 6.283; y = alto + .16 - .25 * (q / r) ** 2 + random.random() * .16; esfera(.20, m[i % 3], (q * math.cos(a), y, q * math.sin(a)), g, (.72, .42, 1.25), (random.random() - .5, random.random() * 6, random.random() - .5), 20)
    return g


def granos(pos, r=1.2, alto=.8, n=900, colores=('#F7F4EA', '#EFEBDD', '#FFFDF5'), forma=(.35, .35, 1.0), tam=.085, base='#E6E1D2', padre=None, monte=.2, rug=.5):
    """Bowl lleno de algo chiquito: arroz, avena, semillas."""
    g = G(pos, padre=padre, nombre='granos'); torno([(0, alto + .10 + monte * .5), (r * .5, alto + .05 + monte * .4), (r * .97, alto - .1)][::-1], mat(base, .8), (0, 0, 0), g, 64); ms = [mat(c, rug, coat=.15, sss=.15) for c in colores]; b = esfera(tam, ms[0], (0, 0, 0), g, forma, seg=16); mallas = []
    for m in ms: me = b.data.copy(); me.materials.clear(); me.materials.append(m); mallas.append(me)
    bpy.data.objects.remove(b)
    for i in range(n): q = math.sqrt(random.random()) * r * .97; a = random.random() * 6.283; o = bpy.data.objects.new('l', mallas[i % len(ms)]); bpy.context.collection.objects.link(o); o.parent = g; o.location = (q * math.cos(a), alto + .12 + monte * (1 - (q / r) ** 2) - .12 * (q / r) ** 2 + random.random() * .09, q * math.sin(a)); o.rotation_euler = (random.random() * .9 - .45, random.random() * 6.28, random.random() * .9 - .45); o.scale = forma
    return g


# ---------- pan, carne, queso, pescado
def _borde_pan(n=96, w=1.08, h=2.1):
    """Silueta de una rodaja de pan lactal: base recta y copete."""
    p = [(-w * .84, .14), (-w * .80, .03), (-w * .66, 0), (w * .66, 0), (w * .80, .03), (w * .84, .14), (w * .85, h * .55), (w * .92, h * .62), (w * 1.0, h * .72), (w * .98, h * .84), (w * .80, h * .94), (w * .42, h * .995), (0, h), (-w * .42, h * .995), (-w * .80, h * .94), (-w * .98, h * .84), (-w * 1.0, h * .72), (-w * .92, h * .62), (-w * .85, h * .55)]
    k = len(p); q = []
    for i in range(n): x = i / n * k; j = int(x); f = x - j; a, b, c, d = (p[(j + m) % k] for m in (-1, 0, 1, 2)); q.append(tuple(.5 * (2 * b[z] + (c[z] - a[z]) * f + (2 * a[z] - 5 * b[z] + 4 * c[z] - d[z]) * f * f + (3 * b[z] - a[z] - 3 * c[z] + d[z]) * f ** 3) for z in (0, 1)))
    return q


def pan(pos, tipo='blanco', giro=0, esc=1, padre=None, incl=0, cab=0, grosor=.30):
    """Rodaja de pan lactal (11 cm) parada. tipo: blanco | integral"""
    g = G(pos, giro, esc, padre, incl, cab, 'pan'); q = _borde_pan(); n = len(q); integ = tipo == 'integral'; cx, cy = 0, 1.05
    mi = mat('#C08D55' if integ else '#FBEFD6', .9, bump=1.0, bump_esc=20, sss=.12, sss_col='#ffe0b0', var=.16 if integ else .06, var_esc=9); co = mat_piel('#A8642A' if integ else '#C98A45', '#7E431A' if integ else '#A9682C', '#54290E' if integ else '#80481A', .15, 2.4, .6); z = grosor / 2; ins = lambda p, k: (cx + (p[0] - cx) * k, cy + (p[1] - cy) * k)
    for s in (1, -1): me = bpy.data.meshes.new('miga'); me.from_pydata([(*ins(p, .965), s * z) for p in q], [], [tuple(range(n))[::s]]); me.update(); o = _pon_(me, mi, (0, 0, 0), g, suave=False); 
    sup(lambda u, v: (lambda p, a: (*ins(p, .955 + .055 * math.sin(a)), -z * 1.02 * math.cos(a)))(q[int(round(v * n)) % n], u * math.pi), None, co, 12, n, g)
    if integ:
        se = [mat(c, .6) for c in ('#EBD9A8', '#6B4420', '#D8B878')]
        for i in range(60): x, y = (random.random() - .5) * 1.7, .1 + random.random() * 1.85; esfera(.045, se[i % 3], (x, y, z + .005), g, (.7, 1.3, .5), (0, 0, random.random() * 3), 12)
    return g


def mat_carne():
    m = mat('#A3202A', .34, coat=.4, sss=.2, sss_col='#ff3030', bump=.25, bump_esc=20); nt = m.node_tree; b = nt.nodes['Principled BSDF']; n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.7; n.inputs['Detail'].default_value = 9; n.inputs['Distortion'].default_value = 2.4; r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    e[0].position, e[0].color = .30, lin('#7E121D'); e[1].position, e[1].color = .62, lin('#B62A33')
    for p, c in ((.46, '#A81F2A'), (.487, '#F0C9BC'), (.50, '#F6D9CC'), (.513, '#F0C9BC'), (.54, '#AE242E')): k = e.new(p); k.color = lin(c)
    nt.links.new(n.outputs['Fac'], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); return m


def bife(pos, giro=0, esc=1, padre=None, incl=0, cab=0, grosor=.42, parado=False):
    """Bife crudo (unos 13 cm) acostado; parado=True → de frente a la cámara."""
    g = G(pos, giro, esc, padre, incl, cab + (math.pi / 2 if parado else 0), 'bife'); R = lambda t: 1.18 * (1 + .16 * math.cos(t - .4) + .10 * math.cos(2 * t + .6) - .07 * math.cos(3 * t + 1.2)); gr = grosor
    def f(k0, k1, ab=0):
        def h(u, v): t = 2 * math.pi * v; a = u * math.pi; q = R(t) * (k0 + (k1 - k0) * math.sin(a) ** .35); y = gr / 2 - gr / 2 * math.copysign(abs(math.cos(a)) ** .55, math.cos(a)); return (q * math.cos(t) * 1.12, y, q * math.sin(t) * .92)
        return h
    sup(f(0, .90), None, mat_carne(), 40, 90, g); gm = mat('#F6E3C6', .4, coat=.35, sss=.25, sss_col='#ffe0b0', bump=.2, var=.06)
    n = 60; pts = [(R(t) * .945 * math.cos(t) * 1.12, gr / 2, R(t) * .945 * math.sin(t) * .92) for t in [2.35 + i / n * 3.4 for i in range(n + 1)]]; tubo(pts, gr * .46, gm, g, radios=[.45 + .6 * math.sin(i / n * math.pi) ** .6 for i in range(n + 1)]); return g


def queso(pos, giro=0, esc=1, padre=None):
    g = G(pos, giro, esc, padre, nombre='queso'); m = mat('#F5C63C', .42, coat=.25, sss=.2, sss_col='#ffc040'); o = plancha([(-1.15, -.62), (1.2, 0), (-1.15, .62)], .95, m, g, (0, .475, 0), (math.pi / 2, 0, 0), bisel=.05, seg=5); h = mat('#D9A21F', .5)
    for x, y, z, r in ((-.75, .62, .585, .15), (-.15, .34, .425, .17), (.35, .66, .285, .11), (-.62, .22, .555, .10), (.1, .74, .355, .08)): esfera(r, h, (x, y, z), g, (1, 1, .32), (0, .27, 0), 28)
    for x, z, r in ((-.7, .05, .17), (-.1, -.12, .13), (-.3, .28, .10), (.4, .03, .09)): esfera(r, h, (x, .95, z), g, (1, .3, 1), seg=24)
    return g


def salame(pos, giro=0, esc=1, padre=None):
    g = G(pos, giro, esc, padre, nombre='salame'); m = mat('#9E2B2B', .4, coat=.3, sss=.15, bump=.2); nt = m.node_tree; b = nt.nodes['Principled BSDF']; v = nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 5.5; r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .30, lin('#F7E3D6'); e[1].position, e[1].color = .36, lin('#A33030'); nt.links.new(v.outputs['Distance'], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); pi = mat('#E9DccB', .8, bump=.8, bump_esc=24)
    q = grupo((-.95, .62, -.1), g, (0, 0, math.pi / 2)); torno([(0, -.95), (.3, -.9), (.56, -.7), (.61, -.4), (.61, .6)], pi, (0, 0, 0), q, 64); torno([(.61, .6), (.60, .615), (0, .615)], m, (0, 0, 0), q, 64)
    for i, (x, y, a) in enumerate(((.18, .50, 1.05), (.50, .42, 1.22), (.84, .34, 1.36))): s = grupo((x, y, .28 + i * .1), g, (0, 0, a)); torno([(0, -.05), (.59, -.05), (.605, 0), (.59, .05), (0, .05)], m, (0, 0, 0), s, 64)
    return g


PEZ = {'caballa': ('#17506B', '#E9EEF0', 'rayas', .150, .125, 1), 'merluza': ('#8C949C', '#EDEFF0', '', .135, .115, 1), 'bacalao': ('#8A7A4A', '#EFEBDD', 'manchas', .165, .135, 3), 'salmon': ('#5E7A8C', '#F2E3DC', 'puntos', .165, .125, 1)}


def pescado(pos, tipo='caballa', largo=5.4, giro=0, esc=1, padre=None, incl=0, cab=0):
    """De perfil, cabeza a la izquierda. tipo: caballa, merluza, bacalao, salmon, lenguado (plano)."""
    g = G(pos, giro, esc, padre, incl, cab, 'pescado'); L = largo
    if tipo == 'lenguado':
        R = lambda u: .25 * L * math.sin(math.pi * u ** .82) ** .72
        sup(lambda u, v: (lambda t: ((u - .5) * L * .84, math.sin(t) * R(u), math.cos(t) * .16 * math.sin(math.pi * u) ** .5))(2 * math.pi * v), lambda u, v: mez('#8B6B42', '#5E4527', .8 if math.sin(u * 23 + math.sin(v * 30) * 1.3) * math.sin(v * 40 + u * 9) > .62 else 0), mat_vc(.42, coat=.35, bump=.35, bump_esc=30, var=.25, var_esc=4), 80, 80, g); al = mat('#6E5230', .5, coat=.2)
        n = 40; ar = [((u - .5) * L * .84, R(u)) for u in [.10 + i / n * .84 for i in range(n + 1)]]
        for s in (1, -1): plancha([(x, s * y * .97) for x, y in ar] + [(x, s * (y + .20 + .05 * math.sin(i * 2.2)) * 1.0) for i, (x, y) in list(enumerate(ar))[::-1]], .05, al, g, bisel=0)
        plancha([(L * .40, .12), (L * .52, .40), (L * .54, 0), (L * .52, -.40), (L * .40, -.12)], .05, al, g, bisel=.01)
        for x, y in ((-L * .335, .17), (-L * .315, -.16)): esfera(.10, mat('#D9C08A', .3), (x, y, .15), g, seg=24); esfera(.055, mat('#0b0b0c', .1, coat=.8), (x, y, .225), g, (1, 1, .6), seg=20)
        return g
    c1, c2, dib, H, W, nd = PEZ[tipo]; al = lambda u: H * L * math.sin(math.pi * min(1, u * 1.04) ** .62) ** .80 * (1 - .10 * u) + .035 * L * (u > 0) * (1 - u) * .3 + (.028 * L if u > .86 else 0) * (u - .86) / .14
    def f(u, v): t = 2 * math.pi * v; h = al(u); w = h * W / H; s = math.sin(t); return ((u - .5) * L * .86, h * s * (1 if s > 0 else 1.02), w * math.cos(t) * .92)
    def col(u, v):
        s = math.sin(2 * math.pi * v); k = (s + .02) / .30; c = mez(c2, c1, k)
        if dib == 'rayas' and s > .12 and .2 < u < .95: c = mez(c, '#06202C', 1 if math.sin(u * 62 + math.sin(s * 7) * 1.6) > .25 else 0)
        if dib == 'manchas' and s > -.2: c = mez(c, '#54461F', .75 if math.sin(u * 47 + s * 5) * math.sin(s * 11 + u * 13) > .45 else 0)
        if dib == 'puntos' and s > .25: c = mez(c, '#1D2A33', 1 if math.sin(u * 80) * math.sin(s * 16 + u * 30) > .72 else 0)
        if .185 < u < .20: c = mez(c, '#30383D', .45)
        return c
    sup(f, col, mat_vc(.25, coat=.55, metal=.22, bump=.12, bump_esc=70, var=.08, var_esc=3), 110, 90, g); fin = mat(c1, .45, coat=.25, var=.2); x1 = L * .43; h1 = al(1)
    plancha([(x1 - .10, h1 * .8), (x1 + .16 * L * .55, .150 * L), (x1 + .155 * L, .165 * L), (x1 + .095 * L, 0), (x1 + .155 * L, -.165 * L), (x1 + .16 * L * .55, -.150 * L), (x1 - .10, -h1 * .8)], .06, fin, g, bisel=.01)
    for a, b, k in ([(.36, .52, .085), (.68, .78, .045)] if nd == 1 else [(.24, .38, .085), (.42, .60, .075), (.64, .80, .06)]): xa, xb = (a - .5) * L * .86, (b - .5) * L * .86; plancha([(xa, al(a) * .9), (xa + (xb - xa) * .30, al(a) + k * L), (xb, al(b) * .95)], .045, fin, g, bisel=.008)
    xa, xb = (.62 - .5) * L * .86, (.76 - .5) * L * .86; plancha([(xa, -al(.62) * .92), (xa + .08 * L, -al(.62) - .045 * L), (xb, -al(.76) * .92)], .045, fin, g, bisel=.008)
    w = al(.27) * W / H; plancha([(0, 0), (.13 * L, .035 * L), (.12 * L, -.045 * L)], .035, fin, g, ((.24 - .5) * L * .86, -.02 * L, w * .93), (0, -.35, -.25), bisel=.006)
    ue = .095; xe = (ue - .5) * L * .86; we = al(ue) * W / H * .80; esfera(.026 * L, mat('#F2E7B8', .2, coat=.6), (xe, .022 * L, we), g, (1, 1, .55), seg=32); esfera(.0155 * L, mat('#0b0b0c', .08, coat=.9), (xe, .022 * L, we + .010 * L), g, (1, 1, .5), seg=28)
    tubo([((.004 - .5) * L * .86, -.006 * L, .012 * L), ((.03 - .5) * L * .86, -.020 * L, al(.03) * W / H * .80), ((.055 - .5) * L * .86, -.026 * L, al(.055) * W / H * .90)], .006 * L, mat('#2A2F33', .5), g); return g
