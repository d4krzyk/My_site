// Świat Nugis: zabawkowe dodatki do elewacji (układ sceny: x od osi hotelu, y w górę, z ku nam). Kanciaste sylwetki, miękkie cieniowanie, barwy z jednej palety.
const Z_=(()=>{
const K={biel:[252,243,224],krem:[246,214,160],bordo:[176,62,56],niebo:[58,126,210],granat:[44,60,128],trawa:[126,206,78],trawaC:[44,132,74],koral:[240,98,80],zolty:[250,190,60],fiolet:[140,82,212],roz:[250,124,180],drewno:[206,124,70],pien:[160,96,66],dach:[74,122,190],daleko:[196,226,240],cien:[34,120,52]};
let MT='farba'; const SIEC={}, POZ={push(...a){(SIEC[MT]=SIEC[MT]||{p:[],n:[],k:[]}).p.push(...a)}},NOR={push(...a){SIEC[MT].n.push(...a)}},KOL={push(...a){SIEC[MT].k.push(...a)}}, na=(m,f)=>{const s=MT;MT=m;const r=f();MT=s;return r}; const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const wloz=(g,k,m)=>{ g=g.index?g.toNonIndexed():g; if(m)g.applyMatrix4(m); const p=g.attributes.position.array,n=g.attributes.normal.array,c=Array.isArray(k)&&k; for(let i=0;i<p.length;i+=3){POZ.push(p[i],p[i+1],p[i+2]);NOR.push(n[i],n[i+1],n[i+2]);const q=c||k(p[i],p[i+1],p[i+2]);KOL.push(q[0]/255,q[1]/255,q[2]/255)} };
const T=(x,y,z,s=[1,1,1],ry=0)=>new THREE.Matrix4().compose(V(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(0,ry,0)),V(...s));
const tr=(a,b,c,k,na,nb,nc)=>{ const n=na?null:b.clone().sub(a).cross(c.clone().sub(a)).normalize(); [[a,na],[b,nb],[c,nc]].forEach(([p,q])=>{POZ.push(p.x,p.y,p.z);const m=q||n;NOR.push(m.x,m.y,m.z);KOL.push(k[0]/255,k[1]/255,k[2]/255)}) };
const cz=(a,b,c,d,k,n)=>{tr(a,b,c,k,n&&n[0],n&&n[1],n&&n[2]);tr(a,c,d,k,n&&n[0],n&&n[2],n&&n[3])};
// bryła o ściętych brzegach: wielokąt (x,y) wyciągnięty w z
const bryla=(P,g,f,k,m,kb)=>{ const s=new THREE.Shape(P.map(p=>new THREE.Vector2(p[0],p[1]))); const e=new THREE.ExtrudeGeometry(s,{depth:g-2*f,bevelEnabled:true,bevelThickness:f,bevelSize:f,bevelOffset:-f,bevelSegments:1,curveSegments:4}); e.translate(0,0,-(g-2*f)/2); wloz(e,k,m) };
const pudlo=(w,h,g,f,k,m)=>bryla([[-w/2,0],[w/2,0],[w/2,h],[-w/2,h]],g,f,k,m);
// kula o małej liczbie ścian, gładko cieniowana; z jaśniejszym czubkiem
const kula=(x,y,z,r,k,sy=1,n=8)=>wloz(new THREE.SphereGeometry(r,n,Math.max(4,n-3)),k,T(x,y,z,[1,sy,1]));
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
const los=(i=>()=>{i=(i*16807)%2147483647;return i/2147483647})(4242);
// karta z kwiatami: wycięta z obrazka, w siatce KW (osobny materiał)
const KW={p:[],u:[],n:[]}; const karta=(b,t,h,g,n)=>{ const a=b.clone().sub(t),c=b.clone().add(t),H=V(0,h,0),d=c.clone().add(H),e=a.clone().add(H),u0=g/4+.004,u1=(g+1)/4-.004; for(const [q,u,v] of [[a,u0,0],[c,u1,0],[d,u1,1],[a,u0,0],[d,u1,1],[e,u0,1]]){KW.p.push(q.x,q.y,q.z);KW.u.push(u,v);KW.n.push(n.x,n.y,n.z)} };
const kepa=(x,z,g,s=1)=>{ const f=los()*3; for(const q of[0,1.57]){ const t=V(Math.cos(f+q)*.62*s,0,Math.sin(f+q)*.62*s); karta(V(x,G0-.02,z),t,1.2*s,g,V(0,1,.3).normalize()) } };
// ---- okna: bez ram, daszków i donic. Od frontu dwa słupy okien łączą się w dwa proste, pionowe pasy w barwie wnęk między żebrami; w części okien gładkie zasłony ----
const okna=O=>{ const LIS=new Set(); O.forEach(([d,s,li,u0,u1,y0,y1,gl,c],nr)=>{ if(!c)return; if(d===0&&s>0&&u0>15&&u1<21)return; /* loggie */ const front=d===1&&s<0,pi=Math.round((y0-1.05)/3.6);
  const pk=(u,y,o)=>d===1?V(u,y,-li-s*o):V(li+s*o,y,-u), nn=(a,b,o)=>{const q=d===1?V(a,b,-s*o):V(s*o,b,-a);return q.normalize()}, zw=(d===1?s<0:s>0)?1:-1, n0=nn(0,0,1), w=u1-u0,h=y1-y0,g=-gl+.05;
  const sc=(a,b,y,yy,oa,ob,k,na,nb)=>{ const A=pk(a,y,oa),B=pk(b,y,ob),C=pk(b,yy,ob),D=pk(a,yy,oa); zw>0?cz(A,B,C,D,k,[na,nb,nb,na]):cz(B,A,D,C,k,[nb,na,na,nb]) };
  // front: okna leżą w głębokiej, pionowej wnęce między dwoma białymi żebrami, od kamiennego dołu aż pod pas (jak wnęki pośrodku); bez zasłon
  if(front){ const up=Math.min(y1+1.35,65.98),kp=[188,188,204]; MT='pas'; sc(u0-.05,u1+.05,y1-.05,Math.min(up+.05,65.99),.03,.03,kp,n0,n0); if(pi<=2)sc(u0-.05,u1+.05,7.12,y0+.05,.03,.03,kp,n0,n0);
    const kl=u0.toFixed(1); if(!LIS.has(kl)){ LIS.add(kl); MT='farba'; for(const u of[u0-.17,u1+.17])pudlo(.42,58.86,.62,.05,K.biel,T(u,7.12,-li+.30)); } MT='farba'; return }
  const k=[0,0,1,0,0,0,2,0,0][(nr*5+pi*3)%9]; if(k){ MT='tkanina2'; const kb=k===1?[246,232,204]:[158,58,54],q=.26,nf=6; for(const str of[0,1])for(let i=0;i<nf;i++){ let t0=i/nf,t1=(i+1)/nf; if(str)[t0,t1]=[t1,t0]; const X=t=>str?u1-t*w*q:u0+t*w*q,o=t=>g+(Math.round(t*nf)%2?.08:.015),n=nn((i%2===0)!==!!str?-.3:.3,0,.85); sc(X(t0),X(t1),y0,y1,o(t0),o(t1),kb,n,n); } }
  MT='farba'; }) };
// ---- wejście, parasole, bloki w oddali ----
// obrys pasa zmierzony na modelu (przekrój na wysokości 67,2 m): odcinki między narożnikami, wykusz jako jedna łamana; żarówki co ok. 1,7 m, równo od narożników
const parasol=(x,y,z,k)=>{ MT='paski'; wloz(new THREE.CylinderGeometry(.06,.06,2.4,5),K.biel,T(x,y+1.2,z)); const n=8; for(let i=0;i<n;i++){ const a=i/n*Math.PI*2,b=(i+1)/n*Math.PI*2,q=i%2?K.biel:k,p=(f,r,h)=>V(x+Math.cos(f)*r,y+h,z+Math.sin(f)*r),N=f=>V(Math.cos(f)*.5,.86,Math.sin(f)*.5); cz(p(b,1.75,2.1),p(a,1.75,2.1),p(a,1.0,2.55),p(b,1.0,2.55),q,[N(b),N(a),N(a),N(b)]); tr(p(b,1.0,2.55),p(a,1.0,2.55),p(0,0,2.8),q,N(b),N(a),V(0,1,0)); tr(p(a,1.75,2.1),p(b,1.75,2.1),p(0,0,2.7),mix(q,[40,40,90],.35)); } MT='farba'; kula(x,y+2.85,z,.14,K.zolty,1,5) };
const G0=-.6;
// ---- wejście: gruba betonowa płyta z gładkim bordowym pasem i trzema plafonami od spodu. Płyta w całości otacza betonowy dach modelu, więc nic się nie przebija ----
const daszek=()=>{ const X=4.9,ZB=2.95,RX=1.7,RZ=1.2,O=[]; const dod=(x,z,nx,nz)=>{const l=Math.hypot(nx,nz);O.push([x,z,nx/l,nz/l])}; const nb=9,nr=6,nf=21;
 for(let i=0;i<nb;i++)dod(-X,ZB*i/nb,-1,0); for(let i=0;i<nr;i++){const a=Math.PI/2*i/nr;dod(-(X-RX)-Math.cos(a)*RX,ZB+Math.sin(a)*RZ,-Math.cos(a)/RX,Math.sin(a)/RZ)} for(let i=0;i<=nf;i++)dod(-(X-RX)+2*(X-RX)*i/nf,ZB+RZ,0,1); for(let i=nr-1;i>=0;i--){const a=Math.PI/2*i/nr;dod((X-RX)+Math.cos(a)*RX,ZB+Math.sin(a)*RZ,Math.cos(a)/RX,Math.sin(a)/RZ)} for(let i=nb-1;i>=0;i--)dod(X,ZB*i/nb,1,0);
 const p=(i,o,y,t=0)=>{const a=O[i],b=O[Math.min(i+1,O.length-1)],m=j=>a[j]+(b[j]-a[j])*t;return V(m(0)+m(2)*o,y,Math.max(0,m(1)+m(3)*o))}, n=(i,k=0)=>V(O[i][2]*Math.cos(k),Math.sin(k),O[i][3]*Math.cos(k)), KB=[146,74,60], ps=(i,a,b,k)=>cz(p(i,a[0],a[1]),p(i+1,a[0],a[1]),p(i+1,b[0],b[1]),p(i,b[0],b[1]),k);
 for(let i=0;i<O.length-1;i++){ MT='farba'; for(const [y0,y1] of[[3.06,3.36],[4.32,4.68]]){ const A=[.30,y0],B=[.36,y0+.05],C=[.36,y1-.05],D=[.30,y1]; for(const[a,b,k]of[[A,B,-.7],[B,C,0],[C,D,.7]])cz(p(i,...a),p(i+1,...a),p(i+1,...b),p(i,...b),K.biel,[n(i,k),n(i+1,k),n(i+1,k),n(i,k)]) }
  cz(p(i,.36,3.352),p(i+1,.36,3.352),p(i+1,.10,3.352),p(i,.10,3.352),K.biel,Array(4).fill(V(0,1,0))); ps(i,[.10,4.325],[.36,4.325],mix(K.biel,[70,50,110],.4));
  cz(p(i,.18,3.35),p(i+1,.18,3.35),p(i+1,.18,4.33),p(i,.18,4.33),KB,[n(i),n(i+1),n(i+1),n(i)]);
  const q=V(0,.2,1).normalize(),U=V(0,1,0); tr(V(0,3.06,0),p(i+1,.30,3.06),p(i,.30,3.06),mix(K.biel,K.krem,.5),q,q,q); tr(p(i,.30,4.68),p(i+1,.30,4.68),V(0,4.68,0),K.biel,U,U,U); }
 // światło: trzy płaskie, szklane plafony w jednym rzędzie przed drzwiami
 for(const x of[-1.45,0,1.45]){ wloz(new THREE.CylinderGeometry(.33,.33,.07,14),K.biel,T(x,3.03,1.75)); MT='swiatlo'; wloz(new THREE.CylinderGeometry(.27,.20,.09,14),[255,240,196],T(x,2.96,1.75)); MT='farba'; } };
// drzwi hotelu z lat 70.: ciemny orzech, duże gładkie szyby, a na środku jeden pomysł: dwa półkoliste pochwyty składają się w koło
const drzwi=()=>{ const OR=[104,60,46],SZ=[58,96,140],OD=[84,126,168],S=(k,m,w,h,g,x,y,z,f=.02)=>na(m,()=>pudlo(w,h,g,f,k,T(x,y,z)));
 S([78,42,40],'farba',3.24,3.2,.06,0,-.02,.03,.01);
 // jedna rama: słupki, próg i dwa rygle; nad drzwiami jedna szyba na całą szerokość
 for(const s of[-1,1]){ S(K.biel,'farba',.30,3.1,.42,s*1.68,0,.15,.03); S(OR,'drzwi',.12,2.95,.20,s*1.47,.02,.11); S(OR,'drzwi',.12,2.30,.20,s*1.05,.02,.11); S(SZ,'swiatlo',.32,2.2,.02,s*1.26,.06,.09,.004);
  const x=s*.5; S(SZ,'swiatlo',.80,2.0,.02,x,.2,.09,.004); na('swiatlo',()=>bryla([[-.34,0],[-.10,0],[.24,1.9],[0,1.9]],.01,.002,OD,T(x,.27,.100)));
  for(const q of[-1,1])S(OR,'drzwi',.13,2.27,.12,x+q*.43,.03,.11); S(OR,'drzwi',.80,.26,.12,x,.03,.11); S(OR,'drzwi',.80,.14,.12,x,2.16,.11);
  // pochwyt: gruby półkrążek odsunięty od skrzydła na dwóch wspornikach
  const P=new THREE.Shape(); P.moveTo(0,-.36); P.absarc(0,0,.36,-Math.PI/2,Math.PI/2,false); P.closePath(); const e=new THREE.ExtrudeGeometry(P,{depth:.05,bevelEnabled:true,bevelThickness:.015,bevelSize:.015,bevelOffset:-.015,bevelSegments:1,curveSegments:12}); const m=new THREE.Matrix4().makeTranslation(s*.022,1.18,s>0?.235:.285); if(s<0)m.multiply(new THREE.Matrix4().makeRotationY(Math.PI)); na('farba',()=>wloz(e,K.biel,m)); for(const y of[1.0,1.36])S(OR,'farba',.06,.06,.09,s*.075,y-.03,.20,.005); }
 S(OR,'drzwi',2.9,.16,.22,0,2.28,.12); S(OR,'drzwi',2.9,.12,.20,0,2.88,.11); S(SZ,'swiatlo',2.86,.48,.02,0,2.42,.09,.004); S(K.biel,'farba',3.06,.12,.42,0,2.98,.15,.03);
 // wpuszczona krata do butów
 MT='farba'; pudlo(2.0,.02,.9,.005,[96,84,84],T(0,.0,1.0)); pudlo(1.92,.03,.82,.005,[74,60,66],T(0,.0,1.0)); for(let i=0;i<9;i++)pudlo(1.9,.036,.03,.004,[132,112,110],T(0,.0,.66+i*.085)); };
const okolica=()=>{ for(let i=0;i<34;i++){ const f=i/34*Math.PI*2+los()*.1,d=560+los()*90,r=90+los()*80; wloz(new THREE.SphereGeometry(r,12,6,0,Math.PI*2,0,Math.PI/2),mix(K.trawa,[120,206,120],los()*.6),T(Math.cos(f)*d,-6,Math.sin(f)*d,[1,.26+los()*.16,1])) }
 for(let i=0;i<75;i++){ const g=Math.floor(i/7.5),f=g/10*Math.PI*2+.35+(los()-.5)*.42,d=330+los()*90,x=Math.cos(f)*d,z=Math.sin(f)*d,ry=los()*Math.PI; if(i%3===2)continue; const W=16+los()*22,Q=9,H=11+Math.floor(los()*4)*3.4,k=[K.koral,K.dach,K.zolty,K.bordo][Math.floor(los()*4)]; pudlo(W,H,Q,.3,mix(K.biel,K.krem,los()*.7),T(x,G0,z,[1,1,1],ry)); pudlo(W+.8,.9,Q+.8,.2,k,T(x,G0+H-.5,z,[1,1,1],ry)); for(const s of[-1,1])for(let y=2;y<H-2.4;y+=3.4)pudlo(W*.88,1.5,.3,.05,K.granat,T(x,G0+y,z,[1,1,1],ry).multiply(T(0,0,s*Q/2))); } };
return O=>{
 const mt=n=>new THREE.ShaderMaterial({uniforms:{...MW,T:{value:WZORY[n]},Q:{value:{farba:.22,drewno:.42,drzwi:.9,zas1:.9,zas2:.9,zas3:.9,tkanina2:.9,pas:.22,swiatlo:.22,liscie:.30,tkanina:.62,paski:.5,gont:.16,deski:.17}[n]},PK:n==='pas'?{value:PAL.value[5]}:{value:new THREE.Vector3(1,1,1)},PO:{value:n==='farba'?.13:n==='paski'?.05:0}},vertexShader:'attribute vec3 color;varying vec3 w,n,k;void main(){k=color;n=normal;w=position;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
  fragmentShader:`varying vec3 w,n,k; uniform sampler2D T; uniform float Q,PO; uniform vec3 PK; ${MGLA} void main(){ vec3 N=normalize(n), sl=normalize(vec3(-.55,.62,.62)); float d=dot(N,sl), l=smoothstep(-.35,.62,d); vec3 a=abs(N); a=pow(a,vec3(4.)); a/=a.x+a.y+a.z; vec3 q=w*Q; vec3 te=texture2D(T,q.zy).rgb*a.x+texture2D(T,q.xz).rgb*a.y+texture2D(T,q.xy).rgb*a.z; vec3 c=k*PK*te*1.12*mix(${n==='farba'?'vec3(.62,.60,.76)':'vec3(.50,.50,.80)'},vec3(1.08,1.03,.94),l)*mix(.86,1.05,N.y*.5+.5); ${n==='swiatlo'?'c=k*1.04;':''} vec3 h=normalize(sl+normalize(cameraPosition-w)); c+=PO*smoothstep(.90,.97,max(dot(N,h),0.)); gl_FragColor=vec4(mgla(c,length(w-cameraPosition)),1.); }`});
 const g=new THREE.Group(),dod=f=>f(); dod(()=>okna(O),'okna'); dod(()=>{daszek();drzwi()},'budynek'); dod(()=>{[[8.5,122.4,4],[8.5,122.4,8.5],[8.5,122.4,13],[8.5,122.4,17.5],[16,122.4,2.9],[20.5,122.4,2.9],[43.9,122.4,11.4],[43.9,122.4,15.6]].forEach(([x,y,z],i)=>parasol(x-12.5,y,-z,[K.koral,K.niebo,K.zolty,K.trawa][i%4]))},'dach'); dod(okolica,'okolica');
 const zbierz=g=>{ for(const n in SIEC){ const s=SIEC[n],b=new THREE.BufferGeometry(); for(const [a,q] of [['position',s.p],['normal',s.n],['color',s.k]])b.setAttribute(a,new THREE.Float32BufferAttribute(q,3)); const q=new THREE.Mesh(b,mt(n)); q.name=n; g.add(q); delete SIEC[n]; } };
 zbierz(g);
 g.visible=false; return g };
})();
