// Wyrwy w bryle: ujemna wartość = tu już nic nie ma. Ten sam wzór w shaderze (RANA_GLSL) i w JS (rana). Układ hotelu: x w prawo, y w górę, z w głąb.
// RU: x = wysokość wyrwy w narożniku (m), y = do jakiej wysokości pękła skorupa wind, z = głębokość wyrwy, w = szerokość pęknięcia
// RV: 1 = minęło 50 lat: zapadnięty lewy róg dachu, oderwany dół wykusza, kawałki pasa i odpadłe płyty ścian
// PLYTY: odpadłe płyty: [płaszczyzna 'f' front | 'l' lewy bok | 'p' prawy bok, środek wzdłuż ściany, środek w górę, połowa szerokości, połowa wysokości]
const PLYTY=[['l',8.05,37.75,1.75,1.75],['l',15.7,52.2,1.9,1.7],['f',19.8,44.95,1.9,1.72],['f',5.4,55.75,1.95,1.75],['p',6.9,41.3,2.1,1.75],['p',26.3,62.9,1.9,1.75]];
const PASY=[['l',6.9,2.9],['f',22.0,2.0]];      // brakujące kawałki pasa (y 66–68,4): ściana, środek, połowa długości
const RANA_GLSL=`uniform vec4 RU; uniform float RV; float tri(float x){ return abs(fract(x)-.5)*4.-1.; }
float zab(float u,float v){ return .5*tri(u*.31+v*.23)+.3*tri(u*.57-v*.49+.3)+.2*tri(u*.93+v*.83); }
float rana(vec3 p){ float d=99.;
 if(RU.x>0.&&p.x>2.&&p.y<60.){ float h=(p.y-4.)/RU.x, pi=floor(p.y/3.6), R=RU.z*(h<.15?mix(.62,1.,clamp(h/.15,0.,1.)):mix(1.,.30,clamp((h-.15)/.85,0.,1.)))+.75*tri(pi*.37+.1);
  float a=(25.2-p.x)*.86+max(p.z,-.6)*.62-R; a+=.60*tri(p.y*.139+p.x*.083)+.42*tri(p.x*.197-p.z*.131+pi*.31)+.24*tri(p.z*.283+p.y*.331); d=max(a,max(4.-p.y,p.y-4.-RU.x)+.5*tri(p.x*.21+p.z*.17)); }
 if(RU.y>0.&&p.x<-.15&&p.z>20.){ float k=RU.w*(1.-.80*clamp((p.y-RU.y*.45)/(RU.y*.55),0.,1.))*(.86+.14*tri(p.y*.021+.3)); vec2 c=vec2(-4.25,23.1+.80*tri(p.y*.027)+.55*tri(p.y*.071+.2)); float q=(p.z-c.y)*(p.z>c.y?.72:1.25), b=length(vec2((p.x-c.x)*.62,q))-k+.34*tri(p.y*.19+(p.z>c.y?.37:0.))+.17*tri(p.y*.53+p.z*.4)+.08*tri(p.y*1.3); d=min(d,max(b,max(2.5-p.y,p.y-RU.y))); }
 if(RV>.5){
  if(p.y>88.&&p.x<20.&&p.z<20.){ float pi=floor(p.y/3.6), R=mix(2.8,10.8,clamp((p.y-91.)/29.,0.,1.1))+.9*tri(pi*.41+.2), a=max(p.x,-1.3)*.80+max(p.z,-1.6)*.66-R+.65*tri(p.y*.131+p.x*.09)+.45*tri(p.x*.19-p.z*.14+pi*.27)+.25*tri(p.z*.29+p.y*.33); d=min(d,max(a,91.-p.y+.7*zab(p.x,p.z))); }
  if(p.z<.42){ float a=max(abs(p.x-15.0+(p.y-71.)*.22)-4.2,abs(p.y-70.9)-5.0)+.95*zab(p.x,p.y); d=min(d,a); }
${PASY.map(([s,c,h])=>s==='l'?`  if(p.x<-.02&&p.y>65.8&&p.y<68.6)d=min(d,abs(p.z-${c.toFixed(2)})-${h.toFixed(2)}+.45*zab(p.z*2.,p.y*2.));`:`  if(p.z<-.02&&p.y>65.8&&p.y<68.6)d=min(d,abs(p.x-${c.toFixed(2)})-${h.toFixed(2)}+.45*zab(p.x*2.,p.y*2.));`).join('\n')}
${PLYTY.map(([s,c,y,a,b])=>{ const u=s==='f'?'p.x':'p.z', w=s==='f'?'p.z<.46':s==='l'?'p.x<.46':'p.x>24.74'; return `  if(${w}&&p.y<66.)d=min(d,max(abs(${u}-${c.toFixed(2)})-${a.toFixed(2)},abs(p.y-${y.toFixed(2)})-${b.toFixed(2)})+.85*zab(${u}*.95,p.y*.95)+.12*zab(${u}*2.3,p.y*2.1));`; }).join('\n')}
 }
 return d; }`;
const RUJ=[0,0,0,0]; let RVJ=0; const tri=x=>Math.abs(x-Math.floor(x)-.5)*4-1, og=(x,a,b)=>Math.min(b,Math.max(a,x)), zab=(u,v)=>.5*tri(u*.31+v*.23)+.3*tri(u*.57-v*.49+.3)+.2*tri(u*.93+v*.83);
const rana=(x,y,z)=>{ const [W,T,G,K]=RUJ, mx=Math.max, ab=Math.abs; let d=99;
 if(W>0&&x>2&&y<60){ const h=(y-4)/W, pi=Math.floor(y/3.6), R=G*(h<.15?.62+.38*og(h/.15,0,1):1-.70*og((h-.15)/.85,0,1))+.75*tri(pi*.37+.1); let a=(25.2-x)*.86+mx(z,-.6)*.62-R; a+=.60*tri(y*.139+x*.083)+.42*tri(x*.197-z*.131+pi*.31)+.24*tri(z*.283+y*.331); d=mx(a,mx(4-y,y-4-W)+.5*tri(x*.21+z*.17)); }
 if(T>0&&x<-.15&&z>20){ const k=K*(1-.80*og((y-T*.45)/(T*.55),0,1))*(.86+.14*tri(y*.021+.3)), cz=23.1+.80*tri(y*.027)+.55*tri(y*.071+.2), q=(z-cz)*(z>cz?.72:1.25), b=Math.hypot((x+4.25)*.62,q)-k+.34*tri(y*.19+(z>cz?.37:0))+.17*tri(y*.53+z*.4)+.08*tri(y*1.3); d=Math.min(d,mx(b,mx(2.5-y,y-T))); }
 if(RVJ){ if(y>88&&x<20&&z<20){ const pi=Math.floor(y/3.6), R=2.8+8.0*og((y-91)/29,0,1.1)+.9*tri(pi*.41+.2), a=mx(x,-1.3)*.80+mx(z,-1.6)*.66-R+.65*tri(y*.131+x*.09)+.45*tri(x*.19-z*.14+pi*.27)+.25*tri(z*.29+y*.33); d=Math.min(d,mx(a,91-y+.7*zab(x,z))); }
  if(z<.42) d=Math.min(d,mx(ab(x-15.0+(y-71)*.22)-4.2,ab(y-70.9)-5.0)+.95*zab(x,y));
  if(y>65.8&&y<68.6) for(const [s,c,h] of PASY){ const u=s==='l'?z:x; if(s==='l'?x<-.02:z<-.02) d=Math.min(d,ab(u-c)-h+.45*zab(u*2,y*2)); }
  if(y<66) for(const [s,c,yy,a,b] of PLYTY){ const u=s==='f'?x:z; if(s==='f'?z<.46:s==='l'?x<.46:x>24.74) d=Math.min(d,mx(ab(u-c)-a,ab(y-yy)-b)+.85*zab(u*.95,y*.95)+.12*zab(u*2.3,y*2.1)); } }
 return d; };
