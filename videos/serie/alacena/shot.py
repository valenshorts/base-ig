import sys,base64,subprocess,time,os
from playwright.sync_api import sync_playwright
modo=sys.argv[1]
fs=[('M9','900','Montserrat-900'),('M8','800','Montserrat-800'),('AB','normal','ArchivoBlack')]
import glob,json
def hall(p):
    c=[f for f in glob.glob('a/fonts/*') if p.lower() in f.lower().replace('_','-')]; assert c,(p,os.listdir('a/fonts')); return c[0]
MAPA=json.load(open('fuentes.json'))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on('console',lambda m:print('js',m.text)); pg.on('pageerror',lambda e:print('ERR',e))
    pg.add_init_script('window.FUENTES='+json.dumps(MAPA)); pg.goto('http://localhost:8123/index.html'); pg.wait_for_function('window.listo',timeout=60000)
    J="t=>{cuadro(t);return document.getElementById('o').toDataURL('image/jpeg',.94)}"
    if modo=='hoja':
        for t in map(float,sys.argv[2:]):
            z=time.time(); d=pg.evaluate(J,t); open(f'f_{t:05.2f}.jpg','wb').write(base64.b64decode(d.split(',')[1])); print(t,round(time.time()-z,2))
    else:
        a,n=int(sys.argv[2]),int(sys.argv[3])
        for i in range(a,n):
            f=f'fr2/{i:05d}.jpg'
            if not os.path.exists(f): open(f,'wb').write(base64.b64decode(pg.evaluate(J,i/30).split(',')[1]))
    b.close()
