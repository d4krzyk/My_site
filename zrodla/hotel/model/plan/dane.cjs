// zrzuca plan (po poprawkach) do ../plan.json: prawdziwe numery pięter 0–33, y prawdziwe
const fs=require('fs'); const T=new Function(fs.readFileSync(__dirname+'/hotel.js','utf8')+';return HOTEL')();
const P={}; for(let p=-1;p<34;p++){ const k=T.naKod(p), s=T.strop(k); P[p]={kod:k,typ:T.typ(k),sciany:T.pietro(k).map(w=>({o:w.o,c:w.c,a:w.a,b:w.b,t:w.t,v1:w.v1,h:w.h,e:w.e?1:0,win:w.win?1:0,sko:w.sko?1:0})),strop:s.o,otw:s.d.filter(q=>q.k!=='b').map(q=>q.p)}; }
const dy=21.6, y=P=>P.map(q=>[q[0],q[1]+dy]); const TRO=[20,21,22,24].flatMap(n=>T.TRO(n)).map(y);
fs.writeFileSync(__dirname+'/../plan.json',JSON.stringify({pietra:P,TRO,TYL:T.TYL.map(y),WSZ:T.WSZ.map(y),ZX:T.ZX,ZEB:T.ZEB,BAS:T.BAS,PIL:T.PIL,OKK:T.OKK,dach:T.dach}));

// meble jako prostokąty (do ustawiania skrzydeł drzwi) i trasy
let w='';for(const l of 'ABCD')w+=fs.readFileSync(__dirname+'/wyp/'+l+'.js','utf8')+'\n;';const C=new Function(w+';return [WYPA,WYPB,WYPC,WYPD]')();const K=Object.assign({},...C.map(c=>c.KATALOG));const R_=new Function(fs.readFileSync(__dirname+'/trasy.js','utf8')+';return TRASY')();
const M={},TR={};for(let p=-1;p<34;p++){const k=T.naKod(p);M[p]=C.flatMap(c=>c.UKLAD[k]||[]).filter(m=>K[m.id]&&!K[m.id].plaski&&(m.y||0)<2).map(m=>[m.x,m.z,K[m.id].w,K[m.id].d,m.obr||0,m.id]);TR[p]=(R_[k]||[]).map(([s,g])=>[s.match(/[\d.-]+ [\d.-]+/g).map(q=>q.split(' ').map(Number)),g]);}
fs.writeFileSync(__dirname+'/../meble.json',JSON.stringify({meble:M,trasy:TR}));
