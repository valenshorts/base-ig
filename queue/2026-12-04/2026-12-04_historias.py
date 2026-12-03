"""Historias del 04/12/2026 (1080×1920): 11:00 A/B/C/D «¿Cómo comés las legumbres?» (adelanta el post 13:00) · 15:00 producto del día Star Platinum Whey 2 lb
· 18:00 B2B «¿Entrenás gente?» + MAYORISTA (adelanta el post 19:30) · 21:30 A/B «¿lentejas o garbanzos?». Precios: kit/README.md."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
ST = '''<style>
.op4{position:absolute;left:80px;right:80px;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.op4 .o{position:relative;height:330px;background:var(--panel);border:2px solid var(--line);display:flex;flex-direction:column}
.op4 .o .ph{flex:1;background:radial-gradient(ellipse at 50% 45%,#3A3A3E 0%,#232326 60%,#141416 100%);border-bottom:2px solid var(--line);display:flex;align-items:center;justify-content:center}
.op4 .o .ph .e{font-size:120px;filter:drop-shadow(0 14px 18px rgba(0,0,0,.55))}
.op4 .o .lt{position:absolute;left:0;top:0;background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:38px;width:62px;height:62px;display:flex;align-items:center;justify-content:center}
.op4 .o .nm{height:90px;display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:900;text-transform:uppercase}
.vote{position:absolute;left:80px;right:80px;text-align:center;font-weight:800;font-size:34px;line-height:1.3}
.vote span{color:var(--l)}
.pd .tile .ph img{max-height:84%}
.pd .tile .ft .b{font-size:30px}
.pd .tile .ft .p{font-size:76px}
.tipb{position:absolute;left:80px;right:80px;font-size:30px;font-weight:700;line-height:1.35;color:#d6d6d8;border-left:6px solid var(--l);padding-left:24px}
.tipb b{color:var(--l)}
.chip{position:absolute;left:12px;top:12px;z-index:2;background:var(--bk);border:2px solid var(--l);color:var(--w);font-size:26px;font-weight:900;letter-spacing:1.5px;padding:6px 14px}
.sz .tile .ph img{max-height:76%;margin-top:30px}
.cd{position:absolute;left:80px;right:80px;height:320px;display:flex}
.cd .n{flex:0 0 340px;background:var(--l);color:var(--bk);display:flex;flex-direction:column;align-items:center;justify-content:center}
.cd .n b{font-family:'Archivo Black';font-weight:400;font-size:220px;line-height:.85}
.cd .n span{font-size:32px;font-weight:900;letter-spacing:6px;margin-top:8px}
.cd .tx{flex:1;background:var(--panel);border:2px solid var(--line);border-left:0;display:flex;flex-direction:column;justify-content:center;padding:0 34px;gap:14px}
.cd .tx b{font-size:46px;font-weight:900;text-transform:uppercase;line-height:1.05}
.cd .tx p{font-size:28px;font-weight:600;color:#bdbdc0;line-height:1.3}.cd .tx p em{font-style:normal;color:var(--l);font-weight:800}
.stp{position:absolute;left:80px;right:80px;display:flex;gap:20px}
.stp div{flex:1;background:var(--panel);border:2px solid var(--line);height:190px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px}
.stp .e{font-size:68px}
.stp p{font-size:24px;font-weight:900;text-transform:uppercase;letter-spacing:.5px;text-align:center;line-height:1.1}
.rem{position:absolute;left:80px;right:80px;display:flex;align-items:center;gap:28px;background:var(--panel);border:2px solid var(--line);padding:44px 28px}
.rem .e{font-size:72px;flex:0 0 90px;text-align:center}
.rem .tx{font-size:28px;font-weight:700;line-height:1.3;color:#d6d6d8}.rem .tx b{color:#fff;font-weight:900;text-transform:uppercase;display:block;font-size:32px}
.rem .tx em{font-style:normal;color:var(--l)}
</style>'''
CAT = f'<div class="vote" style="top:1585px;font-size:28px;letter-spacing:1.5px;color:#d6d6d8">{E("🛒",28)} VER CATÁLOGO · <span>LINK EN LA BIO</span></div>'
LEG = f'<div class="legal" style="bottom:auto;top:1690px">{LEGAL_TXT}</div>'


BAL = ('<svg viewBox="0 0 120 120" width="130" height="130"><rect x="38" y="18" width="44" height="8" fill="#d6d6d8"/>'
       '<rect x="56" y="26" width="8" height="18" fill="#9a9a9e"/><rect x="14" y="44" width="92" height="62" fill="#e8e8ea"/>'
       '<rect x="30" y="58" width="60" height="26" fill="#0B0B0C"/><rect x="38" y="66" width="44" height="10" fill="#C6F432"/></svg>')



def op4(ops, top):
    return f'<div class="op4" style="top:{top}px">' + ''.join(
        f'<div class="o"><div class="ph">{E(e)}</div><div class="lt">{l}</div><div class="nm">{n}</div></div>' for l, e, n in ops) + '</div>'

def tile(f, chip, ft):
    return f'<div class="tile"><div class="ph"><div class="chip">{chip}</div><img src="assets/{f}.png"></div>{ft}</div>'

EXTRA = """<style>
.clock{position:absolute;left:80px;right:80px;height:300px;background:var(--l);color:var(--bk);display:flex;align-items:center;justify-content:center;gap:34px}
.clock .e{font-size:150px}
.clock div{font-family:'Archivo Black';font-size:150px;line-height:.9}
.clock div small{display:block;font-family:Montserrat;font-weight:900;font-size:34px;letter-spacing:4px;margin-bottom:10px}
.next{position:absolute;left:80px;right:80px;display:flex;align-items:center;gap:26px;background:var(--panel);border:2px solid var(--line);padding:26px 28px}
.next .e{font-size:70px}
.next p{font-size:29px;font-weight:700;line-height:1.3;color:#d6d6d8}.next p b{color:#fff;font-weight:900}
</style>"""



# bowls SVG (mismos que el post 1)
def bowl(w, grano, tam):
    import random
    random.seed(len(grano) + tam)
    dots = ''.join(f'<circle cx="{random.uniform(40, 180):.0f}" cy="{random.uniform(52, 76):.0f}" r="{tam}" fill="{grano}" stroke="#00000033" stroke-width="1.5"/>'
                   for _ in range(34 if tam < 9 else 18))
    return (f'<svg viewBox="0 0 220 180" width="{w}" height="{w * 180 / 220:.0f}"><ellipse cx="110" cy="70" rx="92" ry="22" fill="{grano}" opacity=".55"/>{dots}'
            '<path d="M14 72 L206 72 Q200 150 128 166 L92 166 Q20 150 14 72 Z" fill="#3a3a3e" stroke="#5a5a5e" stroke-width="3"/>'
            '<path d="M30 92 Q110 108 190 92" stroke="#C6F432" stroke-width="7" fill="none"/><rect x="78" y="166" width="64" height="10" fill="#2a2a2d"/></svg>')
VS = """<style>
.vs{position:absolute;left:80px;right:80px;display:flex;gap:26px}
.vs .o{flex:1;height:420px;background:var(--panel);border:2px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;position:relative}
.vs .o b{font-family:'Archivo Black';font-weight:400;font-size:40px;text-transform:uppercase}
.vs .o i{position:absolute;left:0;top:0;background:var(--l);color:var(--bk);font-style:normal;font-family:'Archivo Black';font-size:38px;width:62px;height:62px;display:flex;align-items:center;justify-content:center}
</style>"""

# 11:00 · pregunta A/B/C/D (adelanta el post de las 13:00)
h1 = ST + '<div class="eb" style="top:270px">Pregunta del viernes</div>'
h1 += '<div class="t" style="top:325px;font-size:80px">¿Cómo comés<br><span class="box">las legumbres?</span></div>'
h1 += op4([('A', '🍲', 'En guiso'), ('B', '🥗', 'En ensalada'), ('C', '🧆', 'Hummus'), ('D', '🙅', 'No como')], 640)
h1 += f'<div class="vote" style="top:1370px">Respondé esta historia con<br><span>A, B, C o D</span> {E("💬",34)}</div>'
h1 += f'<div class="vote" style="top:1520px;font-size:28px;color:#bdbdc0">A las 13:00: <span>¿lentejas o garbanzos?</span> Cuál tiene más proteína</div>'
h1 += LEG

# 15:00 · PRODUCTO DEL DÍA
h2 = ST + '<div class="eb" style="top:270px">Producto del día</div>'
h2 += '<div class="t" style="top:325px;font-size:92px">Star<br><span class="box">Platinum</span></div>'
h2 += tiles([('platinum1kg_vainilla', pf('Star Platinum Whey 2 lb', '$93.900'))], 620, 760, 560).replace('class="tiles"', 'class="tiles pd"')
h2 += '<div class="tipb" style="top:1400px">Whey de Star Nutrition en pote de 2 lb.<br><b>Precio por transferencia o efectivo.</b></div>'
h2 += CAT + LEG

# 18:00 · B2B: ¿ENTRENÁS GENTE? (adelanta el post de las 19:30)
h3 = ST + '<div class="eb" style="top:270px">Para entrenadores</div>'
h3 += '<div class="t" style="top:325px;font-size:84px">¿Entrenás<br><span class="box">gente?</span></div>'
h3 += ('<div class="stp" style="top:600px">'
       f'<div>{E("🏋️")}<p>Gimnasio<br>o box</p></div><div>{E("🧑‍🏫")}<p>Personal<br>trainer</p></div><div>{E("👥")}<p>Grupos<br>y clases</p></div></div>')
h3 += (f'<div class="rem" style="top:850px">{E("📦")}<div class="tx"><b>Suplementos por mayor</b>'
       f'Proteínas, creatinas y pre-entrenos de <em>ENA, Star, Gold, ON y MyProtein.</em></div></div>')
h3 += ('<div class="tiles" style="top:1090px;--w:290px;--h:250px;--g:24px">'
       + ''.join(f'<div class="tile"><div class="ph"><img src="assets/{f}.png"></div></div>' for f in ['ena_prot_vain', 'creatina_gold_300g', 'tnt_dynamite_star'])
       + '</div>')
h3 += f'<div class="vote" style="top:1400px">Escribí <span>MAYORISTA</span> al<br><span style="font-size:44px">{WA}</span></div>'
h3 += f'<div class="vote" style="top:1570px;font-size:28px;color:#bdbdc0">Solo mensajes · A las 19:30, <span>todo en el post</span></div>'
h3 += LEG

# 21:30 · CIERRE: ¿LENTEJAS O GARBANZOS?
h4 = ST + VS + '<div class="eb" style="top:270px">Antes de dormir</div>'
h4 += '<div class="t" style="top:325px;font-size:84px">¿Lentejas o<br><span class="box">garbanzos?</span></div>'
h4 += (f'<div class="vs" style="top:620px"><div class="o"><i>A</i>{bowl(300, "#8a5a2b", 7)}<b>Lentejas</b></div>'
       f'<div class="o"><i>B</i>{bowl(300, "#e2c48a", 11)}<b>Garbanzos</b></div></div>')
h4 += f'<div class="vote" style="top:1100px">¿Cuál preferís? <span>Respondé A o B</span> {E("💬",34)}</div>'
h4 += f'<div class="vote" style="top:1230px;font-size:30px;color:#d6d6d8">{E("👉",30)} La comparación completa, en el <span>post y el reel de hoy</span></div>'
h4 += CAT + LEG

for h, nm in [(h1, 'historia_1100'), (h2, 'historia_1500'), (h3, 'historia_1800'), (h4, 'historia_2130')]:
    print(render([page(1, h, nxt=False, total=1, story=True, legal=False)], f'{OUT}/{nm}', 1080, 1920))
