// składa rzuty: ściany po zmianach, meble, chodniki; sprawdza kolizje i dojścia -> dane.json
const fs=require('fs'),D=__dirname+'/../bl/hotel/plan/';const T=new Function(fs.readFileSync(D+'hotel.js','utf8')+';return HOTEL')();
let b=fs.readFileSync(D+'wyp/B.js','utf8');b=b.slice(0,b.indexOf('return {KATALOG,UKLAD}; })();'))+fs.readFileSync(__dirname+'/nowe.js','utf8')+';return {KATALOG,NOWE}; })();';const B=new Function(b+';return WYPB')(),K=B.KATALOG;
const PO=T.POLA,d=(a,w=1.01,k='d')=>[a,a+w,0,2.28,k],eq=(a,b)=>Math.abs(a-b)<.02;
const S=(o,c,a,b,t,h=[])=>({o,c,a,b,t,h});
const zmien=(n,typ)=>{ let W=T.pietro(n).map(w=>({o:w.o,c:w.c,a:w.a,b:w.b,t:w.t,h:w.h.map(h=>h.slice(0,5)),e:w.e}));
 const usun=f=>{W=W.filter(w=>!f(w))};
 if('ABCV'.includes(typ)){ usun(w=>w.o==='x'&&w.a>17&&(eq(w.c,PO[3])||eq(w.c,PO[5])));
  for(const w of W){ if(w.o==='z'&&eq(w.c,20.1)&&w.a>8.7) w.h=[]; if(w.o==='z'&&eq(w.c,17.8)){ w.h=w.h.filter(h=>!(h[0]>PO[2]&&h[0]<PO[6]-.1)); for(const i of [3,5]) w.h.push(d(PO[i]-.505)); }
   if(w.o==='x'&&w.a>17&&w.b<20.2&&w.c>8.8){ const i=Math.floor((w.c-PO[0])/3.075); w.h=[d([0,1,6,7].includes(i)?18.8:19.05,.95)]; } } }
 if(typ==='B'){ for(const w of W){ if(w.o==='x'&&eq(w.c,14.4)) w.h=[]; if(w.o==='z'&&eq(w.c,9.77)){ w.h.push(d(16.3),d(20)); } if(w.o==='z'&&eq(w.c,6.6)&&w.a>18.6) w.h=[]; } W.push(S('x',14.4,-2.95,.4,.12)); }
 if(typ==='C'){ W.push(S('z',12.5,-3.02,12.5,.15),S('z',14.35,9.1,12.5,.1,[d(11.35,.95)])); for(const w of W){ if(w.o==='x'&&eq(w.c,12.6)&&w.a>7) w.h.push(d(9.3)); if(w.o==='x'&&eq(w.c,9)&&w.a>7) w.h.push(d(14.6)); } }
 if(typ==='S') W.push(S('z',20.95,8.79,12.52,.12,[d(11.2,.9)]),S('x',12.46,20.95,24.8,.12));
 return W; };
const luk=(w,g)=>{ const m=(w.a+w.b)/2,h=(w.b-w.a)/2-g,L=[]; for(let i=0;i<=24;i++){ const t=Math.PI*i/24,c=Math.cos(t),s=Math.sin(t); L.push([m-h*Math.sign(c)*Math.abs(c)**.8,-(3.3-g)*s**.8]); } return L; };
const WYK={bok:luk({a:8.1,b:18.7},.22).map(([a,b])=>[b,a]),front:luk({a:7.8,b:17.2},.22)};
// chodniki korytarzy (o: oś, c: środek, a–b, f: frędzle na początku/końcu) i płytki na złączach
const CH={ A:{p:[['z',16.815,1.9,12.85,1,0],['z',16.815,13.95,30.9,0,1],['x',13.4,.9,10.25,1,0],['x',13.4,11.35,16.265,0,0],['z',10.8,13.95,22.1,0,1],['z',6.175,3.6,11.9,1,1]],l:[[16.815,13.4],[10.8,13.4]]},
 B:{p:[['z',16.815,1.9,12.85,1,0],['z',16.815,13.95,30.9,0,1],['x',13.4,11.35,16.265,0,0],['z',10.8,13.95,22.1,0,1]],l:[[16.815,13.4],[10.8,13.4]]},
 C:{p:[['z',16.815,7.3,12.85,1,0],['z',16.815,13.95,30.9,0,1],['x',13.4,.9,10.25,1,0],['x',13.4,11.35,16.265,0,0],['z',10.8,13.95,22.1,0,1]],l:[[16.815,13.4],[10.8,13.4]]} }; CH.V=CH.C;
const F={A:[6.5,'A'],B:[7,'B'],C:[13,'C'],V:[16,'V'],S:[19,'S'],M:[26,'M']},O={};
for(const f in F) O[f]={W:zmien(...F[f]),M:B.NOWE[f],wyk:f==='B'?'bok':'CV'.includes(f)?'front':null,ch:CH[f]||null};
O.P={W:zmien(16,'V'),M:B.NOWE.P,wyk:'front'};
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
 const st={A:[16.8,27],B:[16.8,27],C:[16.8,27],V:[16.8,27],S:[16.8,11.5],M:[6.2,8]}[f],V=new Uint8Array(NX*NZ),q=[Math.round((st[1]-z0)/g)*NX+Math.round((st[0]-x0)/g)]; if(occ[q[0]]) console.log('start zajęty',f); V[q[0]]=1; while(q.length){ const p=q.pop(),i=p%NX,j=(p-i)/NX; for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){ const x=i+a,y=j+b,r=y*NX+x; if(x<0||y<0||x>=NX||y>=NZ||occ[r]||V[r]) continue; V[r]=1; q.push(r); } }
 for(const m of M){ if(/nocny|stolik_m|kwiat/.test(m.id)) continue; const P=rog(m); let ok=false; const xs=P.map(p=>p[0]),zs=P.map(p=>p[1]),r=K[m.id].wsuw?1:.62; for(let x=Math.min(...xs)-r;x<=Math.max(...xs)+r&&!ok;x+=g) for(let z=Math.min(...zs)-r;z<=Math.max(...zs)+r;z+=g){ const p=Math.round((z-z0)/g)*NX+Math.round((x-x0)/g); if(V[p]){ ok=true; break; } } if(!ok) zle.push(['brak dojścia',m.id,m.x,m.z]); }
 if(f==='S'||f==='M') for(let i=zle.length;i--;) { const z=zle[i],Z=z[z.length-1]; if(f==='S'&&Z>14.8) zle.splice(i,1); }
 console.log(f,O[f].M.length,'uwag',zle.length); zle.forEach(z=>console.log('  ',z.join(' '))); }
fs.writeFileSync(__dirname+'/dane.json',JSON.stringify({O,WYK,K}));
