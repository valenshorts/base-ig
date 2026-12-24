"""ESTUDIO 3D DE BASE (Blender/Cycles): materiales, luces, fondos, cámara y render.
Todo lo que se ve en los posteos sale de acá. Se corre con `pip install bpy` (no hace falta instalar Blender).
Unidades: 1 = 1 unidad de los personajes de la serie (videos/serie/motor/main.js): un pote mide 2,9 de alto."""
import bpy, math, os, random, sys
from mathutils import Vector, Matrix, Euler
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(AQUI))
OSCURO = bool(os.environ.get('BASE_OSCURO'))   # BASE_OSCURO=1: los sets lima y hueso salen en gris/negro (el fondo del manual de marca)
FUENTES = os.path.join(RAIZ, 'videos', 'fonts'); ASSETS = os.path.join(RAIZ, 'kit', 'assets')
TMP = os.environ.get('ESTUDIO_TMP', '/tmp/estudio'); os.makedirs(TMP, exist_ok=True)
LIMA, NEGRO, BLANCO, HUESO, GRIS = '#C6F432', '#0B0B0C', '#FFFFFF', '#F3F2ED', '#2B2B2F'


def lin(h, a=1.0):
    h = h.lstrip('#'); v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in v) + (a,)


def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    random.seed(7)


# ---------- materiales
def mat(color, rug=.5, metal=0, coat=0, sss=0, trans=0, ior=1.45, emi=0, nombre=None, spec=.5, bump=0, bump_esc=40, sheen=0, alfa=1, sss_col=None, var=0, var_esc=3):
    m = bpy.data.materials.new(nombre or 'm'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes.get('Principled BSDF')
    c = lin(color) if isinstance(color, str) else color
    b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .08; b.inputs['IOR'].default_value = ior
    b.inputs['Transmission Weight'].default_value = trans; b.inputs['Specular IOR Level'].default_value = spec
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (lin(sss_col)[:3] if sss_col else (1, .5, .3)); b.inputs['Subsurface Scale'].default_value = .12
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    if emi: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emi
    if alfa < 1: b.inputs['Alpha'].default_value = alfa
    if var:   # variación suave de color (que no parezca plástico liso)
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = var_esc; n.inputs['Detail'].default_value = 5
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'
        rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[1].position = .72
        rp.color_ramp.elements[0].color = (1 - var, 1 - var, 1 - var, 1); rp.color_ramp.elements[1].color = (1, 1, 1, 1)
        nt.links.new(n.outputs['Fac'], rp.inputs[0]); mx.inputs['Factor'].default_value = 1; mx.inputs[6].default_value = c
        nt.links.new(rp.outputs[0], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bump_esc; n.inputs['Detail'].default_value = 6
        k = nt.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value = bump; k.inputs['Distance'].default_value = .02
        nt.links.new(n.outputs['Fac'], k.inputs['Height']); nt.links.new(k.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_vidrio(tinte='#ffffff', opaco=.03, rug=.02):
    """Vidrio o acrílico fino: deja pasar la luz (lo de adentro se ve bien iluminado) y refleja en los bordes."""
    m = bpy.data.materials.new('vidrio'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; out = N('ShaderNodeOutputMaterial'); tr = N('ShaderNodeBsdfTransparent'); gl = N('ShaderNodeBsdfGlossy'); di = N('ShaderNodeBsdfDiffuse'); fr = N('ShaderNodeLayerWeight'); a = N('ShaderNodeMixShader'); b = N('ShaderNodeMixShader'); mt = N('ShaderNodeMath')
    c = lin(tinte); tr.inputs[0].default_value = tuple(.93 + .07 * x for x in c[:3]) + (1,); gl.inputs[0].default_value = (1, 1, 1, 1); gl.inputs['Roughness'].default_value = rug; di.inputs[0].default_value = c; fr.inputs['Blend'].default_value = .5; mt.operation = 'POWER'; mt.inputs[1].default_value = 3.2
    nt.links.new(tr.outputs[0], b.inputs[1]); nt.links.new(di.outputs[0], b.inputs[2]); b.inputs[0].default_value = opaco; nt.links.new(fr.outputs['Facing'], mt.inputs[0]); nt.links.new(mt.outputs[0], a.inputs[0]); nt.links.new(b.outputs[0], a.inputs[1]); nt.links.new(gl.outputs[0], a.inputs[2]); nt.links.new(a.outputs[0], out.inputs[0]); return m


def mat_img(ruta, rug=.5, coat=0, alfa=False, emi=0, spec=.5):
    m = bpy.data.materials.new('img'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes.get('Principled BSDF')
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(ruta, check_existing=True); t.interpolation = 'Cubic'; t.extension = 'EXTEND'
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rug; b.inputs['Coat Weight'].default_value = coat; b.inputs['Specular IOR Level'].default_value = spec
    if emi: nt.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emi
    if alfa: nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
    return m


# ---------- mallas (coordenadas estilo three.js dentro de un grupo girado: x derecha, y arriba, z hacia la cámara)
def grupo(pos=(0, 0, 0), padre=None, rot=(0, 0, 0), esc=1, nombre='g'):
    e = bpy.data.objects.new(nombre, None); bpy.context.collection.objects.link(e); e.empty_display_size = .1
    if padre is None:
        raiz = bpy.data.objects.new('raiz', None); bpy.context.collection.objects.link(raiz); raiz.rotation_euler = (math.pi / 2, 0, 0); e.parent = raiz
    else: e.parent = padre
    e.location = pos; e.rotation_euler = rot; e.scale = (esc,) * 3 if not hasattr(esc, '__len__') else esc
    return e


def _pon(me, m, pos, padre, rot=(0, 0, 0), esc=(1, 1, 1), suave=True, nombre='o'):
    o = bpy.data.objects.new(nombre, me); bpy.context.collection.objects.link(o)
    if m: me.materials.append(m)
    if suave: me.shade_smooth()
    o.parent = padre; o.location = pos; o.rotation_euler = rot; o.scale = (esc,) * 3 if not hasattr(esc, '__len__') else esc
    return o


def torno(perfil, m, pos=(0, 0, 0), padre=None, seg=96, rot=(0, 0, 0), esc=(1, 1, 1), nombre='torno', uv=False):
    """Superficie de revolución alrededor de y. perfil = [(radio, altura)] de abajo hacia arriba."""
    vs, fs = [], []; n = len(perfil)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for r, h in perfil: vs.append((r * math.sin(a), h, r * math.cos(a)))
    for i in range(seg):
        j = (i + 1) % seg
        for k in range(n - 1): fs.append((i * n + k, j * n + k, j * n + k + 1, i * n + k + 1))
    me = bpy.data.meshes.new(nombre); me.from_pydata(vs, [], fs); me.validate(); me.update()
    o = _pon(me, m, pos, padre, rot, esc, nombre=nombre)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return o


def redondo(r, h, b=.09, n=8):
    p = [(0, -h / 2)]
    for i in range(n + 1): a = i / n * math.pi / 2; p.append((r - b + b * math.sin(a), -h / 2 + b - b * math.cos(a)))
    for i in range(n + 1): a = i / n * math.pi / 2; p.append((r - b + b * math.cos(a), h / 2 - b + b * math.sin(a)))
    return p + [(0, h / 2)]


def envuelto(r, h, m, y, padre, seg=128, r2=None, giro=0):
    """Etiqueta: cilindro abierto con UV; el centro de la imagen queda mirando a cámara."""
    vs, fs, uvs = [], [], []; r2 = r2 or r
    for i in range(seg + 1):
        a = -math.pi + 2 * math.pi * i / seg + giro
        vs += [(r * math.sin(a), -h / 2, r * math.cos(a)), (r2 * math.sin(a), h / 2, r2 * math.cos(a))]
    for i in range(seg): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)); uvs += [(i / seg, 0), ((i + 1) / seg, 0), ((i + 1) / seg, 1), (i / seg, 1)]
    me = bpy.data.meshes.new('etiqueta'); me.from_pydata(vs, [], fs); u = me.uv_layers.new()
    for k, q in enumerate(uvs): u.data[k].uv = q
    me.update(); return _pon(me, m, (0, y, 0), padre, nombre='etiqueta')


def esfera(r, m, pos=(0, 0, 0), padre=None, esc=(1, 1, 1), rot=(0, 0, 0), seg=64, nombre='esfera', corte=None):
    """corte=(a,b): solo el tramo de altura entre los ángulos a y b (0 = polo de arriba) → casquetes, párpados."""
    a, b = corte or (0, math.pi); k = seg // 2
    return torno([(r * math.sin(a + (b - a) * (k - i) / k), r * math.cos(a + (b - a) * (k - i) / k)) for i in range(k + 1)], m, pos, padre, seg, rot, esc, nombre)


def capsula(r, l, m, pos=(0, 0, 0), padre=None, rot=(0, 0, 0), nombre='capsula', esc=(1, 1, 1)):
    n = 12; p = [(r * math.sin(i / n * math.pi / 2), -l / 2 - r * math.cos(i / n * math.pi / 2)) for i in range(n + 1)] + [(r * math.cos(i / n * math.pi / 2), l / 2 + r * math.sin(i / n * math.pi / 2)) for i in range(n + 1)]
    return torno(p, m, pos, padre, 40, rot, esc, nombre)


def tubo(puntos, r, m, padre=None, pos=(0, 0, 0), rot=(0, 0, 0), res=12, ciclo=False, radios=None, nombre='tubo'):
    """Tubo redondeado que pasa por los puntos."""
    c = bpy.data.curves.new(nombre, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; c.resolution_u = 16
    s = c.splines.new('NURBS' if len(puntos) > 3 else 'POLY'); s.points.add(len(puntos) - 1)
    for i, q in enumerate(puntos): s.points[i].co = (*q, 1); s.points[i].radius = radios[i] if radios else 1
    s.use_endpoint_u = True; s.order_u = 4; s.use_cyclic_u = ciclo
    o = bpy.data.objects.new(nombre, c); bpy.context.collection.objects.link(o); c.materials.append(m); o.parent = padre; o.location = pos; o.rotation_euler = rot
    return o


def arco(R, r, ang, m, pos, padre, rot=0, n=24):
    """Arco (boca): tubo de radio R centrado, con puntas redondas."""
    p = [(R * math.cos(i / n * ang), R * math.sin(i / n * ang), 0) for i in range(n + 1)]
    g = grupo(pos, padre, (0, 0, rot)); tubo(p, r, m, g)
    for q in (p[0], p[-1]): esfera(r, m, q, g, seg=20)
    return g


def caja(w, h, d, m, pos=(0, 0, 0), padre=None, rot=(0, 0, 0), bisel=.03, seg=4, nombre='caja'):
    x, y, z = w / 2, h / 2, d / 2; vs = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    me = bpy.data.meshes.new(nombre); me.from_pydata(vs, [], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (0, 4, 7, 3)]); me.update()
    o = _pon(me, m, pos, padre, rot, suave=bool(bisel), nombre=nombre)
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = seg; b.harden_normals = False; o.modifiers.new('n', 'WEIGHTED_NORMAL')
    return o


def plano_img(ruta, alto, pos=(0, 0, 0), padre=None, rot=(0, 0, 0), rug=.42, ancho=None, emi=0, spec=.35):
    """Foto recortada (producto real) parada en el set: refleja en el piso y hace sombra, sin tocar la etiqueta."""
    im = bpy.data.images.load(ruta, check_existing=True); w, h = im.size; an = ancho or alto * w / h
    me = bpy.data.meshes.new('foto'); me.from_pydata([(-an / 2, 0, 0), (an / 2, 0, 0), (an / 2, alto, 0), (-an / 2, alto, 0)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new()
    for k, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): u.data[k].uv = q
    me.update(); return _pon(me, mat_img(ruta, rug, alfa=True, emi=emi, spec=spec), pos, padre, rot, suave=False, nombre='foto')


def texto3d(t, tam, m, pos=(0, 0, 0), padre=None, rot=(0, 0, 0), prof=.18, bisel=.03, fuente='Montserrat-900-3D.ttf', alin='CENTER', esp=1.0, lat=None):
    """Letras 3D en Montserrat 900 paradas en el piso (la base de las letras en y=0). La copia «-3D» es la misma tipografía sin contornos superpuestos: con la común el bisel deja astillas en la Y y la G."""
    c = bpy.data.curves.new('texto', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), fuente), check_existing=True); c.size = tam; c.extrude = prof / 2; c.bevel_depth = bisel; c.bevel_resolution = 4
    c.align_x = alin; c.space_character = esp; c.materials.append(m)
    o = bpy.data.objects.new('texto', c); bpy.context.collection.objects.link(o); o.parent = padre; o.location = pos; o.rotation_euler = rot
    return o


# ---------- set
def ciclorama(color, rug=.55, ancho=60, fondo=7, alto=40, radio=5, frente=30, coat=0, spec=.4, limpio=.6, espejo=0):
    """Fondo infinito de estudio: piso que sube en curva, sin línea de horizonte."""
    if OSCURO and color in (LIMA, HUESO): color, espejo = '#2f2f31', .6
    m = mat(color, rug, coat=coat, spec=spec); p = [(-frente, 0), (fondo - radio, 0)]
    if limpio:   # la cámara ve el color de la marca, pero el rebote sobre los objetos es más neutro: los blancos quedan blancos
        nt = m.node_tree; b = nt.nodes['Principled BSDF']; lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
        c = lin(color); g = .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; mx.inputs[6].default_value = tuple(x * (1 - limpio) + g * limpio for x in c[:3]) + (1,); mx.inputs[7].default_value = c
        nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs['Factor']); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    for i in range(1, 25): a = i / 24 * math.pi / 2; p.append((fondo - radio + radio * math.sin(a), radio - radio * math.cos(a)))
    if espejo:   # el piso refleja (rugosidad baja) y la pared queda mate
        nt = m.node_tree; b = nt.nodes['Principled BSDF']; ge = nt.nodes.new('ShaderNodeNewGeometry'); se = nt.nodes.new('ShaderNodeSeparateXYZ'); r = nt.nodes.new('ShaderNodeMapRange'); q = nt.nodes.new('ShaderNodeMapRange')
        nt.links.new(ge.outputs['Position'], se.inputs[0]); r.inputs['From Min'].default_value = q.inputs['From Min'].default_value = .0; r.inputs['From Max'].default_value = q.inputs['From Max'].default_value = .35
        r.inputs['To Min'].default_value, r.inputs['To Max'].default_value = .24, .95; q.inputs['To Min'].default_value, q.inputs['To Max'].default_value = espejo, 0
        nt.links.new(se.outputs['Z'], r.inputs['Value']); nt.links.new(se.outputs['Z'], q.inputs['Value']); nt.links.new(r.outputs[0], b.inputs['Roughness']); nt.links.new(q.outputs[0], b.inputs['Specular IOR Level'])
    p.append((fondo, alto)); vs, fs = [], []
    for y, z in p: vs += [(-ancho / 2, y, z), (ancho / 2, y, z)]
    for i in range(len(p) - 1): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new('ciclorama'); me.from_pydata(vs, [], fs); me.materials.append(m); me.shade_smooth(); me.update()
    o = bpy.data.objects.new('ciclorama', me); bpy.context.collection.objects.link(o); o['fondo'] = 1; return o


def luz(tipo, pos, a, fuerza, color='#ffffff', tam=2.0, tam2=None, foco=.6, borde=.6, nombre='luz', solo=None):
    """pos y a en coordenadas de Blender (x derecha, y hacia el fondo, z arriba)."""
    L = bpy.data.lights.new(nombre, tipo); L.energy = fuerza; L.color = lin(color)[:3]
    if tipo == 'AREA': L.shape = 'RECTANGLE'; L.size = tam; L.size_y = tam2 or tam
    if tipo == 'SPOT': L.spot_size = foco; L.spot_blend = borde; L.shadow_soft_size = tam
    if tipo == 'POINT': L.shadow_soft_size = tam
    o = bpy.data.objects.new(nombre, L); bpy.context.collection.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(a) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); return o


def ambiente(color='#ffffff', fuerza=.5):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']
    b.inputs[0].default_value = lin(color); b.inputs[1].default_value = fuerza


def camara(pos, a, lente=60, foco=None, fstop=4, desp=(0, 0)):
    c = bpy.data.cameras.new('cam'); c.lens = lente; c.sensor_width = 36; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.shift_x, c.shift_y = desp
    o = bpy.data.objects.new('cam', c); bpy.context.collection.objects.link(o); o.location = pos; o.rotation_euler = (Vector(a) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o
    if foco: c.dof.use_dof = True; c.dof.focus_distance = foco; c.dof.aperture_fstop = fstop
    return o


# ---------- render
def render(sal, w=1080, h=1350, muestras=96, pct=100, transparente=False, rebotes=6, exposicion=0, vista='Khronos PBR Neutral', formato='PNG'):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = muestras; c.use_adaptive_sampling = True; c.adaptive_threshold = .02
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = rebotes; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 12
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 6
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, pct; s.render.film_transparent = transparente
    s.view_settings.view_transform = vista; s.view_settings.look = 'None'; s.view_settings.exposure = exposicion
    im = s.render.image_settings; im.file_format = formato; im.color_mode = 'RGBA' if transparente else 'RGB'; im.compression = 15
    s.render.use_persistent_data = True; s.render.filepath = sal; bpy.ops.render.render(write_still=True); return sal


def mascara(sal, visibles=None, **k):
    """Silueta de los objetos de adelante (para poder poner letras DETRÁS del objeto)."""
    oc = []
    for o in bpy.context.scene.objects:
        if o.get('fondo') or (visibles is not None and o.type not in ('LIGHT', 'CAMERA', 'EMPTY') and not o.get('frente')): oc.append((o, o.hide_render)); o.hide_render = True
    s = bpy.context.scene; d = s.cycles.use_denoising; render(sal, transparente=True, muestras=k.pop('muestras', 24), rebotes=0, **k); s.cycles.use_denoising = d
    for o, v in oc: o.hide_render = v
    from PIL import Image
    a = Image.open(sal).split()[-1]; a.save(sal); return sal


# ---------- juegos de luz listos (posiciones en Blender: x derecha, y fondo, z arriba)
def luces(tipo='claro', k=1.0, foco=(0, 0, 1.5), calida=True, glow=1.0, gris=1.0, contra=LIMA):
    if OSCURO and tipo == 'claro': tipo, k = 'oscuro', k * 1.3
    if tipo == 'claro':     # fondo de color parejo, sombra marcada hacia la derecha
        luz('AREA', (-6.5, -7.5, 10.5), foco, 1750 * k, '#fff4e2' if calida else '#ffffff', 2.6)
        luz('AREA', (8, -7, 5), foco, 330 * k, '#eef3ff', 6); luz('AREA', (0, -4, 14), (0, 3, 0), 1000 * k, '#ffffff', 12); ambiente('#ffffff', .33 * k)
    if tipo == 'oscuro':    # estudio gris/negro: contraluz lima solo sobre los objetos y un resplandor suave en la pared
        luz('AREA', (-5.5, -6.5, 7.5), foco, 700 * k, '#ffffff', 2.4)
        a = luz('AREA', (6.5, 2.6, 5.5), foco, 1000 * k, contra, 1.2, 5); b = luz('AREA', (-6.5, 3.0, 5), foco, 460 * k, '#ffffff', 1, 5); solo_objetos(a, b)
        luz('AREA', (0, -9, 3), foco, 90 * k, '#ffffff', 6); c = luz('SPOT', (3.2, -2, 9), (3.4, 7, 5.6), 1500 * k * glow, LIMA, 2.5, foco=1.0, borde=1.0); d = luz('SPOT', (0, -3.5, 7.5), (0, 7, 3.4), 15000 * k * gris, '#fffdf8', 3.0, foco=1.15, borde=1.0, nombre='pared'); solo_fondo(c, d); ambiente('#ffffff', .035 * k)


def solo_objetos(*luces_):
    """Estas luces no tocan el fondo (light linking)."""
    c = bpy.data.collections.new('objetos')
    for o in bpy.context.scene.objects:
        if o.type in ('MESH', 'CURVE', 'FONT') and not o.get('fondo'): c.objects.link(o)
    for l in luces_: l.light_linking.receiver_collection = c


def solo_fondo(*luces_):
    c = bpy.data.collections.new('fondo')
    for o in bpy.context.scene.objects:
        if o.get('fondo'): c.objects.link(o)
    for l in luces_: l.light_linking.receiver_collection = c


def producto(clave, alto=3.6, pos=(0, 0, 0), bulto=None, brillo=None, rug=.34, giro=0, padre=None):
    """Producto REAL: la foto recortada sobre una superficie apenas curva → la luz del set le pega en los bordes, refleja en el piso
    y hace sombra, y la etiqueta queda intacta (brillo = cuánta luz propia conserva la foto para no perder los colores)."""
    ruta = next(p for p in (os.path.join(RAIZ, 'kit', 'assets', 'hd', clave + '.png'), os.path.join(ASSETS, clave + '.png')) if os.path.exists(p))
    im = bpy.data.images.load(ruta, check_existing=True); w, h = im.size; an = alto * w / h; bolsa = clave in ('creatina_star_300g', 'creatina_gold_300g', 'gold_crea1kg', 'gold_creapure200', 'ena_crea_neutra', 'mp_whey_brownie', 'whey_star_2lb_vainilla'); bulto = (.16 if bolsa else .42) if bulto is None else bulto
    if brillo is None:   # las etiquetas blancas necesitan menos luz propia que las negras (si no, se queman)
        from PIL import Image; import numpy as np
        q = np.asarray(Image.open(ruta).convert('RGBA').resize((60, 80))).astype(float); lum = (q[..., :3].mean(-1)[q[..., 3] > 200]).mean() / 255; brillo = .44 - .36 * min(1, max(0, (lum - .25) / .5))
    n = 60; vs, fs, uv = [], [], []
    for i in range(n + 1): u = i / n; x = (u - .5) * an; q = min(1, abs(2 * u - 1)); z = bulto * an * (math.sqrt(max(0, 1 - q * q)) if not bolsa else (1 - q ** 4)); vs += [(x, 0, z), (x, alto, z)]
    for i in range(n): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)); uv += [(i / n, 0), ((i + 1) / n, 0), ((i + 1) / n, 1), (i / n, 1)]
    me = bpy.data.meshes.new('producto'); me.from_pydata(vs, [], fs); l = me.uv_layers.new()
    for k, q in enumerate(uv): l.data[k].uv = q
    me.update(); g = grupo((pos[0], pos[2], -pos[1]), padre, (0, giro, 0), nombre='producto'); m = mat_img(ruta, rug, coat=.12, alfa=True, emi=brillo, spec=.4); _pon(me, m, (0, 0, 0), g, nombre='producto'); return g
