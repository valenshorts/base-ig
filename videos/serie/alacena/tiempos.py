import json,subprocess,numpy as np
SR=48000;v=json.load(open('voz.json'));P=[p for p in v['palabras'] if not p[0].startswith('[')]
n=[4,3,9,6,9,3,4,3,12,7];S=[.15,2.35,4.9,7.65,10.25,14.05,16.7,20.0,22.35,26.45];FIN=30.0
G=[];i=0
for k in n:G.append(P[i:i+k]);i+=k
assert i==len(P),(i,len(P))
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
# Los tiempos de ElevenLabs vienen corridos (hasta 0,17 s): se corta SIEMPRE en el silencio real entre frases, nunca por el tiempo de la palabra.
H=SR//100;en=20*np.log10(np.sqrt(np.convolve(x**2,np.ones(2*H)/(2*H),'same')[::H])+1e-6)
sil=[];i=0
while i<len(en):
    j=i
    while j<len(en) and en[j]<-45:j+=1
    if j-i>=6:sil.append((i/100,j/100))
    i=max(j,i+1)
bor=[]
for g,h in zip(G,G[1:]):
    c=[q for q in sil if q[1]>g[-1][1]+.05 and q[0]<h[0][1]+.05];assert c,(g[-1],h[0]);bor.append(max(c,key=lambda q:q[1]-q[0]))
ini=[sil[0][1] if sil[0][0]==0 else 0]+[q[1] for q in bor];fin=[q[0] for q in bor]+[sil[-1][0]]
W=[];E=[];voz=np.zeros(int(FIN*SR))
for j,(g,s0) in enumerate(zip(G,S)):
    d=g[0][1]-ini[j];W.append([s0+a-d-ini[j] for _,a,b in g]);W[-1][0]=s0;E.append(s0+fin[j]-ini[j])
    a=max(ini[j]-.05,0);b=fin[j]+.10
    if j<9:b=min(b,ini[j+1]-.055)
    c=x[int(a*SR):int(b*SR)].copy();f=int(.012*SR);c[:f]*=np.linspace(0,1,f);c[-4*f:]*=np.linspace(1,0,4*f)
    q=c[abs(c)>.12*abs(c).max()];c*=10**([-17,-17.5,-18,-18,-18,-17,-17,-20,-18.5,-17.5][j]/20)/np.sqrt((q**2).mean())   # solo volumen: sin saturar
    i=int((s0-(ini[j]-a))*SR);voz[i:i+len(c)]+=c
print('cortes',[(round(a,2),round(b,2)) for a,b in zip(ini,fin)],'pico',abs(voz).max())
np.save('voz.npy',voz)
e=np.array([np.sqrt((voz[int(k*SR/30):int((k+1)*SR/30)+400]**2).mean()) for k in range(int(FIN*30))]);e=np.clip(e/np.percentile(e[e>.01],88),0,1)
MAPA=[[0,0],[2.2,2.7],[4.7,5.3],[7.5,7.8],[10.1,10.9],[14.0,12.95],[15.95,14.9],[16.65,15.6],[18.25,17.05],[20.0,18.8],[21.7,19.7],[22.2,20.3],[26.3,23.0],[30.0,26.7]]
w=W
F=[dict(t=-1,f=2.15,l=[['ME','COMPRASTE'],['EN','*MARZO*.']],w=[-1]*4),
dict(f=4.65,l=[['ESTAMOS'],['EN','*DICIEMBRE*.']],w=w[1]),
dict(f=w[2][3]-.05,l=[['ELLA','ES'],['*MARTA*.']],w=w[2][:3]),
dict(f=7.45,l=[['ES','LO','*ÚNICO*'],['QUE','ME','*TOCA*.']],w=w[2][3:]),
dict(f=10.05,l=[['«LA','TOMO','*TODOS*'],['*LOS','DÍAS*»,','DIJISTE.']],w=w[3]),
dict(f=13.93,l=[['300 G','A','5','POR','DÍA'],['SON','*60','DÍAS*.']],w=[w[4][0],w[4][2],w[4][3],w[4][4],w[4][5],w[4][6],w[4][7],w[4][8]]),
dict(f=15.9,l=[['ESTOY','*LLENO*,'],['HERMANO.']],w=w[5]),
dict(f=17.42,l=[['¿ES','HOY?']],w=w[6][:2]),
dict(f=18.6,l=[['¡ES','*HOY*!']],w=w[6][2:]),
dict(f=21.75,l=[['AH.','LOS','*FIDEOS*.']],w=w[7]),
dict(f=w[8][9]-.05,l=[['DE','3','A','5','GRAMOS.'],['*TODOS','LOS','DÍAS*.']],w=w[8][:8],fu='Fuente: ISSN, posición sobre creatina (2017)'),
dict(f=26.3,l=[['NO','ES','TAN'],['*DIFÍCIL*.']],w=w[8][8:12] if len(w[8])==12 else w[8][-4:],)]
F[10]['f']=F[11]['w'][0]-.05
for f in F:
    assert sum(map(len,f['l']))==len(f['w']),(f['l'],len(f['w']))
    f.setdefault('t',min(f['w'])-.02)
json.dump(dict(F=F,ENV=[round(float(q),3) for q in e],MAPA=MAPA,FIN=FIN,W=W,E=E),open('t.json','w'),ensure_ascii=False)
print([round(q,2) for q in E],[(g[0][0],g[-1][0]) for g in G])
