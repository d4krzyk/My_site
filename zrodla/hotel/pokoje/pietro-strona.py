import json,re,io,base64
from PIL import Image,ImageChops
S='/tmp/claude-0/s/111232509825/scratchpad/'; O={}
sh=open(S+'gpi/zdj.sh').read(); Q=[q.split(',') for q in re.search(r'Q=\((.*?)\)',sh)[1].split()]
I={}
DA=dict(d_lez=(180,300,360,240),d_bar=(1000,520,360,240)); DB=dict(d_lez=(880,420,450,300),d_bar=(280,290,360,240))
for i,q in enumerate(Q):
    for s in 'ab':
        im=Image.open(S+f'gpi/{s}{i}.png').convert('RGB'); rows=-(-len(q)//3); ch=im.height/rows
        for j,id in enumerate(q):
            x,y=j%3*904,round(j//3*ch); c=im.crop((x+3,y+26,x+898,round(y+ch)-4)); bg=Image.new('RGB',c.size,c.getpixel((2,c.height-3))); b=ImageChops.difference(c,bg).convert('L').point(lambda v:255*(v>10)).getbbox()
            m=14; b=(max(0,b[0]-m),max(0,b[1]-m),min(c.width,b[2]+m),min(c.height,b[3]+m)); c=c.crop(b)
            f=io.BytesIO(); c.save(f,'JPEG',quality=86,optimize=True); O[id+s]=base64.b64encode(f.getvalue()).decode(); I[id]=1
Image.MAX_IMAGE_PIXELS=None
for s in 'ab':   # taras: całość i zbliżenia z dużego zdjęcia; wycinki w układzie zdjęcia szerokiego na 1504 px
    im=Image.open(S+f'gpi/dach-{s}.png').convert('RGB'); k=im.width/1504
    for id,(x,y,w,h) in (('d_dach',(150,190,1210,650)),*(DA if s=='a' else DB).items()):
        c=im.crop([round(v*k) for v in (x,y,x+w,y+h)]); c.thumbnail((1500,1000)); f=io.BytesIO(); c.save(f,'JPEG',quality=86,optimize=True); O[id+s]=base64.b64encode(f.getvalue()).decode(); I[id]=1
L='go_%s'
A=[
('sa','Klub i sale','Dla gości: bilard, brydż, konferencje i biblioteka.',[
 ('p_klub','Klub: bilard i bar','Dwa stoły z różnym ułożeniem bil, stojak na kije i mahoniowy bar.','p_klub'),
 ('p_brydz','Sala brydżowa','Karty leżą na dwóch stołach, trzeci jest wolny.','p_brydz'),
 ('p_konf','Sala konferencyjna','Podium ze stołem prezydialnym i mównicą, ekran, rzutnik i sześć rzędów krzeseł.','p_konf'),
 ('p_bibl','Biblioteka','Jasny jesion, każda półka zastawiona inaczej, katalog i stojak na gazety.','p_bibl')]),
('bi','Biura','Dyrekcja i administracja przy osobnym korytarzu.',[
 ('p_dyrektor','Gabinet dyrektora','','p_dyrektor'),('p_ksieg','Księgowość','Tędy wchodzi się też do dyrektora.','p_ksieg'),('p_biuro','Biuro administracji','','p_biuro'),('p_kor','Korytarz przy biurach','','p_kor')]),
('le','Lekarz i zaplecze','',[
 ('p_lekarz','Gabinet lekarski','Kozetka, waga, tablica do badania wzroku.','p_lekarz'),('p_zabieg','Gabinet zabiegowy','','p_zabieg'),
 ('p_pokojowe','Pokój pokojowych i bielizna','','p_pokojowe'),('p_magazyn','Magazyn krzeseł','','p_magazyn'),('p_sprz','Sprzątanie i zsyp','','p_sprz')]),
('ho','Hol i toalety','',[('p_hol','Hol wind i korytarz','','p_hol'),('p_wc_k','Toaleta damska','','p_wc_k'),('p_wc_m','Toaleta męska','','p_wc_m')]),
('da','Dach','Nowy basen z tarasem i pomieszczenia w pawilonie.',[
 ('d_dach','Taras z basenem','Leżaki, pergola, bar, stoliki, natryski i stanowisko ratownika.','d_dach'),
 ('d_lez','Leżaki, brodzik i pergola','','d_lez'),('d_bar','Bar i stoliki','','d_bar'),
 ('d_reczniki','Ręczniki i ratownik','','d_reczniki'),('d_wc_m','Toaleta męska','','d_wc_m'),('d_wc_k','Toaleta damska','','d_wc_k')])]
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
json.dump(D,open(S+'gpi/s/dane.json','w'),ensure_ascii=False); json.dump(O,open(S+'gpi/s/obrazy.json','w')); print(sum(map(len,O.values()))//1024,'KB',len(O))
css=re.search(r'<style>.*?</style>',open(S+'test/strona/index.html').read(),re.S)[0].replace('</style>','''#l{grid-template-columns:1fr;gap:28px}.ii{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:2px;background:#e9dcba}.ii figure{margin:0;display:grid;grid-template-columns:1fr 1fr;align-items:center;position:relative}.ii figcaption{position:absolute;left:10px;top:6px;color:#23304a;font-size:15px}.ii img{display:block;width:100%;height:min(300px,40vw);min-height:0;object-fit:contain;cursor:zoom-in;background:none;aspect-ratio:auto}@media(max-width:620px){.ii img{height:50vw}}.ii .g{grid-column:1/-1}.ii .g img{height:min(460px,56vw)}@media(max-width:620px){.ii .g{grid-template-columns:1fr}.ii .g img{height:72vw}}dialog{border:0;padding:0;background:#e9dcba;width:100vw;height:100dvh;max-width:none;max-height:none;overflow:auto}dialog img{display:block;margin:auto;min-height:0;width:max(100%,860px);max-width:1400px;height:auto;cursor:zoom-out}</style>''')
open(S+'gpi/s/index.html','w').write('''<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pierwsze piętro i dach</title><meta name="claude:search" content="Umeblowane pierwsze piętro i dach z basenem fikcyjnego hotelu w stylu PRL, każde pomieszczenie z dwóch stron. Do każdego można wpisać uwagę i skopiować całość.">'''+css+'''</head><body><header><h1>Pierwsze piętro i dach</h1><p>Każde pomieszczenie widać z dwóch stron. Ściany od strony kamery są schowane, więc część mebli stoi do nas tyłem. Dotknij zdjęcia, żeby je powiększyć.</p><nav id="n" aria-label="Działy"></nav><p id="op">Wczytuję zdjęcia…</p></header><main id="l"></main>
<dialog id="d" aria-label="Powiększone zdjęcie"><img id="di" alt=""></dialog>
<div id="k" hidden><span id="ile"></span><button id="kop">Kopiuj uwagi</button><textarea id="w" hidden readonly aria-label="Lista uwag"></textarea></div>
<script>{
const $=i=>document.getElementById(i),es=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let D,B={},akt=0,U={};const KL='pietro-1';try{U=JSON.parse(localStorage.getItem(KL)||'{}')}catch(e){}
const pas=()=>{const n=Object.keys(U).length;$('k').hidden=!n;$('ile').textContent='Twoje uwagi: '+n;$('w').hidden=true};
const rys=()=>{$('op').textContent=D[akt].t;$('n').innerHTML=D.map((z,i)=>`<button data-z="${i}" aria-pressed="${i===akt}">${z.n} (${z.p.length})</button>`).join('');
$('l').innerHTML=D[akt].p.map(x=>`<article><div class="t"><h2>${es(x.n)}</h2>${x.t?`<p style="margin:0">${es(x.t)}</p>`:''}</div><div class="ii">${x.w.map((w,j)=>`<figure class="g">${w.i.map((s,i)=>`<img src="${B[s]}" tabindex="0" alt="${es(x.n)}, ${es(w.n)}, widok ${i+1}">`).join('')}</figure>`).join('')}</div><div class="t"><input type="text" data-u="${x.id}" placeholder="Uwaga" aria-label="Uwaga: ${es(x.n)}" value="${es(U[x.id]||'')}"></div></article>`).join('')};
$('n').onclick=e=>{const b=e.target.closest('button');if(b){akt=+b.dataset.z;rys()}};
const duze=t=>{if(t.tagName!=='IMG')return;$('di').src=t.src;$('di').alt=t.alt;$('d').showModal()};$('l').onclick=e=>duze(e.target);$('l').onkeydown=e=>{if(e.key==='Enter')duze(e.target)};$('d').onclick=()=>$('d').close();
$('l').oninput=e=>{const i=e.target.dataset.u;if(!i)return;const v=e.target.value.trim();if(v)U[i]=v;else delete U[i];try{localStorage.setItem(KL,JSON.stringify(U))}catch(e){}pas()};
$('kop').onclick=async()=>{const t='PIETRO '+JSON.stringify(U);$('w').value=t;try{await navigator.clipboard.writeText(t);$('kop').textContent='Skopiowane';setTimeout(()=>$('kop').textContent='Kopiuj uwagi',1500)}catch(e){$('w').hidden=false;$('w').select()}};
Promise.all(['dane.json','obrazy.json'].map(u=>fetch(u).then(r=>r.json()))).then(([d,O])=>{for(const k in O)B[k]=URL.createObjectURL(new Blob([Uint8Array.from(atob(O[k]),c=>c.charCodeAt(0))],{type:'image/jpeg'}));D=d;rys();pas()}).catch(()=>{$('op').textContent='Zdjęcia się nie wczytały. Odśwież stronę.'});
}</script></body></html>''')
