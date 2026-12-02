"""Historias del 03/12/2026 (1080×1920): 11:00 pregunta A/B/C/D «¿cómo comés el atún?» · 15:00 producto del día Magnesio glicinato Gold 60 caps
· 18:00 adelanto del post de las 19:30 (Creatina Gold 1 kg, porciones y ahorro por porción) · 21:30 recordatorio del reel «¿atún al natural o en aceite?».
Precios: kit/README.md. Claim magnesio: frase permitida del README."""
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
EXTRA = """<style>
.clock{position:absolute;left:80px;right:80px;height:300px;background:var(--l);color:var(--bk);display:flex;align-items:center;justify-content:center;gap:34px}
.clock .e{font-size:150px}
.clock div{font-family:'Archivo Black';font-size:150px;line-height:.9}
.clock div small{display:block;font-family:Montserrat;font-weight:900;font-size:34px;letter-spacing:4px;margin-bottom:10px}
.next{position:absolute;left:80px;right:80px;display:flex;align-items:center;gap:26px;background:var(--panel);border:2px solid var(--line);padding:26px 28px}
.next .e{font-size:70px}
.next p{font-size:29px;font-weight:700;line-height:1.3;color:#d6d6d8}.next p b{color:#fff;font-weight:900}
</style>"""

def lata(w=220):
    """Lata de atún SVG plana (igual para las dos opciones: no adelanta la respuesta)."""
    return f'''<svg viewBox="0 0 220 150" width="{w}" height="{w * 150 / 220:.0f}">
<rect x="10" y="40" width="200" height="80" fill="#9a9a9e"/>
<ellipse cx="110" cy="120" rx="100" ry="24" fill="#8a8a8e"/>
<rect x="10" y="58" width="200" height="46" fill="#2a2a2d"/>
<path d="M66 81 Q96 62 128 81 Q96 100 66 81 Z" fill="#C6F432"/><path d="M128 81 L150 68 L150 94 Z" fill="#C6F432"/><circle cx="82" cy="78" r="3.5" fill="#0B0B0C"/>
<ellipse cx="110" cy="40" rx="100" ry="24" fill="#d6d6d8"/>
<ellipse cx="110" cy="40" rx="84" ry="18" fill="#bdbdc0"/>
<ellipse cx="150" cy="36" rx="22" ry="10" fill="none" stroke="#7a7a7e" stroke-width="5"/></svg>'''



CAT = f'<div class="vote" style="top:1585px;font-size:28px;letter-spacing:1.5px;color:#d6d6d8">{E("🛒",28)} VER CATÁLOGO · <span>LINK EN LA BIO</span></div>'
LEG = f'<div class="legal" style="bottom:auto;top:1690px">{LEGAL_TXT}</div>'
BOX = """<style>.can{position:absolute;left:80px;right:80px;height:520px;border:2px solid var(--line);background:radial-gradient(ellipse at 50% 55%,#2c2c30 0%,#17171a 60%,#0f0f11 100%);display:flex;align-items:center;justify-content:center;gap:70px}
.can .g{display:flex;flex-direction:column;align-items:center;gap:18px}.can .g b{font-family:'Archivo Black';font-weight:400;font-size:36px;text-transform:uppercase}
.can .vs{font-family:'Archivo Black';font-size:64px;color:var(--l)}</style>"""


DROP = '<svg viewBox="0 0 100 130" width="110" height="143"><path d="M50 6 C50 6 12 58 12 84 a38 38 0 0 0 76 0 C88 58 50 6 50 6 Z" fill="#E8C33A"/><path d="M30 86 a20 20 0 0 0 14 22" stroke="#FFF3B0" stroke-width="7" fill="none"/></svg>'


def op4(ops, top):
    return f'<div class="op4" style="top:{top}px">' + ''.join(
        f'<div class="o"><div class="ph">{e if e.startswith("<svg") else E(e)}</div><div class="lt">{l}</div><div class="nm">{n}</div></div>' for l, e, n in ops) + '</div>'


# 11:00 · Pregunta A/B/C/D (no adelanta el post de las 13:00)
h1 = ST + '<div class="eb" style="top:270px">Pregunta del jueves</div>'
h1 += '<div class="t" style="top:325px;font-size:84px">¿Cómo comés<br>el <span class="box">atún?</span></div>'
h1 += op4([('A', '💧', 'Al natural'), ('B', DROP, 'En aceite'), ('C', '🐟', 'Fresco'), ('D', '🚫', 'No como')], 640)
h1 += f'<div class="vote" style="top:1370px">Respondé esta historia con<br><span>A, B, C o D</span> {E("💬",34)}</div>'
h1 += f'<div class="vote" style="top:1520px;font-size:28px;color:#bdbdc0">A las 13:00, en el post: <span>¿cuál tiene más proteína?</span></div>'
h1 += LEG

# 15:00 · PRODUCTO DEL DÍA
h2 = ST + '<div class="eb" style="top:270px">Producto del día</div>'
h2 += '<div class="t" style="top:325px;font-size:88px">Magnesio<br><span class="box">glicinato</span></div>'
h2 += tiles([('magnesio_glicinato_gold', pf('Magnesio glicinato Gold 60 caps', '$15.900'))], 620, 760, 560).replace('class="tiles"', 'class="tiles pd"')
h2 += '<div class="tipb" style="top:1400px">El magnesio contribuye a disminuir el cansancio y la fatiga.<br><b>Precio por transferencia o efectivo.</b></div>'
h2 += CAT + LEG

# 18:00 · ADELANTO DEL POST DE LAS 19:30
h3 = ST + EXTRA + '<div class="eb" style="top:270px">Hoy a la noche</div>'
h3 += '<div class="t" style="top:325px;font-size:80px">¿Cuántas porciones<br>te <span class="box">rinde?</span></div>'
h3 += f'<div class="clock" style="top:600px">{E("⏰")}<div><small>EN EL POST DE LAS</small>19:30</div></div>'
h3 += tiles([('gold_crea1kg', cf('Creatina Gold 1 kg', 30))], 950, 520, 400)
h3 += f'<div class="vote" style="top:1450px">¿Cuántas porciones creés que trae?<br><span>Contanos por mensaje</span> {E("💬",34)}</div>'
h3 += LEG

# 21:30 · RECORDATORIO DEL REEL
h4 = ST + BOX + '<div class="eb" style="top:270px">¿Te lo perdiste?</div>'
h4 += '<div class="t" style="top:325px;font-size:84px">Mirá el<br><span class="box">reel de hoy</span></div>'
h4 += f'<div class="can" style="top:620px"><div class="g">{lata(260)}<b>Al natural</b></div><div class="vs">VS</div><div class="g">{lata(260)}<b>En aceite</b></div></div>'
h4 += f'<div class="vote" style="top:1220px">{E("🎬",36)} ¿Cuál tiene más proteína?<br><span>La respuesta, en el reel</span></div>'
h4 += f'<div class="vote" style="top:1370px;font-size:30px;color:#d6d6d8">{E("📲",30)} Mandáselo al que vive a atún</div>'
h4 += CAT.replace('top:1585px','top:1490px') + LEG

for h, nm in [(h1, 'historia_1100'), (h2, 'historia_1500'), (h3, 'historia_1800'), (h4, 'historia_2130')]:
    print(render([page(1, h, nxt=False, total=1, story=True, legal=False)], f'{OUT}/{nm}', 1080, 1920))
