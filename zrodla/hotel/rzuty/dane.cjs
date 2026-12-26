// składa rzuty: ściany po zmianach, meble, chodniki; sprawdza kolizje i dojścia -> dane.json
const fs=require('fs'),D=__dirname+'/../bl/hotel/plan/';const T=new Function(fs.readFileSync(D+'hotel.js','utf8')+';return HOTEL')();
let b=fs.readFileSync(D+'wyp/B.js','utf8');b=b.slice(0,b.indexOf('return {KATALOG,UKLAD}; })();'))+fs.readFileSync(__dirname+'/nowe.js','utf8')+fs.readFileSync(__dirname+'/trzy.js','utf8')+fs.readFileSync(__dirname+'/reszta.js','utf8')+';return {KATALOG,NOWE}; })();';const B=new Function(b+';return WYPB')(),K=B.KATALOG;
const PO=T.POLA,d=(a,w=1.01,k='d')=>[a,a+w,0,2.28,k],eq=(a,b)=>Math.abs(a-b)<.02;
const S=(o,c,a,b,t,h=[])=>({o,c,a,b,t,h});
const zmien=(n,typ)=>{ let W=T.pietro(n).map(w=>({o:w.o,c:w.c,a:w.a,b:w.b,t:w.t,h:w.h.map(h=>h.slice(0,5)),e:w.e}));
 const usun=f=>{W=W.filter(w=>w.e||!f(w))}, lin=(o,c,f=()=>1)=>W.filter(w=>w.o===o&&eq(w.c,c)&&f(w)), D=(a,s,w=1.01)=>{const q=d(a,w);q[5]=s;return q};
 if('ABCV'.includes(typ)){ usun(w=>w.o==='x'&&w.a>17&&(eq(w.c,PO[3])||eq(w.c,PO[5])));
  // łazienki w połączonych polach: szersze, między nimi przedpokój
  for(const [f,g,c] of [[PO[3],1.285,1.285],[PO[5],1.285,.62]]){ for(const w of W){ if(w.a<17||w.o!=='x'||w.b>20.2) continue; if(eq(w.c,f-1.285)) w.c=f-.82; else if(eq(w.c,f+1.285)) w.c=f+c; }
   for(const w of W) if(w.o==='z'&&eq(w.c,20.1)){ if(eq(w.b,f-1.285)) w.b=f-.82; if(eq(w.a,f+1.285)) w.a=f+c; } }
  for(const w of W){ if(w.o==='z'&&eq(w.c,20.1)&&w.a>8.7) w.h=[]; if(w.o==='z'&&eq(w.c,17.8)){ w.h=w.h.filter(h=>h[0]>8.7&&!(h[0]>PO[2]&&h[0]<PO[6]-.1)); w.h.push(D(6.97,1)); for(const i of [3,5]) w.h.push(d(PO[i]-.6)); }
   if(w.o==='x'&&w.a>17&&w.b<20.2&&w.c>8.8){ const i=Math.floor((w.c-PO[0])/3.075); w.h=[d([0,1,6,7].includes(i)?18.8:19.05,.95)]; } }
  // narożny
  usun(w=>w.c>3&&w.c<5.6&&w.o==='x'&&w.a>17&&w.b<20.2||w.o==='z'&&eq(w.c,20.1)&&w.b<6||w.o==='z'&&eq(w.c,21.6));
  W.push(S('z',21.5,.3,3.7,.15),S('x',4.5,17.9,20.3,.1),S('x',6.65,17.9,20.3,.1,[D(18.6,-1,.95)]),S('z',20.3,4.45,6.7,.1)); }
 if(typ==='A'||typ==='B'){ // apartamenty rodzinne bez ścianki; front i lewa strona od nowa, każde drzwi prosto z korytarza
  usun(w=>w.o==='x'&&eq(w.c,5.6)&&w.a>7); usun(w=>w.o==='x'&&w.b<=8.05&&w.c<12.7||w.o==='z'&&w.c<5.3&&w.b<12.7);
  W.push(S('x',4.95,.4,5.2,.12),S('x',7.1,.4,5.2,.12),S('z',5.2,4.89,12.6,.15,[D(5.5,-1,.95)]),S('x',12.6,typ==='A'?.4:5.2,7.2,.2,typ==='A'?[D(3.95,-1,.95),D(5.7,-1)]:[D(5.7,-1)]));
  if(typ==='A') W.push(S('x',9.06,.4,5.2,.12,[D(3.95,-1,.95)])); }
 if(typ==='B'){ usun(w=>w.o==='z'&&eq(w.c,9.77)||w.o==='x'&&(eq(w.c,14.4)||eq(w.c,18.6))&&w.b<10||w.o==='z'&&eq(w.c,6.6)&&w.a>14);
  W.push(S('z',5.2,12.6,18.6,.15,[d(15.13,.95)]),S('x',14.2,5.2,9.87,.2,[D(5.65,1)]),S('z',9.77,14.1,22.6,.2,[D(20.1,-1)]),S('x',18.6,.4,9.67,.15,[D(2.1,1,.95)]),S('z',5.2,18.6,22.5,.15),S('z',7.1,14.3,18.55,.12,[D(14.95,1,.95)])); }
 if(typ==='C'||typ==='V'){ usun(w=>w.o==='x'&&eq(w.c,9)&&w.b<16); for(const w of lin('z',7.2)) w.h=typ==='C'?[D(1.2,-1),D(7.9,-1),D(10.95,-1)]:[D(6.1,-1),D(1.2,-1)];
  if(typ==='C') W.push(S('x',9.5,.4,7.2,.14)); W.push(S('x',9,7.2,15.8,.15,[[11.7,13.3,0,2.6,'p']]),S('x',10.5,9.9,13.4,.1,[D(11.6,1,.95)]),S('z',9.9,10.5,12.5,.1),S('z',13.4,10.5,12.5,.1)); }
 if('ACV'.includes(typ)){ for(const w of W) if(w.o==='x'&&eq(w.c,17.4)&&w.b<10) w.c=17.8; for(const w of W) if(w.o==='z'&&eq(w.c,10)&&w.a>14) w.h=[D(16.17,-1),D(18.57,-1)]; }
 if(typ==='S') W.push(S('z',20.95,8.79,12.52,.12),S('x',12.46,20.95,24.8,.12,[D(21.5,1,.9)]));
 return W; };
// wersja 3: [od, do, 0, 2.28, rodzaj, strona skrzydła, zawias]; q = szerokie przejście bez skrzydła
const zmien3=t=>{ let W=zmien(t==='T'?6.5:7,t==='T'?'A':'B'); const D=(a,b,st,kk)=>[a,b,0,2.28,'d',st,kk],Q=(a,b)=>[a,b,0,2.5,'q'],bez=f=>{W=W.filter(w=>w.e||!f(w))};
 if(t==='T'){ for(const w of W){ if(w.o==='z'&&eq(w.c,17.8)) w.h=w.h.map(h=>eq(h[0],17.325)||eq(h[0],6.97)?D(h[0],h[1],1,1):h); if(w.o==='x'&&w.a>17&&eq(w.c,17.105)) w.h=[D(19.05,20,-1,-1)]; }
  bez(w=>w.o==='x'&&w.a>17&&eq(w.c,19.21)||w.o==='z'&&eq(w.c,20.1)&&eq(w.a,19.21)||w.o==='x'&&w.a>17&&w.c<7&&w.b<21||w.o==='z'&&(eq(w.c,20.3)||eq(w.c,21.5)));
  W.push(S('x',4.5,17.9,20.85,.1),S('x',6.65,17.9,20.85,.1),S('z',20.75,4.45,6.7,.1,[D(4.66,5.61,-1,1)]),S('z',21.5,.3,2.9,.15)); }
 else { bez(w=>w.o==='z'&&(eq(w.c,5.2)&&w.a>12&&w.a<13||eq(w.c,7.1))||w.o==='x'&&(eq(w.c,18.6)||eq(w.c,14.2))&&w.b<10);
  W.push(S('z',5.2,12.6,18.6,.15,[Q(15.6,16.7)]),S('x',14.2,5.2,9.87,.2,[D(5.95,6.96,1,-1)]),S('z',7.1,14.3,16.78,.12,[D(15.42,16.37,1,1)]),S('x',16.72,7.1,9.67,.12),S('x',18.6,.4,9.67,.15,[Q(2.6,4.6)]),S('x',10.9,2.35,5.2,.12)); }
 return W; };
// wersja 4: ściany całych pięter
const zmien4=(n,t)=>{ const D=(a,b,st,kk)=>[a,b,0,2.28,'d',st,kk],Q=(a,b)=>[a,b,0,2.5,'q']; let W=t==='B'?zmien3('U'):zmien(n,t); const bez=f=>{W=W.filter(w=>w.e||!f(w))},ust=(o,c,h,f=()=>1)=>{ const L=W.filter(w=>!w.e&&w.o===o&&eq(w.c,c)&&f(w)); if(!L.length) console.log('nie ma ściany',t,o,c); L.forEach(w=>w.h=h); };
 // drzwi do przedsionka schodów i windy towarowej w osi chodnika (x = 16,8)
 ust('x',31.6,[[16.295,17.305,0,2.28,'d']]);
 // prawa strona i narożny
 bez(w=>w.o==='x'&&w.a>17&&(eq(w.c,19.21)||eq(w.c,24.695)||w.c<7)||w.o==='z'&&(eq(w.c,20.1)&&(eq(w.a,19.21)||eq(w.a,24.695))||eq(w.c,20.3)||eq(w.c,21.5)));
 W.push(S('x',4.5,17.9,20.85,.1),S('x',6.65,17.9,20.85,.1),S('z',20.75,4.45,6.7,.1,[D(4.66,5.61,-1,1)]),S('z',21.5,.3,2.9,.15));
 for(const w of W) if(!w.e&&w.o==='z'&&eq(w.c,17.8)) w.h=w.h.map(h=>D(h[0],h[1],1,[11.93,30.38].some(q=>Math.abs(q-h[0])<.05)?-1:1));
 for(const [i,st] of [[0,-1],[1,1],[6,-1],[7,1]]){ const c=PO[i]+(st<0?1.785:1.29); ust('x',c,[D(18.8,19.75,st,-1)],w=>w.a>17); } for(const c of [17.105,23.255]) ust('x',c,[D(19.05,20,-1,-1)],w=>w.a>17);
 if('AB'.includes(t)){ bez(w=>w.o==='z'&&(eq(w.c,11.2)||eq(w.c,9.5)||eq(w.c,12.95))&&w.b<12.7||w.o==='x'&&eq(w.c,9.2)&&w.a>7); ust('x',12.6,[D(9.94,10.95,-1,-1),D(11.45,12.46,-1,1)],w=>w.a>7);
  W.push(S('z',11.2,.3,12.5,.15),S('x',9.2,7.3,9.55,.1),S('z',9.5,9.2,12.5,.1,[D(9.6,10.55,-1,1)]),S('x',10,12.9,15.7,.1),S('z',12.95,10,12.5,.1,[D(10.2,11.15,1,1)]));
  bez(w=>w.o==='x'&&w.b<=7.3&&w.c<12.7||w.o==='z'&&eq(w.c,5.2)&&w.a<12); const A=t==='A';
  W.push(S('x',A?4.95:5.25,A?.4:1.5,5.2,.12),S('x',7.1,.4,5.2,.12,A?[D(1.45,2.4,-1,-1)]:[]),S('z',A?2.79:1.55,A?4.95:5.25,7.1,.1),S('z',5.2,A?4.89:5.19,12.6,.15,[A?D(5.12,6.07,-1,1):D(5.4,6.35,-1,1)]),S('x',12.6,A?.4:5.2,7.2,.2,A?[D(.75,1.76,-1,1),D(5.7,6.71,-1,-1)]:[D(5.7,6.71,-1,-1)])); }
 if(t!=='B'){ ust('z',10,[D(16.17,17.18,-1,1),D(18.57,19.58,-1,1)],w=>w.a>14); ust('x',15.95,[D(7.65,8.6,-1,1)]); ust('x',20.4,[D(7.6,8.55,1,1)]); }
 if('CV'.includes(t)){ bez(w=>w.o==='x'&&w.b<16&&[5.4,9.5,9,10.5].some(c=>eq(w.c,c))||w.o==='z'&&[3.7,9.9,13.4].some(c=>eq(w.c,c))&&w.b<13); ust('z',7.2,[Q(1.3,3.8),D(7.72,8.67,-1,-1),D(9.15,10.1,-1,1)]); ust('z',15.8,[D(10.57,11.58,-1,1)],w=>w.a===9); ust('x',12.6,[t==='C'?D(8.0,9.01,-1,1):D(8.45,9.46,-1,-1)],w=>w.a>7); const m=t==='C'?10.65:9.55;
  W.push(S('x',4.85,.4,7.2,.1),S('x',8.95,.4,7.2,.14),S('x',7.6,7.2,15.8,.15,[Q(11.2,13.8)]),S('x',10.4,7.2,13.4,.1,[D(11.4,12.35,1,-1)]),S('z',m,10.4,12.5,.1),S('z',13.35,10.4,12.5,.1)); }
 return W; };
const luk=(w,g)=>{ const m=(w.a+w.b)/2,h=(w.b-w.a)/2-g,L=[]; for(let i=0;i<=24;i++){ const t=Math.PI*i/24,c=Math.cos(t),s=Math.sin(t); L.push([m-h*Math.sign(c)*Math.abs(c)**.8,-(3.3-g)*s**.8]); } return L; };
const WYK={bok:luk({a:8.1,b:18.7},.22).map(([a,b])=>[b,a]),front:luk({a:7.8,b:17.2},.22)};
// wykładzina: pola [x0,z0,x1,z1] i wzór drogi: odcinki od wind i schodów wzdłuż korytarzy + węzły na skrzyżowaniach
const POLE=t=>[[.4,22.7,10.8,29.7],[10.7,22.7,17.7,26.8],[14.5,26.7,17.7,31.55],[15.9,'CV'.includes(t)?6.8:.3,17.7,22.8],[t==='B'?5.28:.4,12.7,17.7,14.1],[9.87,14.0,11.7,22.8]];
const DROGA=t=>{ const C='CV'.includes(t),x0=t==='B'?6.15:t==='A'?.95:2.1,z=C?26.3:24.25,K=[['z',16.8,13.95,z-.55],['z',16.8,z+.55,31.6],['z',16.8,C?6.95:.95,12.85],['x',13.4,x0,10.25],['x',13.4,11.35,16.25],['z',10.8,13.95,z-.55]],l=[[10.8,z],[12.6,z],[16.8,z],[16.8,13.4],[10.8,13.4]];
 const S=C?[['x',28.15,.42,1.35],['z',1.9,26.85,27.6],['x',z,2.45,10.25]]:[['x',z,.42,10.25],['z',12.6,z+.55,26.78]]; if(C) l.push([1.9,28.15],[1.9,z]);
 return {pola:POLE(t),p:[...S,['x',z,11.35,12.05],['x',z,13.15,16.25],...K],l}; };
const CH=Object.fromEntries([...'ABCV'].map(t=>[t,DROGA(t)]));
const F={A:[6.5,'A'],B:[7,'B'],C:[13,'C'],V:[16,'V'],S:[19,'S'],M:[26,'M']},O={};
for(const f in F) O[f]={W:'ABCV'.includes(f)?zmien4(...F[f]):zmien(...F[f]),M:B.NOWE[f],win:'CV'.includes(f)?28.15:24.25,wyk:f==='B'?'bok':'CV'.includes(f)?'front':null,ch:CH[f]||null};
for(const t of ['T','U']) O[t]={W:zmien4(t==='T'?6.5:7,t==='T'?'A':'B'),M:B.NOWE[t],win:24.25,wyk:t==='U'?'bok':null,ch:CH[t==='T'?'A':'B']};
// ---- kontrola
const R=[]; const bad=[...new Set(Object.values(O).flatMap(o=>o.M.map(m=>m.id)))].filter(i=>!K[i]); if(bad.length) console.log('BRAK W KATALOGU',bad);
const rog=m=>{ const k=K[m.id],a=m.obr*Math.PI/180,c=Math.cos(a),s=Math.sin(a); return [[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>{ const u=i*k.w/2,v=j*k.d/2; return [m.x+u*c+v*s,m.z-u*s+v*c]; }); };
const sat=(A,B)=>{ let m=9; for(const P of [A,B]) for(let i=0;i<4;i++){ const a=P[i],b=P[(i+1)%4],n=[b[1]-a[1],a[0]-b[0]],l=Math.hypot(...n); const q=X=>X.map(p=>(p[0]*n[0]+p[1]*n[1])/l),u=q(A),v=q(B); m=Math.min(m,Math.min(Math.max(...u),Math.max(...v))-Math.max(Math.min(...u),Math.min(...v))); } return m; };
const prost=(x0,z0,x1,z1)=>[[x0,z0],[x1,z0],[x1,z1],[x0,z1]];
const pusto=['n_lawa','n_barierka'];
for(const f in O){ if(f==='P') continue; const o=O[f],zle=[]; const M=o.M.filter(m=>!K[m.id].plaski&&!K[m.id].wisi&&m.y<.3), sc=[]; for(const w of o.W){ let u=w.a; const add=(a,b)=>b-a>.01&&sc.push(w.o==='x'?prost(a,w.c-w.t/2,b,w.c+w.t/2):prost(w.c-w.t/2,a,w.c+w.t/2,b)); for(const h of w.h.filter(h=>h[2]<.05).sort((a,b)=>a[0]-b[0])){ add(u,h[0]); u=h[1]; } add(u,w.b); }
 for(let i=0;i<M.length;i++){ const a=rog(M[i]); for(let j=i+1;j<M.length;j++){ if(pusto.includes(M[i].id)||pusto.includes(M[j].id)) continue; if(Math.abs(M[i].x-M[j].x)+Math.abs(M[i].z-M[j].z)>5) continue; const e=sat(a,rog(M[j])); if(e>.02&&!(K[M[i].id].wsuw||K[M[j].id].wsuw)) zle.push(['kolizja',M[i].id,M[j].id,e.toFixed(2),M[i].x,M[i].z]); }
  for(const s of sc){ const e=sat(a,s); if(e>.02) zle.push(['w ścianie',M[i].id,e.toFixed(2),M[i].x,M[i].z]); }
  for(const w of o.W) for(const h of w.h.filter(h=>h[4]==='d')){ const r=w.o==='x'?prost(h[0],w.c-.75,h[1],w.c+.75):prost(w.c-.75,h[0],w.c+.75,h[1]); const e=sat(a,r); if(e>.08&&!K[M[i].id].wsuw){ if(w.e) continue; zle.push(['przed drzwiami',M[i].id,e.toFixed(2),M[i].x,M[i].z]); } } }
 // dojścia: krąg o promieniu .38, start w korytarzu
 const g=.05,x0=-3.4,z0=-3.4,NX=580,NZ=750,occ=new Uint8Array(NX*NZ),kwa=(P,r)=>{ const xs=P.map(p=>p[0]),zs=P.map(p=>p[1]); for(let j=Math.floor((Math.min(...zs)-r-z0)/g);j<=(Math.max(...zs)+r-z0)/g;j++) for(let i=Math.floor((Math.min(...xs)-r-x0)/g);i<=(Math.max(...xs)+r-x0)/g;i++){ if(i<0||j<0||i>=NX||j>=NZ) continue; const x=x0+i*g,z=z0+j*g; let wn=true,dm=9; for(let q=0;q<4;q++){ const a=P[q],b=P[(q+1)%4],dx=b[0]-a[0],dz=b[1]-a[1],L=dx*dx+dz*dz; if(dx*(z-a[1])-dz*(x-a[0])<0) wn=false; const t=Math.max(0,Math.min(1,((x-a[0])*dx+(z-a[1])*dz)/L)); dm=Math.min(dm,Math.hypot(x-a[0]-t*dx,z-a[1]-t*dz)); } if(wn||dm<r) occ[j*NX+i]=1; } };
 const cw=P=>{ let s=0; P.forEach((p,i)=>{const q=P[(i+1)%4];s+=p[0]*q[1]-q[0]*p[1];}); return s<0?P.slice().reverse():P; };
 for(const s of sc) kwa(cw(s),.38); for(const m of M) if(!K[m.id].wsuw&&m.id!=='n_lawa'&&m.id!=='n_barierka') kwa(cw(rog(m)),.37);
 if(o.wyk){ const L=WYK[o.wyk]; for(let i=1;i<L.length;i++){ for(let t=0;t<1;t+=.1){ const x=L[i-1][0]+(L[i][0]-L[i-1][0])*t,z=L[i-1][1]+(L[i][1]-L[i-1][1])*t; kwa(prost(x-.02,z-.02,x+.02,z+.02),.38); } } }
 const st={T:[16.8,27],U:[16.8,27],A:[16.8,27],B:[16.8,27],C:[16.8,27],V:[16.8,27],S:[16.8,11.5],M:[6.2,8]}[f],V=new Uint8Array(NX*NZ),q=[Math.round((st[1]-z0)/g)*NX+Math.round((st[0]-x0)/g)]; if(occ[q[0]]) console.log('start zajęty',f); V[q[0]]=1; while(q.length){ const p=q.pop(),i=p%NX,j=(p-i)/NX; for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){ const x=i+a,y=j+b,r=y*NX+x; if(x<0||y<0||x>=NX||y>=NZ||occ[r]||V[r]) continue; V[r]=1; q.push(r); } }
 for(const m of M){ if(/nocny|stolik|kwiat|lampa_st/.test(m.id)) continue; const P=rog(m); let ok=false; const xs=P.map(p=>p[0]),zs=P.map(p=>p[1]),r=K[m.id].wsuw?1:.62; for(let x=Math.min(...xs)-r;x<=Math.max(...xs)+r&&!ok;x+=g) for(let z=Math.min(...zs)-r;z<=Math.max(...zs)+r;z+=g){ const p=Math.round((z-z0)/g)*NX+Math.round((x-x0)/g); if(V[p]){ ok=true; break; } } if(!ok) zle.push(['brak dojścia',m.id,m.x,m.z]); }
 const TV=o.M.filter(m=>m.id==='b_tv'); for(const m of o.M){ if(!/^b_(lozko|pietrowe|sofa)/.test(m.id)||'TUSM'.includes(f)||m.x>17.8&&m.z<8.7||f==='B'&&m.x<5.2&&m.z>7.1||'CV'.includes(f)&&m.z<12.6) continue; /* przyjęte pokoje i osobne sypialnie apartamentów */  const a=m.obr*Math.PI/180,fx=-Math.sin(a),fz=-Math.cos(a); let n=180; for(const t of TV){ const x=t.x-m.x+fx*.7,z=t.z-m.z+fz*.7,r=Math.hypot(x,z); if(r>6) continue; if(o.W.some(w=>{ const c=w.o==='x'?[m.z,t.z,m.x,t.x]:[m.x,t.x,m.z,t.z]; if((c[0]-w.c)*(c[1]-w.c)>=0) return false; const q=c[2]+(c[3]-c[2])*(w.c-c[0])/(c[1]-c[0]); return q>w.a&&q<w.b&&!w.h.some(h=>q>h[0]&&q<h[1]); })) continue; n=Math.min(n,Math.acos((x*fx+z*fz)/r)*180/Math.PI); } if(n>52&&!(m.x<10&&m.z>22.6)) zle.push(['telewizor bokiem',m.id,n.toFixed(0),m.x,m.z]); }
 if('TUABCV'.includes(f)){ // zasady wersji 3: miejsce przed meblem, łuki drzwi, odstępy, jeden telewizor na pokój
  const moje=q=>'ABCV'.includes(f)?q.x>17.8||q.z<12.6||q.x<9.95&&q.z>14.2&&q.z<22.55:f==='T'?q.x>17.8&&(q.z<8.65||q.z>14.9&&q.z<20.95):q.z>7.1&&q.z<22.6&&q.x<10&&!(q.x>5.2&&q.z<14.2);
  const N=o.M.filter(m=>moje(m)&&!K[m.id].plaski),S3=N.filter(m=>!K[m.id].wisi&&m.y<.3); const PRZED={b_szafa:.9,b_komoda:.55,b_wc:.6,b_umywalka:.7,b_wanna:.25,b_regal:.8,b_sofa2:.4,b_sofa3:.4,b_prysznic:.5};
  const przed=(m,d)=>{ const k=K[m.id],a=m.obr*Math.PI/180,c=Math.cos(a),s=Math.sin(a); return [[-1,0],[1,0],[1,1],[-1,1]].map(([i,j])=>{ const u=i*(k.w/2-.02),v=-k.d/2-.01-j*d; return [m.x+u*c+v*s,m.z-u*s+v*c]; }); };
  for(const m of S3){ const d=PRZED[m.id]; if(d){ const r=przed(m,d); for(const q of S3) if(q!==m&&!(/sofa/.test(m.id)&&q.id==='stolik'&&0)){ const e=sat(r,rog(q)); if(e>.02) zle.push(['ciasno przed',m.id,q.id,e.toFixed(2),m.x,m.z]); } for(const s of sc){ const e=sat(r,s); if(e>.02) zle.push(['ciasno przed',m.id,'ściana',e.toFixed(2),m.x,m.z]); } } }
  for(let i=0;i<S3.length;i++) for(let j=i+1;j<S3.length;j++){ const a=S3[i],b=S3[j]; if(/nocny|krzeslo|konsola/.test(a.id+b.id)) continue; const e=-sat(rog(a),rog(b)); if(e<.12) zle.push(['za blisko siebie',a.id,b.id,e.toFixed(2),a.x,a.z]); }
  const luki=[]; for(const w of o.W) for(const h of w.h) if(h[4]==='d'&&h[6]){ const Lh=h[1]-h[0],hi=h[6]>0?h[0]:h[1],P=[[0,0]]; for(let i=0;i<=8;i++){ const t=i*Math.PI/16; P.push([Math.cos(t)*Lh*h[6],Math.sin(t)*Lh*h[5]]); } const R2=P.map(([a,b])=>w.o==='x'?[hi+a,w.c+b]:[w.c+b,hi+a]); luki.push(R2); for(const m of N) if(m.y<2){ let e=9; const A=rog(m); e=sat(A,R2); for(let i=1;i<R2.length;i++){} if(e>0) zle.push(['drzwi zahaczają',m.id,e.toFixed(2),m.x,m.z]); } }
  for(let i=0;i<luki.length;i++) for(let j=i+1;j<luki.length;j++) if(sat(luki[i],luki[j])>.02) zle.push(['drzwi o drzwi',i,j,0]);
  // wieszak o krok od drzwi na korytarz, toaleta nie na wprost drzwi łazienki, szafka przy każdym łóżku
  const wej='ABCV'.includes(f)?[...o.W.filter(w=>w.o==='z'&&(eq(w.c,17.8)||eq(w.c,10)||eq(w.c,15.8)&&w.a===9)).flatMap(w=>w.h.map(h=>[w.c,(h[0]+h[1])/2])),...o.W.filter(w=>w.o==='x'&&(eq(w.c,12.6)||eq(w.c,14.2)&&w.b<10)).flatMap(w=>w.h.map(h=>[(h[0]+h[1])/2,w.c]))]:f==='T'?[[17.8,17.83],[17.8,7.475]]:[[6.455,14.2]]; for(const m of N.filter(m=>m.id==='b_wieszak')){ const r=Math.min(...wej.map(e=>Math.hypot(e[0]-m.x,e[1]-m.z))); if(r>1.6) zle.push(['wieszak daleko od drzwi',r.toFixed(2),m.x,m.z]); }
  for(const w of o.W) for(const h of w.h.filter(h=>h[4]==='d'&&h[6])) for(const m of N.filter(m=>m.id==='b_wc')){ const [u,v]=w.o==='x'?[m.x,m.z]:[m.z,m.x],g=(v-w.c)*h[5]; if(g>0&&g<2.1&&u>h[0]+.25&&u<h[1]-.25&&g>1.2) zle.push(['toaleta na wprost drzwi',m.x,m.z]); }
  for(const m of N.filter(m=>/lozko/.test(m.id))){ if(!N.some(q=>q.id==='b_nocny'&&Math.hypot(q.x-m.x,q.z-m.z)<1.5)) zle.push(['łóżko bez szafki',m.x,m.z]); }
  const t=N.filter(m=>m.id==='b_tv').map(m=>[m.x,m.z,m.obr]); console.log('  telewizory',JSON.stringify(t)); }
 if(f==='S'||f==='M') for(let i=zle.length;i--;) { const z=zle[i],Z=z[z.length-1]; if(f==='S'&&Z>14.8) zle.splice(i,1); }
 console.log(f,O[f].M.length,'uwag',zle.length); zle.forEach(z=>console.log('  ',z.join(' '))); }
fs.writeFileSync(__dirname+'/dane.json',JSON.stringify({O,WYK,K}));
