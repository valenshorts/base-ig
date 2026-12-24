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


def pinta(w, h, fondo, textos, sal=None, maxw=.92):
    """Imagen con textos centrados: [(texto, y 0-1, tamaño relativo al alto, color, fuente)]"""
    im = Image.new('RGB', (w, h), fondo); d = ImageDraw.Draw(im)
    for tx, y, s, c, *f in textos:
        n = f[0] if f else 'ArchivoBlack.ttf'; q = h * s
        while d.textlength(tx, font=F_(n, q)) > w * maxw: q *= .96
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
def banana(pos, giro=0, esc=1, padre=None, incl=0, cab=0, R=2.25, ang=1.62, r=.35):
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
    for i in range(10): a = (i + .5) / 10 * 2 * math.pi; q = grupo((0, .755, 0), g, (0, a, 0)); esfera(.18, pu, (0, 0, .385), q, (1.12, .12, 1.72), seg=26)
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
    def f(u, v): t = 2 * math.pi * v; a = u * math.pi; r = .82 * math.sin(a) ** .82 * (1 + .06 * math.sin(2 * t + 1) + .05 * math.sin(3 * t + u * 6) + .05 * math.sin(u * 9 + t)); return (r * math.cos(t), .02 + (1 - math.cos(a)) * 1.04, r * math.sin(t) * .88)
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
    for i, (x, y, z, a) in enumerate(((.05, .56, .30, -.95), (.50, .44, .62, -.72), (.98, .30, .92, -.46))): s = grupo((x, y, z), g, (-a, .35, 0)); torno([(0, -.05), (.59, -.05), (.605, 0), (.59, .05), (0, .05)], m, (0, 0, 0), s, 64)
    return g


PEZ = {'caballa': ('#17506B', '#E9EEF0', 'rayas', .150, .125, 1), 'merluza': ('#8C949C', '#EDEFF0', '', .135, .115, 1), 'bacalao': ('#8A7A4A', '#EFEBDD', 'manchas', .165, .135, 3), 'salmon': ('#5E7A8C', '#F2E3DC', 'puntos', .165, .125, 1)}


def paso(x, a, b):
    """Escalón suave de 0 a 1 entre a y b (si a > b, baja)."""
    k = max(0, min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k)


def pescado(pos, tipo='caballa', largo=5.4, giro=0, esc=1, padre=None, incl=0, cab=0):
    """De perfil, cabeza a la izquierda. tipo: caballa, merluza, bacalao, salmon, lenguado (plano)."""
    g = G(pos, giro, esc, padre, incl, cab, 'pescado'); L = largo
    if tipo == 'lenguado':
        R = lambda u: .25 * L * math.sin(math.pi * u ** .82) ** .72
        sup(lambda u, v: (lambda t: ((u - .5) * L * .84, math.sin(t) * R(u), math.cos(t) * .16 * math.sin(math.pi * u) ** .5))(2 * math.pi * v), lambda u, v: mez('#8B6B42', '#5E4527', .8 * paso(math.sin(u * 23 + math.sin(v * 30) * 1.3) * math.sin(v * 40 + u * 9), .52, .72)), mat_vc(.42, coat=.35, bump=.35, bump_esc=30, var=.25, var_esc=4), 240, 240, g); al = mat('#6E5230', .5, coat=.2)
        n = 40; ar = [((u - .5) * L * .84, R(u)) for u in [.10 + i / n * .84 for i in range(n + 1)]]
        for s in (1, -1): plancha([(x, s * y * .97) for x, y in ar] + [(x, s * (y + .20 + .05 * math.sin(i * 2.2)) * 1.0) for i, (x, y) in list(enumerate(ar))[::-1]], .05, al, g, bisel=0)
        plancha([(L * .40, .12), (L * .52, .40), (L * .54, 0), (L * .52, -.40), (L * .40, -.12)], .05, al, g, bisel=.01)
        for x, y in ((-L * .335, .17), (-L * .315, -.16)): esfera(.10, mat('#D9C08A', .3), (x, y, .15), g, seg=24); esfera(.055, mat('#0b0b0c', .1, coat=.8), (x, y, .225), g, (1, 1, .6), seg=20)
        return g
    c1, c2, dib, H, W, nd = PEZ[tipo]; al = lambda u: H * L * math.sin(math.pi * min(1, u * 1.04) ** .62) ** .80 * (1 - .10 * u) + .035 * L * (u > 0) * (1 - u) * .3 + (.028 * L if u > .86 else 0) * (u - .86) / .14
    def f(u, v): t = 2 * math.pi * v; h = al(u); w = h * W / H; s = math.sin(t); return ((u - .5) * L * .86, h * s * (1 if s > 0 else 1.02), w * math.cos(t) * .92)
    def col(u, v):
        s = math.sin(2 * math.pi * v); k = (s + .02) / .30; c = mez(c2, c1, k)
        if dib == 'rayas': c = mez(c, '#06202C', paso(math.sin(u * 62 + math.sin(s * 7) * 1.6), .10, .40) * paso(s, .08, .16) * paso(u, .19, .22) * paso(u, .96, .93))
        if dib == 'manchas': c = mez(c, '#54461F', .75 * paso(math.sin(u * 47 + s * 5) * math.sin(s * 11 + u * 13), .34, .56) * paso(s, -.24, -.14))
        if dib == 'puntos': c = mez(c, '#1D2A33', paso(math.sin(u * 80) * math.sin(s * 16 + u * 30), .60, .78) * paso(s, .20, .30))
        g_ = .185 + .022 * (1 - s * s)
        c = mez(c, '#30383D', .5 * paso(abs(u - g_ - .006), .009, .004) * paso(s, -.86, -.74) * paso(s, .68, .56))
        return c
    sup(f, col, mat_vc(.25, coat=.55, metal=.22, bump=.12, bump_esc=70, var=.08, var_esc=3), 420, 300, g); fin = mat(c1, .45, coat=.25, var=.2); x1 = L * .43; h1 = al(1)
    plancha([(x1 - .10, h1 * .8), (x1 + .16 * L * .55, .150 * L), (x1 + .155 * L, .165 * L), (x1 + .095 * L, 0), (x1 + .155 * L, -.165 * L), (x1 + .16 * L * .55, -.150 * L), (x1 - .10, -h1 * .8)], .06, fin, g, bisel=.01)
    for a, b, k in ([(.36, .52, .085), (.68, .78, .045)] if nd == 1 else [(.24, .38, .085), (.42, .60, .075), (.64, .80, .06)]): xa, xb = (a - .5) * L * .86, (b - .5) * L * .86; plancha([(xa, al(a) * .9), (xa + (xb - xa) * .30, al(a) + k * L), (xb, al(b) * .95)], .045, fin, g, bisel=.008)
    xa, xb = (.62 - .5) * L * .86, (.76 - .5) * L * .86; plancha([(xa, -al(.62) * .92), (xa + .08 * L, -al(.62) - .045 * L), (xb, -al(.76) * .92)], .045, fin, g, bisel=.008)
    w = al(.27) * W / H; plancha([(0, 0), (.13 * L, .035 * L), (.12 * L, -.045 * L)], .035, fin, g, ((.24 - .5) * L * .86, -.02 * L, w * .93), (0, -.35, -.25), bisel=.006)
    ue = .095; xe = (ue - .5) * L * .86; we = al(ue) * W / H * .80; esfera(.026 * L, mat('#F2E7B8', .2, coat=.6), (xe, .022 * L, we), g, (1, 1, .55), seg=32); esfera(.0155 * L, mat('#0b0b0c', .08, coat=.9), (xe, .022 * L, we + .010 * L), g, (1, 1, .5), seg=28)
    tubo([((.004 - .5) * L * .86, -.006 * L, .012 * L), ((.03 - .5) * L * .86, -.020 * L, al(.03) * W / H * .80), ((.055 - .5) * L * .86, -.026 * L, al(.055) * W / H * .90)], .006 * L, mat('#2A2F33', .5), g); return g


# ---------- botellas, vasos, latas, cajas
def mat_agua(tinte='#8FD3F6', opaco=.62):
    """Agua de estudio: celeste limpio y brillante, medio transparente (sin el gris que da el vidrio común)."""
    m = bpy.data.materials.new('agua'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; c = lin(tinte); b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = .06; b.inputs['Coat Weight'].default_value = .8; b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = .42
    t = nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = tuple(.80 + .20 * x for x in c[:3]) + (1,); x = nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = opaco; nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(b.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], nt.nodes['Material Output'].inputs[0]); return m


def agua(pos, nivel=.86, r=.66, h=2.25, padre=None, tinte='#8FD3F6'):
    """Vaso de 250 ml con agua."""
    g = vaso(pos, None, r=r, h=h, padre=padre); k = lambda y: r * (.80 + .148 * (y - .16) / (h - .16)) - .012; hn = h * nivel
    torno([(0, .15), (k(.16) * .96, .15), (k(.2), .2), (k(hn), hn), (k(hn) - .03, hn + .012), (0, hn + .005)], mat_agua(tinte), (0, 0, 0), g, 96); return g


def botella(pos, r=.82, h=5.3, nivel=.93, giro=0, esc=1, padre=None, tapa=LIMA, manija=False, liquido='#8FD3F6', opaco=.55, cuello=.30, incl=0, cab=0):
    """Botella o bidón de agua."""
    g = G(pos, giro, esc, padre, incl, cab, 'botella'); hc = h * .70; hs = h * .87; ond = lambda y: 1 - .022 * (1 if .12 < y / hc < .92 else 0) * (.5 + .5 * math.cos(y * 5.2))
    P = [(0, .06), (r * .55, .05), (r * .72, 0), (r * .93, .05), (r, .22)] + [(r * ond(hc * i / 40), hc * i / 40) for i in range(3, 41)] + [(r * (1 - (i / 10) ** 2.1) + cuello * (i / 10) ** 2.1, hc + (hs - hc) * (i / 10)) for i in range(1, 11)] + [(cuello, h * .93)]
    torno(P, mat_vidrio('#EAF6FF', .05, .04), (0, 0, 0), g, 96); hn = h * nivel * .90
    if liquido: L = [(0, .10)] + [(max(0, a - .035), max(b, .10)) for a, b in P[1:] if b < hn]; torno(L + [(L[-1][0], hn), (0, hn)], mat_agua(liquido, opaco), (0, 0, 0), g, 96)
    t = mat(tapa, .4, coat=.25); torno(redondo(cuello * 1.22, h * .075, .04, 6), t, (0, h * .955, 0), g, 64)
    for i in range(26): a = i / 26 * 2 * math.pi; caja(.03, h * .055, .03, t, (math.cos(a) * cuello * 1.22, h * .953, math.sin(a) * cuello * 1.22), g, (0, -a, 0), .008, 2)
    if manija: arco(r * .42, .075, math.pi, mat('#ffffff', .4), (0, h * .90, 0), g)
    return g


def aceite(pos, giro=0, esc=1, padre=None, nivel=.78, incl=0, cab=0, tapa=True):
    g = G(pos, giro, esc, padre, incl, cab, 'aceite'); P = [(0, .05), (.60, .04), (.70, .10), (.72, .25), (.72, 3.05), (.68, 3.35), (.45, 3.75), (.27, 4.05), (.22, 4.3), (.215, 4.95)]; torno(P, mat_vidrio('#F3F6E4', .06, .03), (0, 0, 0), g, 96); hn = 3.75 * nivel
    torno([(0, .10), (.62, .10), (.68, .25), (.68, hn), (0, hn)], mat('#D8A712', .12, coat=.4, sss=.35, sss_col='#ffc928', emi=.35), (0, 0, 0), g, 96); torno(redondo(.27, .55, .05), mat(NEGRO, .4, coat=.2), (0, 5.05, 0), g, 64) if tapa else None
    envuelto(.728, 1.35, mat_img(pinta(2600, 780, '#F3F2ED', [('ACEITE', .40, .42, '#0B0B0C'), ('DE OLIVA', .74, .17, '#5E7F12', 'Montserrat-900.ttf')], maxw=.40), .5), 1.55, g); return g


def lata_bebida(pos, texto='GASEOSA', sub='354 ML', color='#C1272D', giro=0, esc=1, padre=None, incl=0):
    """Lata común de gaseosa, sin marca (354 ml: 12,2 cm × 6,6 cm)."""
    g = G(pos, giro, esc, padre, incl, nombre='lata'); me = mat('#d6dade', .22, 1); r = .66; h = 2.44; torno([(0, .06), (r * .70, .0), (r * .82, .04), (r, .22), (r, h - .26), (r * .82, h - .05), (r * .84, h), (r * .78, h), (r * .76, h - .06), (0, h - .06)], me, (0, 0, 0), g, 128)
    im = Image.new('RGB', (2400, 1100), color); d = ImageDraw.Draw(im)
    for i in range(5): d.polygon([(0, 760 + i * 84), (2400, 560 + i * 84), (2400, 590 + i * 84), (0, 790 + i * 84)], fill=(255, 255, 255) if i % 2 == 0 else tuple(int(c * .8) for c in im.getpixel((5, 5))))
    s = 330
    while d.textlength(texto, font=F_('ArchivoBlack.ttf', s)) > 760: s -= 5
    d.text((1200, 370), texto, font=F_('ArchivoBlack.ttf', s), fill='#fff', anchor='mm'); q = tmp('gaseosa'); im.save(q); envuelto(r + .004, h - .50, mat_img(q, .28, coat=.5), (h - .04) / 2, g)
    t = grupo((0, h - .045, .16), g, (0, 0, 0)); torno([(.10, 0), (.19, .02), (.10, .04)], me, (0, 0, .05), t, 32, esc=(1, 1, 1.5)); return g


def cerveza(pos, giro=0, esc=1, padre=None, cara=None, mira='cam', gesto=None):
    """Pinta de cerveza con espuma."""
    g = G(pos, giro, esc, padre, nombre='cerveza'); h = 3.0; R = lambda y: .66 + .24 * (y / h) ** 1.25; torno([(0, 0), (.62, 0), (.66, .05)] + [(R(h * i / 20), h * i / 20) for i in range(2, 21)] + [(R(h) - .05, h), (R(.3) - .06, .28), (0, .24)], mat_vidrio('#ffffff', .03, .02), (0, 0, 0), g, 96); hn = h * .80
    torno([(0, .26)] + [(R(max(.26, hn * i / 16)) - .062, max(.27, hn * i / 16)) for i in range(1, 17)] + [(0, hn)], mat('#E79A12', .15, coat=.3, sss=.3, sss_col='#ffb020', emi=.42), (0, 0, 0), g, 96); es = mat('#FFFBF0', .8, bump=.6, bump_esc=30, sss=.2)
    torno([(R(hn) - .062, hn - .03), (R(h) - .055, h + .02), (R(h) - .02, h + .14), (R(h) - .16, h + .30), (0, h + .36)], es, (0, 0, 0), g, 96)
    for i in range(16): a = random.random() * 6.283; q = .30 + random.random() * .42; o = esfera(.16 + random.random() * .12, es, (q * math.cos(a), h + .20 + random.random() * .10, q * math.sin(a)), g, seg=24)
    bu = mat('#FFE9B0', .2, emi=.8)
    for i in range(60): a = (random.random() - .5) * 2.4; y = .4 + random.random() * (hn - .6); esfera(.012 + random.random() * .018, bu, ((R(y) - .055) * math.sin(a), y, (R(y) - .055) * math.cos(a)), g, seg=8)
    if cara: cara3d(g, (0, 1.72, R(1.72) - .10), .80, cara, mira, parpado='#C97F0C', ceja='#6B3E05', boca='#5A2E05')
    if gesto: brazos3d(g, .74, 1.1, .1, gesto, .95)
    return g


def carton(pos, texto='SOJA', color='#7FB23A', giro=0, esc=1, padre=None, tinta='#ffffff', sub='BEBIDA VEGETAL', dibujo=None):
    """Caja de bebida vegetal de 1 litro, sin marca."""
    g = G(pos, giro, esc, padre, nombre='carton'); w, h, d = 1.62, 3.55, 1.25; W, H = 900, int(900 * h / w); im = Image.new('RGB', (W, H), color); q = ImageDraw.Draw(im); q.rectangle((0, int(H * .60), W, H), fill='#F7F5EE'); s = 300
    while q.textlength(texto, font=F_('ArchivoBlack.ttf', s)) > W * .84: s -= 4
    q.text((W / 2, H * .33), texto, font=F_('ArchivoBlack.ttf', s), fill=tinta, anchor='mm'); q.text((W / 2, H * .47), sub, font=F_('Montserrat-900.ttf', 66), fill=tinta, anchor='mm')
    if dibujo: dibujo(q, W, H)
    q.text((W / 2, H * .955), '1 LITRO', font=F_('Montserrat-900.ttf', 52), fill='#0B0B0C', anchor='mm'); ru = tmp('carton'); im.save(ru); m = mat(color, .38, coat=.25); caja(w, h, d, m, (0, h / 2, 0), g, bisel=.035); imagen(ru, w - .06, h - .06, g, (0, h / 2, d / 2 + .004), rug=.38, coat=.25)
    plancha([(-d / 2, 0), (d / 2, 0), (d / 2, .10), (-d / 2, .62)], w, m, g, (0, h - .01, 0), (0, -math.pi / 2, 0), bisel=.03); torno(redondo(.27, .24, .04), mat('#ffffff', .4, coat=.2), (0, h + .50, -.06), grupo((0, 0, 0), g, (0, 0, 0)), 48, (.42, 0, 0)); return g


def cuchara(pos, giro=0, esc=1, padre=None, contenido=None, largo=3.0, a=.66, b=.46, h=.22, incl=0, cab=0, color='#dfe3e8', monte=.16):
    """Cuchara de metal; mango hacia la derecha. contenido: 'aceite' o un color de polvo."""
    g = G(pos, giro, esc, padre, incl, cab, 'cuchara'); me = mat(color, .16, 1)
    f = lambda k: (lambda u, v: (a * k * math.sin(u * math.pi / 2) * math.cos(2 * math.pi * v) * (1 + .10 * math.cos(2 * math.pi * v)), h - h * k * math.cos(u * math.pi / 2), b * k * math.sin(u * math.pi / 2) * math.sin(2 * math.pi * v)))
    o = sup(f(1), None, me, 24, 72, g); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .035; s.offset = 1
    sup(lambda u, v: (a * .96 + u * largo, h - .02 + .30 * math.sin(min(1, u * 1.6) * math.pi / 2) * (1 - .35 * u) + (.022 + .012 * (1 - u)) * math.cos(2 * math.pi * v), (.075 + .10 * u ** 2.2 + .10 * max(0, 1 - u * 9)) * (1 if u < .97 else max(.0, 1 - ((u - .97) / .03) ** 2) ** .5) * math.sin(2 * math.pi * v)), None, me, 60, 28, g)
    if contenido == 'aceite': m = mat('#E5AE14', .04, coat=1, sss=.25, sss_col='#ffc928', emi=.28); sup(lambda u, v: (a * .985 * u * math.cos(2 * math.pi * v) * (1 + .10 * math.cos(2 * math.pi * v)), h - .015 + .035 * (1 - u ** 6), b * .985 * u * math.sin(2 * math.pi * v)), None, m, 16, 72, g)
    elif contenido: m = mat(contenido, .95, bump=.6, bump_esc=60, sss=.1); o = sup(lambda u, v: (a * .97 * u * math.cos(2 * math.pi * v) * (1 + .10 * math.cos(2 * math.pi * v)), h - .02 + monte * math.cos(u * math.pi / 2) ** 1.3, b * .97 * u * math.sin(2 * math.pi * v)), None, m, 30, 96, g); rugoso(o, .035, .12)
    return g


def salero(pos, giro=0, esc=1, padre=None, cara=None, mira='cam', gesto=None, incl=0, cab=0, nivel=.68):
    g = G(pos, giro, esc, padre, incl, cab, 'salero'); h = 2.7; R = lambda y: .98 - .20 * (y / h) ** 1.2; torno([(0, 0), (.90, 0), (.97, .07)] + [(R(h * i / 16), h * i / 16) for i in range(1, 17)] + [(R(h) - .05, h), (.88, .14), (0, .12)], mat_vidrio('#F4FAFF', .07, .03), (0, 0, 0), g, 10 if False else 96)
    hn = h * nivel; o = torno([(0, .14)] + [(R(max(.14, hn * i / 14)) - .055, max(.15, hn * i / 14)) for i in range(1, 15)] + [(0, hn + .10)], mat('#ffffff', .95, bump=.7, bump_esc=70, sss=.15, emi=.12), (0, 0, 0), g, 96); me = mat('#d4d8dd', .24, 1); torno([(R(h) + .03, -.10), (R(h) + .05, 0), (R(h) + .05, .30), (R(h) - .02, .52), (.45, .76), (0, .84)], me, (0, h, 0), g, 96); ng = mat('#0b0b0c', .7)
    for q, n in ((0, 1), (.24, 6), (.46, 10)):
        for i in range(n): a = i / n * 6.283 + q; y = h + .84 - .08 * (q / .45) ** 2 - .0; esfera(.052, ng, (q * math.cos(a), y - .004 - (.03 if q > .4 else 0), q * math.sin(a)), g, (1, .4, 1), seg=14)
    if cara: cara3d(g, (0, 1.62, R(1.62) - .12), .86, cara, mira, parpado='#cfd6dc', ceja=NEGRO, boca=NEGRO)
    if gesto: brazos3d(g, .92, 1.1, .12, gesto)
    return g


# ---------- medir y contar
def balanza(pos, texto='100 g', giro=0, esc=1, padre=None, color='#17171a', w=3.5, d=3.3, plato_r=1.45):
    """Balanza de cocina con pantalla (el número se ve de frente). Lo que se pesa va en z = pos.z + .60·esc."""
    g = G(pos, giro, esc, padre, nombre='balanza'); m = mat(color, .38, coat=.25); caja(w, .40, d, m, (0, .20, 0), g, bisel=.10, seg=6); torno(redondo(plato_r, .10, .04), mat('#dfe3e8', .22, 1), (0, .53, -.12), g, 128); torno([(0, 0), (.5, 0), (.5, .1), (0, .1)], mat('#3a3a3f', .5), (0, .39, -.12), g, 48)
    t = grupo((0, .30, d / 2 + .06), g, (-.62, 0, 0)); caja(w * .72, .74, .16, m, (0, 0, 0), t, bisel=.06, seg=5); imagen(pinta(1200, 340, '#0A0E05', [(texto, .52, .78, LIMA)]), w * .64, .60, t, (0, 0, .084), rug=.25, emi=1.5); return g


def balanza_bano(pos, texto='70,0', giro=0, esc=1, padre=None, color='#17171a', w=3.0, d=2.7):
    """Balanza de baño: el personaje se para en z = pos.z + .34·esc."""
    g = G(pos, giro, esc, padre, nombre='balanza'); m = mat(color, .3, coat=.4); caja(w, .32, d, m, (0, .16, 0), g, bisel=.12, seg=6); caja(w * .80, .02, d * .66, mat('#3a3a3f', .7, bump=.4, bump_esc=60), (0, .325, -.12), g, bisel=.01); t = grupo((0, .27, d / 2 + .10), g, (-.55, 0, 0)); caja(w * .70, .80, .16, m, (0, 0, 0), t, bisel=.06, seg=5)
    imagen(pinta(1300, 420, '#0A0E05', [(texto, .52, .80, LIMA)]), w * .60, .62, t, (0, 0, .084), rug=.25, emi=1.5); return g


def balanza_platos(pos, ang=0, esc=1, padre=None, L=2.35, H=4.6, color='#17171a', detalle=LIMA, r=1.25, caida=2.5):
    """Balanza de dos platillos. ang>0 → baja el derecho. Devuelve (grupo, izq, der): dónde apoyar cosas, en coordenadas de Blender."""
    g = G(pos, 0, esc, padre, nombre='balanza'); m = mat(color, .35, coat=.3); la = mat(detalle, .35, coat=.3); torno([(0, 0), (1.25, 0), (1.3, .06), (1.25, .16), (.35, .34), (.16, .55), (.12, .9), (.10, H - .3), (.16, H), (0, H + .05)], m, (0, 0, 0), g, 96); esfera(.24, la, (0, H, 0), g, seg=40); b = grupo((0, H, 0), g, (0, 0, -ang)); caja(L * 2 + .3, .17, .17, m, (0, 0, 0), b, bisel=.06); capsula(.04, .9, la, (0, -.42, .14), b); out = []
    for s in (-1, 1):
        x, y = s * L * math.cos(ang), H - s * L * math.sin(ang); esfera(.11, la, (s * L, 0, 0), b, seg=24); yp = y - caida
        for k in range(3): a = k / 3 * 6.283 + .5; tubo([(x, y - .02, 0), (x + r * .93 * math.cos(a), yp + .16, r * .93 * math.sin(a))], .018, mat('#8d9298', .3, 1), g, res=4)
        torno([(0, 0), (r * .6, .01), (r * .9, .08), (r, .19), (r * .985, .20), (r * .88, .12), (r * .6, .05), (0, .045)], mat('#dfe3e8', .2, 1), (x, yp, 0), g, 96); out.append((pos[0] + x * esc, pos[1], pos[2] + (yp + .05) * esc))
    return g, out[0], out[1]


def dias(pos, activos=(), lado=.80, paso=.86, letras='LMMJVSD', padre=None, encendido=LIMA, apagado='#26262b', tinta_on=NEGRO, tinta_off='#77777f', profundo=None, giro=0):
    """Los 7 días de la semana en cubos. Devuelve la posición de arriba de cada cubo (Blender)."""
    g = G(pos, giro, 1, padre, nombre='dias'); on, off, ti, to = mat(encendido, .38, coat=.25), mat(apagado, .45, coat=.15), mat(tinta_on, .5), mat(tinta_off, .5); out = []; p = profundo or lado
    for i, c in enumerate(letras):
        x = (i - (len(letras) - 1) / 2) * paso; a = i in activos; caja(lado, lado, p, on if a else off, (x, lado / 2, 0), g, bisel=.045, seg=5); texto3d(c, lado * .74, ti if a else to, (x, lado * .235, p / 2 + .004), g, prof=.03, bisel=.006); out.append((pos[0] + x, pos[1], pos[2] + lado))
    return out


def cronometro(pos, texto='30', sub='MIN', r=1.5, giro=0, esc=1, padre=None, color=NEGRO, aro=LIMA, aguja=None, cab=0, incl=0, parte=None):
    """Cronómetro de frente. aguja = 0–1 de la vuelta; parte = 0–1 de la esfera pintada en lima."""
    g = G(pos, giro, esc, padre, incl, cab, 'cronometro'); m = mat(color, .32, coat=.4); y = r + .06; d = grupo((0, y, 0), g, (math.pi / 2, 0, 0)); torno(redondo(r, .52, .14, 10), m, (0, 0, 0), d, 128); torno([(r * .90, .262), (r * .985, .275), (r * .985, .22), (r * .90, .22)], mat(aro, .35, coat=.3), (0, 0, 0), d, 128)
    S = 1400; im = Image.new('RGB', (S, S), '#FFFFFF'); q = ImageDraw.Draw(im); c = S / 2
    if parte: q.pieslice((c * .10, c * .10, S - c * .10, S - c * .10), -90, -90 + 360 * parte, fill=LIMA)
    for i in range(60): a = i / 60 * 2 * math.pi; k = i % 5 == 0; r1 = c * .95; r0 = c * (.80 if k else .88); q.line((c + r0 * math.sin(a), c - r0 * math.cos(a), c + r1 * math.sin(a), c - r1 * math.cos(a)), fill='#0B0B0C', width=26 if k else 9)
    if texto: q.text((c, c * (.97 if not sub else .90)), texto, font=F_('ArchivoBlack.ttf', c * (.80 if len(texto) < 3 else .62)), fill='#0B0B0C', anchor='mm')
    if sub: q.text((c, c * 1.42), sub, font=F_('Montserrat-900.ttf', c * .22), fill='#0B0B0C', anchor='mm')
    al = Image.new('L', (S, S), 0); ImageDraw.Draw(al).ellipse((4, 4, S - 4, S - 4), fill=255); im.putalpha(al); ru = tmp('crono'); im.save(ru); imagen(ru, r * 1.82, r * 1.82, g, (0, y, .268), rug=.3, coat=.4, alfa=True)
    if aguja is not None: a = grupo((0, y, .30), g, (0, 0, -aguja * 2 * math.pi)); capsula(.045, r * .72, mat('#E5302A', .35, coat=.3), (0, r * .30, 0), a); esfera(.10, mat('#E5302A', .35, coat=.3), (0, 0, 0), a, (1, 1, .5), seg=24)
    e = 1 if r > .8 else r / 1.05; torno(redondo(.20 * e, .30 * e, .05 * e), m, (0, y + r + .14 * e, 0), g, 48); torno(redondo(.33 * e, .26 * e, .06 * e), mat(aro, .35, coat=.3), (0, y + r + .40 * e, 0), g, 64)
    for s in (-1, 1): b = grupo((0, y, 0), g, (0, 0, s * .72)); torno(redondo(.16 * e, .30 * e, .05 * e), m, (0, r + .10 * e, 0), b, 40)
    return g


def reloj_pared(pos, h=8, mn=0, r=1.0, giro=0, esc=1, padre=None, aro=NEGRO, fondo='#FFFFFF', tinta='#0B0B0C', cab=0):
    """Reloj de agujas de frente."""
    g = G(pos, giro, esc, padre, 0, cab, 'reloj'); y = r + .02; d = grupo((0, y, 0), g, (math.pi / 2, 0, 0)); torno(redondo(r, .30, .10, 8), mat(aro, .35, coat=.4), (0, 0, 0), d, 128); S = 1000; c = S / 2; im = Image.new('RGB', (S, S), fondo); q = ImageDraw.Draw(im)
    for i in range(12): a = i / 12 * 2 * math.pi; k = i % 3 == 0; q.line((c + c * (.74 if k else .82) * math.sin(a), c - c * (.74 if k else .82) * math.cos(a), c + c * .92 * math.sin(a), c - c * .92 * math.cos(a)), fill=tinta, width=34 if k else 16)
    for ang, L, w in (((h % 12 + mn / 60) / 12, .50, 46), (mn / 60, .74, 32)): a = ang * 2 * math.pi; q.line((c - c * .08 * math.sin(a), c + c * .08 * math.cos(a), c + c * L * math.sin(a), c - c * L * math.cos(a)), fill=tinta, width=w)
    q.ellipse((c - 42, c - 42, c + 42, c + 42), fill=tinta); al = Image.new('L', (S, S), 0); ImageDraw.Draw(al).ellipse((3, 3, S - 3, S - 3), fill=255); im.putalpha(al); ru = tmp('reloj'); im.save(ru); imagen(ru, r * 1.80, r * 1.80, g, (0, y, .156), rug=.35, coat=.3, alfa=True); return g


def torre(pos, n, color=LIMA, lado=.62, gap=.05, padre=None, m=None, ancho=None, vivo=0):
    """n cubos apilados (energía, gramos…). n puede tener decimales: el último sale más bajo."""
    g = G(pos, padre=padre, nombre='torre'); m = m or mat(color, .36, coat=.3, emi=vivo); y = 0; q = n
    while q > .01: k = min(1, q); caja(ancho or lado * 1.6, lado * k, ancho or lado * 1.6, m, (0, y + lado * k / 2, 0), g, bisel=min(.05, lado * k * .3), seg=5); y += lado * k + gap; q -= 1
    return pos[2] + y


def bloque(pos, texto, m, lado=1.96, giro=0, esc=1, padre=None, tinta='#ffffff', bisel=.16):
    """Cubo de 1 kg de algo (el lado sale de la densidad)."""
    g = G(pos, giro, esc, padre, nombre='bloque'); caja(lado, lado, lado, m, (0, lado / 2, 0), g, bisel=bisel, seg=8); 
    if texto: texto3d(texto, lado * .34, mat(tinta, .4, coat=.2), (0, lado * .38, lado / 2 - .01), g, prof=.07, bisel=.012)
    return g


def mat_musculo():
    m = mat('#A8252C', .34, coat=.45, sss=.25, sss_col='#ff3030', bump=.5, bump_esc=5); nt = m.node_tree; b = nt.nodes['Principled BSDF']; w = nt.nodes.new('ShaderNodeTexWave'); w.bands_direction = 'X'; w.inputs['Scale'].default_value = 3.6; w.inputs['Distortion'].default_value = 3.5; w.inputs['Detail'].default_value = 4; r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .0, lin('#8E1720'); e[1].position, e[1].color = .7, lin('#B92C33'); tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], w.inputs['Vector']); nt.links.new(w.outputs['Fac'], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); return m


def mat_grasa(): return mat('#F6D06A', .30, coat=.5, sss=.4, sss_col='#ffd060', bump=.55, bump_esc=4.5, var=.08, var_esc=3)


# ---------- disfraces (para los personajes: pos es la del personaje)
def _sobre(pos, giro=0, esc=1, incl=0): return grupo((pos[0], pos[2], -pos[1]), None, (0, giro, incl), esc, 'extra')


def bigote(pos, giro=0, esc=1, y=1.36, z=1.02, padre=None, incl=0, color='#17120E', ancho=1.0):
    g = grupo((0, y, z), padre or _sobre(pos, giro, esc), (0, 0, incl)); m = mat(color, .6, coat=.12, bump=.6, bump_esc=26)
    for s in (-1, 1):
        n = 18; pts = [(s * ancho * (.02 + .64 * (i / n)), -.02 - .15 * math.sin(i / n * 2.2) + .30 * (i / n) ** 3.2, -.09 * (i / n) ** 2) for i in range(n + 1)]; tubo(pts, .14, m, g, radios=[(.72 + .5 * math.sin(min(1, i / n * 1.5) * math.pi)) * (1 - (i / n) ** 2.6) + .05 for i in range(n + 1)])
    return g


def lentes(pos, giro=0, esc=1, y=1.84, z=1.06, padre=None, color='#0b0b0c', marco=LIMA):
    g = grupo((0, y, z), padre or _sobre(pos, giro, esc)); m = mat(color, .06, coat=1); f = mat(marco, .3, coat=.3)
    for s in (-1, 1):
        q = grupo((s * .40, 0, 0), g, (0, s * .28, 0)); pts = [(.37 * math.copysign(abs(math.cos(t)) ** .55, math.cos(t)), .25 * math.copysign(abs(math.sin(t)) ** .6, math.sin(t)) - .02) for t in [i / 40 * 2 * math.pi for i in range(40)]]
        plancha(pts, .07, m, q, (0, 0, .04), bisel=.02); plancha([(x * 1.16, yy * 1.20) for x, yy in pts], .07, f, q, (0, 0, 0), bisel=.02); caja(.09, .08, .75, f, (s * .44, .06, -.38), q, bisel=.02)
    caja(.22, .07, .07, f, (0, .04, .0), g, bisel=.02); return g


def birrete(pos, giro=0, esc=1, y=2.95, padre=None, incl=.06):
    g = grupo((0, y, 0), padre or _sobre(pos, giro, esc), (0, 0, incl)); m = mat('#17171a', .7, coat=.1); torno([(0, 0), (.80, 0), (.86, .34), (0, .36)], m, (0, 0, 0), g, 72); caja(2.15, .09, 2.15, m, (0, .40, 0), g, (0, math.pi / 4, 0), .02); l = mat(LIMA, .5, coat=.1); torno(redondo(.10, .09, .02), l, (0, .48, 0), g, 32); tubo([(0, .48, 0), (.55, .49, .45), (.98, .44, .82), (1.02, .05, .86), (1.02, -.25, .86)], .03, l, g); torno([(.02, .1), (.09, 0), (.12, -.42), (0, -.42)], l, (1.02, -.28, .86), g, 24); return g


def vincha(pos, giro=0, esc=1, y=2.28, r=1.02, padre=None, color='#ffffff', raya=LIMA):
    g = grupo((0, y, 0), padre or _sobre(pos, giro, esc)); torno([(r, -.17), (r + .07, -.12), (r + .085, 0), (r + .07, .12), (r, .17)], mat(color, .95, bump=.9, bump_esc=60), (0, 0, 0), g, 96); torno([(r + .080, -.045), (r + .092, 0), (r + .080, .045)], mat(raya, .8, bump=.5, bump_esc=60), (0, 0, 0), g, 96); return g


def gota(pos, esc=1, padre=None, incl=0, color='#5FB9EE'):
    g = G(pos, 0, esc, padre, incl, 0, 'gota'); torno([(0, 0), (.16, .03), (.25, .14), (.27, .27), (.21, .42), (.10, .60), (.03, .75), (0, .82)], mat(color, .05, coat=1, sss=.2, sss_col='#7fd0ff', emi=.18), (0, 0, 0), g, 48); return g


def halo(pos, giro=0, esc=1, y=3.45, padre=None, r=.72): g = grupo((0, y, 0), padre or _sobre(pos, giro, esc), (.30, 0, .10)); n = 48; tubo([(r * math.cos(i / n * 6.2832), 0, r * math.sin(i / n * 6.2832)) for i in range(n)], .065, mat('#FFE27A', .3, emi=2.6), g, ciclo=True); return g


# ---------- muebles y escenografía
def reposera(pos, giro=0, esc=1, padre=None, c1=LIMA, c2='#ffffff'):
    """Reposera de playa: el respaldo va hacia atrás (se sienta alguien reclinado)."""
    g = G(pos, giro, esc, padre, nombre='reposera'); ma = mat('#D9A766', .5, coat=.2, var=.15); w = 1.35; perf = [(0, .95, 1.75), (0, .62, .95), (0, .62, .1), (0, 1.05, -.55), (0, 2.1, -1.10), (0, 3.55, -1.72)]
    for s in (-1, 1): tubo([(s * w, y, z) for _, y, z in perf], .075, ma, g); tubo([(s * w, .0, 1.35), (s * w, .7, .55), (s * w, 1.45, -.45)], .07, ma, g); tubo([(s * w, 0, -1.5), (s * w, .62, .0), (s * w, 1.0, 1.1)], .07, ma, g); tubo([(s * (w + .02), 1.55, -.55), (s * (w + .02), 1.55, .45), (s * (w + .02), 1.38, 1.0)], .085, ma, g)
    for y, z in ((.95, 1.75), (3.55, -1.72)): capsula(.075, w * 2, ma, (0, y, z), g, (0, 0, math.pi / 2))
    def f(u, v): x = u * (len(perf) - 1); i = min(int(x), len(perf) - 2); k = x - i; h = lambda a, b, c, d: .5 * (2 * b + (c - a) * k + (2 * a - 5 * b + 4 * c - d) * k * k + (3 * b - a - 3 * c + d) * k ** 3); q = [perf[max(0, min(len(perf) - 1, i + j))] for j in (-1, 0, 1, 2)]; return ((v - .5) * 2 * w * .97, h(*[p[1] for p in q]) - .10 * math.sin(v * math.pi) * math.sin(u * math.pi), h(*[p[2] for p in q]))
    sup(f, lambda u, v: lin(c1) if int(v * 7 + 1e-6) % 2 == 0 else lin(c2), mat_vc(.85, bump=.4, bump_esc=80), 50, 84, g, cerrada=False); return g


def sombrilla(pos, giro=0, esc=1, padre=None, c1=LIMA, c2='#ffffff', incl=.12):
    g = G(pos, giro, esc, padre, incl, nombre='sombrilla'); capsula(.07, 5.6, mat('#ffffff', .4, coat=.2), (0, 2.8, 0), g)
    sup(lambda u, v: (lambda t, r: (r * math.cos(t), 5.85 - 1.05 * (u ** 1.9) + .07 * math.cos(8 * t) * u ** 2, r * math.sin(t)))(2 * math.pi * v, 2.7 * u), lambda u, v: lin(c1) if int(v * 8) % 2 == 0 else lin(c2), mat_vc(.75), 24, 160, g); esfera(.13, mat('#ffffff', .4), (0, 5.92, 0), g, seg=20); return g


def cama(pos, giro=0, esc=1, padre=None, manta=LIMA, w=4.6, d=3.6):
    """Cama vista desde los pies: quien duerme va en pos (queda tapado hasta la panza)."""
    g = G(pos, giro, esc, padre, nombre='cama'); ma = mat('#2B2B30', .5, coat=.2); caja(w + .35, .55, d + .3, ma, (0, .28, .35), g, bisel=.08); caja(w + .5, 3.4, .32, ma, (0, 1.7, -d / 2 + .1), g, bisel=.12, seg=6); bl = mat('#F7F6F1', .9, bump=.35, bump_esc=9); caja(w, .60, d, bl, (0, .80, .35), g, bisel=.18, seg=8)
    al = caja(2.9, 1.55, .80, mat('#FFFFFF', .9, bump=.5, bump_esc=5, sss=.1), (0, 1.95, -d / 2 + .75), g, (-.24, 0, 0), .34, 12); s = al.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1
    ma2 = mat(manta, .92, bump=.55, bump_esc=5, var=.08, sheen=.2); o = caja(w + .28, .95, d * .72, ma2, (0, 1.05, .35 + d * .16), g, bisel=.26, seg=10); rugoso(o, .05, .9); caja(w + .34, .34, .62, mat('#ffffff', .9, bump=.4, bump_esc=7), (0, 1.42, .35 - d * .20), g, bisel=.15, seg=8); return g


def luna(pos, R=1.0, giro=0, esc=1, padre=None, incl=-.35, color='#FFF3C4', emi=1.6):
    g = G(pos, giro, esc, padre, incl, nombre='luna'); n = 40; a0 = 1.05; ext = [(R * math.cos(t), R * math.sin(t)) for t in [a0 + i / n * (2 * math.pi - 2 * a0) for i in range(n + 1)]]; x1, y1 = ext[0]; c = R * .52; r2 = math.hypot(x1 - c, y1); b0 = math.atan2(y1, x1 - c); inte = [(c + r2 * math.cos(t), r2 * math.sin(t)) for t in [b0 + i / n * (2 * math.pi - 2 * b0) for i in range(n + 1)]]; plancha(ext + inte[::-1][1:-1], .26, mat(color, .5, emi=emi), g, bisel=.05, seg=5); return g


def zetas(pos, padre=None, color='#ffffff', tams=(.55, .80, 1.10)):
    g = G(pos, padre=padre, nombre='zetas'); m = mat(color, .4, coat=.2, emi=.25); x = y = 0
    for i, t in enumerate(tams): texto3d('Z', t, m, (x, y, 0), g, (0, 0, -.12 + i * .10), prof=.16, bisel=.02); x += t * .72; y += t * .80
    return g


def cactus(pos, giro=0, esc=1, padre=None, cara='orgullo', mira='cam'):
    g = G(pos, giro, esc, padre, nombre='cactus'); ve = mat('#3F9A4A', .5, coat=.2, var=.12); torno([(0, 0), (.72, 0), (.92, 1.0), (1.02, 1.0), (1.05, 1.06), (1.05, 1.32), (.95, 1.36), (.90, 1.20), (0, 1.18)], mat('#C8673C', .75, bump=.2), (0, 0, 0), g, 80); torno([(.93, 1.17), (0, 1.22)], mat('#4A3222', .95, bump=1, bump_esc=30), (0, 0, 0), g, 60)
    H = 3.35; P = lambda u: (.80 * (1 if u > .06 else .7 + 5 * u) * (max(0, 1 - max(0, (u - .72) / .28) ** 2.2)) ** .5, 1.15 + u * H)
    sup(lambda u, v: (lambda t, q: (q[0] * (1 + .065 * math.cos(14 * t)) * math.cos(t), q[1], q[0] * (1 + .065 * math.cos(14 * t)) * math.sin(t)))(2 * math.pi * v, P(u)), None, ve, 60, 168, g); pu = mat('#F6F3D8', .6)
    for i in range(14):
        a = i / 14 * 2 * math.pi
        for k in range(8): u = .10 + k * .10; r, y = P(u); capsula(.012, .10, pu, (r * 1.10 * math.cos(a), y, r * 1.10 * math.sin(a)), g, (0, -a, math.pi / 2 + .4))
    for s, y, L in ((-1, 2.35, .85), (1, 2.75, .70)): tubo([(s * .6, y, 0), (s * 1.05, y - .02, 0), (s * 1.32, y + .12, 0), (s * 1.36, y + .5, 0), (s * 1.36, y + .5 + L * .7, 0)], .27, ve, g, res=8); esfera(.27, ve, (s * 1.36, y + .5 + L * .7, 0), g, seg=32)
    fl = mat('#FF5C8A', .5, sss=.2)
    for i in range(7): a = i / 7 * 6.283; esfera(.16, fl, (.16 * math.cos(a) + .1, 4.55, .16 * math.sin(a)), g, (.8, 1.3, .8), (.5 * math.sin(a), 0, -.5 * math.cos(a)), 20)
    esfera(.09, mat('#FFD54A', .5), (.1, 4.66, 0), g, seg=20); cara3d(g, (0, 3.05, .74), .72, cara, mira, parpado='#2C7A37', ceja='#1F4F27', boca='#143A1B'); return g


def carretilla(pos, giro=0, esc=1, padre=None, color='#C1272D', carga='#ffffff'):
    """Carretilla llena de polvo: la rueda va a la izquierda."""
    g = G(pos, giro, esc, padre, nombre='carretilla'); m = mat(color, .35, coat=.35); me = mat('#2a2a2e', .4, .5); a = [(-1.5, -.62), (1.15, -.55), (1.15, .55), (-1.5, .62)]; b = [(-2.25, -1.18), (1.75, -1.02), (1.75, 1.02), (-2.25, 1.18)]; y0, y1 = 1.15, 2.35
    vs = [(x, y0, z) for x, z in a] + [(x, y1, z) for x, z in b]; me_ = bpy.data.meshes.new('batea'); me_.from_pydata(vs, [], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); me_.update(); o = _pon_(me_, m, (0, 0, 0), g, suave=False); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .07; k = o.modifiers.new('b', 'BEVEL'); k.width = .06; k.segments = 4
    for (x0, z0), (x1, z1) in zip(b, b[1:] + b[:1]): capsula(.055, math.hypot(x1 - x0, z1 - z0), m, ((x0 + x1) / 2, y1, (z0 + z1) / 2), g, (0, 0, math.pi / 2) if abs(z1 - z0) < .3 else (math.pi / 2, 0, 0))
    for z in (-.62, .62): tubo([(-2.35, .62, z * .28), (-1.2, 1.02, z), (1.3, 1.10, z * 1.15), (3.0, 1.75, z * 1.35)], .075, me, g); capsula(.12, .6, mat('#17171a', .7), (2.85, 1.70, z * 1.33), g, (0, 0, math.pi / 2 + .36)); tubo([(1.0, 1.1, z), (1.25, .5, z * 1.1), (1.35, .02, z * 1.12)], .07, me, g)
    r = grupo((-2.35, .62, 0), g, (math.pi / 2, 0, 0)); torno([(.42, -.13), (.58, -.13), (.63, -.06), (.63, .06), (.58, .13), (.42, .13)], mat('#141416', .85, bump=.3), (0, 0, 0), r, 72); torno(redondo(.42, .12, .03), mat(LIMA, .4, coat=.2), (0, 0, 0), r, 48)
    if carga: q = sup(lambda u, v: (lambda t, k: ((-.25 + 1.90 * u * math.copysign(abs(math.cos(t)) ** .75, math.cos(t))), y1 - .16 + 1.45 * k, 1.03 * u * math.copysign(abs(math.sin(t)) ** .75, math.sin(t))))(2 * math.pi * v, math.cos(u * math.pi / 2) ** 1.25), None, mat(carga, .95, bump=.6, bump_esc=36, sss=.1), 40, 96, g); rugoso(q, .10, .35)
    return g


def cartel(pos, ruta, w=2.4, h=1.2, giro=0, esc=1, padre=None, incl=0, cab=0, palo=False, borde='#17171a', emi=0):
    g = G(pos, giro, esc, padre, incl, cab, 'cartel'); y = h / 2 + (1.6 if palo else 0); caja(w + .12, h + .12, .10, mat(borde, .45, coat=.1), (0, y, 0), g, bisel=.02); imagen(ruta, w, h, g, (0, y, .056), rug=.5, emi=emi)
    if palo: capsula(.07, 1.9, mat('#C99A5B', .6, var=.15), (0, .8, -.05), g)
    return g


def papeles(pos, n=20, giro=0, esc=1, padre=None, w=1.55, d=2.05, e=.045):
    """Pila de estudios (hojas)."""
    g = G(pos, giro, esc, padre, nombre='papeles'); ms = [mat(c, .75) for c in ('#FFFFFF', '#F3F1EA', '#E9E6DC')]; li = mat('#8a8d92', .8); cl = mat(LIMA, .5)
    for i in range(n):
        o = caja(w, e, d, ms[i % 3], ((random.random() - .5) * .10, e * (i + .5), (random.random() - .5) * .10), g, (0, (random.random() - .5) * .16, 0), bisel=.006, seg=1)
        if i % 6 == 3: caja(.10, e * .7, .10, cl, (w / 2 + .02, e * (i + .5), -.3 + random.random() * .6), g, bisel=.002, seg=1)
    t = e * n + .003; caja(w * .62, .004, .10, mat('#17171a', .8), (-w * .10, t, -d * .36), g, bisel=0)
    for k in range(9): caja(w * (.80 if k % 4 != 3 else .5), .004, .035, li, (0 if k % 4 != 3 else -w * .15, t, -d * .22 + k * .16), g, bisel=0)
    return pos[2] + t * esc


def capsula_gel(pos, giro=0, esc=1, padre=None, color='#E9A21A', incl=0, cab=0): g = G(pos, giro, esc, padre, incl, cab, 'gel'); esfera(.26, mat(color, .06, coat=1, sss=.4, sss_col='#ffc040', emi=.22), (0, .19, 0), g, (1.9, .74, .74), seg=48); torno([(.196, -.5), (.200, 0), (.196, .5)], mat(color, .1), (0, .19, 0), g, 4) if False else None; return g


def banda(pos, r=1.0, ancho=.42, color=LIMA, giro=0, esc=1, padre=None, incl=0, cab=0, oval=1.0, parada=False):
    """Banda elástica (aro plano)."""
    g = G(pos, giro, esc, padre, incl, cab, 'banda'); q = grupo((0, r if parada else ancho / 2, 0), g, (math.pi / 2, 0, 0) if parada else (0, 0, 0)); torno([(r, -ancho / 2), (r + .05, -ancho / 2 + .02), (r + .05, ancho / 2 - .02), (r, ancho / 2), (r - .02, ancho / 2 - .02), (r - .02, -ancho / 2 + .02), (r, -ancho / 2)], mat(color, .55, coat=.15), (0, 0, 0), q, 120, esc=(oval, 1, 1)); return g


def fritas(pos, giro=0, esc=1, padre=None, color=NEGRO, n=30):
    """Cucurucho de papas fritas, sin marca."""
    g = G(pos, giro, esc, padre, nombre='fritas'); m = mat(color, .5, coat=.2); vs = [(-.75, 0, -.42), (.75, 0, -.42), (.75, 0, .42), (-.75, 0, .42), (-1.05, 2.0, -.55), (1.05, 2.0, -.55), (1.02, 1.55, .58), (-1.02, 1.55, .58)]; me = bpy.data.meshes.new('caja'); me.from_pydata(vs, [], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); me.update(); o = _pon_(me, m, (0, 0, 0), g, suave=False); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .05; k = o.modifiers.new('b', 'BEVEL'); k.width = .03; k.segments = 3
    caja(1.62, .30, .03, mat(LIMA, .5), (0, .78, .545), g, (.09, 0, 0), .01); pa = [mat_piel(a, b, '#A8641A', .2, 5, .5) for a, b in (('#F6CF62', '#EDB23A'), ('#F9D878', '#E8A92E'), ('#F2C24C', '#DE9A22'))]
    for i in range(n): x = (random.random() - .5) * 1.24; z = (random.random() - .5) * .42; L = 2.0 + random.random() * .95; y = .62 + random.random() * .22; q = grupo((x, y, z), g, ((random.random() - .5) * .10 + z * .22, 0, -x * .34 + (random.random() - .5) * .08)); caja(.20, L, .20, pa[i % 3], (0, L / 2, 0), q, (0, random.random() * 1.5, 0), .035, 3)
    return g


def espiga(pos, giro=0, esc=1, padre=None, incl=0, parte=1.0, color='#DDA63A'):
    """Espiga de trigo parada (parte<1 → cortada: medio gramo)."""
    g = G(pos, giro, esc, padre, incl, nombre='espiga'); m = mat(color, .5, coat=.2, var=.15, sss=.1); H = 4.2 * parte; capsula(.045, max(.1, min(2.2, H)), m, (0, min(2.2, H) / 2, 0), g)
    for i in range(9):
        y = 2.1 + i * .24
        if y > H: break
        for k, a in enumerate((-1, 1, 0)): esfera(.15, m, (a * .15, y + (k == 2) * .12, .10 if k == 2 else 0), g, (.62, 1.45, .6), (0, 0, -a * .42), 24)
        for a in (-1, 1): tubo([(a * .18, y + .1, 0), (a * .30, y + .5, .02), (a * .36, y + .95, .03)], .012, m, g, res=3)
    return g


# ---------- los íconos de la app en 3D (mandar, guardar, comentar)
def avion(pos, giro=0, esc=1, padre=None, color=LIMA, incl=0, cab=0):
    """Avioncito de papel (mandar)."""
    g = G(pos, giro, esc, padre, incl, cab, 'avion'); m = mat(color, .45, coat=.15); os_ = mat(color, .7); v = [(1.7, .15, 0), (-1.35, .55, -1.35), (-1.0, .15, -.18), (-1.35, .55, 1.35), (-1.0, .15, .18), (-1.15, -.55, 0)]
    for fs, mm in (([(0, 1, 2)], m), ([(0, 4, 3)], m), ([(0, 2, 5)], os_), ([(0, 5, 4)], os_)):
        ids = sorted({i for f in fs for i in f}); me = bpy.data.meshes.new('ala'); me.from_pydata([v[i] for i in ids], [], [tuple(ids.index(i) for i in f) for f in fs]); me.update(); o = _pon_(me, mm, (0, 0, 0), g, suave=False); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .035
    return g


def estela(puntos, padre=None, color='#ffffff', r=.05, largo=.26, hueco=.22):
    """Línea punteada (el vuelo del avión). puntos en Blender."""
    g = G((0, 0, 0), nombre='estela', padre=padre); q = [Vector(P3(p)) for p in puntos]; m = mat(color, .5); fino = []
    for i in range(len(q) - 1):
        a, b, c, d = q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, len(q) - 1)]
        for k in range(24): t = k / 24; fino.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    s, tramo, on = 0, [fino[0]], True
    for a, b in zip(fino, fino[1:]):
        s += (b - a).length; tramo.append(b)
        if s > (largo if on else hueco):
            if on and len(tramo) > 1: tubo([tuple(tramo[0]), tuple(tramo[len(tramo) // 2]), tuple(tramo[-1])], r, m, g, res=5)
            s, tramo, on = 0, [b], not on
    return g


def marcador(pos, giro=0, esc=1, padre=None, color=LIMA, incl=0, w=1.7, h=2.5):
    """Señalador (guardar)."""
    g = G(pos, giro, esc, padre, incl, nombre='marcador'); plancha([(-w / 2, 0), (0, h * .26), (w / 2, 0), (w / 2, h), (-w / 2, h)], .42, mat(color, .36, coat=.35), g, bisel=.07, seg=6); return g


def globo3d(pos, giro=0, esc=1, padre=None, color='#ffffff', w=3.0, h=2.0, texto='?', tinta=NEGRO, pico=-1, incl=0):
    """Globo de comentario."""
    g = G(pos, giro, esc, padre, incl, nombre='globo'); r = h * .42; n = 14; p = []
    for cx, cy, a0 in ((w / 2 - r, h - r, 0), (-w / 2 + r, h - r, 90), (-w / 2 + r, r, 180), (w / 2 - r, r, 270)):
        for i in range(n + 1): a = math.radians(a0 + 90 * i / n); p.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    k = 3 * (n + 1); x0 = w / 2 - r; tail = [(-x0 + .02, 0), (-x0 - .18, -h * .28), (-x0 + h * .28, 0)] if pico < 0 else [(x0 - h * .28, 0), (x0 + .18, -h * .28), (x0 - .02, 0)]; p = p[:k] + tail + p[k:]; plancha(p, .42, mat(color, .36, coat=.35), g, bisel=.06, seg=6)
    if texto: texto3d(texto, h * .78, mat(tinta, .45, coat=.2), (0, h * .23, .20), g, prof=.08, bisel=.015)
    return g


# ---------- más cosas
CARA['duerme'] = (.0, .16, 0, 'f'); CARA['pensando'] = (.72, .22, .5, 't')
GES['fuerza'] = (1.75, 1.75, 1.25, 1.25); GES['abajo'] = (.12, .12, .1, .1); GES['alto'] = (2.75, 2.75, .2, .2); GES['mitin'] = (.55, 2.3, -1.0, .9)


def mano(pos, gesto, lado=1, giro=0, esc=1, r=1.0):
    """Dónde queda la mano de un personaje (para ponerle algo), en coordenadas de Blender."""
    g = GES[gesto]; i = 0 if lado < 0 else 1; a = g[i]; c = a + g[2 + i]; x = lado * (r + math.sin(a) * .65 + math.sin(c) * .62); y = 1.15 - math.cos(a) * .65 - math.cos(c) * .62; z = .18; X, Z = x * math.cos(giro) + z * math.sin(giro), -x * math.sin(giro) + z * math.cos(giro); return (pos[0] + X * esc, pos[1] - Z * esc, pos[2] + y * esc)


def tenedor(pos, giro=0, esc=1, padre=None, incl=0, cab=0, color='#dfe3e8'):
    """Tenedor parado (18 cm)."""
    g = G(pos, giro, esc, padre, incl, cab, 'tenedor'); m = mat(color, .16, 1); tubo([(0, 0, 0), (0, .8, 0), (0, 1.8, 0), (0, 2.5, 0)], .085, m, g, radios=[1.35, 1.15, .75, .9]); esfera(.27, m, (0, 2.62, 0), g, (1, .95, .22), seg=32)
    for x in (-.20, -.067, .067, .20): tubo([(x * .75, 2.62, 0), (x, 2.85, .02), (x, 3.2, .05), (x, 3.62, .03)], .042, m, g, radios=[1.1, 1, 1, .6], res=6)
    return g


def cuchillo(pos, giro=0, esc=1, padre=None, incl=0, cab=0, color='#dfe3e8'):
    g = G(pos, giro, esc, padre, incl, cab, 'cuchillo'); m = mat(color, .16, 1); capsula(.105, 1.45, m, (0, .82, 0), g, esc=(1, 1, .7)); plancha([(-.12, 0), (.12, 0), (.17, .35), (.16, 1.5), (.06, 1.95), (-.12, 2.05)], .05, m, g, (0, 1.62, 0), bisel=.015); return g


def olla(pos, r=1.7, h=1.55, giro=0, esc=1, padre=None, color='#17171a', asas=LIMA):
    g = G(pos, giro, esc, padre, nombre='olla'); m = mat(color, .3, coat=.45); torno([(0, 0), (r * .94, 0), (r, .08), (r, h), (r + .05, h + .02), (r + .05, h + .08), (r - .05, h + .08), (r - .07, h), (r - .07, .12), (0, .1)], m, (0, 0, 0), g, 128)
    for s in (-1, 1): q = grupo((s * (r + .02), h * .78, 0), g, (math.pi / 2, 0, 0)); tubo([(0, -.42, 0), (s * .34, -.40, 0), (s * .42, 0, 0), (s * .34, .40, 0), (0, .42, 0)], .085, mat(asas, .4, coat=.25), q)
    return g


def colchoneta(pos, giro=0, esc=1, padre=None, color=LIMA):
    """Colchoneta a medio enrollar."""
    g = G(pos, giro, esc, padre, nombre='colchoneta'); m = mat(color, .8, bump=.35, bump_esc=40); caja(1.5, .10, 2.2, m, (0, .05, .9), g, bisel=.03); w = 1.5
    for i in range(1): n = 150; R = lambda t: .13 + .62 * t / 1.0; pts = [(0, R(k / n) * math.sin(k / n * 15.7 - math.pi / 2) + .76, R(k / n) * math.cos(k / n * 15.7 - math.pi / 2) - .35) for k in range(n + 1)]; sup(lambda u, v: (lambda q, s: ((v - .5) * w, q[1], q[2]))(pts[int(round(u * n))], 0), None, m, n, 2, g, cerrada=False).modifiers.new('s', 'SOLIDIFY').thickness = .085
    return g


def lupa(pos, giro=0, esc=1, padre=None, incl=0, cab=0, R=1.0, aro=LIMA):
    g = G(pos, giro, esc, padre, incl, cab, 'lupa'); d = grupo((0, 0, 0), g, (math.pi / 2, 0, 0)); torno([(R, -.10), (R + .13, -.08), (R + .16, 0), (R + .13, .08), (R, .10), (R - .03, 0), (R, -.10)], mat(aro, .3, coat=.4), (0, 0, 0), d, 128); torno([(0, .03), (R * .6, .025), (R, 0), (R * .6, -.025), (0, -.03)], mat_vidrio('#ffffff', .02, .02), (0, 0, 0), d, 96); capsula(.05, .3, mat('#c9ced4', .2, 1), (0, -R - .28, 0), g); capsula(.13, 1.25, mat(NEGRO, .35, coat=.4), (0, -R - 1.1, 0), g); return g


def ring(pos, w=6.6, h=2.6, esc=1, padre=None, piso='#F4F3EE'):
    """Cuadrilátero visto de frente: lona, postes y cuerdas atrás."""
    g = G(pos, 0, esc, padre, nombre='ring'); caja(w, .6, 4.2, mat(piso, .8, bump=.3, bump_esc=30), (0, -.30, 0), g, bisel=.03); caja(w + .06, .42, 4.26, mat(NEGRO, .5, coat=.2), (0, -.44, 0), g, bisel=.02)
    for s in (-1, 1): capsula(.11, h, mat(NEGRO, .35, coat=.4), (s * (w / 2 - .25), h / 2, -1.85), g); caja(.42, 1.7, .30, mat('#C1272D' if s < 0 else '#1E6FB8', .4, coat=.3), (s * (w / 2 - .42), 1.25, -1.62), g, (0, -s * .7, 0), .08, 5)
    for i, c in enumerate(('#ffffff', LIMA, '#C1272D')): capsula(.055, w - .5, mat(c if c != LIMA else '#17171a', .45, coat=.2), (0, .65 + i * .72, -1.85), g, (0, 0, math.pi / 2))
    return g


def pared_rueda(ancho=9.0, alto=(1, 2, 3, 4, 5), padre=None, y=3.2, tinta='#0B0B0C', paso=.92, textos=None, x=-2.6):
    """Líneas de altura de la foto policial."""
    g = G((0, y, 0), padre=padre, nombre='rueda'); m = mat(tinta, .8)
    for i, k in enumerate(alto):
        caja(ancho, .045, .03, m, (0, k * paso, 0), g, bisel=.004)
        for s in (-1, 1): texto3d((textos or [f'{10 + j * 5} CM' for j in range(9)])[i], .34, m, (s * abs(x), k * paso + .09, 0), g, prof=.02, bisel=.004)
    return g

