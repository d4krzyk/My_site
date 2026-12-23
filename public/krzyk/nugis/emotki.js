// Twarze drugiego stylu: zwykła (oczy i ledwo widoczne usta), mruganie, wzrok na zegarek; emotki na chwilę, z symbolem obok głowy.
function EMOTKI(m,RUCH){ const BIEL='#F4F1E6', CY='#35D6E6', tex=(n,rys)=>{ const c=document.createElement('canvas'); c.width=c.height=64; const g=c.getContext('2d'); g.lineCap='square'; g.lineJoin='miter'; rys(g); const t=new THREE.CanvasTexture(c); t.magFilter=THREE.NearestFilter; return t; };
 const kr=(g,L,w,k)=>{ g.strokeStyle=k; g.lineWidth=w; for(const l of L){ g.beginPath(); l.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p)); g.stroke(); } };
 const ZET=[[[16,16],[48,16],[16,48],[48,48]]], ZYLA=[[[8,26],[24,24],[26,8]],[[38,8],[40,24],[56,26]],[[56,40],[40,40],[38,56]],[[26,56],[24,40],[8,38]]], BL=[[[32,6],[32,24]],[[32,40],[32,58]],[[6,32],[24,32]],[[40,32],[58,32]]], WY=[[[32,8],[32,38]],[[32,53],[32,55]]], KR=[[[14,32],[15,32]],[[32,32],[33,32]],[[50,32],[51,32]]];
 const T={3:tex(0,g=>{ kr(g,WY,14,'#22303F'); kr(g,WY,8,CY); }),4:tex(0,g=>kr(g,ZYLA,7,'#B3142A')),5:tex(0,g=>kr(g,BL,5,CY)),6:tex(0,g=>{ kr(g,ZET,15,BIEL); kr(g,ZET,8,'#22303F'); }),7:tex(0,g=>{ kr(g,KR,14,BIEL); kr(g,KR,8,'#22303F'); })};
 const S=[0,1,2].map(()=>{ const s=new THREE.Sprite(new THREE.SpriteMaterial({transparent:true,depthTest:false})); s.visible=false; s.renderOrder=9; m.add(s); return s; });
 // [miejsce względem głowy, wielkość] kolejnych symboli
 const UK={3:[[.27,.34,.05,.17]],4:[[.17,.30,.13,.15]],5:[[.30,.20,.05,.11],[-.30,.30,.05,.09],[.24,.36,.05,.07]],6:[[.22,.26,.08,.07],[.30,.36,.08,.10],[.40,.48,.08,.14]],7:[[.17,.36,.08,.16]]}, CZAS={3:1.8,4:2.4,5:2.6,6:4.2,7:3};
 let e=0,t=0,mr=2.5,cz=0; const M=[], v=new THREE.Vector3();
 return {graj(x){ e=x; t=0; },stan:()=>e,ustaw(x,tt){ e=x; t=tt; },krok(dt,ta,k,p,RM){ cz+=dt; if(e){ t+=dt; if(t>CZAS[e]) e=0; } mr-=dt; if(mr<-.13) mr=2.2+3.1*Math.abs(Math.sin(cz*7.3));
  const c=ta%RUCH.ZC-RUCH.ZO, zeg=k<.3&&c>2.1&&c<5.6; m.twarz(e||(zeg?(c>5.1?7:2):mr<0&&!RM?1:0));
  RUCH.macierze(p,M); v.set(0,1.56+.085,.0).applyMatrix4(M[4]); const tt=RM?1:Math.floor(t*12)/12;                              // symbole skokami 12 kl./s
  S.forEach((s,i)=>{ const u=e&&UK[e][i], od=e===6?i*.45:i*.12; s.visible=!!u&&tt>=od; if(!s.visible) return; const w=Math.min(1,(tt-od)/.17), q=u[3]*(.4+.6*w)*(1+(w>=1&&e===4?.10*Math.sin(tt*14):0)); if(s.material.map!==T[e]){ s.material.map=T[e]; s.material.needsUpdate=true; } s.position.set(v.x+u[0],v.y+u[1]-.12+(e===6?.018*Math.sin(tt*2.4+i):0),v.z+u[2]); s.scale.set(q,q,1); s.material.rotation=e===6?.22*Math.sin(tt*1.8+i):e===5?.12*i:0; }); }}; }

// Zachowanie bez sterowania: po minucie stania nuda, po dwóch zasypia na stojąco; grzywka czasem w chodzie, najczęściej tuż po biegu; na leżaku śmiech.
// Złość (4) i zdziwienie (3) są na wydarzenia: EM.graj(4), gdy Nugis coś zabierze; EM.graj(3), gdy miejsce się odmieni.
function ZACHOWANIE(m,EM,RUCH,RM){ const E=(x,y,z)=>new THREE.Quaternion().setFromEuler(new THREE.Euler(x/57.296,y/57.296,z/57.296)); let bez=0, po=0, tg=-1, los=2.5, plan=-1, sen=0, prz=0, zab=2.6, byl='stoi';
 return {get bez(){ return bez; },get tg(){ return tg; },grzywka(){ tg=0; },obudz(){ bez=0; if(EM.stan()===6||EM.stan()===7) EM.graj(0); },przewin(s){ bez+=s; },
  // stan: stoi, idzie, biegnie, zabawa (leżak, woda), inne; zwraca pozę z dołożonym ruchem głowy
  krok(dt,stan,p){ const b0=bez; if(stan!=='stoi'){ if(bez>0) this.obudz(); bez=0; } else { bez+=dt; if(b0<60&&bez>=60) EM.graj(7); if(bez>=120&&!EM.stan()&&(prz-=dt)<=0){ EM.graj(6); prz=1.6; } }
   if(stan==='biegnie') po=14; else po=Math.max(0,po-dt); if(byl==='biegnie'&&stan!=='biegnie'&&Math.random()<.85) plan=.5+Math.random()*.7; byl=stan;
   if(stan==='zabawa'){ if((zab-=dt)<0){ zab=18+Math.random()*16; EM.graj(5); } } else zab=2.6;
   if((los-=dt)<0){ los=2.5; const sz={idzie:po>0?.34:.09,biegnie:.05,stoi:po>0?.25:.05,zabawa:.05,inne:0}[stan]||0, c=bez%RUCH.ZC-RUCH.ZO; if(bez<115&&!(c>1.2&&c<6.2)&&Math.random()<sz) plan=0; } if(plan>=0&&stan!=='inne'&&(plan-=dt)<0&&tg<0) tg=0;
   if(tg>=0){ tg+=dt; if(!RM) p=RUCH.grzywka(p,tg); if(tg>RUCH.GRZ+.3) tg=-1; }
   sen+=((bez>=120?1:0)-sen)*Math.min(1,dt*(bez>=120?1.1:7)); if(sen>.01){ const o=RM?0:Math.sin(bez*2*Math.PI/4.4), q=p.q.slice(); q[2]=q[2].clone().multiply(E(3*sen,0,0)); q[3]=q[3].clone().multiply(E(9*sen,0,0)); q[4]=q[4].clone().multiply(E((19+2.5*o)*sen,0,3*sen)); q[5]=q[5].clone().multiply(E((21+2*o)*sen,0,3*sen)); p={...p,q}; } return p; },
  oczy(){ if(sen>.45) m.twarz(6); }}; }
