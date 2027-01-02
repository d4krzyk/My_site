import json,re,io,base64
from PIL import Image,ImageChops
S='/tmp/claude-0/s/111232509825/scratchpad/'; O={}
sh=open(S+'gre/zdj.sh').read(); Q=[q.split(',') for q in re.search(r'Q=\((.*?)\)',sh)[1].split()]
I={}
for i,q in enumerate(Q):
    for s in 'ab':
        im=Image.open(S+f'gre/{s}{i}.png').convert('RGB'); rows=-(-len(q)//3); ch=im.height/rows
        for j,id in enumerate(q):
            x,y=j%3*904,round(j//3*ch); c=im.crop((x+3,y+26,x+898,round(y+ch)-4)); bg=Image.new('RGB',c.size,c.getpixel((2,c.height-3))); b=ImageChops.difference(c,bg).convert('L').point(lambda v:255*(v>10)).getbbox()
            m=14; b=(max(0,b[0]-m),max(0,b[1]-m),min(c.width,b[2]+m),min(c.height,b[3]+m)); c=c.crop(b)
            f=io.BytesIO(); c.save(f,'JPEG',quality=86,optimize=True); O[id+s]=base64.b64encode(f.getvalue()).decode(); I[id]=1
Image.MAX_IMAGE_PIXELS=None
ZB=dict(r_rest=dict(a=[('r_loze',(1120,360,760,480)),('r_stoly',(620,820,680,460))],b=[('r_loze',(1300,330,760,480)),('r_stoly',(520,740,820,520))]))   # zbliżenia: wycinki w układzie zdjęcia szerokiego na 2324 px
def wst(c,k): f=io.BytesIO(); c.save(f,'JPEG',quality=86,optimize=True); O[k]=base64.b64encode(f.getvalue()).decode()
for id in ('r_rest','r_antr','r_kaw'):
    for s in 'ab':
        im=Image.open(S+f'gre/d-{id}-{s}.png').convert('RGB'); k=im.width/2324
        for n,(x,y,w,h) in ZB.get(id,{}).get(s,[]): wst(im.crop([round(v*k) for v in (x,y,x+w,y+h)]),n+s); I[n]=1
        c=im.crop((3,26,im.width-3,im.height-3)); bg=Image.new('RGB',c.size,c.getpixel((2,c.height-3))); q=ImageChops.difference(c,bg).convert('L').point(lambda v:255*(v>10)).getbbox(); c=c.crop(q); c.thumbnail((1500,1100)); wst(c,id+s); I[id]=1
L='go_%s'
A=[
('re','Restauracja','Dwa piętra w wysunięciu, 30. i 31., ze skośną szybą na całą wysokość.',[
 ('r_rest','Sala główna','Loże po bokach, stoły z obrusami pośrodku, stoliki dla dwojga przy szybie. Na środku palma i fortepian.','r_rest'),
 ('r_loze','Loże z bliska','','r_loze'),('r_stoly','Stoły z bliska','','r_stoly'),
 ('r_antr','Antresola','Piętro wyżej, z widokiem na salę i okna. Balustrada jak na schodach.','r_antr'),
 ('r_bufet','Bufet śniadaniowy','Zimne i ciepłe dania na środku, kawa i herbata z samowaru przy ścianie.','r_bufet')]),
('ga','Gabinety','Cztery osobne pokoje do kolacji na 30. piętrze.',[
 ('r_gab1','Narożny, dla 8 osób','','r_gab1'),('r_gab2','Mały, dla 4 osób','','r_gab2'),('r_gab3','Podłużny, dla 4 osób','','r_gab3'),('r_gab4','Dla 6 osób, z sofą','','r_gab4')]),
('ba','Bary','Przy sali balowej na 28. piętrze i pod dachem na 32.',[
 ('r_bar_k','Bar koktajlowy','','r_bar_k'),('r_bufet_b','Bufet przy sali balowej','Obok baru winda na potrawy z kuchni piętro niżej.','r_bufet_b'),('r_bar_w','Bar z ciastami','','r_bar_w')]),
('wi','Kawiarnia i salon','Całe 32. piętro wysunięcia.',[
 ('r_kaw','Kawiarnia z widokiem','','r_kaw'),('r_salon','Salon z widokiem','Dawna sala kominkowa, bez kominka: cztery grupy sof, książki i luneta.','r_salon')]),
('za','Winiarnia i toalety','',[('r_wino','Winiarnia','Piętro 27., przy kuchni głównej.','r_wino'),('r_wc_m','Toaleta męska','','r_wc_m'),('r_wc_k','Toaleta damska','','r_wc_k')])]
P=json.load(open(S+'pok/pokoje.json')); N={}
def it(o):
    if isinstance(o,dict):
        if isinstance(o.get('id'),str) and 'n' in o: N[o['id']]=o['n']
        for v in o.values(): it(v)
    elif isinstance(o,list): [it(v) for v in o]
it(P)
def kr(id): n=N.get(id,'Łazienka'); n=n.split(': ')[-1] if ': ' in n else ('Łazienka' if 'lazienka' in id else 'Pokój'); return n[0].upper()+n[1:]
uz=[]
D=[]
for a,n,t,pp in A:
    R=[]
    for id,m,o,q in pp:
        q=q.split(); uz+=q; R.append(dict(id=id,n=m,t=o,w=[dict(n=kr(x) if x!=q[0] or 'salon' in kr(x).lower() or len(q)>2 else 'Pokój',i=[x+'a',x+'b']) for x in q]))
    D.append(dict(id=a,n=n,t=t,p=R))
assert set(uz)==set(I),set(I)^set(uz)
json.dump(D,open(S+'gre/s/dane.json','w'),ensure_ascii=False); json.dump(O,open(S+'gre/s/obrazy.json','w')); print(sum(map(len,O.values()))//1024,'KB',len(O))
css=re.search(r'<style>.*?</style>',open(S+'test/strona/index.html').read(),re.S)[0].replace('</style>','''#l{grid-template-columns:1fr;gap:28px}.ii{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:2px;background:#e9dcba}.ii figure{margin:0;display:grid;grid-template-columns:1fr 1fr;align-items:center;position:relative}.ii figcaption{position:absolute;left:10px;top:6px;color:#23304a;font-size:15px}.ii img{display:block;width:100%;height:min(300px,40vw);min-height:0;object-fit:contain;cursor:zoom-in;background:none;aspect-ratio:auto}@media(max-width:620px){.ii img{height:50vw}}.ii .g{grid-column:1/-1}.ii .g img{height:min(460px,56vw)}@media(max-width:620px){.ii .g{grid-template-columns:1fr}.ii .g img{height:72vw}}dialog{border:0;padding:0;background:#e9dcba;width:100vw;height:100dvh;max-width:none;max-height:none;overflow:auto}dialog img{display:block;margin:auto;min-height:0;width:max(100%,860px);max-width:1400px;height:auto;cursor:zoom-out}</style>''')
open(S+'gre/s/index.html','w').write('''<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Restauracja i bary</title><meta name="claude:search" content="Umeblowana restauracja, kawiarnia i bary fikcyjnego hotelu w stylu PRL, każde pomieszczenie z dwóch stron. Do każdego można wpisać uwagę i skopiować całość.">'''+css+'''</head><body><header><h1>Restauracja i bary</h1><p>Każde pomieszczenie widać z dwóch stron. Ściany od strony kamery są schowane, więc część mebli stoi do nas tyłem. Dotknij zdjęcia, żeby je powiększyć.</p><nav id="n" aria-label="Działy"></nav><p id="op">Wczytuję zdjęcia…</p></header><main id="l"></main>
<dialog id="d" aria-label="Powiększone zdjęcie"><img id="di" alt=""></dialog>
<div id="k" hidden><span id="ile"></span><button id="kop">Kopiuj uwagi</button><textarea id="w" hidden readonly aria-label="Lista uwag"></textarea></div>
<script>{
const $=i=>document.getElementById(i),es=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let D,B={},akt=0,U={};const KL='restauracja-1';try{U=JSON.parse(localStorage.getItem(KL)||'{}')}catch(e){}
const pas=()=>{const n=Object.keys(U).length;$('k').hidden=!n;$('ile').textContent='Twoje uwagi: '+n;$('w').hidden=true};
const rys=()=>{$('op').textContent=D[akt].t;$('n').innerHTML=D.map((z,i)=>`<button data-z="${i}" aria-pressed="${i===akt}">${z.n} (${z.p.length})</button>`).join('');
$('l').innerHTML=D[akt].p.map(x=>`<article><div class="t"><h2>${es(x.n)}</h2>${x.t?`<p style="margin:0">${es(x.t)}</p>`:''}</div><div class="ii">${x.w.map((w,j)=>`<figure class="g">${w.i.map((s,i)=>`<img src="${B[s]}" tabindex="0" alt="${es(x.n)}, ${es(w.n)}, widok ${i+1}">`).join('')}</figure>`).join('')}</div><div class="t"><input type="text" data-u="${x.id}" placeholder="Uwaga" aria-label="Uwaga: ${es(x.n)}" value="${es(U[x.id]||'')}"></div></article>`).join('')};
$('n').onclick=e=>{const b=e.target.closest('button');if(b){akt=+b.dataset.z;rys()}};
const duze=t=>{if(t.tagName!=='IMG')return;$('di').src=t.src;$('di').alt=t.alt;$('d').showModal()};$('l').onclick=e=>duze(e.target);$('l').onkeydown=e=>{if(e.key==='Enter')duze(e.target)};$('d').onclick=()=>$('d').close();
$('l').oninput=e=>{const i=e.target.dataset.u;if(!i)return;const v=e.target.value.trim();if(v)U[i]=v;else delete U[i];try{localStorage.setItem(KL,JSON.stringify(U))}catch(e){}pas()};
$('kop').onclick=async()=>{const t='RESTAURACJA '+JSON.stringify(U);$('w').value=t;try{await navigator.clipboard.writeText(t);$('kop').textContent='Skopiowane';setTimeout(()=>$('kop').textContent='Kopiuj uwagi',1500)}catch(e){$('w').hidden=false;$('w').select()}};
Promise.all(['dane.json','obrazy.json'].map(u=>fetch(u).then(r=>r.json()))).then(([d,O])=>{for(const k in O)B[k]=URL.createObjectURL(new Blob([Uint8Array.from(atob(O[k]),c=>c.charCodeAt(0))],{type:'image/jpeg'}));D=d;rys();pas()}).catch(()=>{$('op').textContent='Zdjęcia się nie wczytały. Odśwież stronę.'});
}</script></body></html>''')
