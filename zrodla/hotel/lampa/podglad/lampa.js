// Lampa survivalowa: model, światło (dookoła albo snop) i ręka, która ją niesie. Układ modelu: y w górę, z do przodu (soczewka), zero na spodzie.
const LAMPA=(()=>{ const V=(x,y,z)=>new THREE.Vector3(x,y,z), NC=9;
// ---- światło wspólne dla wszystkich materiałów: lampa z miękkim cieniem postaci (kości jako walce), księżyc i noc
const U={LP:{value:V(0,1,0)},LU:{value:V(0,1,0)},LK:{value:V(0,0,0)},SP:{value:V(0,1,0)},SD:{value:V(0,0,1)},SK:{value:V(0,0,0)},NOC:{value:V(.2,.25,.4)},KSD:{value:V(-.45,.72,-.53).normalize()},KSK:{value:V(.2,.27,.4)},MGK:{value:V(.02,.03,.05)},MGG:{value:.03},KA:{value:Array.from({length:NC},()=>new THREE.Vector4())},KB:{value:Array.from({length:NC},()=>V(0,0,0))}};
const GLSL=`uniform vec3 LP,LU,LK,SP,SD,SK,NOC,KSD,KSK,MGK; uniform float MGG; uniform vec4 KA[${NC}]; uniform vec3 KB[${NC}];
 // cień: najmniejsza odległość promienia do lampy od każdego walca; im dalej od przeszkody, tym brzeg miększy
 float cienL(vec3 p,vec3 S,float mi){ vec3 d=S-p; float L=max(length(d),1e-3), r=1.; d/=L; for(int i=0;i<${NC};i++){ vec3 a=KA[i].xyz, u=KB[i]-a, o=p-a; float b=dot(d,u), c=dot(u,u), e=dot(d,o), f=dot(u,o), s=clamp((f-b*e)/max(c-b*b,1e-4),0.,1.), t=clamp(dot(a+u*s-p,d),0.,L), q=length(p+d*t-a-u*s), k=.012+.055*t/L; r*=1.-(1.-smoothstep(KA[i].w-k,KA[i].w+k,q))*smoothstep(mi,mi+.12,t)*smoothstep(.0,.10,L-t); } return r; }
 vec3 lampa(vec3 p,vec3 n,float mi){ vec3 c=vec3(0.); if(LK.x+SK.x<.001) return c; float cl=cienL(p,LP,mi); vec3 d=LP-p; float L=length(d); d/=L; float y=-dot(d,LU);
  c+=LK*cl*(.18+.82*max(dot(n,d)*.85+.15,0.))*smoothstep(-.98,-.70,y)*(1.-.75*smoothstep(.60,.92,y))/(1.+L*L*.42)*(1.-smoothstep(6.,13.,L));
  if(SK.x>.001){ d=SP-p; L=length(d); d/=L; float k=-dot(d,SD); c+=SK*(mi>1.?1.:mix(1.,cl,.0))*(smoothstep(.80,.93,k)*.22+smoothstep(.925,.975,k)*.55+smoothstep(.97,.998,k)*.45)*(.25+.75*max(dot(n,d),0.))/(1.+L*L*.030)*(1.-smoothstep(12.,24.,L)); } return c; }
 vec3 ksiezyc(vec3 n){ return KSK*max(dot(n,KSD)*.8+.2,0.); }
 vec3 mgl(vec3 c,float d){ return mix(MGK,c,exp(-d*MGG)); }
 vec3 noc(vec3 c,vec3 T,vec3 w,vec3 m,vec3 V,float me){ vec3 l=lampa(w,m,.16); float rb=pow(1.-max(dot(m,V),0.),2.5); return c*NOC+T*(l+(LK+SK*.55)*.085+KSK*rb*(.45+.55*m.y)*1.9)+me*l*pow(max(dot(reflect(-V,m),normalize(LP-w)),0.),12.)*.7; }
`;
// ---- model
const RA=(()=>{ const c=document.createElement('canvas'); c.width=c.height=256; const g=c.getContext('2d'); let s=5; const r=()=>(s=(s*16807)%2147483647)/2147483647, pl=(x,y,w,h,k)=>{ g.fillStyle=k; g.fillRect(x,y,w,h); };
 // guma: ciemna, lekko wytarta; u dołu gęste żeberka tylko pod palcami
 const plam=(x,y,w,h,K,n)=>{ g.save(); g.beginPath(); g.rect(x,y,w,h); g.clip(); for(let i=0;i<n;i++){ g.globalAlpha=.05+.09*r(); g.fillStyle=K[Math.floor(r()*K.length)]; const a=x+r()*w, b=y+r()*h; g.beginPath(); g.ellipse(a,b,3+r()*16,1.5+r()*5,r()*.5-.25,0,7); g.fill(); } g.restore(); g.globalAlpha=1; };
 pl(0,0,256,96,'#36363a'); plam(0,0,256,96,['#4b4a4b','#28282b','#46423c','#55524d'],230); for(let i=0;i<8;i++){ const x=i*32; g.globalAlpha=.55; pl(x,0,1.5,96,'#18191c'); g.globalAlpha=.35; pl(x+1.5,0,1.5,96,'#4a4b52'); g.globalAlpha=1; }
 g.globalAlpha=.8; pl(0,4,256,2,'#4d4e55'); pl(0,90,256,2,'#45464d'); g.globalAlpha=1;
 pl(0,96,128,64,'#a3a7ac'); plam(0,96,128,64,['#c3c7cb','#7e838a','#8d8a85'],60);      // stal
 pl(128,96,64,64,'#24252a'); for(let i=0;i<8;i++){ pl(128,98+i*8,64,3,'#35363c'); pl(128,101+i*8,64,1,'#17181b'); }      // uchwyt
 // przycisk z symbolem i trzy kropki baterii
 pl(192,96,64,64,'#303136'); g.strokeStyle='#d9dde0'; g.lineWidth=5; g.lineCap='round'; g.beginPath(); g.arc(224,130,15,-1.05,Math.PI+1.05); g.stroke(); g.beginPath(); g.moveTo(224,106); g.lineTo(224,124); g.stroke();
 // mleczny klosz: pionowe pręty światła za szybą, ciemniej przy brzegach
 for(let y=0;y<64;y++) for(let x=0;x<128;x+=1){ const a=.5+.5*Math.cos((x%32-16)/16*Math.PI), b=1-Math.pow(Math.abs(y-32)/32,3)*.5, v=Math.round(255*b*(.74+.26*a)); g.fillStyle=`rgb(${v},${v},${v})`; g.fillRect(x,160+y,1,1); }
 // odbłyśnik: pierścienie i jasny środek
 for(let i=0;i<32;i++){ const v=90+Math.round(150*Math.pow(i/31,1.4))+(i%6<2?-22:0); g.fillStyle=`rgb(${v},${v},${v})`; g.beginPath(); g.arc(160,192,32-i,0,7); g.fill(); }
 const t=new THREE.CanvasTexture(c); t.anisotropy=4; return t; })();
const REG={guma:[0,0,256,96],stal:[0,96,128,64],uchwyt:[128,96,64,64],guzik:[192,96,64,64],klosz:[0,160,128,64],odb:[128,160,64,64]};
// stalowe kółko z pręta: środek, promień, grubość, dwie osie płaszczyzny
const pier3=(f,c,R,g,a,b,n=8)=>{ const A=V(...a),B=V(...b),N=A.clone().cross(B), pr=i=>{ const q=(i+.5)/n*2*Math.PI, d=A.clone().multiplyScalar(Math.cos(q)).addScaledVector(B,Math.sin(q)), s=V(...c).addScaledVector(d,R); return [[1,0],[0,1],[-1,0],[0,-1]].map(([u,v])=>s.clone().addScaledVector(d,u*g).addScaledVector(N,v*g).toArray()); }; for(let i=0;i<n;i++){ const p=pr(i),q=pr(i+1); for(let j=0;j<4;j++){ const l=(j+1)%4; f([p[j],q[l],p[l]],[[0,0],[.3,.2],[0,.2]],1,'stal'); f([p[j],q[j],q[l]],[[0,0],[.3,0],[.3,.2]],1,'stal'); } } };
// zaczepienie: lewe biodro, KP stopni od przodu, tuż za szwem spodni
const KP=117/57.2958, RAD=V(Math.sin(KP),0,Math.cos(KP)), STY=V(Math.cos(KP),0,-Math.sin(KP)), KOLKO=V(0,1.003,0).addScaledVector(RAD,.1455), LUG=V(0,.184,-.048), LC=.056, MASA=V(0,.075,0);
// szlufka: czarna taśma opasuje pasek, schodzi spod kurtki po spodniach i trzyma stalowe kółko (układ postaci w staniu)
const szlufka=()=>{ const F=[], f=(v,u,k,r)=>F.push({v,u,k,r}), P=(y,r,s)=>V(0,y,0).addScaledVector(RAD,r).addScaledVector(STY,s).toArray(), L=[[1.092,.1075],[1.088,.1255],[1.045,.1275],[1.030,.1310],[1.013,.1395],[1.008,.1440]], w=.0135, g=.0035; for(let i=1;i<L.length;i++){ const [y0,r0]=L[i-1],[y1,r1]=L[i],a=(i-1)/5,b=i/5, A=P(y0,r0+g,-w),B=P(y0,r0+g,w),C=P(y1,r1+g,w),D=P(y1,r1+g,-w),A1=P(y0,r0,-w),B1=P(y0,r0,w),C1=P(y1,r1,w),D1=P(y1,r1,-w); f([A,C,B],[[a,0],[b,1],[a,1]],0,'uchwyt'); f([A,D,C],[[a,0],[b,0],[b,1]],0,'uchwyt'); f([B,C,C1],[[a,0],[b,0],[b,.1]],0,'uchwyt'); f([B,C1,B1],[[a,0],[b,.1],[a,.1]],0,'uchwyt'); f([A,D1,D],[[a,0],[b,.1],[b,0]],0,'uchwyt'); f([A,A1,D1],[[a,0],[a,.1],[b,.1]],0,'uchwyt'); if(i===L.length-1){ f([D,C1,C],[[b,0],[b,.1],[b,.1]],0,'uchwyt'); f([D,D1,C1],[[b,0],[b,.1],[b,.1]],0,'uchwyt'); } }
 pier3(f,KOLKO.toArray(),.0125,.0026,STY.toArray(),[0,1,0]); return F.map(q=>({...q,v:q.v.map(p=>[p[0]-PM[0],p[1]-PM[1],p[2]-PM[2]])})); };
let PM=[0,0,0];
const siatka=()=>{ const F=[]; const f=(v,u,k,r)=>F.push({v,u,k,r});
 const pier=(h,c,y)=>[[h-c,-h],[h,-h+c],[h,h-c],[h-c,h],[-h+c,h],[-h,h-c],[-h,-h+c],[-h+c,-h]].map(([x,z])=>[x,y,z]), okr=(R,y,n=12)=>Array.from({length:n},(_,i)=>{ const a=(i+.5)/n*2*Math.PI; return [R*Math.cos(a),y,R*Math.sin(a)]; });
 const loft=(R,r,k,v0=0,v1=1)=>{ let L=[0]; for(let i=1;i<R.length;i++) L.push(L[i-1]+Math.hypot(R[i][1][0]-R[i-1][1][0],R[i][1][1]-R[i-1][1][1],R[i][1][2]-R[i-1][1][2])); const S=L[L.length-1]; for(let j=1;j<R.length;j++){ const n=R[j].length; for(let i=0;i<n;i++){ const a=i/n,b=(i+1)/n,i1=(i+1)%n,p=v0+(v1-v0)*L[j-1]/S,q=v0+(v1-v0)*L[j]/S; f([R[j-1][i],R[j][i],R[j][i1]],[[a,p],[a,q],[b,q]],k,r); f([R[j-1][i],R[j][i1],R[j-1][i1]],[[a,p],[b,q],[b,p]],k,r); } } };
 const dekiel=(R,gora,r,k)=>{ const n=R.length, c=[0,1,2].map(j=>R.reduce((s,p)=>s+p[j],0)/n), m=Math.max(...R.map(p=>Math.hypot(...p.map((x,j)=>x-c[j])))); const e1=V(...R[0]).sub(V(...c)).normalize(), nn=V(...R[0]).sub(V(...c)).cross(V(...R[1]).sub(V(...c))).normalize(), e2=nn.clone().cross(e1), uu=p=>{ const d=V(...p).sub(V(...c)); return [.5+d.dot(e1)/m*.49,.5+d.dot(e2)/m*.49]; }; for(let i=0;i<n;i++){ const a=R[i],b=R[(i+1)%n]; gora?f([c,b,a],[[.5,.5],uu(b),uu(a)],k,r):f([c,a,b],[[.5,.5],uu(a),uu(b)],k,r); } };
 const skrz=(x0,x1,y0,y1,z0,z1,r,k,s=.003)=>{ const P=(x,y,z,d)=>[[x0+d,y,z0+s+d],[x0+s+d,y,z0+d],[x1-s-d,y,z0+d],[x1-d,y,z0+s+d],[x1-d,y,z1-s-d],[x1-s-d,y,z1-d],[x0+s+d,y,z1-d],[x0+d,y,z1-s-d]]; const R=[P(0,y0,0,s),P(0,y0+s,0,0),P(0,y1-s,0,0),P(0,y1,0,s)]; loft(R,r,k); dekiel(R[3],1,r,k); dekiel(R[0],0,r,k); };
 // podstawa: gruba guma ze ściętymi narożnikami, stalowy pierścień, klosz, pokrywa
 const B=[pier(.040,.012,0),pier(.050,.016,.008),pier(.053,.018,.020),pier(.053,.018,.062),pier(.049,.016,.070)]; loft(B,'guma',0); dekiel(B[0],0,'guma',0);
 loft([pier(.049,.016,.070),pier(.0455,.015,.071),pier(.0455,.015,.077)],'stal',1); loft([pier(.0455,.015,.077),pier(.039,.014,.078)],'stal',1);
 loft([pier(.039,.014,.078),pier(.0405,.0145,.088),pier(.0405,.0145,.130),pier(.039,.014,.140)],'klosz',2);
 const C=[pier(.039,.014,.140),pier(.049,.016,.141),pier(.053,.018,.148),pier(.053,.018,.160),pier(.047,.016,.170),pier(.030,.011,.174)]; loft(C,'guma',0); dekiel(C[5],1,'guma',0);
 // cztery słupki chronią klosz w ściętych narożnikach
 for(const a of [1,-1]) for(const b of [1,-1]){ const x=a*.0425, z=b*.0425; skrz(x-.0065,x+.0065,.064,.150,z-.0065,z+.0065,'guma',0); }
 // gumowe nakładki na bokach podstawy
 for(const a of [1,-1]) skrz(a>0?.050:-.058,a>0?.058:-.050,.016,.058,-.022,.022,'uchwyt',0);
 // przycisk na pokrywie z przodu, bateria z tyłu
 { const z=.0535, w=.0095, y=.154, q=[[w,y-w*.62,z+.003],[w,y+w*.62,z+.003],[-w,y+w*.62,z+.003],[-w,y-w*.62,z+.003]], t=q.map(p=>[p[0]*1.18,y+(p[1]-y)*1.18,z-.003]); f([q[0],q[1],q[2]],[[1,1],[1,0],[0,0]],0,'guzik'); f([q[0],q[2],q[3]],[[1,1],[0,0],[0,1]],0,'guzik'); for(let i=0;i<4;i++){ const j=(i+1)%4; f([t[i],q[j],q[i]],[[0,0],[.1,.1],[0,.1]],0,'guma'); f([t[i],t[j],q[j]],[[0,0],[.1,0],[.1,.1]],0,'guma'); } }
 // soczewka z przodu: stalowy kołnierz, odbłyśnik w głębi i szybka
 const kol=(R,z,n=12)=>Array.from({length:n},(_,i)=>{ const a=-(i+.5)/n*2*Math.PI; return [R*Math.cos(a),.0385+R*Math.sin(a),z]; }); loft([kol(.0285,.050),kol(.0285,.060),kol(.0262,.0635),kol(.0232,.0635)],'stal',1); loft([kol(.0232,.0635),kol(.0225,.058)],'guma',0); dekiel(kol(.0225,.058),0,'odb',3);

 // uszko do karabińczyka: z tyłu pokrywy, płasko przy ściance
 pier3(f,[0,.176,-.048],.0105,.0032,[1,0,0],[0,1,0]); return F; };
// pałąk: stalowy pręt zgięty w kilku miejscach i gumowy uchwyt; obraca się na pierścieniu, więc ręka i soczewka mogą patrzeć w różne strony
const GY=.262, palak=()=>{ const F=[], f=(v,u,k,r)=>F.push({v,u,k,r}), W=[[0,.153,.056],[0,.166,.071],[0,.215,.078],[0,.250,.074],[0,GY,.062],[0,GY,-.062],[0,.250,-.074],[0,.215,-.078],[0,.166,-.071],[0,.153,-.056]].map(p=>V(...p));
 const rura=(W,R,n,r,k)=>{ const T=W.map((_,i)=>W[Math.min(W.length-1,i+1)].clone().sub(W[Math.max(0,i-1)]).normalize()), K=W.map((w,i)=>{ const a=V(1,0,0), b=T[i].clone().cross(a).normalize(); return Array.from({length:n},(_,j)=>{ const q=(j+.5)/n*2*Math.PI; return w.clone().addScaledVector(a,R[i]*Math.cos(q)).addScaledVector(b,R[i]*Math.sin(q)).toArray(); }); }); for(let i=1;i<K.length;i++) for(let j=0;j<n;j++){ const l=(j+1)%n, a=j/n, b=(j+1)/n, p=(i-1)/(K.length-1), q=i/(K.length-1); f([K[i-1][j],K[i][l],K[i][j]],[[p,a],[q,b],[q,a]],k,r); f([K[i-1][j],K[i-1][l],K[i][l]],[[p,a],[p,b],[q,b]],k,r); } for(const [q,s] of [[K[0],1],[K[K.length-1],-1]]) for(let j=1;j<n-1;j++) f(s>0?[q[0],q[j+1],q[j]]:[q[0],q[j],q[j+1]],[[0,0],[.1,.1],[.1,0]],k,r); };
 rura(W,W.map(()=>.0042),6,'stal',1); rura([.056,.053,-.053,-.056].map(z=>V(0,GY,z)),[.0095,.0118,.0118,.0095],8,'uchwyt',0);
 for(const s of [1,-1]){ const z=s*.054; rura([V(0,.153,z-.004),V(0,.153,z+.006)].map(p=>p),[.009,.009],8,'stal',1); } return F; };
// karabińczyk, którym uchwyt wisi na pasku
const hak=()=>{ const F=[], W=[[0,-.018],[.013,-.012],[.015,.012],[.011,.040],[0,.050],[-.011,.040],[-.015,.012],[-.013,-.012]], r=.0036; for(let i=0;i<W.length;i++){ const A=W[i],B=W[(i+1)%W.length], K=([x,y])=>{ const l=Math.hypot(x,y-.016)||1, a=x/l, b=(y-.016)/l; return [[x+a*r,y+b*r,-r],[x+a*r,y+b*r,r],[x-a*r,y-b*r,r],[x-a*r,y-b*r,-r]]; }, p=K(A), q=K(B); for(let j=0;j<4;j++){ const l=(j+1)%4; F.push({v:[p[j],p[l],q[l]],u:[[0,0],[0,.2],[.3,.2]],k:1,r:'stal'},{v:[p[j],q[l],q[j]],u:[[0,0],[.3,.2],[.3,0]],k:1,r:'stal'}); } } return F; };
const bryla=(F,kat=50)=>{ const c=Math.cos(kat/57.3), P=F.map(t=>{ const [a,b,d]=t.v.map(p=>V(...p)); return b.sub(a).cross(d.sub(a)); }), K=p=>p.map(x=>Math.round(x*2e4)).join(), M=new Map(); F.forEach((t,i)=>t.v.forEach(p=>{ const k=K(p); M.has(k)||M.set(k,[]); M.get(k).push(i); })); const p=[],n=[],u=[],k=[]; F.forEach((t,i)=>{ const n0=P[i].clone().normalize(), R=REG[t.r]; t.v.forEach((v,j)=>{ const s=V(0,0,0); for(const e of M.get(K(v))) if(P[e].clone().normalize().dot(n0)>c) s.add(P[e]); s.normalize(); p.push(...v); n.push(s.x,s.y,s.z); u.push((R[0]+1+t.u[j][0]*(R[2]-2))/256,1-(R[1]+1+t.u[j][1]*(R[3]-2))/256); k.push(t.k); }); }); const g=new THREE.BufferGeometry(); for(const [a,b,d] of [['position',p,3],['normal',n,3],['uv',u,2],['kk',k,1]]) g.setAttribute(a,new THREE.Float32BufferAttribute(b,d)); return g; };
const UL={t:{value:RA},wl:{value:0},ws:{value:0},PO:{value:.6},...U};
const mat=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:UL,vertexShader:'attribute float kk; varying float k,hy; varying vec3 n,w; varying vec2 u; void main(){ k=kk; u=uv; hy=position.y; n=mat3(modelMatrix)*normal; vec4 q=modelMatrix*vec4(position,1.); w=q.xyz; gl_Position=projectionMatrix*viewMatrix*q; }',
 fragmentShader:`varying float k,hy; varying vec3 n,w; varying vec2 u; uniform sampler2D t; uniform float wl,ws,PO; ${GLSL} bool ko(float q){ return k>q-.5&&k<q+.5; }
 void main(){ vec3 m=normalize(n), V=normalize(cameraPosition-w), T=texture2D(t,u).rgb; if(!gl_FrontFacing) m=-m; vec3 l=normalize(vec3(-.35,.75,.45)); float s=smoothstep(-.35,.85,dot(m,l)), rb=pow(1.-max(dot(m,V),0.),2.5);
  vec3 o=NOC*PO*mix(vec3(.55,.55,.68),vec3(1.25,1.2,1.1),s), c=T*(o+ksiezyc(m)*.8)+KSK*rb*.35;
  float bl=exp(-abs(hy-.109)*34.)*step(hy,.20); vec3 sw=vec3(1.,.90,.74);                                   // blask klosza na gumie tuż obok
  c+=T*sw*bl*wl*2.2*(.35+.65*abs(m.y));
  if(ko(1.)){ vec3 r=reflect(-V,m); float g=smoothstep(-.15,.55,r.y); c=T*(o*mix(.35,1.5,g)+ksiezyc(r)*.9)+T*sw*bl*wl*1.6; }
  if(ko(2.)){ float e=max(dot(m,V),0.); vec3 off=vec3(.60,.62,.62)*(o*1.1+ksiezyc(m))*mix(.75,1.,T.r)+KSK*rb*.5; c=mix(off,mix(vec3(1.,.84,.62),vec3(1.,.985,.95),smoothstep(.45,.95,T.r*(.55+.45*e)))*1.04,wl); }
  if(ko(3.)){ vec3 off=T*(o+ksiezyc(m))*.9+.25*pow(max(dot(reflect(-V,m),l),0.),8.)*o; c=mix(off,mix(vec3(1.,.90,.72),vec3(1.),smoothstep(.55,.95,T.r)),ws*mix(.75,1.,T.r)); }
  gl_FragColor=vec4(mgl(c,length(w-cameraPosition)),1.); }`});
const poswT=(()=>{ const c=document.createElement('canvas'); c.width=c.height=64; const g=c.getContext('2d'), r=g.createRadialGradient(32,32,0,32,32,32); r.addColorStop(0,'rgba(255,236,205,.85)'); r.addColorStop(.14,'rgba(255,226,186,.36)'); r.addColorStop(.42,'rgba(230,214,196,.10)'); r.addColorStop(1,'rgba(160,180,220,0)'); g.fillStyle=r; g.fillRect(0,0,64,64); return new THREE.CanvasTexture(c); })();
// lampa jako obiekt: korpus, pałąk, poświata i snop
const zrob=pm=>{ PM=pm; const G=new THREE.Group(), kor=new THREE.Group(), FK=siatka(), FP=palak(), h=new THREE.Mesh(bryla(hak()),mat), a=new THREE.Mesh(bryla(FK),mat), b=new THREE.Mesh(bryla(FP),mat); kor.add(a); G.add(kor,h); const pg=new THREE.Group(), sz=new THREE.Mesh(bryla(szlufka()),mat); pg.add(b); b.position.y=-.153; G.add(pg,sz); 
 const po=new THREE.Sprite(new THREE.SpriteMaterial({map:poswT,blending:THREE.AdditiveBlending,transparent:true,depthWrite:false})); po.position.y=.109; po.material.onBeforeCompile=s=>{ s.vertexShader=s.vertexShader.replace('gl_Position = projectionMatrix * mvPosition;','mvPosition.xyz*=1.-min(.22,-mvPosition.z*.3)/length(mvPosition.xyz); gl_Position = projectionMatrix * mvPosition;'); }; kor.add(po);
 const H=5.5, sg=new THREE.CylinderGeometry(.024,1.45,H,28,1,true); sg.rotateX(-Math.PI/2); sg.translate(0,0,H/2); const sn=new THREE.Mesh(sg,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{k:UL.ws},vertexShader:'varying vec3 n,w; varying float z; void main(){ z=position.z; n=mat3(modelMatrix)*normal; vec4 q=modelMatrix*vec4(position,1.); w=q.xyz; gl_Position=projectionMatrix*viewMatrix*q; }',fragmentShader:`varying vec3 n,w; varying float z; uniform float k; void main(){ float e=abs(dot(normalize(n),normalize(cameraPosition-w))), a=pow(e,2.2)*exp(-z*.75)*(1.-smoothstep(3.,${H.toFixed(1)},z))*.16*k; gl_FragColor=vec4(vec3(1.,.93,.82)*a,1.); }`})); sn.position.set(0,.0385,.066); sn.rotation.x=.188; kor.add(sn);
 const Y=V(0,1,0), Z=V(0,0,1), qa=(o,a)=>new THREE.Quaternion().setFromAxisAngle(o,a);
 // ustawienie: spód korpusu, obrót, obrót pałąka na pierścieniu i jego złożenie (0 stoi, 2.27 leży przed soczewką)
 const poloz=(p,q,yaw=0,zl=0)=>{ kor.position.copy(p); kor.quaternion.copy(q); pg.position.copy(V(0,.153,0).applyQuaternion(q).add(p)); pg.quaternion.copy(q).multiply(qa(Y,yaw)).multiply(qa(Z,-zl)); };
 return {G,kor,poloz,hak:h,szl:sz,po,sn,ile:FK.length+FP.length}; };
// ---- stan: tryb 0 zgaszona przy pasku, 1 dookoła, 2 snop
const niesie=(L,RUCH,POST)=>{ const e=(x,y,z,o='YXZ')=>new THREE.Quaternion().setFromEuler(new THREE.Euler(x/57.2958,y/57.2958,z/57.2958,o)), sm=(a,b,x)=>{ x=Math.min(1,Math.max(0,(x-a)/(b-a))); return x*x*(3-2*x); }, lp=(a,b,k)=>a.map((x,i)=>x+(b[i]-x)*k), Un=V(.342,-.940,0).normalize(), Nn=V(.940,.342,0).normalize(), W0=RUCH.P[18].clone().sub(RUCH.P[8]), M=new THREE.Matrix4(), M1=new THREE.Matrix4();
 const S={ile:0,patrz:true,tryb:1,pas:0,jl:1,js:0,un:0,un0:0,czas:0,co:9,x:null,v:V(0,0,0),p:V(0,0,0),a:0,va:0,f:0,vf:0,g:V(0,0,0),yaw:0,auto:true,kod:{},bark:1};
 // dłoń ściska uchwyt: palce zgięte, kciuk od przodu
 const chwyt=(q,k=1)=>{ q[18]=q[8].clone().multiply(e(0,0,-98*k)); q[20]=q[8].clone().multiply(new THREE.Quaternion().setFromAxisAngle(Un,38/57.3*k)); return q; };
 const reka=(p,T,lok,kd,kn)=>{ const q=p.q.map(a=>a.clone()); RUCH.reka(q,p.root,1,T,V(...lok),null,V(...kd).normalize(),V(...kn).normalize()); chwyt(q); return {q,j:RUCH.stawy(q,1)}; };
 const WID=1.6;      // tyle trwa odłożenie na pasek albo zdjęcie
 const chw=(w,R)=>W0.clone().addScaledVector(Nn,-.034).addScaledVector(Un,-.030).applyQuaternion(R).add(w), SZ=.10;
 // lampa na pasku: dwa przeguby (kółko i uszko), każdy wychyla się od biodra (f) i w przód–tył (w). Ciężar dociąga korpus do biodra, a najmniejszy kąt,
 // przy którym nic w nic nie wchodzi, jest liczony z bryły nogi i biodra, więc lampa opiera się o nie, odbija i kołysze
 const SON=[[-.040,.004,-.050],[.040,.004,-.050],[-.045,.062,-.053],[.045,.062,-.053],[-.045,.155,-.053],[.045,.155,-.053]].map(a=>V(...a)), F={}, lin=(x,a,b,u,v)=>u+(v-u)*Math.max(0,Math.min(1,(x-a)/(b-a)));
 const kier=(r,s,f,w)=>V(0,-Math.cos(f),0).addScaledVector(r,Math.sin(f)).addScaledVector(s,Math.tan(w)*Math.cos(f)).normalize(), obr=(d,s)=>{ const y=d.clone().negate(), x=s.clone().addScaledVector(y,-s.dot(y)).normalize(); return new THREE.Quaternion().setFromRotationMatrix(M1.makeBasis(x,y,x.clone().cross(y))); };
 const fizyka=(A,s0,r0,W,P,dt)=>{ const r=r0.clone().setY(0).normalize(), s=V(0,1,0).cross(r).normalize(); if(s.dot(s0)<0) s.negate();
  const nog=[[12,13],[13,14]].map(([q,e],i)=>{ const h=Math.hypot(W[e].x-W[q].x,W[e].z-W[q].z)/(W[e].distanceTo(W[q])||1); return [W[q],W[e],i?.096:lin(h,.15,.55,RU0,RU1)]; });
  const luz=x=>{ let m=9; for(const [b,c2,R] of nog){ const u=c2.clone().sub(b), tt=Math.max(0,Math.min(1,x.clone().sub(b).dot(u)/u.lengthSq())); m=Math.min(m,x.distanceTo(u.multiplyScalar(tt).add(b))-R); } const h=x.clone().sub(W[0]); if(h.y>-.09&&h.y<.16) m=Math.min(m,Math.hypot(h.x,h.z*1.04)-lin(h.y,-.06,.06,.160,.132)); return m; };
  const naj=(g,a,b)=>{ let f=a; while(f<b&&g(f)<0) f+=.05; if(f===a) return a; let l=f-.05; for(let i=0;i<5;i++){ const m=(l+f)/2; if(g(m)<0) l=m; else f=m; } return f; };
  const uklad=(w1,w2)=>{ const Qg=obr(kier(r,s,.2,w2),s), g1=SON.slice(4).map(q=>q.clone().sub(LUG).applyQuaternion(Qg)), m1=naj(f=>{ const B=kier(r,s,f,w1).multiplyScalar(LC).add(A); return Math.min(luz(B)-.008,...g1.map(q=>luz(q.clone().add(B))-.004)); },-.1,1.1), fb=Math.max(m1,F.f1||0), B=kier(r,s,fb,w1).multiplyScalar(LC).add(A), m2=naj(f=>{ const Q=obr(kier(r,s,f,w2),s), o=B.clone().sub(LUG.clone().applyQuaternion(Q)); let m=9; for(const q of SON.slice(0,4)) m=Math.min(m,luz(q.clone().applyQuaternion(Q).add(o))); return m-.004; },-.42,1.3); return [m1,m2]; };
  const c=Math.cos(P.k), i=Math.sin(P.k);
  if(F.f1===undefined||dt>.25||Math.hypot(P.x-F.x,P.z-F.z)>.6){ F.f1=0; const m=uklad(0,0); Object.assign(F,{f1:m[0],f2:m[1],w1:0,w2:0,a1:0,a2:0,b1:0,b2:0,m,v:V(0,0,0),vA:V(0,0,0),ac:V(0,0,0),A:A.clone(),x:P.x,z:P.z,k:P.k}); }
  else if(dt>0){ // przyspieszenie kółka: ruch postaci i bioder razem, w układzie postaci
   const vx=(P.x-F.x)/dt, vz=(P.z-F.z)/dt, v=V(vx*c-vz*i,0,vx*i+vz*c).add(A.clone().sub(F.A).multiplyScalar(1/dt)), a=v.clone().sub(F.v).multiplyScalar(1/dt).clampLength(0,14); F.ac.lerp(a,1-Math.exp(-dt*30)); const wob=Math.atan2(Math.sin(P.k-F.k),Math.cos(P.k-F.k))/dt; F.v.copy(v); F.A.copy(A); F.x=P.x; F.z=P.z; F.k=P.k;
   const n=Math.max(1,Math.ceil(dt/.006)), d=dt/n, g=Math.max(6,9.8+F.ac.y*.5), ar=(F.ac.dot(r)-Math.min(6,wob*wob*.25))*.5, as=F.ac.dot(s)*.5, m=uklad(F.w1,F.w2), m0=F.m;
   for(let it=1;it<=n;it++){ const k=it/n, l1=m0[0]+(m[0]-m0[0])*k, l2=m0[1]+(m[1]-m0[1])*k;
    F.a1+=((-g*Math.sin(F.f1)-ar)/.13+18*(F.f2-F.f1)-6*F.a1)*d; F.a2+=((-g*Math.sin(F.f2+.42)-ar)/.15-5*F.a2)*d; F.b1+=((-g*Math.sin(F.w1)-as)/.13+60*(F.w2-F.w1)-4*F.b1)*d; F.b2+=((-g*Math.sin(F.w2)-as)/.15-3*F.b2)*d;
    F.f1+=F.a1*d; F.f2+=F.a2*d; F.w1+=F.b1*d; F.w2+=F.b2*d;
    const od=(f,a,l,vl)=>f<l?[l,Math.max(-.15*a,Math.min(2,Math.max(0,vl)*.3))]:[f,a]; [F.f1,F.a1]=od(F.f1,F.a1,l1,(m[0]-m0[0])/dt); [F.f2,F.a2]=od(F.f2,F.a2,l2,(m[1]-m0[1])/dt);
    if(F.f1>1.1){ F.f1=1.1; F.a1=Math.min(0,F.a1); } const mx=Math.max(.68,l2); if(F.f2>mx){ F.f2=mx; F.a2=Math.min(0,F.a2); } for(const [w,b,z] of [['w1','b1',.5],['w2','b2',.45]]) if(Math.abs(F[w])>z){ F[w]=z*Math.sign(F[w]); F[b]*=-.2; } }
   F.m=m; const e=uklad(F.w1,F.w2); F.f1=Math.max(F.f1,e[0]); F.f2=Math.max(F.f2,e[1]); }
  const d1=kier(r,s,F.f1,F.w1); S.kB=d1.multiplyScalar(LC).add(A); S.lq=obr(kier(r,s,F.f2,F.w2),s); S.lp=S.kB.clone().sub(LUG.clone().applyQuaternion(S.lq)); S.kL=kier(r,s,Math.max(F.f1,.02),F.w1).multiplyScalar(LC).add(A); S.F=F; };
 const RU0=.099, RU1=.122;
 S.krok=(p,P,dt,cz)=>{ const q=p.q.map(a=>a.clone()); p={...p,q}; const W=RUCH.pozycje(p.root,q); let sh=W[6]; const b=sm(0,1,P.bi), w=sm(0,1,P.w)*(1-b), c=Math.cos(P.f*2*Math.PI-.38), z=sm(0,1,P.mz);
  // rozglądanie: w spokojnym staniu co kilkanaście sekund unosi lampę na parę sekund
  const spok=P.v<.02&&!P.ob&&P.mz<=0; if(S.auto){ S.czas=spok&&S.tryb?S.czas+dt:0; S.un0=S.czas%15>6&&S.czas%15<10.5?1:0; } const cu=spok&&S.tryb?S.un0:0; S.un+=Math.sign(cu-S.un)*Math.min(Math.abs(cu-S.un),dt/(cu?.95:.75)); const un=sm(0,1,S.un);
  const cp=S.tryb?0:1; S.pas+=Math.sign(cp-S.pas)*Math.min(Math.abs(cp-S.pas),dt/WID); if(S.pas>.3) P.st=Math.min(P.st,5); const wr=S.pas<.52;
  // gdzie jest dłoń względem barku: stanie, chód, bieg (łokieć zgięty, lampa blisko boku i prawie nieruchoma), zadyszka
  let T=[.168,-.442,.035]; T=lp(T,[.178,-.432,.050-.050*c],w); T=lp(T,[.208,-.366,.150-.040*c],b); T=lp(T,[.215,-.41,.13],z);
  let kd=lp([.05,-1,.03],[.05,-1,.14-.08*c],w), kn=[1,.08,.05]; kd=lp(kd,[.05,-.93,.36],b); kd=lp(kd,[.05,-1,.1],z); const lok=lp([.35,-.1,-1],[.42,-.1,-1],b);
  // spojrzenie na pasek: przy pierwszych razach zawsze, potem tylko czasem (wtedy trafia już z pamięci)
  if((S.tryb===0)!==S.byl0){ if(S.byl0!==undefined){ S.ile++; S.patrz=S.ile<=2||Math.random()<.5; } S.byl0=S.tryb===0; }
  const lw=S.patrz?sm(.03,.26,S.pas)*(1-sm(.66,.90,S.pas)):0; S.lw=lw; if(lw>0){ const ob=(y,x)=>e(0,y*lw,0).multiply(e(x*lw,0,0)), kl=e(0,13*lw,0), g1=e(0,7*lw,0); q[1]=g1.multiply(q[1]); for(const n of [2,6,7,8,9,10,11,18,19,20,21]) q[n]=kl.clone().multiply(q[n]); q[3]=ob(27,10).multiply(q[3]); for(const n of [4,5]) q[n]=ob(66,27).multiply(q[n]); W.splice(0,W.length,...RUCH.pozycje(p.root,q)); sh=W[6]; }
  const org=RUCH.stawy(q,1), N=reka(p,V(sh.x+T[0],sh.y+T[1],sh.z+T[2]),lok,kd,kn); let j=N.j;
  if(un>0){ const o=Math.sin(cz*1.1)*.05, R=reka(p,V(sh.x+.075+o,sh.y+.075,sh.z+.345),[.85,-.75,-.1],[-.18,.10,1],[-.1,1,-.10]); j=RUCH.mixSt(j,R.j,un); q[4]=e(0,(-4+o*260)*un,0).multiply(q[4]); q[5]=e(0,(-4+o*260)*un,0).multiply(q[5]); }
  // pasek: kółko szlufki jedzie z miednicą
  const qm=q[0], zM=v=>v.clone().sub(RUCH.P[0]).applyQuaternion(qm).add(p.root), kA=zM(KOLKO).add(V(0,-.0095,0)), kr=RAD.clone().applyQuaternion(qm), ks=STY.clone().applyQuaternion(qm); fizyka(kA,ks,kr,W,P,dt);
  if(S.pas>0){ const u=S.pas, cg=S.lp.clone().add(V(0,GY-.004,0)), kdp=[-.10*kr.x,-1,-.10*kr.z], knp=[kr.x,.12,kr.z], lp_=[.55,.05,-1]; let Tt=cg.clone().add(V(.02,.10,0)), R=null; for(let i=0;i<2;i++){ R=reka(p,Tt,lp_,kdp,knp); const X=RUCH.pozycje(p.root,R.q); Tt.add(cg.clone().sub(chw(X[8],R.q[8]))); } R=reka(p,Tt,lp_,kdp,knp);
   // przy przypiętej lampie wolna ręka idzie odrobinę szerzej
   const wych=s=>({...org,u:org.u.clone().applyAxisAngle(V(0,0,1),s).normalize()}), iq=S.lq.clone().invert(), odl=s=>{ const qq=q.map(x=>x.clone()); RUCH.naStawy(qq,1,wych(s)); const X=RUCH.pozycje(p.root,qq), ko=X[8].clone().sub(X[7]).normalize(), a=X[7], b=X[8].clone().addScaledVector(ko,.11); let m=9; for(let i=0;i<=6;i++){ const x=a.clone().lerp(b,i/6).sub(S.lp).applyQuaternion(iq), dx=Math.abs(x.x)-.072, dy=Math.abs(x.y-.088)-.086, dz=Math.abs(x.z-.018)-.072; m=Math.min(m,Math.hypot(Math.max(dx,0),Math.max(dy,0),Math.max(dz,0))+Math.min(0,Math.max(dx,dy,dz))-(i>3?.060:.056)); } return m; };
   let cel=SZ; if(u>.6) while(cel<.55&&odl(cel)<.036) cel+=.025; S.sz=S.sz===undefined?SZ:S.sz+(cel-S.sz)*(1-Math.exp(-dt*(cel>S.sz?40:2.5))); const or=wych(S.sz); const T0=V(sh.x+T[0],sh.y+T[1],sh.z+T[2]), T1=W[8].clone(), pop=u<.52, kk=pop?sm(.02,.42,u):1-sm(.64,.96,u), Tk=(pop?T0:T1).clone().lerp(Tt,kk).addScaledVector(kr,.075*Math.sin(Math.PI*kk)), D0=pop?[lok,kd,kn]:[[.35,-.1,-1],[.05,-1,.05],[1,.08,.05]], Rk=reka(p,Tk,lp(D0[0],lp_,kk),lp(D0[1],kdp,kk),lp(D0[2],knp,kk)); j=pop?Rk.j:RUCH.mixSt(Rk.j,or,sm(.70,1,u)); }
  const pal=[q[18].clone(),q[20].clone()].map((x,i)=>q[8].clone().invert().multiply(x)); RUCH.naStawy(q,1,j); chwyt(q); if(!wr){ const u=sm(.56,.70,S.pas); [18,20].forEach((n,i)=>q[n].slerp(q[8].clone().multiply(pal[i]),u)); }
  // uchwyt leży w zgięciu palców; lampa wisi na nim jak wahadło: na boki luźno, w przód i w tył przytrzymuje ją dłoń
  const X=RUCH.pozycje(p.root,q), R=q[8], g=chw(X[8],R), os=V(0,0,1).applyQuaternion(R), H=g;
  POST.updateMatrixWorld(); const gs=V(P.x+H.x*Math.cos(P.k)+H.z*Math.sin(P.k),H.y,P.z-H.x*Math.sin(P.k)+H.z*Math.cos(P.k));
  if(!S.x||S.x.distanceTo(gs)>.5||dt>.25){ S.x=gs; S.v.set(0,0,0); S.p.set(0,0,0); S.wr=wr; } else if(dt>0){ const v=gs.clone().sub(S.x).multiplyScalar(1/dt), ac=v.clone().sub(S.v).multiplyScalar(1/dt).clampLength(0,16); S.p.lerp(ac,Math.min(1,dt*20)); S.v=v; S.x=gs; const C=Math.cos(P.k), Z=Math.sin(P.k), ax=S.p.x*C-S.p.z*Z, az=S.p.x*Z+S.p.z*C, n=Math.ceil(dt/.01), d=dt/n, tl=1-.45*b; for(let i=0;i<n;i++){ S.va=(S.va+(-S.a*62-ax*3.0*tl)*d)*Math.exp(-3.4*d); S.a+=S.va*d; S.vf=(S.vf+(-S.f*95+az*2.4*tl)*d)*Math.exp(-6*d); S.f+=S.vf*d; } const og=(k,m)=>{ if(Math.abs(S[k])>m){ S[k]=Math.sign(S[k])*m; S['v'+k]*=-.3; } }; og('a',.24); og('f',.20); }
  // lampa nie wchodzi w nogę: gdy udo ją dotyka, odpycha ją na bok (przy pasku do tyłu)
  const lsr=(a,f)=>V(0,-.175,0).applyEuler(new THREE.Euler(f,0,a,'ZXY')).add(H), luzN=c=>{ let m=9; for(const [i,k,r] of [[12,13,.146],[15,16,.146],[13,14,.120],[16,17,.120]]){ const A=X[i], u=X[k].clone().sub(A), t=Math.max(-.1,Math.min(1,c.clone().sub(A).dot(u)/u.lengthSq())); m=Math.min(m,c.distanceTo(A.clone().addScaledVector(u,t))-r-.056); } return m; };
  let od=0; for(;S.pas<.5&&od<.75&&luzN(lsr(S.a+od,S.f))<0;) od+=.025; S.od=(S.od||0); S.od=od>S.od?S.od+(od-S.od)*Math.min(1,dt*40):S.od+(od-S.od)*Math.min(1,dt*9);
  // pałąk idzie za dłonią, korpus zawsze patrzy przed siebie
  const oh=Math.hypot(os.x,os.z), yw=oh>.2?Math.atan2(os.x,os.z):S.yaw; S.yaw=yw; const prz=Math.max(-.30,Math.min(.30,Math.atan2(-os.y,oh)))*.55, qg=new THREE.Quaternion().setFromEuler(new THREE.Euler(S.f+prz*(1-un),0,S.a-P.pr+S.od,'ZXY')), al=KP*sm(.06,.44,S.pas), qk=qg.clone().multiply(new THREE.Quaternion().setFromAxisAngle(V(0,1,0),al)), pk=V(0,-GY,0).applyQuaternion(qg).add(H);
  // wpięcie: dłoń donosi lampę na miejsce, lampa przechodzi na karabińczyk, a pałąk składa się dopiero, gdy palce puszczą
  const m=sm(.42,.58,S.pas), zl=2.27*sm(.66,.92,S.pas); L.poloz(pk.lerp(S.lp,m),qk.slerp(S.lq,m),(yw-al)*(1-m)-1.5708*m,zl);
  L.szl.position.copy(p.root); L.szl.quaternion.copy(qm); { const B=m>.5?S.kB:S.kL, y=kA.clone().sub(B).normalize(), x=kr.clone().addScaledVector(y,-kr.dot(y)).normalize(), zz=x.clone().cross(y); L.hak.quaternion.setFromRotationMatrix(M.makeBasis(x,y,zz)); L.hak.position.copy(kA).addScaledVector(y,-.044); }
  S.ost=p; return p; };
 // po ustawieniu postaci: miejsce światła i cieni w świecie
 S.swiatlo=(dt)=>{ if(S.lw>.45) POST.twarz(2); const wl=S.tryb===1&&S.pas<.35?1:0, ws=S.tryb===2&&S.pas<.35?1:0, k=Math.min(1,dt*18); S.wl=(S.wl||0)+(wl-(S.wl||0))*k; S.ws=(S.ws||0)+(ws-(S.ws||0))*k; ustawS(L,S.wl,S.ws); const p=S.ost; if(!p) return; const w=RUCH.pozycje(p.root,p.q), K=[[12,13,.085],[15,16,.085],[13,14,.075],[16,17,.075],[0,3,.125],[4,5,.10],[9,10,.050],[10,11,.045],[7,8,.035]]; POST.updateMatrixWorld(); K.forEach(([a,b,r],i)=>{ const A=w[a].clone().applyMatrix4(POST.matrixWorld), B=w[b].clone(); if(b===5) B.y+=.10; B.applyMatrix4(POST.matrixWorld); U.KA.value[i].set(A.x,A.y,A.z,r); U.KB.value[i].copy(B); }); };
 return S; };
const ustawS=(L,wl,ws)=>{ L.G.updateWorldMatrix(true,true); const m=L.kor.matrixWorld; U.LP.value.set(0,.109,0).applyMatrix4(m); U.LU.value.set(0,1,0).transformDirection(m); U.SP.value.set(0,.0385,.06).applyMatrix4(m); U.SD.value.set(0,-.19,1).normalize().transformDirection(m); const d=(wl+ws*.13)*(1.-.72*(U.jas||0)); U.LK.value.set(1,.915,.80).multiplyScalar(2.0*d); U.SK.value.set(1,.95,.87).multiplyScalar(3.4*ws*(1.-.72*(U.jas||0))); UL.wl.value=Math.min(1,wl+ws*.30); UL.ws.value=ws; L.po.visible=d>.01; const so=!L.po.material.depthTest; L.po.scale.setScalar((so?.62:.95)*(.35+.65*wl)); L.po.material.opacity=Math.min(1,wl*.8+ws*.22)*(so?.42:1); L.sn.visible=ws>.01; };
const beznikogo=()=>{ for(let i=0;i<NC;i++){ U.KA.value[i].set(0,-50,0,.01); U.KB.value[i].set(0,-51,0); } };
return {U,UL,GLSL,zrob,niesie,ustawS,beznikogo,GY}; })();
