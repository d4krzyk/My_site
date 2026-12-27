import json,base64,io,re,shutil
from PIL import Image
S='/tmp/hotel/'; L=json.load(open(S+'ids493.json')); V={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('o.txt')}
G=json.load(open(S+'tek/www-gotowe/lista.json')); O=[]
for i in range(17):
    im=Image.open(f'a/{i:02d}.png').convert('RGB'); b=io.BytesIO(); W=2400; 
    im=im.crop((0,0,2400,min(im.height,2000))); c=Image.new('RGB',(2400,(((im.height+200)//400) or 1)*400),'#cdb98f'); c.paste(im,(0,0)); 
    c.save(b,'JPEG',quality=74,optimize=True); O.append([base64.b64encode(b.getvalue()).decode(),c.height//400])
D=[[g,[[i,n,*V[i],L.index(i)] for i,n in x]] for g,x in G]
json.dump(dict(g=D),open('s/dane.json','w'),ensure_ascii=False); json.dump(O,open('s/obrazy.json','w'))
for f in('josefin.woff2','josefin-ext.woff2'): shutil.copy(S+'prob/s/'+f,'s/')
css=re.search(r'<style>.*?</style>',open(S+'test/strona/index.html').read(),re.S)[0].replace('</style>','''
#l{display:block;padding-left:16px;padding-right:16px}h2.g{font-size:28px;margin:26px 0 10px}.s{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.f{aspect-ratio:1;width:100%;border:0;border-radius:0;padding:0;background-color:#cdb98f;cursor:zoom-in;display:block;min-height:0}.t{padding:10px 12px 12px}h3{font-weight:600;font-size:21px;line-height:1.1;margin:0}.t p{margin:0;font-size:17px;line-height:1.3}
.wy{display:grid;grid-template-columns:1fr 1fr;gap:5px;margin-top:auto}.wy button{font-size:16px;min-height:44px;padding:3px 4px 0}article.zm{outline:3px solid var(--bo)}input[type=text]{margin:0}
dialog{border:0;padding:0;background:#23304aee;width:100vw;height:100dvh;max-width:none;max-height:none}dialog div{width:min(100vw,100dvh,800px);aspect-ratio:1;margin:auto;position:absolute;inset:0;cursor:zoom-out}
@media(max-width:620px){.s{grid-template-columns:1fr 1fr;gap:8px}.t{padding:8px}h3{font-size:19px}.t p{font-size:16px}header,#l{padding-left:10px;padding-right:10px}.wy button{font-size:15px}}</style>''')
open('s/index.html','w').write('''<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Przegląd starych mebli</title><meta name="claude:search" content="Przegląd 493 starych mebli fikcyjnego hotelu PRL: które zostają, które do poprawy, od nowa albo do wyrzucenia. Każdy ma zdjęcie obok postaci, powód i cztery przyciski decyzji.">'''+css+'''</head><body><header><h1>Przegląd starych mebli</h1><p>Przy każdym meblu jest moja propozycja i powód. Jeśli się zgadzasz, nic nie klikaj. Jeśli nie, wybierz inną decyzję albo dopisz uwagę, a na końcu skopiuj całość i wklej mi w rozmowie.</p><nav id="n" aria-label="Decyzje"></nav><p id="op">Wczytuję zdjęcia…</p></header><main id="l"></main>
<dialog id="d" aria-label="Powiększone zdjęcie"><div id="di"></div></dialog>
<div id="k" hidden><span id="ile"></span><button id="kop">Kopiuj zmiany</button><textarea id="w" hidden readonly aria-label="Lista zmian"></textarea></div>
<script>{
const $=i=>document.getElementById(i),es=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),KL='przeglad-mebli-1';
const Z=[['W','Wyrzucam','Wyrzucam','Mają już nowy odpowiednik, powtarzają inny mebel albo nie pasują do hotelu z PRL.'],['N','Od nowa','Od nowa','Rzecz jest potrzebna, ale ten model nie nadaje się do poprawiania.'],['P','Poprawiam','Poprawka','Dobry kształt, drobne zmiany. Każdy z nich dostanie też materiały z próbek i mniej szczegółów.'],['Z','Zostają','Zostaje','Kształt bez zmian. Zmieni się tylko materiał, tak jak w próbkach.']];
let D,B,akt='W',U={};try{U=JSON.parse(localStorage.getItem(KL)||'{}')}catch(e){}
const zap=()=>{try{localStorage.setItem(KL,JSON.stringify(U))}catch(e){}pas()},pas=()=>{const n=Object.keys(U).length;$('k').hidden=!n;$('ile').textContent='Twoje zmiany: '+n;$('w').hidden=true};
const tlo=i=>{const [u,r]=B[Math.floor(i/30)],p=i%30,w=Math.floor(p/6);return `background-image:url(${u});background-size:600% ${r*100}%;background-position:${p%6*20}% ${r>1?w/(r-1)*100:0}%`};
const kt=[];
const rys=()=>{const z=Z.find(z=>z[0]===akt);$('op').textContent=z[3];
$('n').innerHTML=Z.map(z=>`<button data-z="${z[0]}" aria-pressed="${z[0]===akt}">${z[1]} (${D.reduce((s,g)=>s+g[1].filter(x=>x[2]===z[0]).length,0)})</button>`).join('');
$('l').innerHTML=D.map(([g,x])=>{const y=x.filter(x=>x[2]===akt);return y.length?`<section><h2 class="g">${es(g)}</h2><div class="s">${y.map(([i,n,k,t,p])=>{const u=U[i]||{};return `<article data-i="${i}" class="${U[i]?'zm':''}"><button class="f" style="${tlo(p)}" data-p="${p}" aria-label="Powiększ: ${es(n)}"></button><div class="t"><h3>${es(n)}</h3><p>${es(t)}</p><div class="wy">${Z.slice().reverse().map(v=>`<button data-v="${v[0]}" aria-pressed="${(u.d||k)===v[0]}">${{Z:'Zostaje',P:'Popraw',N:'Od nowa',W:'Wyrzuć'}[v[0]]}</button>`).join('')}</div><input type="text" placeholder="Uwaga" aria-label="Uwaga: ${es(n)}" value="${es(u.u||'')}"></div></article>`}).join('')}</div></section>`:''}).join('')};
const ust=(a,f)=>{const i=a.dataset.i,u=U[i]||{};f(u);if(u.d||u.u)U[i]=u;else delete U[i];a.classList.toggle('zm',!!U[i]);zap()};
$('n').onclick=e=>{const b=e.target.closest('button');if(b){akt=b.dataset.z;rys()}};
$('l').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.p){$('di').style.cssText=tlo(+b.dataset.p);return $('d').showModal()}const a=b.closest('article');ust(a,u=>{if(b.dataset.v===akt)delete u.d;else u.d=b.dataset.v});for(const x of b.parentNode.children)x.setAttribute('aria-pressed',x===b)};
$('l').oninput=e=>ust(e.target.closest('article'),u=>{const v=e.target.value.trim();if(v)u.u=v;else delete u.u});
$('d').onclick=()=>$('d').close();
$('kop').onclick=async()=>{const N={Z:'zostaje',P:'popraw',N:'od nowa',W:'wyrzuć'},o={};for(const i in U)o[i]=[U[i].d&&N[U[i].d],U[i].u].filter(Boolean).join(': ');const t='PRZEGLAD '+JSON.stringify(o);$('w').value=t;try{await navigator.clipboard.writeText(t);$('kop').textContent='Skopiowane';setTimeout(()=>$('kop').textContent='Kopiuj zmiany',1500)}catch(e){$('w').hidden=false;$('w').select()}};
Promise.all(['dane.json','obrazy.json'].map(u=>fetch(u).then(r=>r.json()))).then(([d,O])=>{B=O.map(([b,r])=>[URL.createObjectURL(new Blob([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],{type:'image/jpeg'})),r]);D=d.g;rys();pas()}).catch(()=>{$('op').textContent='Przegląd się nie wczytał. Odśwież stronę.'});
}</script></body></html>'''.replace('const kt=[];\n',''))
