import sys,json,base64,os;sys.argv=['x','x','x'];import hacer as H
from playwright.sync_api import sync_playwright
os.makedirs('fo',exist_ok=True)
CR=dict(tipo='pote',nombre='CREATINA',sub='MONOHIDRATO · 300 G',polvo=True)
base=lambda **k:dict(dict(id='x',titulo='',cierre=dict(lineas=[''],palabra='',productos=[]),texto=''),**k)
F=lambda **k:dict(dict(s=1,e=3,quien=1,cara='harto',cam='medio',gesto='quieto',mira='cam',ev=None,ev2=None,abierta=False,reaccion=None),**k)
CAP={k:H.cap(k) for k in ('shaker','nochebuena','magnesio','preentreno','scoop')}
P,L=[0,2.5,9.6],[0,1.75,0]
J=[('creatina',base(escenario='alacena',personaje=CR),[F(cara='triste')],2.2,P,L),
('shaker',base(escenario='cocina',moscas=True,personaje=CAP['shaker']['personaje']),[F(cara='asco',gesto='encoge')],2.2,P,L),
('magnesio',base(escenario='alacena',personaje=CAP['magnesio']['personaje']),[F(cara='desprecio',gesto='encoge')],2.2,P,L),
('pre',base(escenario='noche',personaje=CAP['preentreno']['personaje']),[F(cara='susto',gesto='brazos')],2.2,P,L),
('whey',base(escenario='cocina',personaje=CAP['scoop']['personaje']),[F(cara='picaro',gesto='cintura')],2.2,P,L),
('duelo',base(escenario='navidad',personaje=CAP['nochebuena']['personaje'],companero=CAP['nochebuena']['companero']),[F(cara='enojo',gesto='cintura',mira='der'),F(s=1.1,quien=2,cara='picaro',gesto='cintura')],2.2,[.72,2.4,13.4],[.72,2.5,0]),
('v1',base(escenario='alacena',personaje=CR),[F(cara='enojo')],2.2,[.1,2.3,8.4],[0,1.7,0]),
('v2',base(escenario='alacena',personaje=CR),[F(cara='desprecio',mira='der',gesto='senala',ev='arana',s=.2)],2.2,[.5,2.4,9.2],[.5,1.9,0]),
('v3',base(escenario='alacena',personaje=CR),[F(cara='susto',gesto='brazos',ev='luz',mira='cam')],2.2,[0,2.3,9.2],[0,1.8,0]),
('v4',base(escenario='alacena',personaje=CR),[F(cara='triste',ev='mano',mira='der',s=.6,e=2.6)],1.95,[.7,2.4,9.8],[.7,1.8,0])]
FU=[['M9','/fonts/Montserrat-900.ttf','normal'],['M8','/fonts/Montserrat-800.ttf','normal'],['AB','/fonts/ArchivoBlack.ttf','normal']]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,c,f,t,po,lo in J:
        D=dict(cap=c,frases=f,textos=[],cierre=99,dur=99,env=[0]*3000);pt=H.servir(D);g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERR',n,e))
        g.add_init_script('window.FUENTES='+json.dumps(FU));g.goto(f'http://localhost:{pt}/index.html');g.wait_for_function('window.listo',timeout=60000)
        d=g.evaluate('([t,p,l])=>limpio(t,p,l)',[t,po,lo]);open(f'fo/{n}.jpg','wb').write(base64.b64decode(d.split(',')[1]));g.close()
    b.close()
