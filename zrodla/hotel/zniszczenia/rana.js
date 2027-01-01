// Wyrwy w bryle: ujemna wartość = tu już nic nie ma. Ten sam wzór w shaderze (RANA_GLSL) i w JS (rana). Układ hotelu: x w prawo, y w górę, z w głąb.
// RU: x = wysokość wyrwy w narożniku (m), y = do jakiej wysokości pękła skorupa wind, z = głębokość wyrwy, w = szerokość pęknięcia
const RANA_GLSL=`uniform vec4 RU; float tri(float x){ return abs(fract(x)-.5)*4.-1.; }
float rana(vec3 p){ float d=99.;
 if(RU.x>0.&&p.x>2.&&p.y<60.){ float h=(p.y-4.)/RU.x, pi=floor(p.y/3.6), R=RU.z*(h<.15?mix(.62,1.,clamp(h/.15,0.,1.)):mix(1.,.30,clamp((h-.15)/.85,0.,1.)))+.75*tri(pi*.37+.1);
  float a=(25.2-p.x)*.86+max(p.z,-.6)*.62-R; a+=.60*tri(p.y*.139+p.x*.083)+.42*tri(p.x*.197-p.z*.131+pi*.31)+.24*tri(p.z*.283+p.y*.331); d=max(a,max(4.-p.y,p.y-4.-RU.x)+.5*tri(p.x*.21+p.z*.17)); }
 if(RU.y>0.&&p.x<-.15&&p.z>20.){ float k=RU.w*(1.-.80*clamp((p.y-RU.y*.45)/(RU.y*.55),0.,1.))*(.86+.14*tri(p.y*.021+.3)); vec2 c=vec2(-4.25,23.1+.80*tri(p.y*.027)+.55*tri(p.y*.071+.2)); float q=(p.z-c.y)*(p.z>c.y?.72:1.25), b=length(vec2((p.x-c.x)*.62,q))-k+.34*tri(p.y*.19+(p.z>c.y?.37:0.))+.17*tri(p.y*.53+p.z*.4)+.08*tri(p.y*1.3); d=min(d,max(b,max(2.5-p.y,p.y-RU.y))); }
 return d; }`;
const RUJ=[0,0,0,0], tri=x=>Math.abs(x-Math.floor(x)-.5)*4-1, og=(x,a,b)=>Math.min(b,Math.max(a,x));
const rana=(x,y,z)=>{ const [W,T,G]=RUJ; if(!(W>0)||x<=2||y>=60) return 99; const h=(y-4)/W, pi=Math.floor(y/3.6), R=G*(h<.15?.62+.38*og(h/.15,0,1):1-.70*og((h-.15)/.85,0,1))+.75*tri(pi*.37+.1); let a=(25.2-x)*.86+Math.max(z,-.6)*.62-R; a+=.60*tri(y*.139+x*.083)+.42*tri(x*.197-z*.131+pi*.31)+.24*tri(z*.283+y*.331); return Math.max(a,Math.max(4-y,y-4-W)+.5*tri(x*.21+z*.17)); };
