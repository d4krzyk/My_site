{
const $=i=>document.getElementById(i),T=THREE,R=new T.WebGLRenderer({canvas:$('c'),antialias:true,alpha:true,preserveDrawingBuffer:true}),TL=new T.TextureLoader(),MAT={},DANE={},GEO={};
R.outputEncoding=T.sRGBEncoding;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const OD={c_biurko:1,c_konsola:1,c_konsola_swiatel:1,a_stol_prez:1,a_mownica:1},kat0=n=>-.55+(OD[n]?Math.PI:0),RM=matchMedia('(prefers-reduced-motion:reduce)').matches,TEX=['drewno','listwa','obicie','obicie-g','kolory','zegar','dywan','lastryko','tapeta-b','wykladzina','parkiet','plytki','gres','posadzka'],czek=[];
const tx=n=>{let r;czek.push(new Promise(o=>r=o));const t=TL.load('t/'+n+'.png',r,undefined,r);t.encoding=T.sRGBEncoding;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;if(n==='kolory'){t.magFilter=t.minFilter=T.NearestFilter;t.generateMipmaps=false}return t};
const TT={};TEX.forEach(n=>TT[n]=tx(n));
const mat=m=>MAT[m]||(MAT[m]=m==='swiatlo'?new T.MeshLambertMaterial({color:0xfff0cf,emissive:0xc9a066,side:2}):m==='szklo'?new T.MeshPhongMaterial({color:0xa9d3df,shininess:60,specular:0x666666}):m==='metal'?new T.MeshPhongMaterial({map:TT.kolory,shininess:50,specular:0x777777}):new T.MeshLambertMaterial({map:TT[m]||TT.kolory,side:m==='lisc'?2:0}));
const S=new T.Scene();S.add(new T.HemisphereLight(0xffffff,0xb7a27c,.72));const L=new T.DirectionalLight(0xfff0da,.62);L.castShadow=true;L.shadow.mapSize.set(1024,1024);L.shadow.bias=-.0006;L.shadow.normalBias=.012;S.add(L,L.target);
const ziem=new T.Mesh(new T.PlaneGeometry(1,1),new T.ShadowMaterial({opacity:.24}));ziem.rotation.x=-Math.PI/2;ziem.receiveShadow=true;S.add(ziem);const K=new T.PerspectiveCamera(24,1,.05,120);
const plik=n=>n[0]==='w'?'W':{a:'A2',b:'B2',d:'D2'}[n[0]];
async function dane(f){return DANE[f]||(DANE[f]=Promise.all([fetch('m/'+f+'.json').then(r=>r.json()),fetch('m/'+f+'.bin').then(r=>r.arrayBuffer())]).catch(()=>[{},null]))}
async function model(n){if(GEO[n])return GEO[n];for(const f of n[0]==='c'?['C1','C2']:[plik(n)]){const[j,b]=await dane(f);if(!j[n])continue;const[sk,bb,tr,Q]=j[n],G=new T.Group();
 for(const[m,vo,nv,io,ni,us]of Q){const g=new T.BufferGeometry(),i16=new Int16Array(b,vo,nv*8),i8=new Int8Array(b,vo,nv*16),u16=new Uint16Array(b,vo,nv*8),P=new Float32Array(nv*3),N=new Float32Array(nv*3),U=new Float32Array(nv*2);
  for(let i=0;i<nv;i++){for(let k=0;k<3;k++){P[i*3+k]=i16[i*8+k]*sk;N[i*3+k]=i8[i*16+8+k]/127}U[i*2]=u16[i*8+6]*us;U[i*2+1]=u16[i*8+7]*us}
  g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(N,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(new T.BufferAttribute(nv<65536?new Uint16Array(b,io,ni):new Uint32Array(b,io,ni),1));const s=new T.Mesh(g,mat(m));s.castShadow=true;s.receiveShadow=true;G.add(s)}
 return GEO[n]={G,bb,tr}}return null}
let na=null;function wstaw(o){if(na)S.remove(na.G);na=o;S.add(o.G);const b=o.bb,r=Math.hypot(b[3]-b[0],b[4]-b[1],b[5]-b[2])/2;o.r=r;o.c=new T.Vector3((b[0]+b[3])/2,(b[1]+b[4])/2,(b[2]+b[5])/2);const c=L.shadow.camera;L.target.position.copy(o.c);L.position.set(o.c.x-r*1.6,o.c.y+r*2.6,o.c.z-r*1.5);c.left=c.bottom=-r*1.5;c.right=c.top=r*1.5;c.near=.1*r;c.far=r*7;c.updateProjectionMatrix();ziem.position.set(o.c.x,b[1]-.002,o.c.z);ziem.scale.setScalar(r*8)}
function rys(ob,wz,zb,w,h){K.aspect=w/h;const f=K.fov*Math.PI/360,d=na.r*1.06/Math.sin(Math.min(f,Math.atan(Math.tan(f)*K.aspect)))/zb;K.near=Math.max(.02,d-na.r*3);K.far=d+na.r*8;K.updateProjectionMatrix();K.position.set(na.c.x+Math.sin(ob)*Math.cos(wz)*d,na.c.y+Math.sin(wz)*d,na.c.z-Math.cos(ob)*Math.cos(wz)*d);K.lookAt(na.c);R.render(S,K)}
let LI=[],dz=0,Z={};try{Z=JSON.parse(localStorage.getItem('meble-uwagi')||'{}')}catch(e){}
const zapisz=()=>{try{localStorage.setItem('meble-uwagi',JSON.stringify(Z))}catch(e){}const n=Object.keys(Z).length;$('pasek').hidden=!n;$('ile').textContent='Do poprawy: '+n;$('wynik').hidden=true;document.querySelectorAll('#siatka button').forEach(b=>b.classList.toggle('zazn',b.dataset.n in Z))};
let bieg=0;async function dzial(i){dz=i;const m=++bieg;[...$('dzialy').children].forEach((b,k)=>b.setAttribute('aria-pressed',k===i));const[g,q]=LI[i];$('tyt').textContent=g+' ';const s=document.createElement('small');s.textContent=q.length+' rzeczy';$('tyt').append(s);
 $('siatka').replaceChildren(...q.map(([n,t],k)=>{const b=document.createElement('button');b.dataset.n=n;const c=document.createElement('canvas');c.width=c.height=360;b.append(c,t);b.onclick=()=>otworz(k);return b}));zapisz();await Promise.all(czek);
 for(let k=0;k<q.length;k++){const o=await model(q[k][0]);if(m!==bieg)return;while($('okno').open)await new Promise(r=>setTimeout(r,200));if(m!==bieg)return;const c=$('siatka').children[k].firstChild;if(!o){const d=document.createElement('span');d.className='brak';d.textContent='W przygotowaniu';c.replaceWith(d);continue}
  R.setPixelRatio(1);R.setSize(360,360,false);wstaw(o);rys(kat0(q[k][0]),.42,1,360,360);c.getContext('2d').drawImage($('c'),0,0);if(k%3===2)await new Promise(r=>requestAnimationFrame(r))}
 if(m===bieg)document.documentElement.dataset.gotowe=i}
let ob=0,wz=.35,zb=1,kt=0,ruch=0,pq=0;const pal=new Map();
function klatka(){pq=0;if(!$('okno').open||!na)return;const w=$('duzy').clientWidth,h=$('duzy').clientHeight,p=Math.min(2,devicePixelRatio);R.setPixelRatio(p);R.setSize(w,h,false);if(!pal.size&&!RM&&performance.now()-ruch>1500){ob+=.006}rys(ob,wz,zb,w,h);if(!RM&&!pal.size)pros()}
const pros=()=>{if(!pq)pq=requestAnimationFrame(klatka)};
async function otworz(k){const q=LI[dz][1];kt=(k+q.length)%q.length;const[n,t]=q[kt],o=await model(n);if(!o)return;if(!$('okno').open)$('okno').showModal();wstaw(o);ob=kat0(n);wz=.35;zb=1;ruch=0;$('nazwa').textContent=t;$('uwaga').value=Z[n]||'';$('zaz').setAttribute('aria-pressed',n in Z);pros()}
const nn=()=>LI[dz][1][kt][0];$('zaz').onclick=()=>{const n=nn();if(n in Z)delete Z[n];else Z[n]=$('uwaga').value;$('zaz').setAttribute('aria-pressed',n in Z);zapisz()};
$('uwaga').oninput=()=>{const n=nn();if($('uwaga').value||n in Z){Z[n]=$('uwaga').value;$('zaz').setAttribute('aria-pressed',true);zapisz()}};$('pop').onclick=()=>otworz(kt-1);$('nast').onclick=()=>otworz(kt+1);$('zamk').onclick=()=>$('okno').close();
const c=$('c'),rus=()=>{ruch=performance.now();pros()};c.onpointerdown=e=>{c.setPointerCapture(e.pointerId);pal.set(e.pointerId,[e.clientX,e.clientY]);rus()};
c.onpointermove=e=>{const a=pal.get(e.pointerId);if(!a)return;const x=e.clientX,y=e.clientY;if(pal.size===2){const b=[...pal].find(p=>p[0]!==e.pointerId)[1];zb=Math.min(5,Math.max(.6,zb*Math.hypot(x-b[0],y-b[1])/Math.max(20,Math.hypot(a[0]-b[0],a[1]-b[1]))))}else{ob+=(x-a[0])*.009;wz=Math.min(1.5,Math.max(-.5,wz+(y-a[1])*.007))}pal.set(e.pointerId,[x,y]);rus()};
c.onpointerup=c.onpointercancel=e=>{pal.delete(e.pointerId);rus()};c.addEventListener('wheel',e=>{e.preventDefault();zb=Math.min(5,Math.max(.6,zb*Math.exp(-e.deltaY*.0015)));rus()},{passive:false});
c.onkeydown=e=>{const k={ArrowLeft:[-.15,0,1],ArrowRight:[.15,0,1],ArrowUp:[0,.12,1],ArrowDown:[0,-.12,1],'+':[0,0,1.15],'-':[0,0,1/1.15]}[e.key];if(!k)return;e.preventDefault();ob+=k[0];wz=Math.min(1.5,Math.max(-.5,wz+k[1]));zb=Math.min(5,Math.max(.6,zb*k[2]));rus()};addEventListener('resize',pros);
$('kopiuj').onclick=async()=>{const w=$('wynik');w.value='MEBLE '+JSON.stringify(Z);w.hidden=false;w.select();try{await navigator.clipboard.writeText(w.value);$('ile').textContent='Skopiowane. Wklej w rozmowie.'}catch(e){$('ile').textContent='Zaznacz i skopiuj tekst.'}};
let pew=0;$('czysc').onclick=()=>{if(!pew){pew=1;$('czysc').textContent='Na pewno?';setTimeout(()=>{pew=0;$('czysc').textContent='Wyczyść'},3000);return}Z={};pew=0;$('czysc').textContent='Wyczyść';zapisz()};
fetch('lista.json').then(r=>r.json()).then(j=>{LI=j;$('dzialy').append(...j.map(([g],i)=>{const b=document.createElement('button');b.textContent=g;b.onclick=()=>dzial(i);return b}));dzial(0)});
window.__kat={dzial,otworz};
}
