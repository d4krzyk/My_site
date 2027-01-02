// Każde drzwi i każdy kierunek: node przejscia.cjs i/n. Trzy sposoby: strzałki prosto, strzałki na skos, klik w podłogę tuż za progiem; chód i bieg.
// Mierzy, czy skrzydło nie wchodzi w ciało, czy się w ogóle otwiera i czy postać trafia do następnego miejsca.
const{chromium}=require('playwright'),serw=require('./serw.cjs');(async()=>{const[I,N]=process.argv[2].split('/').map(Number),[s,U]=await serw(),b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader']}),p=await b.newPage({viewport:{width:240,height:220}}),E=[];p.on('pageerror',e=>E.push(e.message));await p.goto(U);await p.waitForFunction(()=>document.documentElement.dataset.gotowe==='1',0,{timeout:60000});await p.evaluate(()=>__hotel.recznie());
const L=(await p.evaluate(()=>Object.values(__hotel.miejsca).filter(m=>!/^winda/.test(m.id)).flatMap(m=>m.w.map((e,i)=>[m.id,i])))).filter((_,i)=>i%N===I);let ile=0,zle=0;
for(const[id,i]of L)for(const sp of['prosto','skos','klik','bieg']){const w=await p.evaluate(async([id,i,sp])=>{const h=__hotel;await h.wejdz(id,null,1);const e=h.M.w[i];if(/^winda/.test(e.do))return null;const KY=(t,k,sh)=>h.okno.dispatchEvent?0:0;
 const bg=sp==='bieg';let r=bg?2.2:1.25,x,z;if(e.id)[x,z]=[(e.id==='gora'?11.72:13.48)-12.5,-28];else for(;;r-=.15){[x,z]=h.granica(e.X-e.nx*r,e.Z-e.nz*r,1);if(r<.6||Math.abs((x-e.X)*-e.nz+(z-e.Z)*e.nx)<.3)break}if(!e.id&&Math.hypot(x-e.X,z-e.Z)>2.4)[x,z]=h.granica(e.X-e.nx*.6,e.Z-e.nz*.6,1);h.staw(x,z,Math.atan2(e.nx,e.nz));h.krok(1/30,12);
 const kl=[],dx=e.id?0:e.nx,dz=e.id?-1:e.nz;let wci=[];const daj=L=>{for(const k of wci)if(!L.includes(k))dispatchEvent(new KeyboardEvent('keyup',{key:k,code:k,shiftKey:bg,bubbles:true}));for(const k of L)if(!wci.includes(k))document.getElementById('c').dispatchEvent(new KeyboardEvent('keydown',{key:k,code:k,shiftKey:bg,bubbles:true}));wci=L};
 const kie=(a,c)=>{const o=[];if(a>.35)o.push('ArrowRight');if(a<-.35)o.push('ArrowLeft');if(c>.35)o.push('ArrowDown');if(c<-.35)o.push('ArrowUp');return o};
 if(!document.activeElement||document.activeElement.id!=='c')document.getElementById('c').focus();
 let n=0,wn=0,otw=0;const sk=()=>(h.SKR[id]||[]).filter(k=>k.e===e);let poza=0;
 if(sp==='klik')h.G.idz(...h.granica(e.X+e.nx*.02,e.Z+e.nz*.02,1),false);
 while(n++<600&&h.M.id===id&&!h.ladow){ if(sp!=='klik'){ const lp=(h.P.x-e.X)*-e.nz+(h.P.z-e.Z)*e.nx; let a=dx,c=dz; if(e.id&&-h.P.z>31.45){a=e.id==='gora'?1:-1;c=0} else if(sp==='skos'&&!e.id&&Math.abs(lp)>.05){ a+=-e.nz*-Math.sign(lp)*.7; c+=e.nx*-Math.sign(lp)*.7; } daj(kie(a,c)); }
  h.krok(1/60); h.spr(); if(h.M.id!==id||h.ladow)break; const l=(h.P.x-e.X)*e.nx+(h.P.z-e.Z)*e.nz, q=(h.P.x-e.X)*-e.nz+(h.P.z-e.Z)*e.nx;
  for(const k of sk()){ otw=Math.max(otw,k.o); // odległość środka ciała od skrzydła
   const hx=k.pv.position.x,hz=k.pv.position.z, v=new THREE.Vector3(); k.pv.updateWorldMatrix(true,true); const bx=new THREE.Box3(); let ax=k.s, dl=k.dl||e.sz/ (sk().length>1?2:1); const kat=k.pv.rotation.y, tx=-e.nz*-k.s,tz=e.nx*-k.s, cc=Math.cos(kat), ss=Math.sin(kat), ux=tx*cc+tz*ss, uz=-tx*ss+tz*cc; const t=Math.min(dl,Math.max(0,(h.P.x-hx)*ux+(h.P.z-hz)*uz)), d=Math.hypot(h.P.x-hx-ux*t,h.P.z-hz-uz*t); if(Math.abs(q)<e.sz/2+.1&&Math.abs(l)<1&&d<.24)wn=Math.max(wn,.24-d); }
  if(sp==='klik'&&!h.P.tr.length&&h.P.v<.02&&n>60)break;
  if(h.ladow)await new Promise(r=>setTimeout(r,15)); }
 daj([]);for(let t=0;h.ladow&&t<200;t++)await new Promise(r=>setTimeout(r,15));
 return{id,do:e.do+(e.id||''),sp,n,wn:+wn.toFixed(2),otw:+otw.toFixed(2),ma:sk().length,tu:h.M.id,cel:e.do,l:+((h.P.x-e.X)*e.nx+(h.P.z-e.Z)*e.nz).toFixed(2),poz:[+(h.P.x+12.5).toFixed(2),+(-h.P.z).toFixed(2)]}},[id,i,sp]);if(!w)continue;ile++;const z=(w.tu!==w.cel&&sp!=='klik')||w.wn>.05||(w.ma&&w.tu===w.cel&&w.otw<(w.ma>1?.75:.9));if(z){zle++;console.log(JSON.stringify(w))}}
console.log(ile,'przejść',zle,'złych; błędy',E.join('|'));await b.close();s.close()})();
