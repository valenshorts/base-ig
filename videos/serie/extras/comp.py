import subprocess,os
from playwright.sync_api import sync_playwright
FD='/home/claude/base-ig/videos/fonts'
CSS=f'''<meta charset=utf8><style>@font-face{{font-family:M9;src:url(file://{FD}/Montserrat-900.ttf)}}@font-face{{font-family:M8;src:url(file://{FD}/Montserrat-800.ttf)}}@font-face{{font-family:AB;src:url(file://{FD}/ArchivoBlack.ttf)}}
*{{box-sizing:border-box;margin:0}}body{{background:#0B0B0C;color:#fff;font-family:M8;position:relative;overflow:hidden}}.a{{position:absolute}}.t{{font-family:M9;text-transform:uppercase;line-height:1.02}}b{{color:#C6F432;font-weight:normal}}
.leg{{left:0;right:0;text-align:center;font-size:19px;color:rgba(255,255,255,.75)}}</style>'''
LOGO='<div class=a style="left:72px;top:{y}px;width:52px;height:52px;background:#C6F432"><div class=a style="left:12px;top:34px;width:28px;height:7px;background:#0B0B0C"></div></div><div class=a style="left:138px;top:{y2}px;font:44px AB">BASE</div><div class=a style="left:140px;top:{y3}px;font:13px M8;letter-spacing:3px;color:#C6F432">SUPLEMENTOS</div><div class=a style="right:72px;top:{y4}px;font-size:24px">@basesuplementos.ar</div>'
def logo(y): return LOGO.format(y=y,y2=y-9,y3=y+40,y4=y+14)
LEG='SUPLEMENTA DIETAS INSUFICIENTES. CONSULTE A SU MÉDICO Y/O FARMACÉUTICO.'
I=lambda n:f'file:///tmp/m/fo/{n}.jpg'
duelo=CSS+f'''<body style="width:1080px;height:1920px"><img class=a src={I('duelo')} style="left:0;top:-60px;width:1080px"><div class=a style="inset:0;background:linear-gradient(#000c 0,#0008 28%,#0000 42%,#0000 72%,#0B0B0C 86%)"></div>{logo(150)}
<div class="a t" style="left:72px;right:72px;top:285px;font-size:118px;text-align:center">Esta noche<br>gana <b>uno</b></div>
<div class="a t" style="left:60px;top:1440px;width:465px;height:190px;background:#fff;color:#0B0B0C;text-align:center;padding-top:26px;font-size:46px"><div style="font:92px AB;line-height:.95">1</div>La proteína</div>
<div class="a t" style="right:60px;top:1440px;width:465px;height:190px;background:#C6F432;color:#0B0B0C;text-align:center;padding-top:26px;font-size:46px"><div style="font:92px AB;line-height:.95">2</div>El pan dulce</div>
<div class="a t" style="left:495px;top:1490px;width:90px;height:90px;border-radius:50%;background:#0B0B0C;font-size:36px;display:grid;place-items:center">VS</div>
<div class="a t" style="left:0;right:0;top:1655px;text-align:center;font-size:40px">Respondé 1 o 2</div><div class="a leg" style="top:1722px">{LEG}</div>'''
def viñ(n,x,y,tx,pos,num,col='#fff',s=34): 
    return f'''<div class=a style="left:{x}px;top:{y}px;width:462px;height:440px;overflow:hidden;border:6px solid #fff"><img src={I(n)} style="width:462px;margin-top:-190px"></div><div class="a t" style="left:{x+18}px;top:{y+18}px;width:auto;max-width:420px;background:{col};color:#0B0B0C;padding:11px 18px 13px;font-size:{s}px;line-height:1.08">{tx}</div>'''
comic=CSS+f'''<body style="width:1080px;height:1350px">{logo(60)}<div class="a t" style="left:72px;top:148px;font-size:63px">Creatina <b>abandonada</b></div>
{viñ('v1',72,240,'Me compraste<br>en marzo.','',1)}{viñ('v2',546,240,'Ella es Marta.<br>Vivimos juntas.','',2)}{viñ('v3',72,692,'¿¡Es hoy!?','',3,s=46)}{viñ('v4',546,692,'Los fideos.','',4,'#C6F432',42)}
<div class="a t" style="left:72px;right:72px;top:1156px;height:92px;background:#C6F432;color:#0B0B0C;display:grid;place-items:center;font-size:42px">Etiquetá al que la tiene así</div><div class="a leg" style="top:1275px">{LEG}</div>'''
Q=[('creatina','La creatina','Te compran con ganas y se olvidan'),('shaker','El shaker','Hace tres días que no te bañás'),('pre','El pre-entreno','Aparecés a las once de la noche'),('whey','La proteína','Todos te buscan y vos lo sabés'),('magnesio','El magnesio','Nadie sabe bien para qué viniste')]
def cap(k):
    n,a,b=Q[k];return CSS+f'''<body style="width:1080px;height:1920px">{logo(150)}<div class="a t" style="left:60px;right:60px;top:262px;font-size:100px;text-align:center">¿Quién sos en<br><b>el gimnasio</b>?</div>
<div class=a style="left:150px;top:500px;width:780px;height:830px;overflow:hidden;border:10px solid #C6F432"><img src={I(n)} style="width:780px;margin-top:-370px"></div>
<div class="a t" style="left:105px;right:105px;top:1250px;background:#C6F432;color:#0B0B0C;text-align:center;padding:20px 20px 24px;font-size:{74 if len(a)<13 else 66}px">{a}<div style="font:35px M8;text-transform:none;margin-top:10px">{b}</div></div>
<div class="a t" style="left:0;right:0;top:1500px;text-align:center;font-size:58px">Sacá captura</div><div class=a style="left:0;right:0;top:1575px;text-align:center;font-size:38px">y mandanos quién te tocó</div><div class="a leg" style="top:1690px">{LEG}</div>'''
with sync_playwright() as p:
    b=p.chromium.launch()
    def foto(h,w,al,sal):
        open('/tmp/m/x.html','w').write(h);g=b.new_page(viewport=dict(width=w,height=al));g.goto('file:///tmp/m/x.html');g.wait_for_timeout(250);g.screenshot(path=sal,type='jpeg',quality=93);g.close()
    foto(duelo,1080,1920,'mu/historia_duelo.jpg');foto(comic,1080,1350,'mu/flyer_historieta.jpg')
    for k in range(5):foto(cap(k),1080,1920,f'cu/{k}.jpg')
