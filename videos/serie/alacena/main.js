import * as T from 'three';
const W=1080,H=1920,LIMA='#C6F432';
const oscuro={k:0};const o=document.getElementById('o'),g=o.getContext('2d');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.15;
const S=new T.Scene();S.background=new T.Color('#0b0806');
const cam=new T.PerspectiveCamera(32,W/H,.1,60);
// ---------- utilidades
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k;
const sm=(t,a,b)=>{const k=cl((t-a)/(b-a));return k*k*(3-2*k)};
const back=(t,a,d=.35)=>{const k=cl((t-a)/d);if(k<=0)return 0;const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};
const mat=(c,r=.6,m=0,x={})=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...x});
const mesh=(geo,m,p,par)=>{const q=new T.Mesh(geo,m);q.castShadow=q.receiveShadow=true;q.position.set(...p);(par||S).add(q);return q};
const redondo=(r,h,b=.09)=>{const p=[[0,-h/2]];for(let i=0;i<=6;i++){const a=i/6*Math.PI/2;p.push([r-b+b*Math.sin(a),-h/2+b-b*Math.cos(a)])}for(let i=0;i<=6;i++){const a=i/6*Math.PI/2;p.push([r-b+b*Math.cos(a),h/2-b+b*Math.sin(a)])}p.push([0,h/2]);return new T.LatheGeometry(p.map(q=>new T.Vector2(...q)),72)};
// ---------- alacena
const F=async(n,u,w)=>{const f=new FontFace(n,`url(${u})`,{weight:w||'normal'});await f.load();document.fonts.add(f)};
for(const [n,u,w] of window.FUENTES)await F(n,u,w);
const madera=(c1,c2,ver)=>tex(1024,1024,(x,w,h)=>{x.fillStyle=c1;x.fillRect(0,0,w,h);for(let i=0;i<260;i++){x.strokeStyle=c2;x.globalAlpha=.05+rnd()*.17;x.lineWidth=1+rnd()*5;x.beginPath();let y=rnd()*h;x.moveTo(0,y);for(let k=0;k<=w;k+=64){y+=(rnd()-.5)*7;x.lineTo(k,y)}x.stroke()}x.globalAlpha=1;
 x.strokeStyle='rgba(20,8,2,.75)';x.lineWidth=7;for(let i=1;i<4;i++){x.beginPath();x.moveTo(0,i*h/4);x.lineTo(w,i*h/4);x.stroke()}});
const m1=madera('#8a5a34','#3c200d'),m2=madera('#9a6840','#4a2a12');
const fondo=mesh(new T.PlaneGeometry(9,9),new T.MeshStandardMaterial({map:m1,roughness:.85}),[0,2.6,-1.9]);
const piso=mesh(new T.BoxGeometry(9,.3,5),new T.MeshStandardMaterial({map:m2,roughness:.7}),[0,-.15,0]);
mesh(new T.BoxGeometry(9,.3,5),new T.MeshStandardMaterial({map:m2,roughness:.7}),[0,6.4,0]);
for(const s of[-1,1])mesh(new T.BoxGeometry(.3,9,5),new T.MeshStandardMaterial({map:m1,roughness:.8}),[s*3.35,3,0]);
// rayitas de preso en el fondo
const rayas=tex(1024,512,(x,w,h)=>{x.lineCap='round';let n=0;for(let f=0;f<4;f++)for(let c=0;c<7;c++){const X=60+c*138,Y=50+f*115;x.strokeStyle='rgba(255,236,205,.92)';x.lineWidth=8;for(let k=0;k<4;k++){x.beginPath();x.moveTo(X+k*21+rnd()*5,Y+rnd()*7);x.lineTo(X+k*21+rnd()*6,Y+74+rnd()*8);x.stroke()}x.beginPath();x.moveTo(X-14,Y+66);x.lineTo(X+80,Y+14);x.stroke()}});
const ray=new T.Mesh(new T.PlaneGeometry(3.5,1.75),new T.MeshStandardMaterial({map:rayas,transparent:true,roughness:1,opacity:.42}));ray.position.set(.2,4.35,-1.88);S.add(ray);
// vecinos
const caja=(w,h,d,c,txt,sub,p,ry)=>{const f=tex(512,Math.round(512*h/w),(x,a,b)=>{x.fillStyle=c;x.fillRect(0,0,a,b);x.fillStyle='rgba(255,255,255,.93)';x.fillRect(0,b*.3,a,b*.26);x.fillStyle=c;x.font='92px M9';x.textAlign='center';x.textBaseline='middle';let s=92;while(x.measureText(txt).width>a*.86){s-=4;x.font=`${s}px M9`}x.fillText(txt,a/2,b*.43);x.fillStyle='#fff';x.font='40px M9';x.fillText(sub,a/2,b*.72)});
 const l=mat(c,.65);const q=mesh(new T.BoxGeometry(w,h,d),[l,l,l,l,new T.MeshStandardMaterial({map:f,roughness:.6}),l],p);q.rotation.y=ry;return q};
const fideos=caja(1.15,2.7,.7,'#1f5fbf','FIDEOS','TIRABUZÓN',[2.0,1.35,-.35],-.14);
caja(1.25,2.2,.8,'#2f7d3a','YERBA','CON PALO',[-2.25,1.1,-.75],.2);
const lata=new T.Group();S.add(lata);lata.position.set(-1.75,.62,.75);
mesh(redondo(.52,1.2,.05),mat('#b9bcc0',.35,.7),[0,0,0],lata);
const lt=tex(1024,256,(x,w,h)=>{x.fillStyle='#c0392b';x.fillRect(0,0,w,h);x.fillStyle='#fff';x.font='96px M9';x.textAlign='center';x.textBaseline='middle';x.fillText('ARVEJAS',w/2,h/2)});
{const q=mesh(new T.CylinderGeometry(.528,.528,.85,48,1,true),new T.MeshStandardMaterial({map:lt,roughness:.5}),[0,0,0],lata);q.rotation.y=Math.PI}
// telaraña
{const p=[],c=[-3.15,6.2,-1.6],ang=[...Array(7)].map((_,i)=>-i/6*Math.PI/2);const P=(a,r)=>[c[0]+Math.cos(a)*r,c[1]+Math.sin(a)*r,c[2]];
 ang.forEach(a=>p.push(...c,...P(a,2.3)));for(let r=.4;r<2.2;r+=.33)for(let i=0;i<6;i++)p.push(...P(ang[i],r),...P(ang[i+1],r));
 const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(p,3));S.add(new T.LineSegments(ge,new T.LineBasicMaterial({color:'#d9d2c4',transparent:true,opacity:.55})))}
// ---------- PERSONAJE
const bot=new T.Group();S.add(bot);
const cuerpo=new T.Group();bot.add(cuerpo);
mesh(redondo(1,2.5,.14),mat('#17171a',.42,.05),[0,1.25,0],cuerpo);
const et=tex(2048,420,(x,w,h)=>{x.fillStyle=LIMA;x.fillRect(0,0,w,h);x.fillStyle='#0b0b0c';x.textAlign='center';x.textBaseline='middle';x.font='122px AB';x.fillText('CREATINA',w/2,h*.42);x.font='46px M9';x.fillText('MONOHIDRATO · 300 G',w/2,h*.79)});
{const q=mesh(new T.CylinderGeometry(1.008,1.008,.82,72,1,true),new T.MeshStandardMaterial({map:et,roughness:.5}),[0,.62,0],cuerpo);q.rotation.y=Math.PI}
const tapa=new T.Group();cuerpo.add(tapa);tapa.position.y=2.5;
mesh(redondo(1.07,.42,.08),mat(LIMA,.45),[0,.17,0],tapa);
for(let i=0;i<44;i++){const a=i/44*6.283;const q=mesh(new T.BoxGeometry(.05,.28,.05),mat('#a9d422',.5),[Math.cos(a)*1.075,.16,Math.sin(a)*1.075],tapa);q.rotation.y=-a}
const polvo=mesh(new T.CylinderGeometry(.99,1.05,.05,48),mat('#a89c8a',1),[0,.4,0],tapa);
for(let i=0;i<26;i++){const a=rnd()*6.283,r=rnd()*.85;const q=mesh(new T.SphereGeometry(.05+rnd()*.09,10,8),mat('#b3a793',1),[Math.cos(a)*r,.42,Math.sin(a)*r],tapa);q.scale.y=.45}
const lleno=mesh(new T.SphereGeometry(.9,40,20),mat('#f6f6f2',.95),[0,2.32,0],cuerpo);lleno.scale.y=.42;
// cara
const cara=new T.Group();cuerpo.add(cara);cara.position.set(0,1.72,0);
const ojos=[-1,1].map(s=>{const e=new T.Group();e.position.set(s*.37,.12,.86);e.rotation.y=s*.3;cara.add(e);
 const b=mesh(new T.SphereGeometry(.33,64,48),mat('#ffffff',.18),[0,0,0],e);b.scale.z=.6;
 const pu=new T.Group();e.add(pu);const q=mesh(new T.SphereGeometry(.15,24,18),mat('#0b0b0c',.12),[0,0,.13],pu);q.scale.z=.5;const br=mesh(new T.SphereGeometry(.045,12,10),new T.MeshBasicMaterial({color:'#fff'}),[.05,.06,.2],pu);
 const up=mesh(new T.SphereGeometry(.366,64,32,0,6.283,0,Math.PI/2),mat('#2c2c31',.5),[0,0,0],e);up.scale.z=.66;
 const dn=mesh(new T.SphereGeometry(.362,64,32,0,6.283,Math.PI/2,Math.PI/2),mat('#2c2c31',.5),[0,0,0],e);dn.scale.z=.66;
 const ce=mesh(new T.CapsuleGeometry(.05,.36,6,12),mat(LIMA,.5),[0,.47,.16],e);return{e,b,pu,up,dn,ce,s}});
const boca=mesh(new T.SphereGeometry(.2,30,20),mat('#5d1420',.5),[0,-.4,.95],cara);const leng=mesh(new T.SphereGeometry(.11,20,14),mat('#e0637a',.5),[0,-.47,.99],cara);
const raya=mesh(new T.TorusGeometry(.2,.026,10,24,2.1),mat('#f4f4f4',.5),[0,-.5,.985],cara);raya.rotation.z=Math.PI/2-1.05;
// brazos
const brazos=[-1,1].map(s=>{const h=new T.Group();h.position.set(s*1.0,1.15,.15);cuerpo.add(h);const a=mesh(new T.CapsuleGeometry(.075,.55,6,12),mat('#17171a',.5),[0,-.33,0],h);const c=new T.Group();c.position.y=-.65;h.add(c);mesh(new T.CapsuleGeometry(.07,.45,6,12),mat('#17171a',.5),[0,-.27,0],c);
 const m=new T.Group();m.position.y=-.6;c.add(m);mesh(new T.SphereGeometry(.17,20,16),mat('#fff',.6),[0,0,0],m);for(let i=0;i<3;i++){const d=mesh(new T.CapsuleGeometry(.05,.13,5,10),mat('#fff',.6),[(i-1)*.1,-.18,0],m);d.rotation.z=(i-1)*.25}const p=mesh(new T.CapsuleGeometry(.05,.1,5,10),mat('#fff',.6),[-s*.17,-.05,.04],m);p.rotation.z=-s*1;return{h,c,m,s}});
// ---------- Marta
const marta=new T.Group();S.add(marta);const mp=mat('#5b3f73',.75);
mesh(new T.SphereGeometry(.25,28,20),mp,[0,0,0],marta).scale.set(1,1.1,.95);mesh(new T.SphereGeometry(.17,24,18),mp,[0,-.27,.09],marta);
for(const s of[-1,1]){mesh(new T.SphereGeometry(.082,18,14),mat('#fff',.2),[s*.08,-.25,.23],marta);mesh(new T.SphereGeometry(.04,14,10),mat('#000',.2),[s*.07,-.26,.295],marta)}
const patas=[];for(const s of[-1,1])for(let i=0;i<4;i++){const l=new T.Group();l.position.set(s*.18,-.05,.06);marta.add(l);const a=mesh(new T.CapsuleGeometry(.024,.32,4,8),mp,[s*.16,.1,0],l);a.rotation.z=-s*1.0;const b=mesh(new T.CapsuleGeometry(.02,.34,4,8),mp,[s*.38,.03,0],l);b.rotation.z=s*.45;l.rotation.z=s*(.5-i*.36);l.rotation.y=-s*(i-1.5)*.35;patas.push({l,s,i,z:l.rotation.z})}
const hilo=mesh(new T.CylinderGeometry(.009,.009,8,6),new T.MeshBasicMaterial({color:'#e8e2d4'}),[0,4.2,0],marta);hilo.castShadow=false;
// ---------- mano
const mano=new T.Group();S.add(mano);const piel=mat('#d79a72',.65);
{const p=mesh(new T.SphereGeometry(.5,30,22),piel,[0,0,0],mano);p.scale.set(.95,1,.45);for(let i=0;i<4;i++){const d=new T.Group();d.position.set(-.34+i*.225,.38,0);mano.add(d);mesh(new T.CapsuleGeometry(.115,.42,8,14),piel,[0,.2,0],d);const e=new T.Group();e.position.y=.46;d.add(e);mesh(new T.CapsuleGeometry(.105,.3,8,14),piel,[0,.16,0],e);d.name='d'}
 const pu=mesh(new T.CapsuleGeometry(.13,.42,8,14),piel,[-.55,.05,-.05],mano);pu.rotation.z=.8;
 const an=mesh(new T.CapsuleGeometry(.3,1.2,10,18),piel,[0,-.95,.15],mano);an.rotation.x=-.2;const ma=mesh(new T.CylinderGeometry(.46,.56,3,30),mat('#3a4a63',.9),[0,-2.9,.5],mano);ma.rotation.x=-.15}
// ---------- nube de polvo y motas
const N=170,mot=new T.InstancedMesh(new T.SphereGeometry(.012,6,5),new T.MeshBasicMaterial({color:'#ffe9c4',transparent:true,opacity:.6}),N);S.add(mot);const mo=[...Array(N)].map(()=>[rnd()*6-3,rnd()*6,rnd()*4-1.5,rnd()*6.28]);
const NP=60,nub=new T.InstancedMesh(new T.SphereGeometry(.13,12,10),mat('#f7f7f3',1),NP);S.add(nub);const nu=[...Array(NP)].map(()=>[rnd()*6.283,.5+rnd()*1.6,1.1+rnd()*1.3,.25+rnd()*.6]);
// ---------- luces
const hemi=new T.HemisphereLight('#ffdcb0','#2a160a',.55);S.add(hemi);
const key=new T.SpotLight('#ffd9a0',120,30,.62,.7,1.7);key.position.set(-2.6,5.6,6.5);key.target.position.set(0,1.6,0);key.castShadow=true;key.shadow.mapSize.set(2048,2048);key.shadow.bias=-.0004;key.shadow.radius=6;S.add(key,key.target);
const rim=new T.PointLight(LIMA,9,9,1.8);rim.position.set(2.2,3.6,-1.1);S.add(rim);
const puerta=new T.SpotLight('#fff2d8',0,40,.75,.6,1.3);puerta.position.set(1.5,5.4,9);puerta.target.position.set(0,1.8,0);S.add(puerta,puerta.target);
// ---------- GUION
const C=window.CORTES={s1:0,s2:2.7,s3:5.3,s4:7.8,s5:10.9,s6:14.9,s7:20.3,s8:23.0,fin:27.2};
window.FRASES=[
 {t:-1,f:2.65,l:[['ME','COMPRASTE'],['EN','*MARZO*.']],b:[.15,1.35]},
 {t:2.8,f:5.2,l:[['ESTAMOS'],['EN','*DICIEMBRE*.']],b:[2.85,4.15]},
 {t:5.4,f:7.7,l:[['ELLA','ES'],['*MARTA*.']],b:[5.55,6.4]},
 {t:7.9,f:10.8,l:[['«LA','TOMO','*TODOS*'],['*LOS','DÍAS*»,','DIJISTE.']],b:[8.0,9.8]},
 {t:11.0,f:12.9,l:[['300 G','A','5','POR','DÍA'],['SON','*60 DÍAS*.']],b:[11.05,12.6]},
 {t:12.95,f:14.8,l:[['ESTOY'],['*LLENO*.']],b:[13.0,13.8]},
 {t:15.6,f:17.1,l:[['¿¡ES','*HOY*!?']],b:[15.6,16.2]},
 {t:18.75,f:20.2,l:[['AH.','LOS','*FIDEOS*.']],b:[18.8,19.7]},
 {t:20.55,f:22.95,l:[['3','A','5','GRAMOS.'],['*TODOS','LOS','DÍAS*.']],b:[20.6,22.2],fu:'Fuente: ISSN, posición sobre creatina (2017)'}];
const habla=t=>{for(const f of FRASES)if(t>=f.b[0]&&t<f.b[1])return .35+.65*Math.abs(Math.sin((t-f.b[0])*21)*Math.cos((t-f.b[0])*8.3));return 0};
function pose(t){
 const p={ab:.55,mx:0,my:0,ce:0,asi:0,br:[.25,.25],co:[.35,.35],tilt:0,y:0,sq:1,gy:0};
 if(t<C.s2){p.ab=mix(.42,.5,sm(t,0,2));p.ce=-.25;p.gy=.06}
 else if(t<C.s3){p.ab=.5;p.ce=-.3;p.tilt=.03;p.mx=sm(t,3.9,4.2)*.0;p.br=[.25+.9*back(t,3,.4),.25+.9*back(t,3,.4)];p.co=[.9,.9]}
 else if(t<C.s4){p.ab=.6;p.mx=sm(t,5.35,5.6)*.13-sm(t,6.7,6.95)*.13;p.gy=.28*sm(t,5.3,5.6)-.28*sm(t,6.7,7);p.br=[.25,.25+1.55*back(t,5.5,.45)];p.co=[.35,.55]}
 else if(t<C.s5){p.ab=.46;p.ce=-.15;p.asi=.5;const k=back(t,8.2,.4);p.br=[.25+2.05*k,.25+2.05*k];const q=Math.sin(t*16)*.18*(t>8.5&&t<9.8?1:0);p.co=[.5+q,.5+q];p.my=.04}
 else if(t<C.s6){p.ab=.62;p.br=[.25,.25+1.2*back(t,11.2,.4)-1.2*sm(t,12.8,13)];p.co=[.35,.9];if(t>12.95){const k=back(t,13,.3);p.br=[.25+1.9*k,.25+1.9*k];p.co=[.5,.5];p.ab=mix(.62,.8,k);p.ce=-.35;p.sq=1-.12*Math.exp(-(t-12.95)*7)*Math.cos((t-12.95)*26)}}
 else if(t<C.s7){const e=back(t,15.25,.4),tr=sm(t,18.05,18.6);p.ab=mix(mix(.5,1.15,e),.36,tr);p.ce=mix(.35*e,-.45*0+.1,tr);p.y=(t>15.5&&t<17.3)?Math.abs(Math.sin((t-15.5)*9))*.16:0;p.br=[mix(.25+2.2*e,.12,tr),mix(.25+2.2*e,.12,tr)];p.co=[mix(.3,.1,tr),mix(.3,.1,tr)];
   p.mx=sm(t,17.1,17.6)*.15-sm(t,18.7,19)*.15;p.gy=.25*sm(t,17.1,17.6)-.25*sm(t,18.7,19);p.sq=mix(1,.94,tr);p.my=mix(.03,-.05,tr)}
 else{p.ab=.5;p.ce=-.1}
 for(const b of[1.9,4.6,7.2,10.2,14.5,19.3,21.4,22.5])if(t>b&&t<b+.16)p.ab*=.05;
 return p}
function camara(t){let p,l,f=32;
 const v=k=>k;
 if(t<C.s2){const k=t/2.7;p=[mix(.25,.1,k),mix(2.2,2.15,k),mix(10.2,8.9,k)];l=[0,2.5,0]}
 else if(t<C.s3){const k=sm(t,2.7,5.3);p=[mix(-.6,-.2,k),2.7,mix(12.6,13.6,k)];l=[.1,2.85,0]}
 else if(t<C.s4){const k=(t-5.3)/2.5;p=[mix(.75,.95,k),2.5,mix(10.8,9.8,k)];l=[.55,2.75,0]}
 else if(t<C.s5){const k=sm(t,7.8,10.9);p=[mix(.6,-.35,k),mix(2.3,2.7,k),mix(11.2,13,k)];l=[0,mix(2.8,3.0,k),0]}
 else if(t<C.s6){const k=sm(t,10.9,14.9);p=[mix(-.7,-.2,k),mix(2.7,3.5,k),mix(11.6,11,k)];l=[0,2.8,0]}
 else if(t<C.s7){const k=sm(t,14.9,20.3);p=[mix(.1,.35,k),2.6,mix(12.4,13.4,k)-sm(t,18.6,20)*2.6];l=[mix(.45,.1,sm(t,18.6,20)),2.75,0]}
 else{const k=(t-20.3)/2.7;p=[0,2.2,mix(10.2,9.2,k)];l=[0,2.6,0]}
 let sh=0;for(const h of[13.0,15.0,18.05])if(t>h)sh+=.09*Math.exp(-(t-h)*9);
 cam.position.set(p[0]+Math.sin(t*61)*sh,p[1]+Math.cos(t*53)*sh,p[2]);cam.lookAt(...l);cam.updateProjectionMatrix()}
const M=new T.Matrix4(),Q=new T.Quaternion(),V=new T.Vector3(),E=new T.Vector3();
function escena(t){
 const p=pose(t),h=habla(t),resp=Math.sin(t*2.4)*.008;
 bot.position.set(0,p.y,.15);bot.rotation.y=p.gy+Math.sin(t*1.1)*.02;bot.rotation.z=p.tilt+Math.sin(t*1.7)*.008;cuerpo.scale.set(2-p.sq-resp,p.sq+resp+h*.012,2-p.sq-resp);
 ojos.forEach((o,i)=>{const a0=cl(p.ab-(i==1?p.asi*.2:0),0,1.2);const ab=a0>1?a0:a0<.06?0:Math.pow(a0,.42);o.pu.position.set(p.mx+(i?-.02:.02),p.my,0);const gr=1+.12*cl(ab-1,0,1)*5;o.b.scale.set(gr,gr,.6);o.b.material.emissive.set('#fff6da');o.b.material.emissiveIntensity=sm(t,19.75,20.1)*.75;
  o.up.rotation.x=mix(1.45,-.55,cl(ab));o.dn.rotation.x=mix(-.25,.45,cl(ab));o.up.visible=ab<1.05;o.dn.visible=ab<1.05;
  o.ce.rotation.z=Math.PI/2+o.s*(p.ce)*-1;o.ce.position.y=.47+cl(p.ce)*.2+(i==0?p.asi*.16:0)-(.75-Math.min(ab,.75))*.1+(ab>1?.1:0)});
 const feliz=t>15.3&&t<18.1&&h<.05;boca.visible=h>.05||feliz;leng.visible=boca.visible;raya.visible=!boca.visible;boca.scale.set(feliz?1.25:mix(1.15,.8,h),feliz?.8:.25+h*.95,.35);leng.position.y=-.43-(feliz?.05:h*.07);leng.scale.set(1,.5,.5);boca.position.y=-.4;
 brazos.forEach((b,i)=>{b.h.rotation.z=b.s*p.br[i];b.c.rotation.z=b.s*p.co[i];b.h.rotation.x=-.18});
 // tapa que salta
 const k=t>12.95&&t<C.s6?(t<14.45?Math.sin(cl((t-12.95)/1.5)*Math.PI):0):0;tapa.position.y=2.5+k*1.25;tapa.rotation.z=k*.35;tapa.rotation.y=(t>12.95&&t<14.45)?(t-12.95)*4:0;lleno.visible=t>12.9&&t<C.s6;
 // marta
 let my=9;if(t>=C.s2&&t<C.s3)my=mix(7.4,3.0,back(t,3.7,1.1));else if(t>=C.s3&&t<C.s4)my=2.75+Math.sin(t*2.2)*.05;else if(t>=C.s4&&t<C.s6)my=2.9+Math.sin(t*1.8)*.06;else if(t>=C.s7)my=2.7;
 else if(t>=C.s6&&t<C.s7)my=mix(2.9,7.5,sm(t,15,15.4));
 marta.position.set(t<C.s2?9:t<C.s4?1.6:1.85,my,.75);marta.rotation.z=Math.sin(t*2.1)*.07;marta.rotation.y=t<C.s4?-.35:0;const sal=t>6.0&&t<7.6;patas.forEach(q=>{q.l.rotation.z=q.z+Math.sin(t*5+q.i)*.05+(sal&&q.s==1&&q.i==0?.5+Math.sin(t*17)*.35:0)});
 // mano
 let mx=0,mY=-9,mz=5;fideos.position.set(2.0,1.35,-.35);fideos.rotation.y=-.14;
 if(t>15.9&&t<C.s7){const a=sm(t,15.9,16.7),b=sm(t,17.05,17.6),c=sm(t,17.95,18.6);mx=mix(mix(.9,.15,a),2.0,b);mY=mix(mix(-3.2,1.45,a),1.55,b);mz=mix(mix(5.5,2.6,a),.62,b);mz=mix(mz,7.5,c);mY=mix(mY,-1.8,c);mx=mix(mx,2.6,c);
  if(c>0)fideos.position.set(mx,mY-.2,mz-.97)}
 mano.position.set(mx,mY,mz);mano.rotation.set(-.85,0,-.05+Math.sin(t*3)*.02);
 // luces
 const ab=sm(t,14.95,15.3)*(1-sm(t,19.75,20.1)),osc=sm(t,19.75,20.1);
 puerta.intensity=ab*105;key.intensity=mix(125,22,osc);hemi.intensity=mix(.55+ab*.5,.13,osc);rim.intensity=mix(8,7,osc);
 for(let i=0;i<N;i++){const m=mo[i];V.set(m[0]+Math.sin(t*.3+m[3])*.3,(m[1]+t*.05)%6,m[2]);M.makeTranslation(V.x,V.y,V.z);mot.setMatrixAt(i,M)}mot.instanceMatrix.needsUpdate=true;
 const q=t-12.95;for(let i=0;i<NP;i++){const n=nu[i];let s=0;if(q>0&&q<1.7){s=n[3]*Math.sin(cl(q/1.6)*Math.PI)*1.3;V.set(Math.cos(n[0])*n[1]*(1-Math.exp(-q*3)),2.75+n[2]*(1-Math.exp(-q*3.5))-q*q*.5,.15+Math.sin(n[0])*n[1]*.7*(1-Math.exp(-q*3)))}M.compose(V,Q,E.set(s,s,s));nub.setMatrixAt(i,M)}nub.instanceMatrix.needsUpdate=true;
 camara(t);R.render(S,cam)}
// ---------- CAPA 2D
const img=async u=>{const i=new Image();i.src=u;await i.decode();return i};
const [i1,i2,i3]=await Promise.all(['a/creatina_gold_300g.png','a/creatina_star_300g.png','a/ena_crea_neutra.png'].map(img));
function marca(t){g.textAlign='left';g.textBaseline='alphabetic';g.fillStyle=LIMA;g.fillRect(72,120,52,52);g.fillStyle='#0b0b0c';g.fillRect(84,154,28,7);g.fillStyle='#fff';g.font='44px AB';g.fillText('BASE',138,151);g.fillStyle=LIMA;g.font='13px M8';g.letterSpacing='3px';g.fillText('SUPLEMENTOS',140,171);g.letterSpacing='0px';
 g.textAlign='right';g.fillStyle='rgba(255,255,255,.8)';g.font='24px M8';g.fillText('@basesuplementos.ar',1008,155);
 g.textAlign='center';g.fillStyle='rgba(255,255,255,.72)';g.font='19px M8';g.fillText('SUPLEMENTA DIETAS INSUFICIENTES. CONSULTE A SU MÉDICO Y/O FARMACÉUTICO.',540,214)}
function frase(f,t){g.textBaseline='middle';let tam=112;g.font=`${tam}px M9`;const lim=f.l.map(l=>l.join(' ').replace(/\*/g,''));while(Math.max(...lim.map(x=>g.measureText(x).width))>900){tam-=3;g.font=`${tam}px M9`}
 const al=tam*1.2,y0=f.l.length==1?400:345;let n=0;f.l.forEach((l,r)=>{const esp=g.measureText(' ').width;const an=lim[r];let x=540-g.measureText(an).width/2;let on=false;const y=y0+r*al;
  l.forEach((w,j)=>{let lm=on;if(w.startsWith('*')){lm=true;on=true}const fin=/\*[.,»!?]*$/.test(w)&&(w.length>1);const s=w.replace(/\*/g,'');const a=g.measureText(s).width,k=back(t,f.t+n*.11,.24);if(fin&&(w.match(/\*/g).length==2||!w.startsWith('*')))on=false;
   if(k>0){g.save();g.translate(x+a/2,y);g.scale(k,k);g.textAlign='center';g.shadowColor='rgba(0,0,0,.75)';g.shadowBlur=26;g.shadowOffsetY=6;g.fillStyle=lm?LIMA:'#fff';g.fillText(s,0,0);g.shadowBlur=0;g.shadowOffsetY=0;g.restore()}x+=a+esp;n++})});
 if(f.fu&&t>f.t+.8){g.textAlign='center';g.font='26px M8';g.fillStyle='rgba(255,255,255,.8)';g.fillText(f.fu,540,y0+2*al-10)}}
function cierre(t){const u=t-C.s8;g.fillStyle='#0b0b0c';g.fillRect(0,0,W,H);let q=g.createRadialGradient(540,1150,50,540,1150,900);q.addColorStop(0,'rgba(198,244,50,.20)');q.addColorStop(1,'rgba(198,244,50,0)');g.fillStyle=q;g.fillRect(0,0,W,H);
 const L=[['MANDÁSELO AL QUE','#fff',84,.0],['LA TIENE JUNTANDO','#fff',84,.12]];g.textAlign='center';g.textBaseline='middle';L.forEach((l,i)=>{const k=back(u,l[3],.3);g.save();g.translate(540,360+i*104);g.scale(k,k);g.fillStyle=l[1];g.font=`${l[2]}px M9`;g.fillText(l[0],0,0);g.restore()});
 {const k=back(u,.28,.35);g.save();g.translate(540,590);g.rotate(-.035);g.scale(k,k);g.font='136px M9';const a=g.measureText('TIERRA').width;g.fillStyle=LIMA;g.fillRect(-a/2-34,-84,a+68,168);g.fillStyle='#0b0b0c';g.fillText('TIERRA',0,6);g.restore()}
 [[i1,'GOLD 300 G','$22.900'],[i2,'STAR 300 G','$23.800'],[i3,'ENA 300 G','$26.900']].forEach((d,i)=>{const k=back(u,.55+i*.12,.4),w=300,h=500,x=60+i*330,y=800+(1-k)*700+Math.sin(t*2+i)*5;const z=g.createLinearGradient(0,y,0,y+h);z.addColorStop(0,'#3b3b41');z.addColorStop(1,'#1c1c20');g.fillStyle=z;g.fillRect(x,y,w,h);
  const e=Math.min(238/d[0].width,330/d[0].height);g.drawImage(d[0],x+w/2-d[0].width*e/2,y+26+(330-d[0].height*e)/2,d[0].width*e,d[0].height*e);g.fillStyle='#fff';g.font='30px M9';g.fillText(d[1],x+w/2,y+396);g.fillStyle=LIMA;g.font='50px AB';g.fillText(d[2],x+w/2,y+450)});
 if(u>.9){g.fillStyle='rgba(255,255,255,.75)';g.font='25px M8';g.fillText('Precio por transferencia o efectivo',540,1342)}
 {const k=back(u,1.05,.35)*(1+.02*Math.sin(t*9));g.save();g.translate(540,1450);g.scale(k,k);g.fillStyle=LIMA;g.fillRect(-400,-66,800,132);g.fillStyle='#0b0b0c';g.font='58px M9';g.fillText('LINK EN LA BIO',0,4);g.restore()}
 if(u>1.3){g.fillStyle='#fff';g.font='32px M8';g.fillText('WhatsApp 11 2178-9431 · solo mensajes',540,1572)}}
window.cuadro=t=>{if(t<C.s8){escena(t);g.drawImage(R.domElement,0,0);let q=g.createLinearGradient(0,0,0,760);q.addColorStop(0,'rgba(0,0,0,.78)');q.addColorStop(.55,'rgba(0,0,0,.42)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,W,760);
  if(t>C.s7-.02&&0){}for(const f of FRASES)if(t>=f.t&&t<f.f)frase(f,t);if(t<.0){}}
 else cierre(t);marca(t)};
window.listo=true;
