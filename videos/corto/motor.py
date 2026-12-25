"""MOTOR DE LOS CORTOS («el dato a escala», 13:00). Blender/Cycles: los objetos del estudio 3D (kit/estudio) con peso de verdad.
Se corre con `pip install bpy==5.3.1` (Python 3.13). No hace falta tener Blender.

  python videos/corto/motor.py <tema> <toma> --sal carpeta [--cuadros 0:90] [--pct 75] [--muestras 10] [--hoja 6]

Cada toma es una función de temas.py. Recibe `t` (la toma) y ordena lo que pasa: t.cae, t.lluvia, t.pop, t.cuenta, t.cam…
Todo sale en función del tiempo y se graba en claves: por eso se puede repartir una toma entre varias máquinas.
De acá salen los cuadros y toma.json (golpes para el sonido, puntos en pantalla para los rótulos)."""
import argparse, hashlib, json, math, os, random, sys, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A)); sys.path.insert(0, f'{R}/kit/estudio'); sys.path.insert(0, A)
from escenas_educa import *   # noqa: F401,F403  (objetos, personajes, luces)
import escenas_educa as EE
from escenas_educa import _papa, _batata, _pan
import bpy
from mathutils import Matrix, Vector, Euler
FPS = 30; GRAV = 85.0
VERSION = 1   # subirlo rehace TODOS los videos (unos 30 minutos en GitHub). Cambios de una sola escena no lo necesitan.
base, letras, terron_cara = EE._base, EE._letras, EE._terron_cara
M_RAIZ = Matrix.Rotation(math.pi / 2, 4, 'X')


# ---------- curvas
def lim(x, a=0., b=1.): return a if x < a else b if x > b else x
def sal3(x): x = lim(x); return 1 - (1 - x) ** 3
def ent3(x): x = lim(x); return x ** 3
def suav(x): x = lim(x); return x * x * (3 - 2 * x)
def elas(x):
    """0→1 pasándose un poco (entrada con rebote)."""
    return 0 if x <= 0 else 1 if x >= 1 else 1 + 2 ** (-9 * x) * math.sin((x * 9 - .75) * 2 * math.pi / 3)


class Toma:
    def __init__(t, dur, frases, semilla=7):
        t.dur = dur; t.n = int(round(dur * FPS)); t.f = frases; t.ev = []; t.mov = {}; t.base = {}; t.tapa = []; t.anc = []; t.camf = None; t.sac = []; t.granos = []; t.vuelan = []; t.lleva = []; random.seed(semilla)

    # ---- quién se mueve
    def _g(t, g):
        if g not in t.base: t.base[g] = (Vector(g.location), Vector(g.rotation_euler), Vector(g.scale)); t.mov[g] = []
        return t.mov[g]

    def anima(t, g, fn):
        """fn(x) → (corrimiento, giro, escala). Se pueden sumar varias sobre el mismo objeto."""
        t._g(g).append(fn)

    def golpe(t, en, fuerza=1.0, sfx='golpe', camara=True):
        t.ev.append((round(en, 3), sfx, round(fuerza, 3)))
        if camara and fuerza > .25: t.sac.append((en, fuerza))

    def cae(t, g, en, alto=11, bot=.30, aplasta=.10, giro=0, fuerza=1.0, sfx='golpe', suelta=0):
        """Llega al piso (a su lugar) en el segundo «en», pica un poco y se aplasta apenas."""
        T0 = math.sqrt(2 * alto / GRAV); v = GRAV * T0; pic = []; a = en
        for k in range(3):
            v2 = v * bot; d = 2 * v2 / GRAV
            if d < .03: break
            pic.append((a, d, v2)); a += d; v = v2
        def fn(x):
            y = 0; s = 0; r = 0
            if x < en: u = max(x - (en - T0), 0); y = alto - .5 * GRAV * u * u; s = .05 * lim(u / T0); r = giro * (1 - lim(u / T0)) ** 1.5 if T0 else 0
            else:
                for a_, d, v_ in pic:
                    if a_ <= x < a_ + d: w = x - a_; y = v_ * w - .5 * GRAV * w * w; r = giro * .18 * math.sin(math.pi * w / d) * (v_ / (GRAV * T0))
                for a_ in [en] + [q[0] + q[1] for q in pic]:
                    if x >= a_: w = x - a_; s -= aplasta * (1 if a_ == en else bot) * math.exp(-13 * w) * math.cos(34 * w)
            return (0, y, 0), (0, 0, r), (1 - s * .5, 1 + s, 1 - s * .5)
        t.anima(g, fn); t.golpe(en, fuerza, sfx)
        for k, (a_, d, v_) in enumerate(pic[:2]): t.golpe(a_ + d, fuerza * bot ** (k + 1), sfx, camara=False)

    def pop(t, g, en, dur=.42, sfx='pop', fuerza=.6):
        t.anima(g, lambda x: ((0, 0, 0), (0, 0, 0), (max(elas((x - en) / dur), 1e-4),) * 3))
        if sfx: t.ev.append((round(en + .04, 3), sfx, fuerza))

    def chau(t, g, en, dur=.18): t.anima(g, lambda x: ((0, 0, 0), (0, 0, 0), (max(1 - ent3((x - en) / dur), 1e-4),) * 3))

    def salta(t, g, en, alto=.5, giro=0, dur=None):
        d = dur or 2 * math.sqrt(2 * alto / GRAV) * 1.35; k = 4 * alto / d / d
        def fn(x):
            w = x - en; y = k * w * (d - w) if 0 < w < d else 0; s = -.07 * math.exp(-14 * (w - d)) * math.cos(34 * (w - d)) if w >= d else (-.05 * math.sin(math.pi * lim((w + .09) / .09)) if -.09 < w < 0 else 0)
            return (0, y, 0), (0, 0, giro * math.sin(math.pi * lim(w / d))), (1 - s * .5, 1 + s, 1 - s * .5)
        t.anima(g, fn)

    def mueve(t, g, en, dur, pos=(0, 0, 0), rot=(0, 0, 0), esc=1, curva=suav):
        """pos en (derecha, arriba, hacia la cámara)."""
        def fn(x): k = curva((x - en) / dur); return tuple(q * k for q in pos), tuple(q * k for q in rot), (1 + (esc - 1) * k,) * 3
        t.anima(g, fn)

    def desde(t, g, en, dur, pos=(0, 0, 0), rot=(0, 0, 0), curva=sal3):
        """Entra desde otro lado y termina en su lugar."""
        def fn(x): k = 1 - curva((x - en) / dur); return tuple(q * k for q in pos), tuple(q * k for q in rot), (1, 1, 1)
        t.anima(g, fn)

    def vive(t, g, amp=.03, vel=1.0, fase=0, giro=.02):
        """Respira: que nada quede congelado."""
        t.anima(g, lambda x: ((0, amp * math.sin(2 * math.pi * vel * x + fase), 0), (0, 0, giro * math.sin(2 * math.pi * vel * .5 * x + fase)), (1, 1, 1)))

    def gira(t, g, vueltas=1.0, en=0, dur=None, curva=None):
        d = dur or t.dur; t.anima(g, lambda x: ((0, 0, 0), (0, 2 * math.pi * vueltas * ((curva or lim)((x - en) / d)), 0), (1, 1, 1)))

    def crece(t, o, en, dur, eje=1, desde=0.0, hasta=1.0, curva=suav):
        """Llenar o vaciar: estira un objeto por un eje desde su origen."""
        def fn(x): k = max(desde + (hasta - desde) * curva((x - en) / dur), 1e-4); return (0, 0, 0), (0, 0, 0), tuple(k if i == eje else 1 for i in range(3))
        t.anima(o, fn)

    def ver(t, g, de=0, a=1e9):
        """Se ve solo entre dos momentos."""
        t.tapa.append((g, de, a))

    def ancla(t, nombre, p, g=None):
        """Punto que el montaje usa para pegar un rótulo: p en coordenadas de Blender, o relativo a un grupo si se pasa g."""
        t.anc.append((nombre, Vector(p), g))

    # ---- física de verdad (Bullet): cosas que caen, chocan, ruedan y se quedan donde quedan
    def lluvia(t, gs, en, desde, forma='BOX', giro=6, quietos=(), pica=.28, roce=.55, vel=0, sfx='terron', fuerza=.5, g=None, masa=1, empuje=None, corral=None):
        """gs[i] se suelta en el segundo en[i] desde desde(i) = (x, y, z) en Blender. quietos: grupos con los que choca.
        corral = (x0, x1, y0, y1): paredes invisibles para que nada se vaya de cuadro."""
        s = bpy.context.scene; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); cuad = lambda x: int(round(x * FPS)) + 1
        if not s.rigidbody_world:
            bpy.ops.rigidbody.world_add(); w = s.rigidbody_world; w.substeps_per_frame = 24; w.solver_iterations = 30
        s.gravity = (0, 0, -(g or GRAV)); w = s.rigidbody_world; w.point_cache.frame_start = 1; w.point_cache.frame_end = t.n + 2
        def puntos(gr):
            P = []
            for o in gr.children_recursive:
                if o.type in ('MESH', 'CURVE', 'FONT'):
                    e = o.evaluated_get(dg); me = e.to_mesh(); q = [e.matrix_world @ v.co for v in me.vertices]; e.to_mesh_clear(); P += q if len(q) < 500 else random.sample(q, 500)
            return P
        def cuerpo(P, din, fo):
            import bmesh
            a = Vector([min(p[i] for p in P) for i in range(3)]); b = Vector([max(p[i] for p in P) for i in range(3)]); c = (a + b) / 2; bm = bmesh.new()
            if fo == 'BOX': d = (b - a) / 2; P = [Vector((x, y, z)) for x in (a.x, b.x) for y in (a.y, b.y) for z in (a.z, b.z)]
            for p in P: bm.verts.new(p - c)
            bmesh.ops.convex_hull(bm, input=bm.verts); [bm.verts.remove(v) for v in [v for v in bm.verts if not v.link_faces]]
            me = bpy.data.meshes.new('px'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('px', me); bpy.context.collection.objects.link(o); o.location = c; o.hide_render = True; bpy.context.view_layer.update()
            bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type='ACTIVE' if din else 'PASSIVE'); r = o.rigid_body; r.collision_shape = 'BOX' if fo == 'BOX' else 'CONVEX_HULL'; r.friction = roce; r.restitution = pica; r.use_margin = True; r.collision_margin = .004; r.mass = masa; r.linear_damping = .04; r.angular_damping = .12; o.select_set(False)
            return o
        if not getattr(t, 'piso', None):
            piso = t.piso = cuerpo([Vector((x, y, z)) for x in (-40, 40) for y in (-40, 40) for z in (-2, 0)], False, 'BOX'); piso.rigid_body.restitution = .5
        for q in quietos: cuerpo(puntos(q), False, 'HULL')
        if corral:
            x0, x1, y0, y1 = corral
            for a_, b_ in (((x0 - 2, -40), (x0, 40)), ((x1, -40), (x1 + 2, 40)), ((-40, y0 - 2), (40, y0)), ((-40, y1), (40, y1 + 2))): cuerpo([Vector((x, y, z)) for x in (a_[0], b_[0]) for y in (a_[1], b_[1]) for z in (0, 40)], False, 'BOX')
        cs = []
        for i, gr in enumerate(gs):
            G0 = gr.matrix_world.copy(); esc = gr.matrix_world.to_scale(); o = cuerpo(puntos(gr), True, forma); P0 = o.matrix_world.copy(); c = o; f0 = cuad(en[i]); p = Vector(desde(i))
            ro = Euler([random.uniform(-3, 3) for _ in range(3)]) if giro else Euler((0, 0, random.uniform(-.2, .2))); w_ = [random.uniform(-giro, giro) / FPS for _ in range(3)]; e_ = Vector(empuje(i)) / FPS if empuje else Vector((0, 0, 0))
            for k in (-3, 0): # arranca ya con velocidad y girando
                o.location = p + Vector((0, 0, -k * vel / FPS)) + e_ * k; o.rotation_euler = (ro.x + w_[0] * k, ro.y + w_[1] * k, ro.z + w_[2] * k); o.keyframe_insert('location', frame=f0 + k); o.keyframe_insert('rotation_euler', frame=f0 + k)
            o.rigid_body.kinematic = True; o.rigid_body.keyframe_insert('kinematic', frame=1); o.rigid_body.kinematic = True; o.rigid_body.keyframe_insert('kinematic', frame=max(f0, 2)); o.rigid_body.kinematic = False; o.rigid_body.keyframe_insert('kinematic', frame=max(f0, 2) + 1)
            cs.append((gr, o, P0, G0, f0))
        t.sims = getattr(t, 'sims', []) + [(cs, sfx, fuerza)]
        return cs

    def _simula(t):
        """Corre la física una vez y guarda dónde está cada cosa en cada cuadro."""
        t.pista = {}
        if not getattr(t, 'sims', None): return
        s = bpy.context.scene; s.frame_start = 1; s.frame_end = t.n + 2; P = {}
        for f in range(1, t.n + 3):
            s.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
            for cs, _, _ in t.sims:
                for gr, o, P0, G0, f0 in cs: P.setdefault(o, []).append(o.evaluated_get(dg).matrix_world.copy())
        for cs, sfx, fu in t.sims:
            for gr, o, P0, G0, f0 in cs:
                M = P[o]; inv = P0.inverted(); t.pista[gr] = [M_RAIZ.inverted() @ (m @ inv @ G0) for m in M]
                v = [(M[k + 1].translation - M[k].translation) * FPS for k in range(len(M) - 1)]; ult = -9
                for k in range(max(f0, 1), len(v)):   # golpe = cambio brusco de velocidad
                    dv = (v[k] - v[k - 1]).length - GRAV / FPS * 1.4
                    if dv > 2.2 and k - ult > 2: t.ev.append((round((k - .3) / FPS, 3), sfx, round(min(1, dv / 22) * fu, 3))); ult = k
                gr['golpes'] = 1
        for cs, _, _ in t.sims:
            for _, o, *_ in cs: bpy.data.objects.remove(o)
        bpy.ops.rigidbody.world_remove()

    # ---- número que cuenta (letras 3D en el set)
    def cuenta(t, vals, en, pos=(0, 2.4, 0), tam=4.2, color=NEGRO, m=None, prof=.8, ancho=None, sfx='tic', bisel=.06, giro=0, pulso=.22):
        """vals[i] aparece en en[i] y queda hasta el que sigue."""
        m = m or mat(color, .34, coat=.3); gs = []
        for i, v in enumerate(vals):
            g = G(pos, giro); o = texto3d(str(v), tam, m, (0, 0, 0), g, prof=prof, bisel=bisel, esp=.93); bpy.context.view_layer.update()
            if ancho and o.dimensions.x > ancho: o.scale = (ancho / o.dimensions.x,) * 3
            t.ver(g, en[i], en[i + 1] if i + 1 < len(vals) else 1e9)
            t.anima(g, lambda x, a=en[i]: ((0, 0, 0), (0, 0, 0), (1 + pulso * math.exp(-11 * max(x - a, 0)) * math.cos(20 * max(x - a, 0)),) * 3)); gs.append(g)
            if sfx: t.ev.append((round(en[i], 3), sfx, round(i / max(1, len(vals) - 1), 3)))
        return gs

    # ---- set y cámara (llamar cuando ya están todos los objetos: las luces oscuras se enlazan a lo que existe)
    def claro(t, color=LIMA, k=1.0): ciclorama(color); luces('claro', k)
    def oscuro(t, k=1.18, foco=(0, 0, 2), contra=LIMA, c='#2f2f31', espejo=.6, **q): ciclorama(c, espejo=espejo); luces('oscuro', k, foco, contra=contra, **q)

    def cam(t, p0, a0, p1=None, a1=None, lente=53, curva=suav, en=0, dur=None, mas=()):
        """De (p0 mirando a a0) hasta (p1, a1). mas = [(segundo, duración, corrimiento de cámara, corrimiento de mira)]"""
        p0, a0 = Vector(p0), Vector(a0); p1 = Vector(p1) if p1 else p0; a1 = Vector(a1) if a1 else a0; d = dur or t.dur - en
        def fn(x):
            k = curva((x - en) / d); p = p0.lerp(p1, k); a = a0.lerp(a1, k)
            for e, du, dp, da in mas: q = suav((x - e) / du); p = p + Vector(dp) * q; a = a + Vector(da) * q
            return p, a
        t.camf = (fn, lente)

    # ---- grabar en claves
    def hornea(t):
        t._simula(); s = bpy.context.scene; bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; s.frame_start = 1; s.frame_end = t.n
        for g, fs in t.mov.items():
            L, Ro, E = t.base[g]; pis = t.pista.get(g)
            for f in range(0, t.n + 2):
                x = (f - 1) / FPS; l = Vector(L); r = Vector(Ro); e = Vector(E)
                for fn in fs:
                    a, b, c = fn(x); l += Vector(a); r += Vector(b); e = Vector([e[i] * c[i] for i in range(3)])
                if pis is None: g.location = l; g.rotation_euler = r; g.keyframe_insert('location', frame=f); g.keyframe_insert('rotation_euler', frame=f)
                g.scale = e; g.keyframe_insert('scale', frame=f)
        for g, s0, T0, q0, q1, ro in t.granos:   # solo mientras caen
            a = math.floor(s0 * FPS) + 1; b = math.ceil((s0 + T0) * FPS) + 1
            for f in range(a - 1, b + 2):
                u = (f - 1) / FPS - s0; k = lim(u / T0); p = q0.lerp(q1, k); z = q0.z - (q0.z - q1.z) * k * k; g.location = (p.x, z, -p.y); g.rotation_euler = [w * u for w in ro]; g.scale = (1 if 0 <= u <= T0 else 1e-4,) * 3
                for c in ('location', 'rotation_euler', 'scale'): g.keyframe_insert(c, frame=f)
        for g, s0, T0, pos, rot in t.vuelan:
            for f in range(math.floor(s0 * FPS), math.ceil((s0 + T0) * FPS) + 3):
                u = (f - 1) / FPS - s0; g.location = pos(lim(u, 0, T0)); g.rotation_euler = rot(lim(u, 0, T0)); g.scale = (1 if 0 <= u <= T0 else 1e-4,) * 3
                for c in ('location', 'rotation_euler', 'scale'): g.keyframe_insert(c, frame=f)
        for g, M in t.pista.items():
            g.rotation_mode = 'QUATERNION'; ant = None; E = Vector(t.base[g][2]) if g in t.base else Vector(g.scale)
            for k, m in enumerate(M):
                l, q, _ = m.decompose()
                if ant and ant.dot(q) < 0: q = -q
                ant = q; g.location = l; g.rotation_quaternion = q; g.keyframe_insert('location', frame=k + 1); g.keyframe_insert('rotation_quaternion', frame=k + 1)
        if getattr(t, 'vuelo', None): t._vuela()
        for g, mano_, c, r0, a in t.lleva:   # lo que un personaje tiene en la mano
            W = []
            for f in range(0, t.n + 2): s.frame_set(max(f, 1)); W.append((f, M_RAIZ.inverted() @ (mano_.matrix_world @ Vector((0, -.16, .10)))))
            b0 = t.base[g][1] if g in t.base else Vector(g.rotation_euler)
            for f, q in W: x = (f - 1) / FPS; ro = Vector(r0(x) if callable(r0) else r0); g.location = q + Euler(ro).to_matrix() @ Vector(c); g.rotation_euler = ro; g.keyframe_insert('location', frame=f); g.keyframe_insert('rotation_euler', frame=f)
        for g, de, a in t.tapa:   # constante: aparece y desaparece de un cuadro al otro
            for o in [g] + list(g.children_recursive):
                if o.type == 'EMPTY': continue
                for f in range(1, t.n + 1):
                    x = (f - 1) / FPS; v = not (de - 1e-6 <= x < a - 1e-6)
                    if f == 1 or v != ant_: o.hide_render = v; o.keyframe_insert('hide_render', frame=f)
                    ant_ = v
        fn, lente = t.camf; c = camara((0, -17, 4), (0, 0, 2), lente); t.camo = c
        for f in range(0, t.n + 2):
            x = (f - 1) / FPS; p, a = fn(x); q = (a - p).to_track_quat('-Z', 'Y'); dx = dy = ro = 0
            for e, fu in t.sac:
                w = x - e
                if 0 <= w < .5: k = fu * math.exp(-11 * w); dx += .035 * k * math.sin(61 * w + e * 9); dy -= .11 * k * math.cos(44 * w); ro += .0035 * k * math.sin(52 * w + 1)
            c.rotation_mode = 'QUATERNION'; c.location = p + q @ Vector((dx, dy, 0)); c.rotation_quaternion = q @ Euler((0, 0, ro)).to_quaternion(); c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_quaternion', frame=f)

    def _vuela(t):
        """El avioncito: va en la mano hasta que lo sueltan y después sigue la curva (puntos en: derecha, arriba, hacia la cámara). Termina de frente, tapando el cuadro."""
        g, mano_, a, C, reposo = t.vuelo; s = bpy.context.scene; g.rotation_mode = 'QUATERNION'; W = []; inv = M_RAIZ.inverted()
        def enlamano(f): s.frame_set(max(f, 1)); return inv @ (mano_.matrix_world @ Vector((0, -.16, .16)))
        f0 = int(round(a * FPS)) + 1; p0 = enlamano(f0); K = [(0, p0)] + [(q[0], Vector(q[1])) for q in C]; n = len(K); v0 = (p0 - enlamano(f0 - 2)) * FPS / 2
        m = [v0.lerp((K[1][1] - p0) / K[1][0], .5)] + [(K[i + 1][1] - K[i - 1][1]) / (K[i + 1][0] - K[i - 1][0]) for i in range(1, n - 1)] + [(K[-1][1] - K[-2][1]) / (K[-1][0] - K[-2][0]) * 1.4]
        def pos(w):
            i = max(k for k in range(n - 1) if K[k][0] <= w or k == 0); d = K[i + 1][0] - K[i][0]; u = min((w - K[i][0]) / d, 1.0); u2, u3 = u * u, u ** 3
            return (2 * u3 - 3 * u2 + 1) * K[i][1] + (u3 - 2 * u2 + u) * d * m[i] + (-2 * u3 + 3 * u2) * K[i + 1][1] + (u3 - u2) * d * m[i + 1]
        fin = K[-1][0]; ant = None
        for f in range(0, t.n + 2):
            x = (f - 1) / FPS; w = x - a; l = enlamano(f) if w <= 0 else pos(w); d = Vector(reposo).normalized() if w <= 0 else (pos(min(w, fin - .021) + .02) - pos(min(w, fin - .021) - .02)).normalized()
            if 0 < w < .12: d = Vector(reposo).normalized().lerp(d, w / .12).normalized()
            lado_ = 0 if w <= 0 else lim((pos(w + .06) - 2 * pos(w) + pos(w - .06)).x * 9, -1.1, 1.1); ar = Vector((lado_, 1, 0)); k = suav((w - fin + .30) / .26)
            z = d.cross(ar).normalized(); y = z.cross(d); q = Matrix((d, y, z)).transposed().to_quaternion()
            if k > 0: q = q.slerp(Matrix((Vector((.12, .99, 0)).normalized(), Vector((0, 0, 1)), Vector((.99, -.12, 0)).normalized())).transposed().to_quaternion(), k)   # al final muestra las alas de frente
            if ant and ant.dot(q) < 0: q = -q
            ant = q; W.append((f, l.copy(), q.copy()))
        for f, l, q in W: g.location = l; g.rotation_quaternion = q; g.keyframe_insert('location', frame=f); g.keyframe_insert('rotation_quaternion', frame=f)

    def datos(t):
        """Golpes y puntos en pantalla (en píxeles de 1080×1920)."""
        from bpy_extras.object_utils import world_to_camera_view as wv
        s = bpy.context.scene; an = {n: [] for n, _, _ in t.anc}; h = hashlib.sha1()
        for f in range(1, t.n + 1):
            s.frame_set(f)
            for n, p, g in t.anc: q = wv(s, t.camo, (g.matrix_world @ p) if g else p); an[n].append((round(q.x * 1080, 1), round((1 - q.y) * 1920, 1)))
            if f % 15 == 0:
                for g in list(t.pista): h.update(('%.2f %.2f %.2f' % tuple(g.matrix_world.translation)).encode())
        return dict(dur=t.dur, n=t.n, ev=sorted((e for e in t.ev if e[0] < t.dur), key=lambda e: e[0]), anclas=an, fisica=h.hexdigest())


# ---------- acciones listas
def llena(t, v, en, dur, desde=0., hasta=1., sfx=.7):
    """Llena o vacía un vaso de agua(): el líquido se estira y se abre con el vaso."""
    l = next(o for o in v.children if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.startswith('agua'))
    def fn(x): k = max(desde + (hasta - desde) * suav((x - en) / dur), 1e-3); r = (.80 + .148 * k) / .948; return (0, 0, 0), (0, 0, 0), (r, k, r)
    t.anima(l, fn)
    if desde <= 0: t.ver(l, en)
    if sfx: t.ev.append((round(en, 3), 'agua', sfx, {'d': round(dur + .1, 2)}))


def chorro(t, desde, hasta, de, a, n=110, tam=.055, m=None, ancho=.07, forma=(1, 1, 1), abre=.10, sfx='grano', cada=6):
    """Granos que caen en hilo de un punto a otro (coordenadas de Blender)."""
    p0, p1 = Vector(desde), Vector(hasta); T0 = math.sqrt(2 * (p0.z - p1.z) / GRAV); m = m or mat('#ffffff', .9); me = None; r = random.Random(4)
    for i in range(n):
        s = de + (a - de) * i / n; g = G((0, 0, 0), nombre='grano')
        if me is None: o = esfera(tam, m, (0, 0, 0), g, forma, seg=14); me = o.data
        else: o = bpy.data.objects.new('grano', me); bpy.context.collection.objects.link(o); o.parent = g; o.scale = forma
        q0 = p0 + Vector((r.gauss(0, ancho), r.gauss(0, ancho), 0)); q1 = p1 + Vector((r.gauss(0, ancho + abre), r.gauss(0, ancho + abre), 0)); ro = [r.uniform(-9, 9) for _ in range(3)]; t.granos.append((g, s, T0, q0, q1, ro))
        if sfx and i % cada == 0: t.ev.append((round(s + T0, 3), sfx, r.uniform(.3, .8)))


def hilo(t, desde, hasta, de, a, r=.09, m=None, sfx='agua', fuerza=.8):
    """Chorro continuo de un líquido: nace arriba, llega abajo y se corta desde arriba."""
    p0, p1 = Vector(desde), Vector(hasta); h = p0.z - p1.z; T0 = math.sqrt(2 * h / GRAV); g = G((0, 0, 0), nombre='hilo'); n = 60; pts = [(r * (1.25 - .45 * (i / n) ** .5) * (1 + .06 * math.sin(i * .7) + .03 * math.sin(i * 1.9)) * (1 if 0 < i < n else .01), -i / n) for i in range(n + 1)][::-1]
    torno(pts, m, (0, 0, 0), g, 24)
    def fn(x):
        ar = p0.z - .5 * GRAV * max(x - a, 0) ** 2; ab = max(p0.z - .5 * GRAV * max(x - de, 0) ** 2, p1.z); ar = max(ar, p1.z); l = max(ar - ab, 1e-3); k = (1 + .06 * math.sin(x * 47)) if l > .02 else 1e-3
        return (p0.x + (p1.x - p0.x) * .5, ar, -p0.y), (0, x * 19, .5 * math.atan2(p0.x - p1.x, h)), (k, l, k)
    t.anima(g, fn); t.ver(g, de, a + T0)
    if sfx: t.ev.append((round(de + T0, 3), sfx, fuerza, {'d': round(max(a - de, .25), 2)}))
    return g


def escalones(t, g, n, en, cada, alto, sfx='tic', de=1):
    """Una torre que sale del piso de a un bloque por vez (con lo que tenga arriba)."""
    def fn(x): return (0, alto * (sum(elas((x - en - i * cada) / .26) for i in range(math.ceil(n))) - math.ceil(n)) * n / math.ceil(n), 0), (0, 0, 0), (1, 1, 1)
    t.anima(g, fn)


def semana(t, pos, prende, lado=.76, paso=.83, **k):
    """Los 7 días en cubos; prende = {día: segundo en que se enciende}. Devuelve la posición de arriba de cada uno."""
    q = dias(pos, (), lado=lado, paso=paso, **k); a = bpy.data.objects; ant = set(o.name for o in a); dias(pos, tuple(prende), lado=lado, paso=paso, **k); nue = [o for o in a if o.name not in ant and o.type != 'EMPTY']; vie = [o for o in a if o.name in ant and o.parent and o.parent.name.startswith('dias') and o.type != 'EMPTY']
    for i in range(7):
        x = (i - 3) * paso
        for o in nue:
            if abs(o.location.x - x) < .05: t.ver(o, prende.get(i, 1e8)); t.anima(o, lambda z, e=prende.get(i, 1e8): ((0, 0, 0), (0, 0, 0), (1 + .16 * math.exp(-9 * max(z - e, 0)) * math.cos(22 * max(z - e, 0)),) * 3))
        for o in vie:
            if abs(o.location.x - x) < .05: t.ver(o, 0, prende.get(i, 1e9))
    return q


def balanza_viva(t, pos, vals, en, bano=False, **k):
    """Balanza que va marcando: vals[i] desde en[i]. De cocina, o de baño con bano=True."""
    g = (balanza_bano if bano else balanza)(pos, vals[0], **k); base_ = next(o for o in g.children_recursive if o.type == 'MESH' and o.data.uv_layers and o.data.materials[0].name.startswith('img')); w = k.get('w', 3.0 if bano else 3.5)
    for i, v in enumerate(vals):
        o = base_ if i == 0 else imagen(pinta(1300, 420, '#0A0E05', [(v, .52, .80, LIMA)]), w * .60, .62, base_.parent, tuple(base_.location), rug=.25, emi=1.5) if bano else imagen(pinta(1200, 340, '#0A0E05', [(v, .52, .78, LIMA)]), w * .64, .60, base_.parent, tuple(base_.location), rug=.25, emi=1.5); t.ver(o, en[i], en[i + 1] if i + 1 < len(vals) else 1e9)
    return g


def reloj_vivo(t, pos, horas, en, giro=0, esc=1, color='#FF4B3A'):
    """Despertador digital que va cambiando de hora."""
    g = G(pos, giro, esc, nombre='reloj'); caja(1.9, 1.0, .75, mat('#15161a', .35, coat=.3), (0, .5, 0), g, bisel=.1, seg=8)
    for i, h in enumerate(horas): o = imagen(pinta(760, 380, '#050607', [(h, .52, .58, color)]), 1.6, .8, g, (0, .5, .379), rug=.2, emi=2.2); t.ver(o, en[i], en[i + 1] if i + 1 < len(horas) else 1e9)
    return g


def salpica(t, p0, n, de, a, m=None, tam=.09, vel=(2.6, 5.0), sfx='gota', cada=3, atras=.4):
    """Gotas que saltan de un punto hacia los costados y desaparecen al tocar el piso. p0(i) → punto de salida en Blender."""
    m = m or mat('#5FB9EE', .05, coat=1, emi=.25); r = random.Random(9); me = None
    for i in range(n):
        s = de + (a - de) * (i + .5) / n; g = G((0, 0, 0), nombre='salpica')
        if me is None: o = esfera(tam, m, (0, 0, 0), g, (.8, 1.25, .8), seg=18); me = o.data
        else: o = bpy.data.objects.new('gota', me); bpy.context.collection.objects.link(o); o.parent = g; k = r.uniform(.6, 1.2); o.scale = (.8 * k, 1.25 * k, .8 * k)
        q = Vector(p0(i)); la = 1 if i % 2 else -1; v = Vector((la * r.uniform(.4, 1) * vel[0], -r.uniform(-atras, 1) * vel[0] * .8, r.uniform(.6, 1) * vel[1])); g_ = GRAV * .32; T0 = (v.z + math.sqrt(v.z ** 2 + 2 * g_ * q.z)) / g_
        t.vuelan.append((g, s, T0, lambda u, q=q, v=v, g_=g_: (q.x + v.x * u, q.z + v.z * u - .5 * g_ * u * u, -(q.y + v.y * u)), lambda u, v=v, g_=g_: (0, 0, -math.atan2(v.x, v.z - g_ * u))))
        if sfx and i % cada == 0: t.ev.append((round(s + T0, 3), sfx, r.uniform(.4, .9)))


def balanza_dos(t, pos, ang, L=1.92, H=3.45, r=1.12, caida=1.98, **k):
    """Balanza de dos platillos que se mueve: ang(x) en radianes (positivo baja el de la derecha). Devuelve dónde apoyar y cómo se mueve cada lado."""
    ant = set(bpy.data.objects); g, a, b = balanza_platos(pos, 0, 1.0, L=L, H=H, r=r, caida=caida, **k); nue = [o for o in bpy.data.objects if o not in ant]; bpy.context.view_layer.update()
    viga = next(o for o in nue if o.type == 'EMPTY' and o.parent == g); t.anima(viga, lambda x: ((0, 0, 0), (0, 0, -ang(x)), (1, 1, 1))); mov = {}
    for sg in (-1, 1): mov[sg] = lambda x, sg=sg: ((sg * L * (math.cos(ang(x)) - 1), -sg * L * math.sin(ang(x)), 0), (0, 0, 0), (1, 1, 1))
    for o in nue:
        if o.parent == g and o.type in ('MESH', 'CURVE'):
            cx = sum((o.matrix_world @ Vector(c)).x for c in o.bound_box) / 8 - pos[0]
            if abs(cx) > .5: t.anima(o, mov[1 if cx > 0 else -1])
    return g, a, b, mov


def aguja_de(g): return next(o for o in g.children if o.type == 'EMPTY' and abs(o.location.z - .30) < 1e-3)


class Actor:
    """Un personaje de la serie con las articulaciones a mano: brazos, párpados, ojos y tapa."""
    def __init__(s, t, quien, pos=(0, 0, 0), giro=0, esc=1, cara='feliz', gesto='quieto', mira='cam', **k):
        """quien: nombre de un personaje, o un grupo ya armado con cara3d y brazos3d (salero, papa, terrón)."""
        if not isinstance(gesto, str): GES['libre'] = tuple(gesto); gesto = 'libre'
        s.t = t; s.g = personaje(quien, pos, giro=giro, esc=esc, cara=cara, gesto=gesto, mira=mira, **k) if isinstance(quien, str) else quien; s.gesto = list(GES[gesto] if isinstance(gesto, str) else gesto); s.giro = giro; s.esc = esc
        E = [c for c in s.g.children if c.type == 'EMPTY']; s.hombros = sorted([c for c in E if abs(c.rotation_euler.x + .18) < 1e-4], key=lambda c: c.location.x); s.codos = [next(c for c in h.children if c.type == 'EMPTY') for h in s.hombros]; s.manos = [next(c for c in k_.children if c.type == 'EMPTY') for k_ in s.codos]
        s.cara = next(c for c in E if sum(1 for q in c.children if q.type == 'EMPTY' and abs(abs(q.location.x) - .37) < 1e-3) == 2); s.ojos = [c for c in s.cara.children if c.type == 'EMPTY' and abs(abs(c.location.x) - .37) < 1e-3]; s.pup = [next(c for c in o.children if c.type == 'EMPTY') for o in s.ojos]
        s.parp = [[c for c in o.children if c.type == 'MESH' and .355 < max(v.co.length for v in c.data.vertices) < .37] for o in s.ojos]; s.tapa = next((c for c in E if c.location.y > 2.2), None)

    def pose(s, en, dur, gesto, curva=suav):
        """Pasa los brazos a otro gesto (nombre de GES o los cuatro ángulos)."""
        b = list(GES[gesto] if isinstance(gesto, str) else gesto); a = s.gesto; s.gesto = b
        for i, sg in enumerate((-1, 1)):
            for o, k in ((s.hombros[i], i), (s.codos[i], 2 + i)): s.t.anima(o, lambda x, d=sg * (b[k] - a[k]): ((0, 0, 0), (0, 0, d * curva((x - en) / dur)), (1, 1, 1)))

    def parpadea(s, *en):
        for o in s.parp:
            if len(o) < 2: continue
            for m, d in ((o[0], 1.45 - o[0].rotation_euler.x), (o[1], -.25 - o[1].rotation_euler.x)):
                for e in en: s.t.anima(m, lambda x, e=e, d=d: ((0, 0, 0), (d * max(0, 1 - abs(x - e) / .085), 0, 0), (1, 1, 1)))

    def mira(s, en, dur, dx, dy):
        for q in s.pup: s.t.mueve(q, en, dur, (dx, dy, 0))

    def agarra(s, g, lado=1, corr=(0, 0, 0), rot=(0, 0, 0)):
        """Lleva algo en la mano (lado 1 = la de la derecha de la imagen). corr: desde la mano hasta el origen del objeto; rot puede depender del tiempo."""
        s.t.lleva.append((g, s.manos[1 if lado > 0 else 0], corr, rot, 0))


def apoya(g, z=0):
    """Baja (o sube) un objeto hasta que toca el piso, o la altura z. Llamarla antes de animarlo."""
    bpy.context.view_layer.update(); g.location.z += z - min((o.matrix_world @ Vector(c)).z for o in g.children_recursive if o.type in ('MESH', 'CURVE') for c in o.bound_box); bpy.context.view_layer.update(); return g


def brilla(g, k=.5):
    """Luz propia: para lo que se acerca a la cámara y queda de espaldas a las luces."""
    for o in [g] + list(g.children_recursive):
        for m in (o.data.materials if getattr(o, 'data', None) and hasattr(o.data, 'materials') else []): b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = b.inputs['Base Color'].default_value; b.inputs['Emission Strength'].default_value = k


TEMAS = {}
def toma(tema, n):
    def d(f): TEMAS[(tema, n)] = f; return f
    return d


def alista(pct=75, muestras=10, borroso=True, rebotes=4):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = muestras; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.adaptive_min_samples = 0
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = rebotes; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 4; c.transparent_max_bounces = 8
    for k, v in (('denoising_quality', 'BALANCED'), ('denoising_prefilter', 'FAST'), ('use_light_tree', False), ('use_animated_seed', False), ('use_fast_gi', True), ('ao_bounces_render', 1)):   # luz rebotada aproximada: tarda menos y los blancos quedan blancos
        if hasattr(c, k): setattr(c, k, v)
    c.seed = 7; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 6; s.render.use_persistent_data = False   # con True, cada tanto un cuadro salía con una luz de menos
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1080, 1920, pct; s.render.fps = FPS
    s.render.use_motion_blur = borroso; s.render.motion_blur_shutter = .38
    s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'
    im = s.render.image_settings; im.file_format = 'JPEG'; im.color_mode = 'RGB'; im.quality = 96
    for m in bpy.data.materials:   # sin dispersión interna: a este tamaño no se nota y tarda un tercio menos
        if m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type == 'BSDF_PRINCIPLED': n.inputs['Subsurface Weight'].default_value = 0


def arma(tema, n, dur, frases):
    import hacer, temas  # noqa: F401  (las escenas se registran solas)
    limpiar(); t = Toma(dur, frases); t.pal = hacer.hablado(hacer.guion(tema)['tomas'][n - 1]['frases'][0]['voz']).lower().split(); TEMAS[(tema, n)](t); t.hornea(); return t   # t.pal[k] se dice en t.f[0]['w'][k]


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('tema'); p.add_argument('toma', type=int); p.add_argument('--sal', required=True); p.add_argument('--cuadros'); p.add_argument('--pct', type=int, default=75); p.add_argument('--muestras', type=int, default=10); p.add_argument('--hoja', type=int); p.add_argument('--tiempos'); p.add_argument('--solo_datos', action='store_true'); p.add_argument('--en')
    a = p.parse_args(); sys.modules['motor'] = sys.modules['__main__']
    if a.tiempos: D = json.load(open(a.tiempos, encoding='utf-8'))
    else:
        import hacer; D = hacer.tiempos(a.tema, True)[0]
    q = D['tomas'][a.toma - 1]; os.makedirs(a.sal, exist_ok=True); x0 = time.time(); t = arma(a.tema, a.toma, q['dur'], q['frases']); alista(a.pct, a.muestras)
    json.dump(t.datos(), open(f'{a.sal}/toma{a.toma}{"." + a.cuadros.replace(":", "-") if a.cuadros else ""}.json', 'w')); s = bpy.context.scene; print(f'armada en {time.time() - x0:.1f} s, {t.n} cuadros, {len(t.ev)} golpes', flush=True)
    if a.solo_datos: sys.exit()
    if a.en: L = [int(float(x) * FPS) for x in a.en.split(',')]
    elif a.hoja: L = [int((k + .5) * t.n / a.hoja) for k in range(a.hoja)]
    else: b, c = map(int, a.cuadros.split(':')) if a.cuadros else (0, t.n); L = range(b, min(c, t.n))
    x0 = time.time()
    for k in L: s.frame_set(k + 1); s.render.filepath = f'{a.sal}/t{a.toma}_{k:04d}.jpg'; bpy.ops.render.render(write_still=True)
    print(f'{len(L)} cuadros en {time.time() - x0:.0f} s')
