// Strefy: każde pomieszczenie ma strefę; pokój nie może stykać się ścianą, podłogą ani sufitem z hałasem (R) i techniką (T).
const fs=require('fs'); const T=new Function(fs.readFileSync(__dirname+'/hotel.js','utf8')+';return HOTEL')();
const S=.1,NX=475,NZ=337,id=(i,j)=>j*NX+i, out={}; let zle=0;
const mapa=(n,meb,drz)=>{ const g=new Uint8Array(NX*NZ), z=(x0,x1,z0,z1)=>{ for(let j=Math.max(0,Math.ceil(z0/S-1e-6));j<=Math.min(NZ-1,z1/S+1e-6);j++) for(let i=Math.max(0,Math.ceil(x0/S-1e-6));i<=Math.min(NX-1,x1/S+1e-6);i++) g[id(i,j)]=1; };
 const po=T.strop(n).o, tak=(x,zz)=>{ let c=false; for(let i=0,j=po.length-1;i<po.length;j=i++){ const a=po[i],b=po[j]; if((a[1]>zz)!==(b[1]>zz)&&x<(b[0]-a[0])*(zz-a[1])/(b[1]-a[1])+a[0]) c=!c; } return c; };
 for(let j=0;j<NZ;j++) for(let i=0;i<NX;i++) if(!tak(i*S,j*S)) g[id(i,j)]=1;
 const sc=(w,a,b)=>b-a>.01&&(w.o==='x'?z(a,b,w.c-w.t/2,w.c+w.t/2):z(w.c-w.t/2,w.c+w.t/2,a,b));
 for(const w of T.pietro(n)){ let u=w.a; for(const q of w.h.filter(q=>q[2]===0&&!drz&&(q[4]!=='b')).sort((a,b)=>a[0]-b[0])){ sc(w,u,q[0]); u=q[1]; } sc(w,u,w.b); }
 z(11,14.2,28.4,33.2); if(meb) for(const m of T.meb(n)) if((m[6]||0)<1.5&&!(n===27&&m[6])) z(m[0],m[1],m[2],m[3]); return g; };

const OK={}, LI={27:'bas',0:'parter','1':'pie1','-1':'piw'}; const pola={}, out2={}; let bl=0;
const zrob=n=>{ const g=mapa(n,false,true), rg=new Int32Array(NX*NZ).fill(-1), R=[]; for(let p=0;p<g.length;p++){ if(g[p]||rg[p]>=0) continue; const k=R.length; let c=0; const st=[p]; rg[p]=k; while(st.length){ const q=st.pop(),i=q%NX,j=(q-i)/NX; c++; for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){ const x=i+a,y=j+b; if(x<0||y<0||x>=NX||y>=NZ) continue; const r=id(x,y); if(!g[r]&&rg[r]<0){ rg[r]=k; st.push(r); } } } R.push({m2:c*S*S,s:'',a:'',d:[]}); }
 const przy=(x,z)=>{ for(let e=0;e<9;e++) for(let v=-e;v<=e;v++) for(let u=-e;u<=e;u++){ const i=Math.round(x/S)+u,j=Math.round(z/S)+v; if(i>=0&&j>=0&&i<NX&&j<NZ&&rg[id(i,j)]>=0) return rg[id(i,j)]; } return -1; };
 const L=LI[n]?T.opis[LI[n]].map(([k,x,z])=>['nr '+k,x,z,0,T.strefyOp[LI[n]][k-1]]):T.nazwy(n); for(const [a,x,z,,s] of L){ const k=przy(x,z); if(k<0) continue; if(R[k].s&&R[k].s!==s&&s!=='K'&&R[k].s!=='K') console.log('dwie strefy w jednym pomieszczeniu',n,R[k].a,a); if(!R[k].s||R[k].s==='K'){ R[k].s=s; R[k].a=a; } }
 for(const w of T.pietro(n)) for(const q of w.h) if(q[2]===0){ const m=(q[0]+q[1])/2,o=w.t/2+.25,[a,b]=w.o==='x'?[przy(m,w.c-o),przy(m,w.c+o)]:[przy(w.c-o,m),przy(w.c+o,m)]; if(a>=0&&b>=0&&a!==b){ R[a].d.push(b); R[b].d.push(a); } }
 for(const r of R) if(!r.s&&r.d.length>3) r.s='K'; for(let k=0;k<4;k++) for(const r of R) if(!r.s){ const q=r.d.map(i=>R[i]).find(q=>q.s&&q.s!=='K')||r.d.map(i=>R[i]).find(q=>q.s); if(q){ r.s=q.s; r.a=q.a; } } for(const r of R) if(!r.s) r.s=r.m2>1?'K':'';
 return {rg,R}; };
const PH=[-1,...Array(34).keys()], KOD=p=>T.naKod(p); for(const p of PH){ const k=KOD(p); if(!pola[k]) pola[k]=zrob(k); }
for(const p of PH){ const A=pola[KOD(p)], zg=new Set(); for(let j=0;j<NZ;j+=1) for(let i=0;i<NX;i++){ const q=id(i,j), r=A.rg[q]; if(r<0||A.R[r].s!=='M') continue; for(const [a,b] of [[5,0],[-5,0],[0,5],[0,-5]]){ const x=i+a,y=j+b; if(x<0||y<0||x>=NX||y>=NZ) continue; const e=A.rg[id(x,y)]; if(e>=0&&e!==r&&A.R[e].s&&'RT'.includes(A.R[e].s)) zg.add('ściana: '+A.R[r].a+' | '+A.R[e].a); }
  for(const u of [1,-1]){ const B=pola[KOD(p+u)]; if(!B) continue; const e=B.rg[q]; if(e>=0&&B.R[e].s&&'RT'.includes(B.R[e].s)) zg.add((u>0?'nad':'pod')+': '+B.R[e].a+(B.R[e].s)); } }
 for(const z of zg) console.log('KONFLIKT piętro',p,z),bl++; }
// zapis: poziome paski stref dla rzutów i udział stref na piętrze
for(const k in pola){ const {rg,R}=pola[k], L={}; const uz={}; for(const r of R) if(r.s) uz[r.s]=(uz[r.s]||0)+r.m2; const otw={}; for(let j=0;j<NZ;j+=2){ const te={}; let i=0; while(i<NX){ const s=rg[id(i,j)]>=0?R[rg[id(i,j)]].s:''; let e=i; while(e<NX&&(rg[id(e,j)]>=0?R[rg[id(e,j)]].s:'')===s) e++; if(s) te[s+i+'_'+e]=[s,i,e]; i=e; } for(const q in otw) if(!te[q]){ const [s,a,b,y]=otw[q]; (L[s]=L[s]||[]).push([a,y,b-a,j-y]); delete otw[q]; } for(const q in te) if(!otw[q]) otw[q]=[...te[q],j]; } for(const q in otw){ const [s,a,b,y]=otw[q]; (L[s]=L[s]||[]).push([a,y,b-a,NZ-y]); }
 out2[k]={d:Object.fromEntries(Object.entries(L).map(([s,l])=>[s,l.map(([a,y,w,h])=>`M${(a*S-.05).toFixed(2)} ${(y*S-.05).toFixed(2)}h${(w*S).toFixed(1)}v${(h*S+.02).toFixed(2)}h-${(w*S).toFixed(1)}z`).join('')])),u:uz}; }
fs.writeFileSync(__dirname+'/strefy.js','const STREFY='+JSON.stringify(out2)+';'); console.log(bl?'KONFLIKTY '+bl:'STREFY OK', fs.statSync(__dirname+'/strefy.js').size);
