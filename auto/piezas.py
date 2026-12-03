"""Plantillas del generador automático: arma el HTML de cada pieza con kit/lib.py (Design System de BASE)."""
import os, sys, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import page, tiles, pf, cf, E, render, ARROW, WA, LEGAL_TXT  # noqa: E402
from catalogo import PRODUCTOS, CATEGORIA, CATEGORIAS_MAYORISTA, MARCA  # noqa: E402

ST = '''<style>
.op4{position:absolute;left:80px;right:80px;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.op4 .o{position:relative;background:var(--panel);border:2px solid var(--line);display:flex;flex-direction:column}
.op4 .o .ph{flex:1;background:radial-gradient(ellipse at 50% 45%,#3A3A3E 0%,#232326 60%,#141416 100%);border-bottom:2px solid var(--line);display:flex;align-items:center;justify-content:center}
.op4 .o .ph .e{filter:drop-shadow(0 14px 18px rgba(0,0,0,.55))}
.op4 .o .lt{position:absolute;left:0;top:0;background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:36px;width:60px;height:60px;display:flex;align-items:center;justify-content:center}
.op4 .o .nm{height:78px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:900;text-transform:uppercase;white-space:nowrap}
.mv{position:absolute;left:80px;right:80px;height:84px;border:3px solid #4a4a4e;display:flex;align-items:center;justify-content:center;font-family:'Archivo Black';font-size:36px;letter-spacing:2px;gap:14px}
.big{position:absolute;left:80px;right:80px;font-family:'Archivo Black';line-height:1;text-transform:uppercase;letter-spacing:-2px;white-space:nowrap}
.big span{background:var(--l);color:var(--bk);padding:0 24px 8px;display:inline-block}
.nbox{position:absolute;left:80px;right:80px;height:300px;display:flex}
.nbox .n{flex:0 0 360px;background:var(--l);color:var(--bk);display:flex;align-items:center;justify-content:center;font-family:'Archivo Black';line-height:.9}
.nbox .tx{flex:1;background:var(--panel);border:2px solid var(--line);border-left:0;display:flex;flex-direction:column;justify-content:center;padding:0 34px;gap:12px}
.nbox .tx b{font-size:44px;font-weight:900;text-transform:uppercase;line-height:1.05}
.nbox .tx p{font-size:28px;font-weight:600;color:#bdbdc0;line-height:1.3}
.src{position:absolute;left:80px;right:80px;font-size:23px;font-weight:600;color:#a9a9ad;line-height:1.4}.src b{color:#fff}
.st{position:absolute;left:80px;right:80px;display:flex;gap:26px;align-items:center;border:2px solid var(--line);background:var(--panel);padding:0 30px}
.st .e{flex:0 0 100px;text-align:center}
.st p{font-size:26px;font-weight:600;line-height:1.28;color:#d6d6d8}.st p b{display:block;color:#fff;font-weight:900;font-size:31px;text-transform:uppercase;margin-bottom:4px}
.st p em{font-style:normal;color:var(--l);font-weight:800}
.st.on{border-color:var(--l)}
.cta{position:absolute;left:80px;right:80px;font-size:29px;font-weight:800;line-height:1.4}.cta span{color:var(--l)}
.vs2{position:absolute;left:80px;right:80px;display:flex;gap:28px}
.vs2 .c{flex:1;background:var(--panel);border:2px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;position:relative}
.vs2 .c b{font-family:'Archivo Black';font-weight:400;font-size:52px;text-transform:uppercase}
.vs2 .c i{position:absolute;left:0;top:0;background:var(--l);color:var(--bk);font-style:normal;font-family:'Archivo Black';font-size:36px;width:60px;height:60px;display:flex;align-items:center;justify-content:center}
.qm{position:absolute;left:50%;top:50%;width:130px;height:130px;margin-left:-65px;margin-top:-65px;background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:96px;display:flex;align-items:center;justify-content:center;transform:rotate(-6deg);box-shadow:0 18px 40px rgba(0,0,0,.5)}
.tag{position:absolute;right:80px;top:192px;border:2px solid var(--l);color:var(--l);font-weight:800;font-size:22px;letter-spacing:4px;padding:8px 16px}
.shelf{position:absolute;left:80px;right:80px;border:2px solid var(--line);background:radial-gradient(circle 340px at 50% 50%,rgba(198,244,50,.10),transparent 100%),radial-gradient(ellipse at 50% 42%,#3A3A3E 0%,#232326 58%,#141416 100%);display:flex;align-items:flex-end;justify-content:center;gap:6px;padding-bottom:50px}
.shelf img{filter:drop-shadow(0 22px 30px rgba(0,0,0,.6));max-width:24%;object-fit:contain}
.shelf .ic{position:absolute;left:30px;top:26px;width:120px;height:120px;border:3px solid var(--l);background:var(--bk);display:flex;align-items:center;justify-content:center}
.row{position:absolute;left:80px;right:80px;height:150px;display:flex;border:2px solid var(--line);background:var(--panel)}
.row .ph{flex:0 0 190px;background:radial-gradient(ellipse at 50% 42%,#3A3A3E 0%,#232326 58%,#141416 100%);display:flex;align-items:center;justify-content:center;border-right:2px solid var(--line)}
.row .ph img{max-height:86%;max-width:80%;filter:drop-shadow(0 12px 16px rgba(0,0,0,.6))}
.row .tx{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 30px;gap:6px}
.row .tx b{font-size:34px;font-weight:900;text-transform:uppercase;line-height:1}
.row .tx p{font-size:25px;font-weight:600;color:#bdbdc0;line-height:1.25}
.pst{position:absolute;left:80px;right:80px;display:flex;gap:30px;align-items:center}
.pst i{flex:0 0 96px;height:96px;border:3px solid var(--l);color:var(--l);font-style:normal;font-family:'Archivo Black';font-size:52px;display:flex;align-items:center;justify-content:center}
.pst p{font-size:29px;font-weight:600;line-height:1.3;color:#d6d6d8}.pst p b{display:block;color:#fff;font-weight:900;font-size:34px;text-transform:uppercase;margin-bottom:4px}
.pst p em{font-style:normal;color:var(--l);font-weight:800}
.wa{position:absolute;left:80px;right:80px;height:150px;background:var(--l);color:var(--bk);display:flex;align-items:center;justify-content:center;gap:22px}
.wa div{font-family:'Archivo Black';font-size:50px;line-height:1}.wa small{display:block;font-family:Montserrat;font-weight:800;font-size:22px;letter-spacing:2px;margin-bottom:8px}
.cat2{position:absolute;left:80px;right:80px;text-align:center;font-size:27px;font-weight:800;letter-spacing:1.5px;color:#d6d6d8}.cat2 span{color:var(--l)}
.note{position:absolute;left:80px;right:80px;font-size:23px;font-weight:600;color:#a9a9ad;line-height:1.4}
.pr{position:absolute;left:80px;right:80px;height:150px;display:flex;align-items:center;gap:22px}
.pr .p{background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:68px;line-height:1;padding:16px 24px 20px;white-space:nowrap}
.pr .ah{border:3px solid var(--l);color:var(--l);font-weight:900;font-size:25px;letter-spacing:1px;padding:12px 16px;text-transform:uppercase;white-space:nowrap}
.pr .mm{font-size:23px;font-weight:700;color:#a9a9ad;line-height:1.35}
.cmp{position:absolute;left:80px;right:80px;display:grid;grid-template-columns:240px 1fr 1fr}
.cmp > div{height:110px;display:flex;align-items:center;justify-content:center;border-bottom:2px solid var(--line);text-align:center;padding:0 8px}
.cmp .h{font-family:'Archivo Black';font-size:30px;text-transform:uppercase;line-height:1.05}
.cmp .k{justify-content:flex-start;font-size:25px;font-weight:800;letter-spacing:1.5px;color:#a9a9ad;text-transform:uppercase}
.cmp .v{font-size:30px;font-weight:800;color:#e6e6e8}
.cmp .v.pz{font-family:'Archivo Black';font-size:44px;color:var(--l)}
.clock{position:absolute;left:80px;right:80px;height:280px;background:var(--l);color:var(--bk);display:flex;align-items:center;justify-content:center;gap:34px}
.clock div{font-family:'Archivo Black';font-size:150px;line-height:.9}
.clock div small{display:block;font-family:Montserrat;font-weight:900;font-size:32px;letter-spacing:4px;margin-bottom:10px}
.vote{position:absolute;left:80px;right:80px;text-align:center;font-weight:800;font-size:34px;line-height:1.3}
.vote span{color:var(--l)}
.sp .tile .ft .b{font-size:24px}.sp .tile .ft .p{font-size:80px}
.hp .tile .ft .b{font-size:30px}.hp .tile .ft .p{font-size:84px}
</style>'''


def T(titulo, top, fs=None, right=None):
    """Título Montserrat 900; [palabra] = caja lima. Tamaño según el largo."""
    n = len(re.sub(r'[\[\]]', '', titulo))
    if fs is None:
        fs = 84 if n <= 22 else 76 if n <= 32 else 70 if n <= 44 else 62
    html = re.sub(r'\[(.+?)\]', r'<span class="box">\1</span>', titulo)
    st = f'top:{top}px;font-size:{fs}px' + (f';right:{right}px' if right else '')
    return f'<div class="t" style="{st}">{html}</div>'


def limpio(s):
    return re.sub(r'[*\[\]]', '', s)


def EB(txt, top=190):
    return f'<div class="eb" style="top:{top}px">{txt}</div>'


def big(txt, top, maxfs=118):
    fs = int(min(maxfs, 880 / max(1, len(txt) * 0.74)))
    return f'<div class="big" style="top:{top}px;font-size:{fs}px"><span>{txt}</span></div>'


def st_rows(filas, top, alto=165, gap=18, efs=72):
    out = ''
    for e, t, d in filas:
        out += f'<div class="st" style="top:{top}px;height:{alto}px">{E(e, efs)}<p><b>{t}</b>{d}</p></div>'
        top += alto + gap
    return out, top


def op4(ops, top, alto, efs=96, letras=True):
    cel = ''.join(f'<div class="o" style="height:{alto}px"><div class="ph">{E(e, efs)}</div>'
                  + (f'<div class="lt">{"ABCD"[i]}</div>' if letras else '') + f'<div class="nm">{n}</div></div>'
                  for i, (e, n) in enumerate(ops))
    return f'<div class="op4" style="top:{top}px">{cel}</div>'


def btn_catalogo():
    return f'<div class="btn" style="left:80px;bottom:76px;font-size:27px">{E("🛒", 27)} VER CATÁLOGO · LINK EN LA BIO {ARROW}</div>'


def nombre(k):
    return PRODUCTOS[k][0]


def precio(k):
    return PRODUCTOS[k][2]


def opciones_tema(t):
    return t['opciones'] if t['formato'] == 'quiz' else [('✅', 'Verdad'), ('❌', 'Mito')]


# ============ POST EDUCA (4 slides) ============
def post_educa(t, out):
    s1 = ST + EB('Mito o verdad' if t['formato'] == 'mito' else 'Quiz')
    s1 += T(t['titulo'], 240)
    if t['formato'] == 'quiz':
        s1 += op4(t['opciones'], 610, 214, 92)
        s1 += f'<div class="mv" style="top:1094px">COMENTÁ A, B, C O D {E("👇", 36)}</div>'
    else:
        s1 += (f'<div class="vs2" style="top:640px;height:380px"><div class="c" style="height:380px">{E("✅", 130)}<b>Verdad</b></div>'
               f'<div class="c" style="height:380px">{E("❌", 130)}<b>Mito</b></div><div class="qm">?</div></div>')
        s1 += f'<div class="mv" style="top:1094px">COMENTÁ VERDAD O MITO {E("👇", 36)}</div>'

    s2 = ST + EB('La respuesta') + big(t['respuesta'], 240)
    s2 += f'<div class="txt" style="top:400px;font-size:33px">{t["explicacion"]}</div>'
    if t.get('num'):
        v, u, b = t['num']
        fsn = 200 if len(str(v)) <= 2 else 150
        s2 += (f'<div class="nbox" style="top:620px"><div class="n" style="font-size:{fsn}px">{v}</div>'
               f'<div class="tx"><b>{u}</b><p>{b}</p></div></div>')
    else:
        ok = opciones_tema(t)[t['correcta']]
        s2 += (f'<div class="st on" style="top:640px;height:260px">{E(ok[0], 130)}<p><b style="font-size:46px">{ok[1]}</b>'
               f'{"La respuesta correcta" if t["formato"] == "quiz" else "Esa es la respuesta"}</p></div>')
    s2 += f'<div class="src" style="top:1000px">Fuente: <b>{t["fuente"]}</b>.</div>'

    s3 = ST + EB('Tenelo en cuenta') + T('3 [claves]', 240, 80)
    filas, fin = st_rows(t['puntos'], 420, 170, 18)
    s3 += filas + f'<div class="src" style="top:{fin + 16}px">Fuente: <b>{t["fuente"]}</b>.</div>'

    s4 = ST + EB('Antes de irte') + T('Guardalo y [compartilo]', 240, 72)
    if t.get('producto'):
        k = t['producto']
        s4 += tiles([(k, pf(PRODUCTOS[k][1], precio(k)))], 450, 470, 380)
        s4 += (f'<div class="cta" style="top:950px">{E("📌", 29)} <span>Guardalo</span> para después · '
               f'{E("📲", 29)} <span>Mandáselo</span> {t["mandaselo"]}<br>{E("👇", 29)} <span>Comentá:</span> {t["pregunta_final"]}</div>')
    else:
        filas, _ = st_rows([('📌', 'Guardalo', 'Para tenerlo a mano cuando lo necesites.'),
                            ('📲', 'Mandáselo', t['mandaselo'][0].upper() + t['mandaselo'][1:] + '.'),
                            ('👇', 'Comentá', t['pregunta_final'])], 460, 160, 20)
        s4 += filas
    s4 += btn_catalogo()
    return render([page(1, s1, True, 4), page(2, s2, True, 4), page(3, s3, True, 4), page(4, s4, False, 4)], out)


def caption_educa(t):
    fin = '📌 Guardalo y mandáselo ' + t['mandaselo'] + '.'
    return (f"{limpio(t['titulo'])} Deslizá y fijate 👉\n\n{t['caption']}\n\nFuente: {t['fuente']}.\n\n{fin}\n\n"
            + PIE + f"\n\n{t['pregunta_final']} 👇\n\n{t['hashtags']}")


PIE = ('🛒 Catálogo completo en la web: link en la bio\n💬 Consultas por WhatsApp al 11 2178-9431 (solo mensajes, no llamadas)\n\n'
       + LEGAL_TXT)


# ============ CÓMO COMPRAR (slide compartida) ============
def slide_comprar():
    s = ST + EB('Cómo comprar') + T('Elegí cómo [pagar]', 240, 76)
    s += (f'<div class="st" style="top:440px;height:250px">{E("🛒", 84)}<p><b>Online en la web</b>Mercado Pago a <em>precio de lista</em>.<br>'
          'Envío CABA y GBA $9.900 · resto del país $14.900.</p></div>')
    s += (f'<div class="st on" style="top:720px;height:250px">{E("💬", 84)}<p><b>Por WhatsApp · 10% OFF</b>Transferencia o efectivo.<br>'
          f'Al <em>{WA}</em>, solo mensajes.</p></div>')
    s += '<div class="note" style="top:1000px">Precios publicados: por transferencia o efectivo. Envíos a todo el país, a cargo de quien compra.</div>'
    return s + btn_catalogo()


# ============ PRODUCTOS ============
def post_destacado(k, out):
    nom, corto, pz, cat, cont = PRODUCTOS[k]
    s1 = ST + EB('Producto destacado') + T(corto, 240)
    s1 += f'<div class="sp">{tiles([(k, pf(nom, pz))], 400, 600, 560)}</div>'
    cname, cemo, filas = CATEGORIA[cat]
    s2 = ST + EB(cname) + T('Lo que tenés que [saber]', 240, 72)
    f, fin = st_rows(filas, 470, 170, 18)
    s2 += f + f'<div class="note" style="top:{fin + 14}px">{nom}: {pz} por transferencia o efectivo.</div>'
    return render([page(1, s1, True, 3), page(2, s2, True, 3), page(3, slide_comprar(), False, 3)], out)


def caption_destacado(k):
    nom, corto, pz, cat, cont = PRODUCTOS[k]
    cname, cemo, filas = CATEGORIA[cat]
    puntos = '\n'.join(f'{e} {d}' for e, _, d in filas)
    return (f"{cemo} Producto destacado: {nom}.\n\n{puntos}\n\nPrecio por transferencia o efectivo: {pz}. Online con Mercado Pago, a precio de lista.\n\n"
            + PIE + f"\n\n¿Ya probaste {corto}? 👇\n\n#{cname.lower().replace(' ', '').replace('-', '')} #suplementos #gymargentina #{MARCA[k].lower().replace(' ', '')} #basesuplementos")


def post_combo(c, out):
    s1 = ST + EB('Combo de la semana') + T(c['nombre'], 240, 84)
    fotos = c['fotos']
    if len(fotos) == 2:
        s1 += tiles([(f, cf(n, 22)) for f, n in zip(fotos, c['items'])], 400, 420, 430)
    else:
        s1 += tiles([(fotos[0], cf(c['items'][1], 22))], 400, 520, 430)
    s1 += (f'<div class="pr" style="top:960px"><div class="p">{c["precio"]}</div><div><div class="ah">Ahorrás {c["ahorro"]}</div>'
           '<div class="mm" style="margin-top:10px">Por transferencia o efectivo</div></div></div>')
    s2 = ST + EB('Qué trae') + T(f'{len(c["items"])} productos, [un precio]', 240, 72)
    rows = ''
    top = 470
    for f, n in zip(fotos if len(fotos) == len(c['items']) else [None] + fotos, c['items']):
        ph = f'<img src="assets/{f}.png">' if f else E('🥤', 90)
        cat = 'Creatina' if 'reatina' in n else 'Proteína'
        rows += (f'<div class="row" style="top:{top}px"><div class="ph">{ph}</div><div class="tx"><b>{n}</b><p>{cat}</p></div></div>')
        top += 170
    s2 += rows + f'<div class="note" style="top:{top + 20}px">Combo {c["precio"]} por transferencia o efectivo: ahorrás {c["ahorro"]} contra comprar por separado.</div>'
    return render([page(1, s1, True, 3), page(2, s2, True, 3), page(3, slide_comprar(), False, 3)], out)


def caption_combo(c):
    items = ' + '.join(c['items'])
    return (f"🔥 {c['nombre']}: {items} por {c['precio']}.\n\nAhorrás {c['ahorro']} contra comprarlos por separado (precio por transferencia o efectivo). "
            "En la web lo podés pagar con Mercado Pago, a precio de lista.\n\n" + PIE
            + "\n\n¿Lo sumás a tu próxima compra? 👇\n\n#combo #proteina #creatina #gymargentina #basesuplementos")


def post_comparacion(a, b, out):
    s1 = ST + EB('¿Cuál te llevás?') + T(f'{PRODUCTOS[a][1]} o [{PRODUCTOS[b][1]}]', 240)
    s1 += tiles([(a, pf(PRODUCTOS[a][1], precio(a))), (b, pf(PRODUCTOS[b][1], precio(b)))], 520, 430, 400)
    s1 += '<div class="note" style="top:1100px">Precios por transferencia o efectivo.</div>'
    s2 = ST + EB('Cara a cara') + T('Las diferencias', 240, 76)
    filas = [('Marca', MARCA[a], MARCA[b], ''), ('Contenido', PRODUCTOS[a][4], PRODUCTOS[b][4], ''),
             ('Precio', precio(a), precio(b), ' pz')]
    g = f'<div></div><div class="h">{PRODUCTOS[a][1]}</div><div class="h">{PRODUCTOS[b][1]}</div>'
    for kname, va, vb, cls in filas:
        g += f'<div class="k">{kname}</div><div class="v{cls}">{va}</div><div class="v{cls}">{vb}</div>'
    s2 += f'<div class="cmp" style="top:440px">{g}</div>'
    cname, cemo, fl = CATEGORIA[PRODUCTOS[a][3]]
    s2 += f'<div class="st" style="top:920px;height:160px">{E(fl[0][0], 70)}<p><b>{fl[0][1]}</b>{fl[0][2]}</p></div>'
    return render([page(1, s1, True, 3), page(2, s2, True, 3), page(3, slide_comprar(), False, 3)], out)


def caption_comparacion(a, b):
    na, nb = nombre(a), nombre(b)
    fl = CATEGORIA[PRODUCTOS[a][3]][2]
    return (f"{PRODUCTOS[a][1]} o {PRODUCTOS[b][1]}: ¿cuál te llevás? 🤔\n\n• {na}: {PRODUCTOS[a][4]}, {precio(a)}\n• {nb}: {PRODUCTOS[b][4]}, {precio(b)}\n"
            f"(precios por transferencia o efectivo)\n\n{fl[0][2]}\n\n" + PIE
            + f"\n\n¿Vos cuál elegís? 👇\n\n#suplementos #{CATEGORIA[PRODUCTOS[a][3]][0].lower().replace(' ', '').replace('-', '')} #gymargentina #basesuplementos")


# ============ MAYORISTAS (sin precios, mínimos, descuentos, stock ni plazos) ============
def post_mayorista(m, out):
    TAG = '<div class="tag">BASE MAYORISTAS</div>'
    titulo = m.get('titulo') or (f'¿Entrenás [{m["quien"]}]?' if m.get('verbo') else f'¿Tenés [{m["quien"]}]?')
    s1 = ST + TAG + EB(f'Para {m["publico"]}', 200) + T(titulo + '<br>Sumá suplementos', 255, 70, 300)
    alt = ['290', '400', '300', '270']
    imgs = ''.join(f'<img src="assets/{f}.png" style="height:{h}px">' for f, h in zip(m['estante'], alt))
    s1 += f'<div class="shelf" style="top:620px;height:540px"><div class="ic">{E(m["emoji"], 80)}</div>{imgs}</div>'
    s2 = ST + TAG + EB('Lo que te piden', 200) + T(f'4 categorías<br>[para tus {m["tag"]}]', 255, 70)
    top = 440
    for f, t, d in CATEGORIAS_MAYORISTA:
        s2 += f'<div class="row" style="top:{top}px"><div class="ph"><img src="assets/{f}.png"></div><div class="tx"><b>{t}</b><p>{d}</p></div></div>'
        top += 160
    s2 += '<div class="note" style="top:1092px">Marcas por mayor: ENA, Star Nutrition, Gold Nutrition, Optimum Nutrition y MyProtein.</div>'
    s3 = ST + TAG + EB('Cómo pedir', 200) + T('Tu lista en<br>[3 pasos]', 255, 72)
    pasos = [('1', 'Mandá MAYORISTA', 'Por WhatsApp, <em>solo mensajes</em>.'),
             ('2', 'Contanos de tu negocio', 'Qué tenés y en qué zona estás.'),
             ('3', 'Recibí la propuesta', 'Te pasamos la lista para tu caso.')]
    top = 480
    for n, t, d in pasos:
        s3 += f'<div class="pst" style="top:{top}px"><i>{n}</i><p><b>{t}</b>{d}</p></div>'
        top += 160
    s3 += f'<div class="wa" style="top:990px">{E("💬", 62)}<div><small>ESCRIBÍ MAYORISTA · SOLO MENSAJES</small>{WA}</div></div>'
    s3 += f'<div class="cat2" style="top:1170px">{E("🛒", 28)} VER CATÁLOGO · <span>LINK EN LA BIO</span></div>'
    return render([page(1, s1, True, 3), page(2, s2, True, 3), page(3, s3, False, 3)], out)


def caption_mayorista(m):
    quien = limpio(m['titulo']) if m.get('titulo') else (f"¿Entrenás {m['quien']}?" if m.get('verbo') else f"¿Tenés {m['quien']}?")
    return (f"{quien} En BASE también vendemos por mayor 📦\n\nTrabajamos con {m['publico']} de todo el país: proteínas, creatinas, pre-entrenos, "
            "magnesio y omega 3 de ENA, Star Nutrition, Gold Nutrition, Optimum Nutrition y MyProtein.\n\n"
            f"Para recibir la lista, escribí MAYORISTA al WhatsApp 11 2178-9431 (solo mensajes, no llamadas) y contanos de tu negocio.\n\n"
            "🛒 Catálogo completo en la web: link en la bio\n\n" + LEGAL_TXT
            + f"\n\n¿Conocés a alguien con {m['quien'].replace('ganas de revender', 'ganas de revender')} que le pueda servir? 👇\n\n#mayorista #suplementosmayorista #{m['publico'].split()[0]} #emprendedores #basesuplementos")


# ============ CONFIANZA ============
def post_confianza(c, out):
    s1 = ST + EB(c['eb']) + T(c['titulo'], 240)
    if c.get('tiles'):
        s1 += tiles([(f, cf(MARCA[f], 20)) for f in c['tiles']], 560, 200, 300, 20)
        s1 += '<div class="note" style="top:1000px">Proteínas, creatinas, magnesio, omega 3, colágeno y pre-entrenos.</div>'
    else:
        s1 += (f'<div class="shelf" style="top:560px;height:500px;align-items:center;padding:0">{E(c["emoji"], 300)}</div>')
    s2 = ST + EB(c['eb']) + T('Así de [simple]', 240, 76)
    f, fin = st_rows(c['filas'], 440, 175, 20)
    s2 += f
    return render([page(1, s1, True, 3), page(2, s2, True, 3), page(3, slide_comprar(), False, 3)], out)


def caption_confianza(c):
    filas = '\n'.join(f'{e} {t}: {d}' for e, t, d in c['filas'])
    return (f"{c['hook']}\n\n{filas}\n\nOnline con Mercado Pago a precio de lista (envío CABA y GBA $9.900 · resto del país $14.900) "
            "o por WhatsApp con 10% OFF por transferencia o efectivo.\n\n" + PIE
            + f"\n\n{c['pregunta']} 👇\n\n#suplementos #gymargentina #proteina #creatina #basesuplementos")


# ============ HISTORIAS (1080×1920, sin stickers: la interacción va escrita) ============
LEG = f'<div class="legal" style="bottom:auto;top:1690px">{LEGAL_TXT}</div>'
CAT = f'<div class="vote" style="top:1585px;font-size:28px;letter-spacing:1.5px;color:#d6d6d8">{E("🛒", 28)} VER CATÁLOGO · <span>LINK EN LA BIO</span></div>'


def historia(body, out):
    return render([page(1, ST + body + LEG, False, 1, story=True, legal=False)], out, 1080, 1920)


def h_pregunta(t, cuando, out):
    b = EB('Pregunta del día', 300) + T(t['pregunta'], 350, 78)
    if t['formato'] == 'quiz':
        b += op4(t['opciones'], 690, 330, 120)
        b += f'<div class="vote" style="top:1440px">Respondé esta historia con <span>A, B, C o D</span></div>'
    else:
        b += (f'<div class="vs2" style="top:700px;height:620px"><div class="c" style="height:620px">{E("✅", 170)}<b>Verdad</b></div>'
              f'<div class="c" style="height:620px">{E("❌", 170)}<b>Mito</b></div><div class="qm">?</div></div>')
        b += f'<div class="vote" style="top:1400px">Respondé esta historia: <span>¿verdad o mito?</span></div>'
    b += f'<div class="vote" style="top:1510px;font-size:28px;color:#a9a9ad">La respuesta, {cuando}</div>'
    return historia(b, out)


def h_producto(k, out):
    nom, corto, pz, cat, cont = PRODUCTOS[k]
    b = EB('Producto del día', 300) + T(corto, 350, 84)
    b += f'<div class="hp">{tiles([(k, pf(nom, pz))], 560, 760, 680)}</div>'
    b += f'<div class="vote" style="top:1420px;font-size:28px;color:#a9a9ad">Precio por transferencia o efectivo</div>'
    b += f'<div class="btn" style="left:80px;right:80px;top:1480px;justify-content:center;font-size:32px">{E("🛒", 32)} PEDILO · LINK EN LA BIO {ARROW}</div>'
    return historia(b, out)


def h_adelanto(titulo, visual, out, hora='19:30'):
    b = EB('Hoy en el feed', 300)
    b += f'<div class="clock" style="top:360px">{E("⏰", 130)}<div><small>A LAS</small>{hora}</div></div>'
    b += T(titulo, 700, 74)
    b += visual
    b += f'<div class="vote" style="top:1500px">Mirá el post de hoy a las <span>{hora}</span> {E("👀", 34)}</div>'
    return historia(b + CAT, out)


def h_cierre(t, out):
    b = EB('Cerramos el día', 300) + T(t['pregunta_final'], 350, 76)
    b += f'<div class="shelf" style="top:680px;height:500px;align-items:center;padding:0">{E(t["emoji"], 260)}</div>'
    b += (f'<div class="st" style="top:1230px;height:170px">{E("🎬", 70)}<p><b>¿Viste el reel de hoy?</b>'
          f'{limpio(t["reel"]["gancho"])}</p></div>')
    b += f'<div class="vote" style="top:1450px">Respondé esta historia {E("💬", 34)}</div>'
    return historia(b + CAT, out)


def h_b2b(m, out):
    b = '<div class="tag" style="top:302px">BASE MAYORISTAS</div>' + EB('¿Tenés un negocio?', 300)
    b += T('Vendé suplementos en [tu negocio]', 360, 78)
    alt = ['330', '440', '340', '300']
    imgs = ''.join(f'<img src="assets/{f}.png" style="height:{h}px">' for f, h in zip(m['estante'], alt))
    b += f'<div class="shelf" style="top:720px;height:600px">{imgs}</div>'
    b += f'<div class="wa" style="top:1360px">{E("💬", 62)}<div><small>ESCRIBÍ MAYORISTA · SOLO MENSAJES</small>{WA}</div></div>'
    return historia(b + CAT, out)


# ============ REEL (guion para videos/hacer_reel.py + voz de Valentín) ============
BEAT = 60 / 124


def _beats(base, voz, extra=0.0):
    import math
    if not voz:
        return base
    need = extra + 0.25 + len(voz.split()) / 2.8
    return max(base, math.ceil(need / BEAT))


def marcar(texto):
    """En el reel cada palabra se marca sola: '*mismo lugar*' → '*mismo* *lugar*' (y [x] → *x*)."""
    texto = re.sub(r'\[(.+?)\]', r'*\1*', texto)
    return re.sub(r'\*([^*]+)\*', lambda m: ' '.join(f'*{w}*' for w in m.group(1).split()), texto)


def corto(txt, n=20):
    if len(txt) <= n:
        return txt
    a = txt.split(',')[0].strip()
    return a if len(a) <= n else ''


def guion_reel(t, fotos_cierre):
    r, voz = t['reel'], t['reel']['voz']
    esc = []
    esc.append(('gancho', 5, {'eb': 'Mito o verdad' if t['formato'] == 'mito' else 'Quiz', 'texto': marcar(r['gancho']), 'emoji': r['emoji']}, voz[0], 0))
    ops = [list(o) for o in opciones_tema(t)]
    esc.append(('quiz', 12, {'pregunta': t['pregunta'], 'opciones': ops, 'correcta': t['correcta'], 'revelar': 3.2,
                                **({'respuesta': ops[t['correcta']][1]} if t['formato'] == 'mito' else {})}, voz[1], 3.2))
    if t.get('num'):
        v, u, b = t['num']
        esc.append(('numero', 6, {'texto': corto(b), 'valor': v, 'unidad': u, 'emoji': t['emoji']}, voz[2], 0))
    dt, de, ex, exe = r['dato']
    esc.append(('dato', 8, {'eb': 'El dato', 'texto': marcar(dt), 'fuente': t['fuente'], 'emoji': de, 'extra': ex, 'extra_emoji': exe}, voz[3], 0))
    if t.get('producto') and voz[4]:
        k = t['producto']
        esc.append(('producto', 5, {'foto': k, 'nombre': PRODUCTOS[k][1], 'chip': precio(k)}, voz[4], 0))
    esc.append(('cierre', 9, {'texto': 'Mandáselo a *alguien*', 'fotos': fotos_cierre}, voz[5], 0))
    escenas = []
    for pl, base, datos, v, extra in esc:
        d = {'plantilla': pl, 'dur': round(_beats(base, v, extra) * BEAT, 3), 'datos': datos}
        if v:
            d['voz'] = v
        escenas.append(d)
    return {'voz': False, 'musica': True, 'voz_propia': True, 'escenas': escenas}


def caption_reel(t):
    """Distinto del texto del post (el mismo día salen los dos): respuesta corta + las 3 claves."""
    claves = '\n'.join(f'{e} {ti}: {d}' for e, ti, d in t['puntos'])
    return (f"{limpio(t['reel']['gancho'])} {t['reel']['emoji']}\n\n{t['explicacion']}\n\n{claves}\n\nFuente: {t['fuente']}.\n\n"
            f"📲 Mandáselo {t['mandaselo']}.\n\n🛒 Pedí lo tuyo: catálogo completo en la web, link en la bio\n"
            f"💬 Consultas por WhatsApp al 11 2178-9431 (solo mensajes, no llamadas)\n\n{LEGAL_TXT}\n\n{t['pregunta_final']} 👇\n\n{t['hashtags']}")
