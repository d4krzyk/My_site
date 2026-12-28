import json,re,io,base64
from PIL import Image,ImageChops
S='/tmp/claude-0/s/111232509825/scratchpad/'; O={}
sh=open(S+'gpar/zdj.sh').read(); Q=[q.split(',') for q in re.search(r'Q=\((.*?)\)',sh)[1].split()]
I={}
for i,q in enumerate(Q):
    for s in 'ab':
        im=Image.open(S+f'gpar/{s}{i}.png').convert('RGB'); rows=-(-len(q)//3); ch=im.height/rows
        for j,id in enumerate(q):
            x,y=j%3*904,round(j//3*ch); c=im.crop((x+3,y+26,x+898,round(y+ch)-4)); bg=Image.new('RGB',c.size,c.getpixel((2,c.height-3))); b=ImageChops.difference(c,bg).convert('L').point(lambda v:255*(v>10)).getbbox()
            m=14; b=(max(0,b[0]-m),max(0,b[1]-m),min(c.width,b[2]+m),min(c.height,b[3]+m)); c=c.crop(b)
            f=io.BytesIO(); c.save(f,'JPEG',quality=86,optimize=True); O[id+s]=base64.b64encode(f.getvalue()).decode(); I[id]=1
L='go_%s'
A=[
('us','Usługi przy holu','Pokoje, do których z holu prowadzą okienka i drzwi: szatnia, kiosk, wymiana walut i fryzjer.',[
 ('szatnia','Szatnia','Stalowe stojaki na płaszcze, część jeszcze pusta, a numerki wiszą na tablicy.','szatnia'),
 ('kiosk','Kiosk','Według Twoich zdjęć: ciemne regały z towarem w rzędach i stalowy stojak na prasę.','kiosk'),
 ('wymiana','Wymiana walut','Obsługa siedzi przy okienku, drugie biurko jest do liczenia.','wymiana'),
 ('kasa','Kasa','Sejf i biurko kasjera, wejście tylko przez wymianę walut.','kasa'),
 ('fryzjer','Fryzjer','Wiszące szafki z lustrami i dwie suszarki, jak na Twoich zdjęciach.','fryzjer')]),
('ga','Bar i kawiarnia','Miejsca, w których goście siedzą, i zaplecze kawiarni.',[
 ('bar','Bar nocny','Mahoń, granatowe ściany, pikowany bar i bordowe kanapy.','bar'),
 ('kawiarnia','Kawiarnia','Jasny jesion, białe stoliki na rurce i lada z ciastami.','kawiarnia'),
 ('kuchnia_b','Kuchnia kawiarni','Stalowe stoły, kuchnia z okapem, dwie lodówki i zlew.','kuchnia_b')]),
('za','Biura i toalety','Za recepcją i przy pasażu.',[
 ('biuro','Biuro recepcji','Dwa biurka, szafy na akta i ściana w słomianą matę.','biuro'),
 ('kierownik','Gabinet kierownika','','kierownik'),
 ('wc_m','Toaleta męska','Kabiny to teraz osobny mebel, ten sam w obu toaletach.','wc_m'),
 ('wc_k','Toaleta damska','','wc_k'),
 ('wc_p','Przedsionek toalet','Stolik osoby pilnującej, duże lustro, znaki nad drzwiami.','wc_p')]),
('zp','Zaplecze','Nowe: pomieszczenia za barem i przy rampie dostaw.',[
 ('bagaz','Bagażownia','Regały na walizki, każda inna, waga i wózek.','bagaz'),
 ('sprzatanie','Sprzątanie i zsyp','Gospodarczy zlew, regał z zapasami i zsyp na pościel.','sprzatanie'),
 ('dostawy','Korytarz dostaw','','dostawy'),
 ('spizarnia','Spiżarnia i chłodnia','Beczki, słoje, worki i dwie białe chłodnie.','spizarnia'),
 ('przyjecie','Przyjęcie dostaw','Biurko, waga i towar czekający na rozwiezienie.','przyjecie')]),
('sw','Schody i windy','Nowe: według Twoich zdjęć.',[
 ('schody','Klatka schodowa','Lastryko, boazeria z listew i czarna balustrada, w której co czwarty pręt jest falisty.','schody'),
 ('winda_1','Winda pierwsza','Miodowa okleina, stalowe narożniki, panel z okrągłymi przyciskami, małe lustro.','winda_1'),
 ('winda_2','Winda druga','Ta sama kabina, panel po drugiej stronie.','winda_2')])]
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
json.dump(D,open(S+'gpar/s/dane.json','w'),ensure_ascii=False); json.dump(O,open(S+'gpar/s/obrazy.json','w')); print(sum(map(len,O.values()))//1024,'KB',len(O))
css=re.search(r'<style>.*?</style>',open(S+'test/strona/index.html').read(),re.S)[0].replace('</style>','''#l{grid-template-columns:1fr;gap:28px}.ii{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:2px;background:#e9dcba}.ii figure{margin:0;display:grid;grid-template-columns:1fr 1fr;align-items:center;position:relative}.ii figcaption{position:absolute;left:10px;top:6px;color:#23304a;font-size:15px}.ii img{display:block;width:100%;height:min(300px,40vw);min-height:0;object-fit:contain;cursor:zoom-in;background:none;aspect-ratio:auto}@media(max-width:620px){.ii img{height:50vw}}.ii .g{grid-column:1/-1}.ii .g img{height:min(460px,56vw)}@media(max-width:620px){.ii .g{grid-template-columns:1fr}.ii .g img{height:72vw}}dialog{border:0;padding:0;background:#e9dcba;width:100vw;height:100dvh;max-width:none;max-height:none;overflow:auto}dialog img{display:block;margin:auto;min-height:0;width:max(100%,860px);max-width:1400px;height:auto;cursor:zoom-out}</style>''')
open(S+'gpar/s/index.html','w').write('''<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Parter hotelu</title><meta name="claude:search" content="Umeblowany parter fikcyjnego hotelu w stylu PRL: szatnia, kiosk, bar, kawiarnia, fryzjer, biura i toalety, każde z dwóch stron. Do każdego można wpisać uwagę i skopiować całość.">'''+css+'''</head><body><header><h1>Parter hotelu</h1><p>Każde pomieszczenie widać z dwóch stron. Ściany od strony kamery są schowane, więc część mebli stoi do nas tyłem. Dotknij zdjęcia, żeby je powiększyć.</p><nav id="n" aria-label="Działy"></nav><p id="op">Wczytuję zdjęcia…</p></header><main id="l"></main>
<dialog id="d" aria-label="Powiększone zdjęcie"><img id="di" alt=""></dialog>
<div id="k" hidden><span id="ile"></span><button id="kop">Kopiuj uwagi</button><textarea id="w" hidden readonly aria-label="Lista uwag"></textarea></div>
<script>{
const $=i=>document.getElementById(i),es=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let D,B={},akt=0,U={};const KL='parter-1';try{U=JSON.parse(localStorage.getItem(KL)||'{}')}catch(e){}
const pas=()=>{const n=Object.keys(U).length;$('k').hidden=!n;$('ile').textContent='Twoje uwagi: '+n;$('w').hidden=true};
const rys=()=>{$('op').textContent=D[akt].t;$('n').innerHTML=D.map((z,i)=>`<button data-z="${i}" aria-pressed="${i===akt}">${z.n} (${z.p.length})</button>`).join('');
$('l').innerHTML=D[akt].p.map(x=>`<article><div class="t"><h2>${es(x.n)}</h2>${x.t?`<p style="margin:0">${es(x.t)}</p>`:''}</div><div class="ii">${x.w.map((w,j)=>`<figure class="g">${w.i.map((s,i)=>`<img src="${B[s]}" tabindex="0" alt="${es(x.n)}, ${es(w.n)}, widok ${i+1}">`).join('')}</figure>`).join('')}</div><div class="t"><input type="text" data-u="${x.id}" placeholder="Uwaga" aria-label="Uwaga: ${es(x.n)}" value="${es(U[x.id]||'')}"></div></article>`).join('')};
$('n').onclick=e=>{const b=e.target.closest('button');if(b){akt=+b.dataset.z;rys()}};
const duze=t=>{if(t.tagName!=='IMG')return;$('di').src=t.src;$('di').alt=t.alt;$('d').showModal()};$('l').onclick=e=>duze(e.target);$('l').onkeydown=e=>{if(e.key==='Enter')duze(e.target)};$('d').onclick=()=>$('d').close();
$('l').oninput=e=>{const i=e.target.dataset.u;if(!i)return;const v=e.target.value.trim();if(v)U[i]=v;else delete U[i];try{localStorage.setItem(KL,JSON.stringify(U))}catch(e){}pas()};
$('kop').onclick=async()=>{const t='PARTER '+JSON.stringify(U);$('w').value=t;try{await navigator.clipboard.writeText(t);$('kop').textContent='Skopiowane';setTimeout(()=>$('kop').textContent='Kopiuj uwagi',1500)}catch(e){$('w').hidden=false;$('w').select()}};
Promise.all(['dane.json','obrazy.json'].map(u=>fetch(u).then(r=>r.json()))).then(([d,O])=>{for(const k in O)B[k]=URL.createObjectURL(new Blob([Uint8Array.from(atob(O[k]),c=>c.charCodeAt(0))],{type:'image/jpeg'}));D=d;rys();pas()}).catch(()=>{$('op').textContent='Zdjęcia się nie wczytały. Odśwież stronę.'});
}</script></body></html>''')
