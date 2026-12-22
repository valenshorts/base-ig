import json,numpy as np,wave,subprocess
from scipy.signal import lfilter,butter,resample_poly
T=json.load(open('t.json'));rl=lambda o:float(np.interp(o,[m[1] for m in T['MAPA']],[m[0] for m in T['MAPA']]))
SR=48000;D=30.0;n=int(D*SR);rng=np.random.default_rng(3)
voz=np.zeros(n+SR);mus=np.zeros(n+SR);fx=np.zeros(n+SR)
def put(b,x,t,g=1):
    i=int(t*SR);j=min(len(b),i+len(x));b[i:j]+=x[:j-i]*g
def wav(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'sfx/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(r,np.float32).astype(float);return x/max(abs(x).max(),1e-6)
def bp(x,f,q):
    w=2*np.pi*f/SR;a=np.sin(w)/(2*q);return lfilter([a,0,-a],[1+a,-2*np.cos(w),1-a],x)
V={'a':(750,1250),'e':(480,1900),'i':(300,2250),'o':(480,850),'u':(330,750)}
def sil(v,f0,f1,d,cons):
    m=int(d*SR);t=np.arange(m)/SR;f=np.linspace(f0,f1,m)*(1+.02*np.sin(2*np.pi*6*t));ph=np.cumsum(f)/SR
    s=2*(ph%1)-1+.25*rng.normal(size=m)*.4; a,b=V[v]
    y=bp(s,a,6)*1.0+bp(s,b,9)*.6+bp(s,2900,8)*.18+.10*np.sin(2*np.pi*ph)
    e=np.minimum(1,t/.018)*np.minimum(1,(d-t)/.035);y*=np.clip(e,0,1)
    if cons:
        k=int(.022*SR);y[:k]*=.15;y[:k]+=rng.normal(size=k)*.10*np.linspace(1,0,k)
    return y
def frase(t0,t1,txt,base,cont):
    vs=[c for c in txt if c in V];d=(t1-t0)/len(vs)
    for i,v in enumerate(vs):
        k=i/max(1,len(vs)-1);f=base*(cont[0]+(cont[1]-cont[0])*k)*(1+rng.uniform(-.07,.07));u=d*(1.0 if i<len(vs)-1 else 1.5)
        put(voz,sil(v,f*1.05,f*.95,min(u,.34),i%3!=1),t0+i*d,1)



# musica: pizzicato en puntas de pie
def pluck(f,d=.5,b=.5):
    m=int(d*SR);p=int(SR/f);z=rng.uniform(-1,1,p);z=np.convolve(z,np.ones(5)/5,'same');o=np.zeros(m)
    o[:p]=z[:m] if p>m else z
    a=np.zeros(p+2);a[0]=1;a[p]=-.498;a[p+1]=-.498
    x=np.zeros(m);x[:p]=z;y=lfilter([1],a,x);return y*np.exp(-np.arange(m)/SR*5)
def marim(f,d=.4):
    t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*30))*np.exp(-t*11)
hz=lambda m:440*2**((m-69)/12)
b=60/112
baj=[38,None,45,None,38,None,44,43];mel=[62,65,None,69,68,None,65,None,62,65,69,74,73,None,68,None]
t=0;i=0
while t<rl(14.85):
    x=baj[i%8]
    if x:put(mus,pluck(hz(x),.7),t,.55)
    q=mel[i%16]
    if q and t>2.1:put(mus,marim(hz(q)),t,.10)
    if i%2 and t>7.5:put(mus,np.diff(rng.normal(size=1500),prepend=0)*np.exp(-np.arange(1500)/250),t,.02)
    t+=b/2;i+=1
# puerta: coro
def coro(ns,d,g):
    t=np.arange(int(d*SR))/SR;o=0
    for m in ns:
        for dt in(-.006,0,.007):
            f=hz(m)*(1+dt);o=o+np.sin(2*np.pi*f*t+rng.uniform(0,6))+.35*np.sin(4*np.pi*f*t)
    return o*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.25)*g/len(ns)
put(mus,coro([62,66,69,74,78],3.1,.10),rl(15.1))
for k,(m,d) in enumerate([(62,.24),(61,.24),(60,.24),(59,.6)]):   # trombon triste
    m_=int(d*SR);t=np.arange(m_)/SR;f=hz(m-12)*(1+(.018*np.sin(2*np.pi*5.5*t) if k==3 else 0));s=2*((np.cumsum(f*np.ones(m_))/SR)%1)-1
    y=bp(s,520,2)+.5*bp(s,1200,3);put(mus,y*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.06),18.98+k*.25,.26)
put(fx,wav('grillos'),rl(20.1),.12)
# cierre: groove
def bombo():
    t=np.arange(int(.3*SR))/SR;return np.sin(2*np.pi*(45*t+ 9*(1-np.exp(-t*28))))*np.exp(-t*11)
t=26.3;i=0;be=60/124
while t<29.8:
    put(mus,bombo(),t,.62)
    put(mus,np.diff(rng.normal(size=1800),prepend=0)*np.exp(-np.arange(1800)/300),t+be/2,.05)
    put(mus,pluck(hz([38,38,41,43][i%4]),.4),t+be/2,.6);put(mus,marim(hz([62,65,69,74][i%4])),t,.12);put(mus,marim(hz([69,74,77,81][i%4])),t+be/2,.09)
    t+=be;i+=1
def swanee(f0,f1,d):
    t=np.arange(int(d*SR))/SR;f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
put(fx,swanee(1500,520,.75),rl(3.7),.13)
for q in range(4):put(fx,swanee(1700,2300,.07),rl(6.05)+q*.19,.09)
def tierra(d=.5):
    x=rng.normal(size=int(d*SR));bb,aa=butter(2,[300,2600],'band',fs=SR);return lfilter(bb,aa,x)*np.exp(-np.arange(len(x))/SR*9)
W=wav
put(fx,W('hit'),rl(0),.32);put(fx,W('whoosh'),rl(2.58),.22);put(fx,W('whoosh'),rl(5.18),.2);put(fx,W('whoosh'),rl(7.68),.2);put(fx,W('whoosh'),rl(10.78),.2)
put(fx,W('ding'),rl(12.1),.2);put(fx,W('pop'),rl(12.95),.75);put(fx,tierra(.9),rl(13.0),.28);put(fx,bombo(),rl(14.45),.5)
put(fx,W('creak'),rl(14.75),.42);put(fx,swanee(500,1300,.25),rl(15.25),.10)
for q in(15.5,15.85,16.2,16.55,16.9):put(fx,swanee(320,620,.12),rl(q),.07)
put(fx,W('whoosh'),rl(17.05),.2);put(fx,W('box'),rl(17.65),.3);put(fx,W('whoosh'),rl(18.0),.25);put(fx,W('thud'),rl(19.85),.65)
put(fx,W('hit'),rl(23.0),.4)
for q in(23.28,23.55,23.67,23.79):put(fx,W('pop'),rl(q),.22)
put(fx,W('ding'),rl(24.05),.28)
voz=voz[:n];mus=mus[:n];fx=fx[:n]
v=np.load('voz.npy');v=np.r_[v,np.zeros(n)][:n];v=v+.10*np.r_[np.zeros(1100),v][:n]*(np.arange(n)<26.3*SR);voz=np.tanh(v*1.25)
env=lfilter([.0006],[1,-.9994],abs(voz));mus=mus/abs(mus).max()*.34*(1-.62*np.clip(env/.05,0,1))
x=voz+mus+fx;fi=int(.25*SR);x[-fi:]*=np.linspace(1,0,fi);x=np.tanh(x*1.15)*.84
w=wave.open('son.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
import json
W2=T['W'];m=(mus+fx)
for a,b in zip(T['W'],T['E']):
    i,j=int(a[0]*SR),int(b*SR);r=lambda q:20*np.log10(np.sqrt((q[i:j]**2).mean())+1e-9);print(f'{a[0]:.1f}s voz {r(voz):.0f} dB, resto {r(m):.0f} dB')
