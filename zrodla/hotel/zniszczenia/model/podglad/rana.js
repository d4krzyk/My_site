// Gdzie ściany już nie ma: wielokąty z pękania płyt (wyrwy.json). rana() < 0: wyrwa; dodatnia: odległość od jej brzegu. Układ hotelu: x w prawo, y w górę, z w głąb.
const RANA_GLSL='uniform vec4 RU; uniform float RV; float tri(float x){ return abs(fract(x)-.5)*4.-1.; } float zab(float u,float v){ return .5*tri(u*.31+v*.23)+.3*tri(u*.57-v*.49+.3)+.2*tri(u*.93+v*.83); } float rana(vec3 p){ return 99.; }';
let WYRWY=null; const og=(x,a,b)=>Math.min(b,Math.max(a,x));
const odl=(L,x,y)=>{ let w=false,d=1e9; for(const R of L||[]) for(let i=0,j=R.length-1;i<R.length;j=i++){ const [a,b]=R[i],[c,e]=R[j]; if(b>y!==e>y&&x<(c-a)*(y-b)/(e-b)+a) w=!w; const u=c-a,v=e-b,t=og(((x-a)*u+(y-b)*v)/(u*u+v*v),0,1),q=Math.hypot(x-a-u*t,y-b-v*t); if(q<d) d=q; } return w?-d:d; };
const rana=(x,y,z)=>{ const W=WYRWY; if(!W) return 99; let d=99; const m=q=>{ if(q<d) d=q; };
 if(x<-.15&&z>22){ m(odl(W.sz0,.1-x,y)); m(odl(W.sz1,(z-22.6)*1.414,y)); if(x<-4.2) m(odl(W.sz2,z-23.3,y)); return d; }
 if(z<-.15&&x>7.8&&x<17.2&&y>65.5&&y<98) return Math.max(Math.abs(x-15+(y-71)*.22)-4.3,Math.abs(y-70.9)-5.1);
 if(y>65.7&&y<68.7&&(x<-.2||z<-.2)) return x<-.2?odl(W.pl,z,y):odl(W.pf,x,y);
 if(z<.6) m(odl(W.fr,x,y)); if(x<.6) m(odl(W.le,z,y)); if(x>24.6) m(odl(W.pr,z,y));
 if(x>.12&&x<25.1&&z>.12){ const p=Math.round((y+.1)/3.6), L=W.s[(p<15?'G':'R')+p]; if(L) m(odl(L,x,z)); } return d; };
