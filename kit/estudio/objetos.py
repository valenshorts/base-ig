"""Objetos 3D propios de BASE. ESCALA: 1 unidad = 5 cm (un pote de creatina mide 14,5 cm), así las cantidades se ven a escala real entre sí.
Cada función recibe pos en coordenadas de Blender (x, profundidad, altura) y devuelve el grupo."""
import math, os, random
from base3d import *

P3 = lambda p: (p[0], p[2], -p[1])   # Blender → coordenadas del grupo (y arriba)


def G(pos, giro=0, esc=1, padre=None, incl=0, cab=0, nombre='g'): return grupo(P3(pos), padre, (cab, giro, incl), esc, nombre)


def metabola(partes, m, padre, res=.07, umbral=.3, nombre='meta'):
    """Forma orgánica: elipsoides que se funden. partes = [(x,y,z, rx,ry,rz, giro_z, giro_x, giro_y)]"""
    mb = bpy.data.metaballs.new(nombre); mb.resolution = mb.render_resolution = res; mb.threshold = umbral
    for q in partes:
        x, y, z, rx, ry, rz = q[:6]; gz, gx, gy = (list(q[6:]) + [0, 0, 0])[:3]; e = mb.elements.new(type='ELLIPSOID'); e.co = (x, y, z); r = max(rx, ry, rz); e.radius = r * 1.62; e.size_x, e.size_y, e.size_z = rx / r, ry / r, rz / r; e.stiffness = 2.2
        e.rotation = Euler((gx, gy, gz)).to_quaternion()
    o = bpy.data.objects.new(nombre + str(random.random()), mb); bpy.context.collection.objects.link(o); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(m); me.shade_smooth()
    o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o); o.parent = padre; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = 6; s.factor = .5; return o


def rugoso(o, fuerza=.02, esc=.25, tipo='CLOUDS'):
    t = bpy.data.textures.new('r', tipo); t.noise_scale = esc; d = o.modifiers.new('d', 'DISPLACE'); d.texture = t; d.strength = fuerza; d.mid_level = .5; return o


def mat_piel(c1='#E8A24A', c2='#A4541A', c3='#6E2F0C', coat=.55, esc=2.2, rug=.38):
    """Dorado al horno: mezcla de tonos con brillo."""
    m = mat(c1, rug, coat=coat, sss=.12, sss_col='#ff9a50', bump=.25, bump_esc=22); nt = m.node_tree; b = nt.nodes['Principled BSDF']; n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = .6
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .30, lin(c3); e[1].position, e[1].color = .66, lin(c1); k = e.new(.46); k.color = lin(c2)
    nt.links.new(n.outputs['Fac'], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); return m


# ---------- vajilla
def plato(pos, r=2.0, color='#ffffff', padre=None, oval=1):
    g = G(pos, padre=padre, nombre='plato'); torno([(0, .02), (r * .55, .02), (r * .6, .0), (r * .64, .03), (r * .98, .2), (r, .235), (r * .985, .25), (r * .64, .09), (r * .6, .07), (0, .07)], mat(color, .22, coat=.4), (0, 0, 0), g, 128, esc=(oval, 1, 1)); return g


def bowl(pos, r=1.3, h=.95, color='#17171a', padre=None):
    g = G(pos, padre=padre, nombre='bowl'); p = [(0, 0), (r * .42, 0), (r * .45, .05)] + [(r * (.45 + .55 * math.sin(i / 12 * math.pi / 2)), .05 + (h - .05) * (1 - math.cos(i / 12 * math.pi / 2))) for i in range(1, 13)] + [(r * .985, h + .02), (r * .955, h)] + [(r * (.955 * math.sin(i / 12 * math.pi / 2)) + .02, .1 + (h - .1) * (1 - math.cos(i / 12 * math.pi / 2))) for i in range(11, 0, -1)] + [(0, .1)]
    torno(p, mat(color, .3, coat=.35), (0, 0, 0), g, 128); return g


def vaso(pos, contenido='#ffffff', nivel=.86, r=.66, h=2.25, padre=None, sss=.35, emi=.10):
    """Vaso de 250 ml."""
    g = G(pos, padre=padre, nombre='vaso'); vi = mat_vidrio(); torno([(0, 0), (r * .80, 0), (r * .84, .04), (r, h), (r * .955, h), (r * .79, .16), (0, .14)], vi, (0, 0, 0), g, 96)
    if contenido:
        k = lambda y: r * (.80 + .148 * (y - .16) / (h - .16)) - .012; hn = h * nivel; torno([(0, .15), (k(.16) * .96, .15), (k(.2), .2), (k(hn), hn), (k(hn) - .03, hn + .012), (0, hn + .005)], mat(contenido, .28, sss=sss, sss_col='#fff4e4', emi=emi), (0, 0, 0), g, 96)
    return g


# ---------- alimentos
def huevo(pos, color='#D79B6B', giro=0, incl=0, cab=0, esc=1, padre=None, parado=False):
    """Huevo grande: 5,7 cm × 4,4 cm."""
    g = G(pos, giro, esc, padre, incl, cab, 'huevo'); n = 40; p = []
    for i in range(n + 1): t = math.pi * i / n; y = -math.cos(t); p.append((.44 * math.sin(t) * (1 - .17 * y), .57 * y))
    p[0] = (0, p[0][1]); p[-1] = (0, p[-1][1]); torno(p, mat(color, .48, sss=.15, sss_col='#ffb080', bump=.12, bump_esc=70, var=.08, var_esc=4), (0, 0, 0), g, 72); return g


def huevera(pos, n=(2, 2), padre=None, color='#17171a'):
    g = G(pos, padre=padre, nombre='huevera'); m = mat(color, .95, bump=.4, bump_esc=50)
    for i in range(n[0]):
        for j in range(n[1]): x, z = (i - (n[0] - 1) / 2) * 1.02, (j - (n[1] - 1) / 2) * 1.02; torno([(.2, 0), (.30, .02), (.47, .34), (.5, .36), (.52, .34), (.36, 0)], m, (x, 0, z), g, 40)
    caja(1.02 * n[0] + .12, .07, 1.02 * n[1] + .12, m, (0, .035, 0), g, bisel=.03); return g


def pollo_asado(pos, giro=0, esc=1, padre=None, piel=True):
    """Pollo entero al horno. piel=False → sin piel (más claro y mate). Patas hacia la cámara."""
    g = G(pos, giro, esc, padre, nombre='pollo')
    m = mat_piel('#E3A04C', '#B4692A', '#7A3E14', .5, 1.7, .36) if piel else mat('#EBC8A2', .55, sss=.25, bump=.3, bump_esc=20, var=.16, var_esc=2.5)
    cu = metabola([(0, .95, -.35, 1.22, .92, 1.35), (-.46, 1.42, -.15, .74, .62, 1.12, .10, .08), (.46, 1.42, -.15, .74, .62, 1.12, -.10, .08), (0, .62, .55, .95, .55, .75)], m, g, .07); rugoso(cu, .045, .4)
    hu = mat('#F6EAD4', .45, sss=.2); tela = mat('#ffffff', .6)
    for s in (-1, 1):
        pa = metabola([(s * 1.02, .80, .42, .62, .66, .74, s * -.2, .1, 0), (s * .98, 1.02, 1.12, .47, .50, .62, s * -.1, -.35, 0), (s * .84, 1.34, 1.72, .30, .31, .46, 0, -.55, -s * .15), (s * .74, 1.58, 2.10, .19, .19, .26, 0, -.6, -s * .15)], m, g, .05); rugoso(pa, .035, .3)
        h = grupo((s * .69, 1.70, 2.30), g, (.98, -s * .16, 0)); capsula(.085, .30, hu, (0, .04, 0), h); esfera(.13, hu, (-.075, .24, 0), h, seg=28); esfera(.13, hu, (.075, .24, 0), h, seg=28)
        al = metabola([(s * 1.30, 1.10, -.55, .30, .36, .52, 0, .25, 0), (s * 1.50, .92, -.05, .22, .25, .46, 0, .2, s * .25), (s * 1.34, .84, .34, .15, .17, .30, 0, .1, s * .5)], m, g, .05); rugoso(al, .03, .25)
    return g


def papa(pos, esc=1, giro=0, color='#D9A24E', padre=None, asada=True):
    g = G(pos, giro, esc, padre, nombre='papa'); o = esfera(.42, mat_piel('#E9B75C', '#C07F2C', '#8A4E18', .4, 3) if asada else mat(color, .75, bump=.3, bump_esc=16, var=.2), (0, .34, 0), g, (1.25, .82, .95), (random.random() * .4, random.random() * 3, random.random() * .3), 48); rugoso(o, .12, .5); return g


def limon(pos, giro=0, incl=0, cab=0, esc=1, padre=None):
    g = G(pos, giro, esc, padre, incl, cab, 'limon'); c = mat('#F4D21F', .45, coat=.2, bump=.3, bump_esc=60); torno([(0, -.5), (.09, -.48), (.16, -.42), (.38, -.2), (.45, 0)], c, (0, 0, 0), g, 64); torno([(.45, 0), (.44, .012), (.40, .015)], c, (0, 0, 0), g, 64); torno([(.405, .012), (.36, .016), (0, .016)], mat('#FFF7CF', .5), (0, 0, 0), g, 64)
    for i in range(9): a = i / 9 * 2 * math.pi; q = grupo((0, .02, 0), g, (0, a, 0)); esfera(.105, mat('#F9DE4A', .25, coat=.4, sss=.2), (0, 0, .2), q, (.95, .16, 1.45), seg=24)
    return g


def hojas(pos, n=7, largo=.9, color='#3E8E2F', padre=None, abre=1.0):
    """Ramito verde (perejil/romero estilizado)."""
    g = G(pos, padre=padre, nombre='hojas'); m = mat(color, .5, coat=.15, var=.25, var_esc=5)
    for i in range(n): a = (i / n - .5) * math.pi * abre + random.random() * .3; q = grupo((0, .05, 0), g, (0, a, 0)); esfera(.17, m, (0, .06 + random.random() * .08, largo * (.4 + random.random() * .35)), q, (.62, .16, 1.7), (-.25 - random.random() * .3, 0, 0), 24)
    return g


def pechuga(pos, giro=0, esc=1, padre=None, marcas=True, color='#EDC48F'):
    """Pechuga a la plancha de unos 80 g (9 × 6 × 2 cm): dorada despareja y con las marcas de la parrilla solo arriba."""
    g = G(pos, giro, esc, padre, nombre='pechuga'); m = mat_piel(color, '#DDA562', '#B9763A', .30, 1.5, .46); nt = m.node_tree; b = nt.nodes['Principled BSDF']; N = lambda q, **k: (lambda n: ([setattr(n, a, v) for a, v in k.items()], n)[1])(nt.nodes.new('ShaderNode' + q)); L = nt.links.new
    if marcas:
        tc = N('TexCoord'); arr = N('SeparateXYZ'); L(tc.outputs['Normal'], arr.inputs[0]); tapa = N('MapRange'); tapa.inputs[1].default_value = .35; tapa.inputs[2].default_value = .80; L(arr.outputs[1], tapa.inputs[0]); rui = N('TexNoise'); rui.inputs['Scale'].default_value = 7; rui.inputs['Detail'].default_value = 5; L(tc.outputs['Object'], rui.inputs['Vector'])
        def barras(ang, paso, ancho, fuerza):
            mp = N('Mapping'); mp.inputs['Rotation'].default_value = (0, ang, 0); L(tc.outputs['Object'], mp.inputs[0]); sx = N('SeparateXYZ'); L(mp.outputs[0], sx.inputs[0]); k = None
            for op, v in (('ADD', None), ('DIVIDE', paso), ('FRACT', None), ('SUBTRACT', .5), ('ABSOLUTE', None)):
                n = N('Math', operation=op)
                if op == 'ADD': t_ = N('Math', operation='MULTIPLY'); t_.inputs[1].default_value = .05; L(rui.outputs['Fac'], t_.inputs[0]); L(sx.outputs[0], n.inputs[0]); L(t_.outputs[0], n.inputs[1])
                else:
                    L(k, n.inputs[0])
                    if v is not None: n.inputs[1].default_value = v
                k = n.outputs[0]
            r = N('MapRange'); r.inputs[1].default_value = ancho / paso / 2 + .06; r.inputs[2].default_value = ancho / paso / 2 - .05; r.inputs[4].default_value = fuerza; L(k, r.inputs[0]); return r.outputs[0]
        su = N('Math', operation='MAXIMUM'); L(barras(.62, .27, .085, .92), su.inputs[0]); L(barras(-.55, .30, .07, .38), su.inputs[1]); mu = N('Math', operation='MULTIPLY'); L(su.outputs[0], mu.inputs[0]); L(tapa.outputs[0], mu.inputs[1]); ro = N('Math', operation='MULTIPLY'); q = N('MapRange'); q.inputs[1].default_value = .30; q.inputs[2].default_value = .52; q.inputs[3].default_value = .55; L(rui.outputs['Fac'], q.inputs[0]); L(mu.outputs[0], ro.inputs[0]); L(q.outputs[0], ro.inputs[1])
        ant = b.inputs['Base Color'].links[0].from_socket; mx = N('Mix', data_type='RGBA'); L(ro.outputs[0], mx.inputs['Factor']); L(ant, mx.inputs[6]); mx.inputs[7].default_value = lin('#4A2410'); L(mx.outputs[2], b.inputs['Base Color'])
    o = metabola([(-.34, .17, .04, .68, .20, .62), (.02, .20, -.04, .60, .21, .54), (-.10, .24, .02, .40, .16, .34), (.48, .16, .05, .46, .16, .37, 0, 0, -.25), (.86, .12, .16, .27, .10, .19)], m, g, .04); rugoso(o, .07, .28); return g


def lentejas(pos, r=1.22, alto=.8, n=900, padre=None, color='#A5662F'):
    """Lentejas cocidas llenando un bowl (cada lenteja es una pieza)."""
    g = G(pos, padre=padre, nombre='lentejas'); torno([(0, alto + .10), (r * .5, alto + .07), (r * .97, alto - .1)][::-1], mat('#6E3F1A', .7), (0, 0, 0), g, 64)
    ms = [mat(c, .42, coat=.35, sss=.1) for c in (color, '#8C5426', '#B87A3E', '#7A4A20', '#9A6B35')]; base = esfera(.105, ms[0], (0, 0, 0), g, (1, .42, 1), seg=20); mallas = []
    for m in ms: me = base.data.copy(); me.materials.clear(); me.materials.append(m); mallas.append(me)
    bpy.data.objects.remove(base)
    for i in range(n):
        q = math.sqrt(random.random()) * r * .97; a = random.random() * 6.283; y = alto + .10 - .2 * (q / r) ** 2 + random.random() * .10; o = bpy.data.objects.new('l', mallas[i % 5]); bpy.context.collection.objects.link(o); o.parent = g; o.location = (q * math.cos(a), y, q * math.sin(a)); o.rotation_euler = (random.random() * 1.4 - .7, random.random() * 3, random.random() * 1.4 - .7); o.scale = (1, .42, 1)
    return g


def lata(pos, texto='ATÚN', sub='AL NATURAL', color='#1E6FB8', giro=0, abierta=True, padre=None, r=.85, h=.72):
    """Lata de 170 g."""
    from PIL import Image, ImageDraw, ImageFont
    g = G(pos, giro, padre=padre, nombre='lata'); me = mat('#cfd3d8', .24, 1); torno([(0, 0), (r * .96, 0), (r, .03), (r, .06), (r * .985, .08), (r * .985, h - .08), (r, h - .06), (r, h - .02), (r * .97, h), (r * .93, h - .01), (r * .93, h - .08), (0, h - .08)], me, (0, 0, 0), g, 128)
    W = 3000; H = round(W * (h - .2) / (2 * math.pi * r)); im = Image.new('RGB', (W, H), color); d = ImageDraw.Draw(im); d.rectangle((0, H * .80, W, H), fill='#0B0B0C'); d.text((W / 2, H * .40), texto, font=ImageFont.truetype(f'{FUENTES}/ArchivoBlack.ttf', int(H * .56)), fill='#fff', anchor='mm'); d.text((W / 2, H * .895), sub, font=ImageFont.truetype(f'{FUENTES}/Montserrat-900.ttf', int(H * .13)), fill=LIMA, anchor='mm'); im.save(f'{TMP}/lata_{texto}.png'); envuelto(r * .992, h - .2, mat_img(f'{TMP}/lata_{texto}.png', .35, coat=.3), h / 2, g)
    if abierta:
        at = [mat(c, .55, sss=.25, bump=.6, bump_esc=26) for c in ('#E9C3A2', '#DDB08A', '#F0D2B6')]
        for i in range(26): q = math.sqrt(random.random()) * r * .72; a = random.random() * 6.283; o = esfera(.2, at[i % 3], (q * math.cos(a), h - .06 + random.random() * .05, q * math.sin(a)), g, (1.2, .5, .8), (random.random(), random.random() * 3, random.random() * .5), 20); rugoso(o, .08, .2)
        t = grupo((0, h - .02, -r * .93), g, (-1.25, 0, 0)); torno([(0, 0), (r * .9, 0), (r * .93, .015), (r * .9, .03), (0, .03)], me, (0, 0, -r * .93), t, 96); torno([(.12, 0), (.2, .02), (.12, .04)], me, (0, .035, -r * 1.6), t, 32)
    return g


def scoop(pos, contenido='#F3E3C2', color=NEGRO, giro=0, esc=1, padre=None, lleno=1.0, incl=0, cab=0, detalle=True):
    """Medida (scoop) de ~65 ml, llena de polvo. giro=0 → mango hacia la derecha."""
    g = G(pos, giro, esc, padre, incl, cab, 'scoop'); m = mat(color, .38, coat=.2); torno([(0, 0), (.40, 0), (.44, .04), (.52, .86), (.55, .88), (.55, .93), (.50, .93), (.485, .88), (.405, .07), (0, .06)], m, (0, 0, 0), g, 72)
    caja(1.5, .07, .30, m, (1.22, .885, 0), g, bisel=.034); caja(1.25, .03, .06, m, (1.22, .935, 0), g, bisel=.012) if detalle else None
    if contenido and lleno:
        o = torno([(0, .30 * lleno), (.16, .275 * lleno), (.34, .15 * lleno), (.485, 0)][::-1], mat(contenido, .96, bump=.55, bump_esc=48, sss=.08), (0, .885, 0), g, 72); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; rugoso(o, .05, .16)
    return g


def polvo(pos, r=.6, h=.3, color='#ffffff', padre=None, oval=1.0):
    """Montañita de polvo (azúcar, creatina, sal)."""
    g = G(pos, padre=padre, nombre='polvo'); p = [(r * i / 10, h * math.cos(i / 10 * math.pi / 2) ** 1.6) for i in range(11)][::-1]; p[-1] = (0, h); o = torno(p, mat(color, .95, bump=.6, bump_esc=55, sss=.1), (0, 0, 0), g, 72, esc=(oval, 1, 1)); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; rugoso(o, .07, .18); return g


def terron(pos, lado=.33, giro=0, padre=None, color='#ffffff'):
    """Terrón de azúcar de 4 g (1,6 cm de lado)."""
    g = G(pos, giro, padre=padre, nombre='terron'); caja(lado, lado, lado, mat(color, .85, bump=.8, bump_esc=95, sss=.2, sss_col='#ffffff'), (0, lado / 2, 0), g, bisel=.028, seg=3); return g


def manteca(pos, lado, giro=0, padre=None, color='#F7D978'):
    g = G(pos, giro, padre=padre, nombre='manteca'); caja(lado, lado, lado, mat(color, .35, coat=.35, sss=.3, sss_col='#ffd060'), (0, lado / 2, 0), g, bisel=lado * .07, seg=6); return g


# ---------- cosas del gimnasio
def suave(p, n=7):
    """Perfil de torno con más puntos (curva que pasa por todos): que no se vean facetas en primer plano."""
    q = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        for k in range(n): t = k / n; q.append(tuple(.5 * (2 * b[z] + (c[z] - a[z]) * t + (2 * a[z] - 5 * b[z] + 4 * c[z] - d[z]) * t * t + (3 * b[z] - a[z] - 3 * c[z] + d[z]) * t ** 3) for z in (0, 1)))
    return [(max(0, x), y) for x, y in q] + [p[-1]]


def pesa_rusa(pos, color=NEGRO, giro=0, esc=1, padre=None, banda=LIMA):
    g = G(pos, giro, esc, padre, nombre='pesa'); m = mat(color, .45, coat=.15, bump=.06, bump_esc=60); torno([(0, 0), (.38, 0)] + suave([(.40, 0), (.47, .04), (.62, .28), (.70, .60), (.63, .90), (.44, 1.10), (.2, 1.18), (0, 1.19)]), m, (0, 0, 0), g, 128)
    tubo([(-.30, 1.0, 0), (-.50, 1.35, 0), (-.40, 1.78, 0), (0, 1.88, 0), (.40, 1.78, 0), (.50, 1.35, 0), (.30, 1.0, 0)], .095, m, g)
    if banda:
        for s in (-1, 1): torno([(.106, -.05), (.112, 0), (.106, .05)], mat(banda, .4), (s * .468, 1.42, 0), g, 32, (0, 0, -s * .05))
    return g


def mancuerna(pos, color=NEGRO, giro=0, esc=1, padre=None, aro=LIMA, incl=0):
    g = G(pos, giro, esc, padre, incl, nombre='mancuerna'); ba = mat('#c9ced4', .22, 1); capsula(.10, 1.25, ba, (0, .5, 0), g, (0, 0, math.pi / 2)); m = mat(color, .5, bump=.05, bump_esc=70)
    for s in (-1, 1):
        o = torno([(0, -.22), (.44, -.22), (.5, -.16), (.5, .16), (.44, .22), (0, .22)], m, (s * .82, .5, 0), g, 6, (0, math.pi / 6, math.pi / 2)); o.data.shade_flat(); b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 4
        torno([(.30, -.225), (.33, -.235), (.36, -.225)], mat(aro, .4), (s * .82, .5, 0), g, 64, (0, 0, s * math.pi / 2)); torno([(0, -.23), (.12, -.23), (.13, -.21)], ba, (s * .82, .5, 0), g, 32, (0, 0, s * math.pi / 2))
    return g


def shaker(pos, giro=0, esc=1, padre=None, liquido='#E9D3AE', nivel=.72, vaso_col='#dfe9ee', tapa=NEGRO, pico=LIMA, marcas=True):
    """Shaker transparente con el batido adentro."""
    g = G(pos, giro, esc, padre, nombre='shaker'); r0, r1, h = .80, 1.0, 2.62; torno([(0, 0), (r0 * .94, 0), (r0, .06), (r1, h), (r1 * .96, h), (r0 * .95, .12), (0, .1)], mat_vidrio(vaso_col, .10, .10), (0, 0, 0), g, 96)
    if liquido: k = lambda y: (r0 + (r1 - r0) * y / h) * .945; H = h * nivel; torno([(0, .11), (k(.12), .12), (k(H), H), (k(H) - .05, H + .03), (0, H + .02)], mat(liquido, .4, sss=.25, sss_col='#ffe6c0', emi=.32), (0, 0, 0), g, 96)
    ng = mat(tapa, .4, coat=.2); torno(redondo(1.1, .5, .1, 12), ng, (0, h + .12, 0), g); torno(redondo(.4, .42, .08, 12), mat(pico, .35, coat=.2), (.35, h + .52, .2), g); arco(.42, .07, math.pi, ng, (-.35, h + .35, 0), g); return g


# ---------- escenografía
def pedestal(pos, r=1.6, h=.5, color='#2B2B2F', padre=None, cuadrado=False, rug=.45):
    g = G(pos, padre=padre, nombre='pedestal'); m = mat(color, rug, coat=.1)
    if cuadrado: caja(r * 2, h, r * 1.5, m, (0, h / 2, 0), g, bisel=.03)
    else: torno(redondo(r, h, .035, 6), m, (0, h / 2, 0), g, 160)
    return g


def celular(pos, pantalla, giro=0, esc=1, padre=None, cab=0, incl=0, alto=3.0, brillo=.9):
    """Celular con una captura real adentro (pantalla = imagen 9:19,5)."""
    g = G(pos, giro, esc, padre, incl, cab, 'celular'); an = alto * .485
    def redon(w, h, r, z, m, prof=0, img=None):
        n = 12; pts = []
        for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
            for i in range(n + 1): a = math.radians(a0 + 90 * i / n); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        k = len(pts); vs = [(x, y, z) for x, y in pts]; fs = [tuple(range(k))]
        if prof: vs += [(x, y, z - prof) for x, y in pts]; fs += [tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)]
        me = bpy.data.meshes.new('cel'); me.from_pydata(vs, [], fs); u = me.uv_layers.new()
        for l in me.loops: v = me.vertices[l.vertex_index].co; u.data[l.index].uv = (v.x / w + .5, v.y / h + .5)
        me.update(); o = _pon_plano(me, m, g); 
        if prof: b = o.modifiers.new('b', 'BEVEL'); b.width = .035; b.segments = 5; b.limit_method = 'ANGLE'; o.modifiers.new('n', 'WEIGHTED_NORMAL')
        return o
    def _pon_plano(me, m, g): o = bpy.data.objects.new('cel', me); bpy.context.collection.objects.link(o); me.materials.append(m); o.parent = g; o.location = (0, alto / 2, 0); return o
    redon(an, alto, .2, .08, mat('#1a1a1d', .3, .6), .16); redon(an - .05, alto - .05, .18, .083, mat('#000000', .08, coat=1)); redon(an - .12, alto - .12, .15, .086, mat_img(pantalla, .12, coat=.6, emi=brillo)); return g


def mecha(puntos, padre=None, r=.055, chispa=True, color='#C9B79A'):
    """Mecha encendida apoyada en el piso (puntos en coordenadas de Blender)."""
    g = G((0, 0, 0), nombre='mecha', padre=padre); q = [P3(p) for p in puntos]; tubo(q, r, mat(color, .9, bump=.9, bump_esc=70), g); x, y, z = q[-1]
    if chispa:
        esfera(.10, mat('#fff3c4', .5, emi=40), (x, y, z), g, seg=24)
        for i in range(46): a, b, d = random.random() * 6.283, random.random() * math.pi, .16 + random.random() ** 1.8 * .75; esfera(.012 + random.random() * .02, mat(['#ffd45a', '#ffb02e', '#fff0b0'][i % 3], .5, emi=26), (x + d * math.sin(b) * math.cos(a), y + abs(d * math.cos(b)) * .9, z + d * math.sin(b) * math.sin(a)), g, seg=10)
        luz('POINT', (x, -z, y + .25), (0, 0, 0), 130, '#ffb347', .12)
    return g


def reloj(pos, hora='23:00', giro=0, esc=1, padre=None, color='#FF4B3A'):
    from PIL import Image, ImageDraw, ImageFont
    g = G(pos, giro, esc, padre, nombre='reloj'); caja(1.9, 1.0, .75, mat('#15161a', .35, coat=.3), (0, .5, 0), g, bisel=.1, seg=8); im = Image.new('RGB', (760, 380), '#050607'); ImageDraw.Draw(im).text((380, 196), hora, font=ImageFont.truetype(f'{FUENTES}/ArchivoBlack.ttf', 215), fill=color, anchor='mm'); im.save(f'{TMP}/reloj.png')
    me = bpy.data.meshes.new('p'); me.from_pydata([(-.8, .1, .379), (.8, .1, .379), (.8, .9, .379), (-.8, .9, .379)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new()
    for k, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): u.data[k].uv = q
    o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o); me.materials.append(mat_img(f'{TMP}/reloj.png', .2, emi=2.2)); o.parent = g; return g
