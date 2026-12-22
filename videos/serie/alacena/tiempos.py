import json,subprocess,numpy as np
SR=48000;v=json.load(open('voz.json'));P=[p for p in v['palabras'] if not p[0].startswith('[')]
n=[4,3,9,6,9,3,4,3,12,7];S=[.15,2.35,4.9,7.65,10.25,14.05,16.7,20.0,22.35,26.45];FIN=30.0
G=[];i=0
for k in n:G.append(P[i:i+k]);i+=k
assert i==len(P),(i,len(P))
W=[[s+(a-g[0][1]) for _,a,b in g] for g,s in zip(G,S)];E=[s+g[-1][2]-g[0][1] for g,s in zip(G,S)]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
voz=np.zeros(int(FIN*SR))
for j,(g,s) in enumerate(zip(G,S)):
    a=g[0][1]-.03;b=g[-1][2]+(.09 if j<9 and G[j+1][0][1]-g[-1][2]>.12 else .05)
    c=x[int(max(a,0)*SR):int(b*SR)].copy();f=int(.02*SR);c[:f]*=np.linspace(0,1,f);c[-2*f:]*=np.linspace(1,0,2*f)
    q=c[abs(c)>.15*abs(c).max()];r=np.sqrt((q**2).mean());c*=10**(([-15,-15.5,-16,-16,-16,-14.5,-14.5,-18,-16.5,-15.5][j])/20)/r;c=np.tanh(c*1.1)/1.1
    i=int((s-.03)*SR);voz[i:i+len(c)]+=c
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
