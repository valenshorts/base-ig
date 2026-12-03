"""03/12/2026 · post1 13:00 [EDUCA] error común «¿La banana es la que más potasio tiene?»
· post2 19:30 [PRODUCTOS] «¿Cuánto te sale cada scoop?» (precio por porción de 30 g, precios por transferencia o efectivo del README).
Datos potasio (USDA FoodData Central, SR Legacy, cada 100 g): espinaca cruda 558 mg · papa al horno con cáscara 535 mg ·
palta 485 mg · banana 358 mg. Banana mediana (118 g) ≈ 422 mg.
Cuenta del scoop (porción de referencia 30 g): ENA 100% Whey 907 g $66.900 → 907/30 ≈ 30 porciones → ≈ $2.210 ·
MyProtein Impact 1 kg $78.900 → 33 → ≈ $2.370 · Star Whey 2 lb (907 g) $81.900 → ≈ $2.710 · Star Platinum 2 lb $93.900 → ≈ $3.110."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'

ST = '''<style>
.ring{position:absolute;left:80px;right:80px;height:500px;background:radial-gradient(ellipse at 50% 55%,#2c2c30 0%,#17171a 60%,#0f0f11 100%);border:2px solid var(--line);display:flex;align-items:center;justify-content:center}
.ring .e{font-size:250px;margin-bottom:40px;filter:drop-shadow(0 24px 30px rgba(0,0,0,.6))}
.ring .q{position:absolute;right:120px;top:70px;transform:rotate(8deg);width:150px;height:150px;background:var(--l);color:var(--bk);font-family:'Archivo Black';font-size:108px;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.ring .k{position:absolute;left:34px;bottom:18px;font-family:'Archivo Black';font-size:44px;letter-spacing:1px;color:#d6d6d8}
.ring .k span{color:var(--l)}
.mv{position:absolute;left:80px;right:80px;display:flex;gap:28px}
.mv div{flex:1;height:100px;border:3px solid #4a4a4e;display:flex;align-items:center;justify-content:center;font-family:'Archivo Black';font-size:40px;letter-spacing:2px}
.big{position:absolute;left:80px;font-family:'Archivo Black';font-size:118px;line-height:1;text-transform:uppercase;letter-spacing:-2px}
.big span{background:var(--l);color:var(--bk);padding:0 24px 8px;display:inline-block}
.bars{position:absolute;left:80px;right:80px;display:flex;flex-direction:column;gap:18px}
.bar{display:flex;align-items:center;gap:22px;height:118px}
.bar .ic{flex:0 0 118px;height:118px;background:var(--panel);border:2px solid var(--line);display:flex;align-items:center;justify-content:center}
.bar .ic .e{font-size:76px}
.bar .tr{flex:1;position:relative;height:118px;background:var(--panel);border:2px solid var(--line)}
.bar .fl{position:absolute;left:0;top:0;bottom:0;background:#3a3a3e}
.bar.on .fl{background:var(--l)}
.bar .lb{position:absolute;left:24px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.bar .lb b{font-size:30px;font-weight:900;text-transform:uppercase;line-height:1.05}
.bar .lb small{font-size:21px;font-weight:700;color:#d6d6d8;letter-spacing:.5px}
.bar.on .lb b,.bar.on .lb small{color:var(--bk)}
.bar .v{position:absolute;right:22px;top:0;bottom:0;display:flex;align-items:center;font-family:'Archivo Black';font-size:50px}
.bar .v small{font-family:Montserrat;font-weight:800;font-size:24px;margin-left:6px;color:#a9a9ad}
.bar.dim .lb b{color:#fff}
.src{position:absolute;left:80px;right:80px;font-size:23px;font-weight:600;color:#a9a9ad;line-height:1.4}.src b{color:#fff}
.st{position:absolute;left:80px;right:80px;display:flex;gap:28px;align-items:center;height:150px;border:2px solid var(--line);background:var(--panel);padding:0 30px}
.st .e{font-size:76px;flex:0 0 100px;text-align:center}
.st p{font-size:27px;font-weight:600;line-height:1.28;color:#d6d6d8}.st p b{display:block;color:#fff;font-weight:900;font-size:32px;text-transform:uppercase;margin-bottom:4px}
.st p em{font-style:normal;color:var(--l);font-weight:800}
.hero{position:absolute;left:80px;right:80px;height:330px;display:flex}
.hero .n{flex:0 0 360px;background:var(--l);color:var(--bk);display:flex;flex-direction:column;align-items:center;justify-content:center}
.hero .n .e{font-size:150px}
.hero .tx{flex:1;background:var(--panel);border:2px solid var(--line);border-left:0;display:flex;flex-direction:column;justify-content:center;padding:0 34px;gap:8px}
.hero .tx small{font-size:24px;font-weight:800;letter-spacing:3px;color:#a9a9ad;text-transform:uppercase}
.hero .tx b{font-family:'Archivo Black';font-weight:400;font-size:120px;line-height:1;color:var(--l)}
.hero .tx b i{font-style:normal;font-family:Montserrat;font-weight:800;font-size:40px;margin-left:8px;color:#d6d6d8}
.cta{position:absolute;left:80px;right:80px;font-size:30px;font-weight:800;line-height:1.38}.cta span{color:var(--l)}
/* POST 2 */
.eq{position:absolute;left:80px;right:80px;display:flex;align-items:center;gap:16px}
.eq .c{flex:1;height:250px;background:var(--panel);border:2px solid var(--line);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.eq .c.on{border-color:var(--l);background:linear-gradient(160deg,rgba(198,244,50,.13),var(--panel) 70%)}
.eq .c small{font-size:22px;font-weight:800;letter-spacing:2.5px;color:#a9a9ad;text-transform:uppercase}
.eq .c b{font-family:'Archivo Black';font-weight:400;font-size:62px;line-height:1}
.eq .c.on b{color:var(--l)}
.eq.sm .c b{font-size:46px}
.eq .op{flex:0 0 40px;text-align:center;font-family:'Archivo Black';font-size:58px;color:var(--l)}
.rk{position:absolute;left:80px;right:80px;display:flex;flex-direction:column;gap:14px}
.rk .r{height:150px;display:flex;border:2px solid var(--line);background:var(--panel)}
.rk .r.on{border-color:var(--l)}
.rk .ph{flex:0 0 160px;background:radial-gradient(ellipse at 50% 42%,#3A3A3E 0%,#232326 58%,#141416 100%);display:flex;align-items:center;justify-content:center;border-right:2px solid var(--line)}
.rk .ph img{max-height:86%;max-width:80%;filter:drop-shadow(0 12px 16px rgba(0,0,0,.6))}
.rk .tx{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 26px;gap:6px}
.rk .tx b{font-size:30px;font-weight:900;text-transform:uppercase;line-height:1.05}
.rk .tx p{font-size:23px;font-weight:600;color:#a9a9ad}
.rk .pr{flex:0 0 250px;display:flex;flex-direction:column;align-items:center;justify-content:center;border-left:2px solid var(--line)}
.rk .pr b{font-family:'Archivo Black';font-weight:400;font-size:52px;line-height:1}
.rk .pr small{font-size:19px;font-weight:800;letter-spacing:2px;color:#a9a9ad;margin-top:6px}
.rk .r.on .pr{background:var(--l);color:var(--bk);border-left-color:var(--l)} .rk .r.on .pr small{color:var(--bk)}
.note{position:absolute;left:80px;right:80px;font-size:23px;font-weight:600;color:#a9a9ad;line-height:1.4}.note b{color:#fff}
.chip{position:absolute;left:12px;top:12px;z-index:2;background:var(--bk);border:2px solid var(--l);color:var(--w);font-size:26px;font-weight:900;letter-spacing:1.5px;padding:6px 14px}
</style>'''

# ===== POST 1 · EDUCA: ERROR COMÚN · ¿LA BANANA ES LA QUE MÁS POTASIO TIENE? =====
a1 = ST + '<div class="eb" style="top:190px">Error común</div>'
a1 += '<div class="t" style="top:240px;font-size:76px">¿La banana es<br>la que más<br><span class="box">potasio</span> tiene?</div>'
a1 += f'<div class="ring" style="top:580px;height:440px">{E("🍌")}<div class="q">?</div><div class="k">POTASIO · <span>CADA 100 g</span></div></div>'
a1 += f'<div class="mv" style="top:1050px"><div>SÍ {E("👍",40)}</div><div>NO {E("👎",40)}</div></div>'

bars = [('🥬', 'Espinaca', 'cruda', 558, False), ('🥔', 'Papa', 'al horno, con cáscara', 535, False),
        ('🥑', 'Palta', '', 485, False), ('🍌', 'Banana', '', 358, True)]
a2 = ST + '<div class="eb" style="top:190px">La respuesta</div>'
a2 += '<div class="big" style="top:240px"><span>No</span></div>'
a2 += '<div class="txt" style="top:392px;font-size:33px">Varios <b>la superan</b>. Potasio <em>cada 100 g:</em></div>'
h = '<div class="bars" style="top:520px">'
for e, n, s, v, on in bars:
    w = v / 558 * 100
    h += (f'<div class="bar{" on" if on else ""}"><div class="ic">{E(e)}</div><div class="tr"><div class="fl" style="width:{w:.0f}%"></div>'
          f'<div class="lb"><b>{n}</b>{f"<small>{s}</small>" if s else ""}</div><div class="v">{v}<small>mg</small></div></div></div>')
a2 += h + '</div>'
a2 += '<div class="src" style="top:1095px">Valores <b>cada 100 g</b> de alimento. Fuente: <b>USDA FoodData Central</b>.</div>'

a3 = ST + '<div class="eb" style="top:190px">¿Y entonces?</div>'
a3 += '<div class="t" style="top:240px;font-size:76px">¿Por qué la<br><span class="box">banana?</span></div>'
a3 += f'<div class="hero" style="top:470px"><div class="n">{E("🍌")}</div><div class="tx"><small>Una banana mediana</small><b>≈422<i>mg</i></b></div></div>'
a3 += (f'<div class="st" style="top:810px">{E("🎒")}<p><b>Es práctica</b>Se lleva en la mochila y <em>no hay que cocinarla.</em></p></div>'
       f'<div class="st" style="top:975px">{E("⚖️")}<p><b>Pesa más de 100 <span style="text-transform:none">g</span></b>Una mediana ronda <em>los 118 g.</em></p></div>')
a3 += '<div class="src" style="top:1140px">Banana mediana (118 g). Fuente: <b>USDA FoodData Central</b>.</div>'

a4 = ST + '<div class="eb" style="top:190px">Para tu plato</div>'
a4 += '<div class="t" style="top:240px;font-size:72px">Sumá<br><span class="box">variedad</span></div>'
a4 += (f'<div class="st" style="top:440px">{E("🥗")}<p><b>Espinaca en la ensalada</b>Cruda o salteada, <em>con lo que comas.</em></p></div>'
       f'<div class="st" style="top:610px">{E("🥔")}<p><b>Papa con cáscara</b>Al horno, <em>sin pelarla.</em></p></div>'
       f'<div class="st" style="top:780px">{E("🥑")}<p><b>Palta</b>En la tostada o en la ensalada.</p></div>')
a4 += (f'<div class="cta" style="top:960px">{E("📌",30)} <span>Guardalo</span> para armar tu plato<br>'
       f'{E("📲",30)} <span>Mandáselo</span> al que lleva banana al gym<br>'
       f'{E("👇",30)} ¿Lo sabías? <span>Comentá</span></div>')
a4 += f'<div class="btn" style="left:80px;bottom:76px;font-size:27px">{E("🛒",27)} VER CATÁLOGO · LINK EN LA BIO {ARROW}</div>'
print(render([page(1, a1, True, 4), page(2, a2, True, 4), page(3, a3, True, 4), page(4, a4, False, 4)], f'{OUT}/post1'))

# ===== POST 2 · PRODUCTOS: ¿CUÁNTO TE SALE CADA SCOOP? =====
b1 = ST + '<div class="eb" style="top:190px">Hacé la cuenta</div>'
b1 += '<div class="t" style="top:240px;font-size:76px">¿Cuánto te<br>sale cada<br><span class="box">scoop?</span></div>'
b1 += ('<div class="tiles" style="top:640px;--w:290px;--h:400px;--g:24px">'
       + ''.join(f'<div class="tile"><div class="ph"><div class="chip">{c}</div><img src="assets/{f}.png"></div>{cf(n, 24)}</div>'
                 for c, f, n in [('A', 'ena_prot_vain', 'ENA 907 g'), ('B', 'mp_whey_brownie', 'MyProtein 1 kg'), ('C', 'whey_star_2lb_vainilla', 'Star 2 lb')])
       + '</div>')

b2 = ST + '<div class="eb" style="top:190px">La cuenta</div>'
b2 += '<div class="t" style="top:240px;font-size:72px">Precio ÷<br><span class="box">porciones</span></div>'
b2 += ('<div class="eq" style="top:480px"><div class="c"><small>Pote</small><b>907 g</b></div><div class="op">÷</div>'
       '<div class="c"><small>Scoop</small><b>30 g</b></div><div class="op">=</div><div class="c on"><small>Porciones</small><b>≈30</b></div></div>')
b2 += ('<div class="eq sm" style="top:770px"><div class="c"><small>ENA 907 g</small><b>$66.900</b></div><div class="op">÷</div>'
       '<div class="c"><small>Porciones</small><b>30</b></div><div class="op">=</div><div class="c on"><small>Cada scoop</small><b>≈$2.210</b></div></div>')
b2 += '<div class="note" style="top:1065px">Porción de referencia: <b>30 g</b>. La porción de cada marca puede variar: fijate la etiqueta. Precios por transferencia o efectivo.</div>'

rk = [('ena_prot_vain', 'ENA 100% Whey', '907 g · $66.900', '$2.210', True),
      ('mp_whey_brownie', 'MyProtein Impact', '1 kg · $78.900', '$2.370', False),
      ('whey_star_2lb_vainilla', 'Star Whey Protein', '2 lb · $81.900', '$2.710', False),
      ('platinum1kg_vainilla', 'Star Platinum', '2 lb · $93.900', '$3.110', False)]
b3 = ST + '<div class="eb" style="top:190px">Cada 30 g</div>'
b3 += '<div class="t" style="top:240px;font-size:72px">Precio por<br><span class="box">scoop</span></div>'
h = '<div class="rk" style="top:450px">'
for f, n, d, p, on in rk:
    h += (f'<div class="r{" on" if on else ""}"><div class="ph"><img src="assets/{f}.png"></div><div class="tx"><b>{n}</b><p>{d}</p></div>'
          f'<div class="pr"><b>≈{p}</b><small>POR SCOOP</small></div></div>')
b3 += h + '</div>'
b3 += '<div class="note" style="top:1125px">Cuenta aproximada. No es solo precio: la proteína por porción cambia entre marcas.</div>'

b4 = ST + '<div class="eb" style="top:190px">Pedí la tuya</div>'
b4 += '<div class="t" style="top:240px;font-size:72px">Elegí tu<br><span class="box">proteína</span></div>'
b4 += tiles([('ena_prot_vain', pf('ENA 100% Whey 907 g', '$66.900')), ('mp_whey_brownie', pf('MyProtein Impact 1 kg', '$78.900'))], 470, 430, 400, 26)
b4 += '<div class="note" style="top:1010px;text-align:center">Por transferencia o efectivo · La proteína contribuye a aumentar y mantener la masa muscular.</div>'
b4 += f'<div class="btn" style="left:80px;bottom:76px;font-size:27px">{E("🛒",27)} VER CATÁLOGO · LINK EN LA BIO {ARROW}</div>'
print(render([page(1, b1, True, 4), page(2, b2, True, 4), page(3, b3, True, 4), page(4, b4, False, 4)], f'{OUT}/post2'))
