// kolizje na parterze i pierwszym piętrze: pilastry i meble z otworami, meble ze ścianami i ze sobą
const T=new Function(require('fs').readFileSync('hotel.js','utf8')+';return HOTEL')();let z=0;
for(const n of [-1,0,1,2,3,4,5,6,6.4,6.5,...Array(21).keys()].map((v,i)=>i<10?v:v+7).filter((v,i,a)=>a.indexOf(v)===i&&v<28)){const P=T.pietro(n),M=T.meb(n);
 const F=[];for(const w of P)for(const q of w.h){if(q[1]-q[0]>3)continue;const g=q[2]===0?.7:.3;if((q[4]==='p'&&q[2]>0)||q[4]==='b')continue;F.push([w,q,g])}
 for(const m of M){for(const [w,q,g] of F){const dol=(m[6]||0),gor=dol+m[4];if(q[2]>0&&gor<=q[2]+.02)continue;if(q[2]>0&&w.v1<9&&!w.e)continue;
   const [a,b,c,d]=w.o==='x'?[m[0],m[1],m[2],m[3]]:[m[2],m[3],m[0],m[1]];if(Math.min(b,q[1]-.05)-Math.max(a,q[0]+.05)>0&&c<w.c+w.t/2+g&&d>w.c-w.t/2-g&&dol<2){if(q[2]===0){console.log('mebel w przejściu',n,m.join(),'|',w.o+w.c,q.join());z++}else{console.log('mebel w oknie',n,m.join(),w.o+w.c,q.join());z++}}}
  for(const w of P){const [a,b,c,d]=w.o==='x'?[m[0],m[1],m[2],m[3]]:[m[2],m[3],m[0],m[1]];const wz=Math.min(d,w.c+w.t/2)-Math.max(c,w.c-w.t/2),wl=Math.min(b,w.b)-Math.max(a,w.a);if(wz>.12&&wl>.1&&!w.h.some(q=>q[2]>0&&a>=q[0]-.05&&b<=q[1]+.05&&(m[6]||0)>=q[2]-.1)){console.log('mebel w ścianie',n,m.join(),w.o+w.c);z++}}}
 if(n===0)for(const s of T.PIL)for(const w of P)if(w.o==='z'&&(w.c===7.2||w.c===17.8))for(const q of w.h)if(s<q[1]+.1&&s+.52>q[0]-.1){console.log('pilaster w otworze',s,w.c,q.join());z++}}
console.log('kolizje',z);
