"""03/12/2026 · post1 13:00 [EDUCA] error común «¿qué atún tiene más proteína: al natural o en aceite?»
· post2 19:30 [PRODUCTOS] producto destacado Creatina Gold 1 kg $57.900 (precio por porción).
Datos (USDA FoodData Central, SR Legacy, atún claro en lata, escurrido, cada 100 g):
en aceite 29,13 g proteína · 198 kcal; al natural (en agua) 25,51 g · 116 kcal. Diferencia: +82 kcal.
Precio por porción (cuenta propia, porciones de 5 g, precios de kit/README.md por transferencia o efectivo):
Gold 1 kg: 57.900 / 200 = 289,5 por porción; Gold doypack 300 g: 22.900 / 60 = 381,7; ≈ 24 % menos (no se publican los montos por porción)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'

ST = '''<style>
.ring{position:absolute;left:80px;right:80px;height:470px;background:radial-gradient(ellipse at 50% 55%,#2c2c30 0%,#17171a 60%,#0f0f11 100%);border:2px solid var(--line);display:flex;justify-content:space-around;align-items:flex-end;padding:0 60px 30px}
.ring .g{display:flex;flex-direction:column;align-items:center;gap:16px}
.ring .g b{font-family:'Archivo Black';font-weight:400;font-size:38px;letter-spacing:1px;text-transform:uppercase}
.ring .g i{font-style:normal;background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:34px;width:58px;height:58px;display:flex;align-items:center;justify-content:center}
.ring .q{position:absolute;left:50%;top:40%;transform:translate(-50%,-50%) rotate(-6deg);width:140px;height:140px;background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:100px;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.mv{position:absolute;left:80px;right:80px;display:flex;gap:28px}
.mv div{flex:1;height:100px;border:3px solid #4a4a4e;display:flex;align-items:center;justify-content:center;font-family:'Archivo Black';font-size:40px;letter-spacing:2px}
.big{position:absolute;left:80px;font-family:'Archivo Black';font-size:112px;line-height:1;text-transform:uppercase;letter-spacing:-2px}
.big span{background:var(--l);color:var(--bk);padding:0 24px 8px;display:inline-block}
.cmp{position:absolute;left:80px;right:80px;display:grid;grid-template-columns:260px 1fr 1fr}
.cmp > div{height:110px;display:flex;align-items:center;justify-content:center;border-bottom:2px solid var(--line)}
.cmp .c0{justify-content:flex-start}
.cmp .chip{border:3px solid var(--l);color:var(--l);font-weight:900;font-size:26px;letter-spacing:2px;padding:8px 14px}
.cmp .h{font-family:'Archivo Black';font-size:34px;text-transform:uppercase;letter-spacing:.5px;text-align:center;line-height:1.05}
.cmp .k{justify-content:flex-start;font-size:27px;font-weight:800;letter-spacing:1.5px;color:#a9a9ad;text-transform:uppercase}
.cmp .v{font-family:'Archivo Black';font-size:56px;color:#d6d6d8}
.cmp .v small{font-family:Montserrat;font-weight:800;font-size:26px;margin-left:8px;color:#8b8b8f}
.cmp .on{background:var(--l);color:var(--bk);border-bottom-color:var(--l)} .cmp .on small{color:var(--bk)}
.cmp .k.on{color:var(--bk);padding-left:22px}
.src{position:absolute;left:80px;right:80px;font-size:23px;font-weight:600;color:#a9a9ad;line-height:1.4}.src b{color:#fff}
.vs2{position:absolute;left:80px;right:80px;display:flex;gap:28px}
.vs2 .c{flex:1;height:270px;background:var(--panel);border:2px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.vs2 .c small{font-size:24px;font-weight:800;letter-spacing:3px;color:#a9a9ad;text-transform:uppercase}
.vs2 .c b{font-family:'Archivo Black';font-weight:400;font-size:96px;line-height:1}
.vs2 .c b i{font-style:normal;font-family:Montserrat;font-weight:800;font-size:34px;margin-left:6px;color:#a9a9ad}
.vs2 .c.on{border-color:var(--l)} .vs2 .c.on b{color:var(--l)}
.dif{position:absolute;left:80px;right:80px;height:120px;background:var(--l);color:var(--bk);display:flex;align-items:center;justify-content:center;gap:20px;font-family:'Archivo Black';font-size:52px}
.dif small{font-family:Montserrat;font-weight:900;font-size:28px;letter-spacing:1px;text-transform:uppercase}
.st{position:absolute;left:80px;right:80px;display:flex;gap:28px;align-items:center;height:150px;border:2px solid var(--line);background:var(--panel);padding:0 30px}
.st .e{font-size:76px;flex:0 0 100px;text-align:center}
.st p{font-size:27px;font-weight:600;line-height:1.28;color:#d6d6d8}.st p b{display:block;color:#fff;font-weight:900;font-size:32px;text-transform:uppercase;margin-bottom:4px}
.st p em{font-style:normal;color:var(--l);font-weight:800}
.cta{position:absolute;left:80px;right:80px;font-size:30px;font-weight:800;line-height:1.38}.cta span{color:var(--l)}
.hero{position:absolute;left:80px;right:80px;height:560px;border:2px solid var(--line);background:radial-gradient(circle 330px at 50% 46%,rgba(198,244,50,.12),transparent 100%),radial-gradient(ellipse at 50% 40%,#3A3A3E 0%,#232326 55%,#141416 100%);display:flex;align-items:center;justify-content:center}
.hero:after{content:'';position:absolute;left:50%;bottom:7%;width:46%;height:30px;transform:translateX(-50%);border-radius:50%;background:rgba(0,0,0,.5);filter:blur(18px)}
.hero img{position:relative;z-index:1;height:470px;filter:drop-shadow(0 26px 34px rgba(0,0,0,.6))}
.hero .sv{position:absolute;right:-2px;top:-2px;z-index:2;background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:34px;padding:12px 22px 14px}
.pr{position:absolute;left:80px;right:80px;display:flex;align-items:flex-end;justify-content:space-between}
.pr .nm{font-family:'Archivo Black';font-size:50px;text-transform:uppercase;line-height:1}
.pr .nm small{display:block;font-family:Montserrat;font-weight:700;font-size:25px;color:#bdbdc0;text-transform:none;margin-top:10px;letter-spacing:0}
.pr .p{font-family:'Archivo Black';font-size:96px;line-height:.9;color:var(--l)}
.fine{position:absolute;left:80px;right:80px;font-size:22px;line-height:1.38;color:#9a9a9e;font-weight:600}
.mini{position:absolute;left:80px;width:300px;height:300px;border:2px solid var(--line);background:radial-gradient(ellipse at 50% 40%,#3A3A3E 0%,#232326 55%,#141416 100%);display:flex;align-items:center;justify-content:center}
.mini img{height:250px;filter:drop-shadow(0 16px 22px rgba(0,0,0,.6))}
.row{position:absolute;left:80px;right:80px;height:250px;display:flex;border:2px solid var(--line);background:var(--panel)}
.row .ph{flex:0 0 250px;background:radial-gradient(ellipse at 50% 42%,#3A3A3E 0%,#232326 58%,#141416 100%);display:flex;align-items:center;justify-content:center;border-right:2px solid var(--line)}
.row .ph img{max-height:84%;max-width:80%;filter:drop-shadow(0 12px 16px rgba(0,0,0,.6))}
.row .tx{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 30px;gap:8px}
.row .tx b{font-size:32px;font-weight:900;text-transform:uppercase;line-height:1.05}
.row .tx p{font-size:25px;font-weight:600;color:#bdbdc0;line-height:1.25}
.row .pp{flex:0 0 250px;border-left:2px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.row .pp b{font-family:'Archivo Black';font-weight:400;font-size:62px;line-height:1}
.row .pp small{font-size:20px;font-weight:800;letter-spacing:2px;color:#a9a9ad;text-transform:uppercase}
.row.on{border-color:var(--l)} .row.on .pp{background:var(--l);color:var(--bk);border-left-color:var(--l)} .row.on .pp small{color:var(--bk)}
</style>'''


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


# ===== POST 1 · EDUCA: ¿QUÉ ATÚN TIENE MÁS PROTEÍNA? =====
a1 = ST + '<div class="eb" style="top:190px">Pregunta del jueves</div>'
a1 += '<div class="t" style="top:240px;font-size:74px">¿Qué atún<br>tiene más<br><span class="box">proteína?</span></div>'
a1 += (f'<div class="ring" style="top:580px"><div class="g">{lata(250)}<b>Al natural</b><i>A</i></div>'
       f'<div class="g">{lata(250)}<b>En aceite</b><i>B</i></div><div class="q">?</div></div>')
a1 += f'<div class="mv" style="top:1082px"><div>COMENTÁ A O B {E("👇",40)}</div></div>'

a2 = ST + '<div class="eb" style="top:190px">La respuesta</div>'
a2 += '<div class="big" style="top:240px">En <span>aceite</span></div>'
a2 += '<div class="txt" style="top:385px;font-size:33px">Escurrido, trae <b>un poco más de proteína</b> que el al natural. <em>Sorpresa.</em></div>'
cmp = '<div class="c0"><span class="chip">CADA 100 g</span></div><div class="h">Al<br>natural</div><div class="h">En<br>aceite</div>'
for k, a, b, u, on in [('Proteína', '25,5', '29,1', 'g', True), ('Calorías', '116', '198', 'kcal', False)]:
    c = ' on' if on else ''
    cmp += f'<div class="k{c}">{k}</div><div class="v{c}">{a}<small>{u}</small></div><div class="v{c}">{b}<small>{u}</small></div>'
a2 += f'<div class="cmp" style="top:540px">{cmp}</div>'
a2 += '<div class="src" style="top:900px">Atún claro en lata, <b>escurrido</b>, valores <b>cada 100 g</b>.<br>Fuente: <b>USDA FoodData Central</b>.</div>'
a2 += f'<div class="st" style="top:1020px;height:130px">{E("👀",64)}<p><b>Ojo con la fila de abajo</b>Lo que más cambia <em>no es la proteína.</em></p></div>'

a3 = ST + '<div class="eb" style="top:190px">El error</div>'
a3 += '<div class="t" style="top:240px;font-size:70px">La diferencia<br>real está en las<br><span class="box">calorías</span></div>'
a3 += '<div class="txt" style="top:500px;font-size:31px">Elegir el al natural <b>«por la proteína»</b> es el error común.</div>'
a3 += ('<div class="vs2" style="top:600px"><div class="c on"><small>Al natural</small><b>116<i>kcal</i></b></div>'
       '<div class="c"><small>En aceite</small><b>198<i>kcal</i></b></div></div>')
a3 += f'<div class="dif" style="top:900px">{E("🔥",60)}<span>+82 KCAL</span><small>cada 100 g, por el aceite</small></div>'
a3 += '<div class="src" style="top:1075px">Mismo atún claro, escurrido. Fuente: <b>USDA FoodData Central</b>.</div>'

a4 = ST + '<div class="eb" style="top:190px">En la góndola</div>'
a4 += '<div class="t" style="top:240px;font-size:72px">Leé la<br><span class="box">etiqueta</span></div>'
a4 += (f'<div class="st" style="top:440px">{E("🔎")}<p><b>La tabla de tu marca</b>Los valores cambian: <em>compará cada 100 g.</em></p></div>'
       f'<div class="st" style="top:610px"><span style="flex:0 0 100px;text-align:center">{lata(100)}</span><p><b>Peso escurrido</b>Fijate si la tabla está <em>calculada escurrido.</em></p></div>'
       f'<div class="st" style="top:780px">{E("🏷️")}<p><b>Claro o blanco</b>Compará <em>el mismo tipo</em> de atún.</p></div>')
a4 += (f'<div class="cta" style="top:960px">{E("📌",30)} <span>Guardalo</span> para tu próxima compra<br>'
       f'{E("📲",30)} <span>Mandáselo</span> al que vive a atún<br>'
       f'{E("👇",30)} ¿Natural o aceite? <span>Comentá</span></div>')
a4 += f'<div class="btn" style="left:80px;bottom:76px;font-size:27px">{E("🛒",27)} VER CATÁLOGO · LINK EN LA BIO {ARROW}</div>'
print(render([page(1, a1, True, 4), page(2, a2, True, 4), page(3, a3, True, 4), page(4, a4, False, 4)], f'{OUT}/post1'))

# ===== POST 2 · PRODUCTOS: CREATINA GOLD 1 KG =====
b1 = ST + '<div class="eb" style="top:190px">Producto destacado</div>'
b1 += '<div class="t" style="top:240px;font-size:76px">Creatina Gold<br><span class="box">1 kg</span></div>'
b1 += '<div class="hero" style="top:450px"><img src="assets/gold_crea1kg.png"><div class="sv">1 KG</div></div>'
b1 += '<div class="pr" style="top:1050px"><div class="nm">Creatina Gold<small>Por transferencia o efectivo</small></div><div class="p">$57.900</div></div>'

b2 = ST + '<div class="eb" style="top:190px">La cuenta</div>'
b2 += '<div class="t" style="top:240px;font-size:70px">¿Cuántas porciones<br>te <span class="box">rinde?</span></div>'
b2 += ('<div class="row on" style="top:450px"><div class="ph"><img src="assets/gold_crea1kg.png"></div>'
       '<div class="tx"><b>Gold 1 kg</b><p>$57.900 por transferencia o efectivo</p></div><div class="pp"><b>200</b><small>porciones de 5 g</small></div></div>')
b2 += ('<div class="row" style="top:730px"><div class="ph"><img src="assets/creatina_gold_300g.png"></div>'
       '<div class="tx"><b>Gold 300 g</b><p>$22.900 por transferencia o efectivo</p></div><div class="pp"><b>60</b><small>porciones de 5 g</small></div></div>')
b2 += f'<div class="dif" style="top:1010px;height:100px;font-size:40px">{E("💰",48)}<span>≈ 24 % MENOS</span><small>por porción con 1 kg</small></div>'
b2 += '<div class="fine" style="top:1130px;right:420px">Cuenta: precio ÷ porciones de 5 g, comparando los dos formatos de Gold.</div>'

b3 = ST + '<div class="eb" style="top:190px">Pedí la tuya</div>'
b3 += '<div class="t" style="top:240px;font-size:72px">Así la<br><span class="box">pedís</span></div>'
b3 += '<div class="mini" style="top:450px"><img src="assets/gold_crea1kg.png"></div>'
b3 += ('<div style="position:absolute;left:410px;right:80px;top:470px"><div style="font-family:\'Archivo Black\';font-size:40px;text-transform:uppercase;line-height:1.05">Creatina<br>Gold 1 kg</div>'
       '<div style="font-family:\'Archivo Black\';font-size:84px;color:var(--l);margin-top:18px;line-height:1">$57.900</div>'
       '<div style="font-size:24px;font-weight:700;color:#bdbdc0;margin-top:10px">por transferencia o efectivo</div></div>')
b3 += (f'<div class="st" style="top:770px;height:140px">{E("💬")}<p><b style="white-space:nowrap">WhatsApp 11 2178-9431</b>Solo mensajes · <em>10% OFF</em> por transferencia o efectivo.</p></div>'
       f'<div class="st" style="top:925px;height:140px">{E("💳")}<p><b>Online en la web</b>Con <em>Mercado Pago</em>, a precio de lista.</p></div>')
b3 += '<div class="fine" style="top:1090px;font-size:24px">La creatina aumenta el rendimiento físico en series sucesivas de ejercicios cortos de alta intensidad. Envíos a todo el país, a cargo de quien compra.</div>'
b3 += f'<div class="btn" style="left:80px;bottom:76px;font-size:27px">{E("🛒",27)} VER CATÁLOGO · LINK EN LA BIO {ARROW}</div>'
print(render([page(1, b1, True, 3), page(2, b2, True, 3), page(3, b3, False, 3)], f'{OUT}/post2'))
