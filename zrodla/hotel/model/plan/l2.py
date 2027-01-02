# Nakłada poprawki konstrukcyjne na KOPIĘ planu pl16 (oryginału nie rusza). Lista LATY jest jednocześnie listą zmian do planu.
import os,re,shutil
T=os.path.dirname(os.path.abspath(__file__))+'/'; Z=T+'../../../hotel/pl16/'
for f in ('sens.cjs','kol0.cjs','trasy.cjs','strefy.cjs'): shutil.copy(Z+f,T+f)
s=open(Z+'hotel.js',encoding='utf8').read()
LATY=[ # (opis, stare, nowe)
('Pokoje: ścianka łazienki przy przedpokoju 4 cm w stronę łazienki, żeby drzwi 0,95 miały po 10 cm muru',"p=i%2?a+1.25:a+.09,q=i%2?POLA[i+1]-.09:POLA[i+1]-1.25;","p=i%2?a+1.40:a+.09,q=i%2?POLA[i+1]-.09:POLA[i+1]-1.40;"),
('Parter: okienko szatni i kiosku odsunięte od drzwi 1,05 (z 1,2–3 → 1,1–2,9; 5,05–6,1 → 4,85–5,9)',"[[1.2,3,1,2.4,'p'],dr(3.2,.95),[5.05,6.1,1,2.4,'p'],dr(6.3),","[[1.1,2.9,1,2.4,'p'],dr(3.2,.95),[4.85,5.9,1,2.4,'p'],dr(6.3),"),
('Piętra 13–17: ścianka między apartamentami x 11,2 → 11,35, żeby zmieściły się drzwi',"s('z',11.2,.3,12.5,.15);","s('z',t==='C'?11.3:11.2,.3,12.5,.15);"),
('Prawy bok: okno 10,125 → 9,975 (0,3 m od fugi 11,775)',"[10.125,12.425,0,0,","[9.975,12.425,0,0,"),
('Loggie: szyby 15,4–17,75 i 18,1–20,45 → 15,55–17,625 i 18,225–20,3 (0,3 m od fugi, słupek nie stoi przed szybą)',"i===2?[15.4,17.75,.15,3.2,'b']:i===3?[18.1,20.45,.15,3.2,'b']","i===2?[15.55,17.625,.15,3.2,'b']:i===3?[18.225,20.3,.15,3.2,'b']"),
('Parter, kawiarnia: te same dwa okna',"[15.4,17.75,.7,3.1,'o'],[18.1,20.45,.7,3.1,'o']","[15.55,17.625,.7,3.1,'o'],[18.225,20.3,.7,3.1,'o']"),
('Wykusz frontowy na osi 12,5: przejście 8,4–16,8 → 8,3–16,7',"[[8.4,16.8,0,3.25,'p']]","[[8.3,16.7,0,3.25,'p']]"),
('Piętro 1: ściany nad halą zlicowane z holem (x 7,35; z 12,45), od strony pokoi bez zmian',"s('z',7.2,.3,12.6,.25); s('x',12.6,8.1,17.9,.25,[]);","s('z',7.2125,.3,12.6,.275); s('x',12.5875,7.2,17.9,.275,[]);"),
('Piętro 1: prawa ściana holu zlicowana z holem (x 17,65)',"s('z',17.8,.3,33.3,.2,[dr(12.95,1.3)","s('z',17.775,.3,12.6,.25); s('z',17.8,12.6,33.3,.2,[dr(12.95,1.3)"),
('Strop nad holem: brzeg równo z licem ścian',"o=[[0,0],[7.2,0],[7.2,12.6],[17.7,12.6],[17.7,0],","o=[[0,0],[7.35,0],[7.35,12.45],[17.65,12.45],[17.65,0],"),
('Sale na dwa piętra: otwór w stropie równo z licem ścian',"p:R4(7.4,15.7,.4,n===4?9.6:12.4)","p:R4(7.325,15.7,.3,n===4?9.6:12.5)"),
('Klatka schodowa: otwór w stropie równo z licem ścian',"p:R4(11.0,14.2,28.4,33.2)","p:R4(10.925,14.275,28.4,33.3)"),
('Piwnica: bez drzwi do wind gości (goście 1 staje na 0–17); za nimi była ziemia',"s('z',.2,.4,33.2,.4,[prz(23.6,24.9,2.2),prz(27.5,28.8,2.2)],E);","s('z',.2,.4,33.2,.4,[],E);"),
('Windy: drzwi tylko tam, gdzie winda staje (goście 1: 0–17, goście 2: 0, 1 i od 19)',"[[23.6,24.9,0,2.2,'d'],[27.5,28.8,0,2.2,'d']],{win:1}","[...(n<12?[[23.6,24.9,0,2.2,'d']]:[]),...(n<2||n>12?[[27.5,28.8,0,2.2,'d']]:[])],{win:1}"),
('Piętro 33: ściany pod niecką stoją dokładnie pod jej ścianami i sięgają jej dna (były 15 cm obok i 5 cm za niskie)',
 "const m={v1:1.5}, wl=a=>[a,a+1.2,0,1.3,'d'];\n  s('z',12.45,4.45,24.55,.2,[wl(8),wl(20)],m); s('x',4.45,12.45,22.55,.2,[],m); s('z',22.45,4.45,11.7,.2,[],m); s('x',11.7,22.45,40.55,.2,[],m); s('z',40.55,11.7,24.55,.2,[wl(17)],m); s('x',24.55,12.45,40.55,.2,[wl(18),wl(31.2)],m);",
 "const m={v1:1.55}, wl=a=>[a,a+1.2,0,1.3,'d'];\n  s('z',12.85,4.7,24.3,.3,[wl(8),wl(20)],m); s('x',4.85,12.35,22.3,.3,[],m); s('z',22.15,4.7,12.05,.3,[],m); s('x',12.05,22.15,40.3,.3,[],m); s('z',40.15,11.9,24.3,.3,[wl(17)],m); s('x',24.15,12.7,40.3,.3,[wl(18),wl(31.2)],m);"),
('Piętro 33: ścianki przy niecce dociągnięte do jej ściany',"s('x',12.6,.4,12.35,.2,[dr(10.6,1.3)]); s('z',12.45,.35,4.35,.2,[dr(1.8)]);","s('x',12.6,.4,12.7,.2,[dr(10.6,1.3)]); s('z',12.45,.3,4.85,.2,[dr(1.8)]);"),
('Piętro 33: prawa ściana dochodzi do niecki z obu stron',"s('z',25.0,.3,11.6,.4,[prz(9.2,11.3)],{...E,pr:1}); s('z',25.0,24.6,GL,.4,","s('z',25.0,.3,11.9,.4,[prz(9.2,11.3)],{...E,pr:1}); s('z',25.0,24.3,GL,.4,"),
('Piętro 33: ściana zewnętrzna sięga stropu (było 12 cm mniej)',"n===27?H-.12:H","n===27?H:H"),
('Drzwi wewnętrzne szersze: 0,90–1,00 → 1,05 m; 0,75–0,85 → 0,95 m (tabela drzwi-popr.json; symetrycznie albo w stronę bez przeszkody)',"const pietro=n=>uloz(n).map(w=>w.e&&!w.l?{...w,v1:w.v1>H?2*H:n===27?H:H}:w);","const DP=/*DP*/{}; const pietro=n=>uloz(n).map(w=>({...w,h:w.h.map(q=>{ const r=DP[[n,w.o,w.c,q[0].toFixed(3)].join('|')]; return r&&q[4]==='d'?[r[0],r[1],...q.slice(2)]:q; })})).map(w=>w.e&&!w.l?{...w,v1:w.v1>H?2*H:H}:w);"),
]
import json,sys
exec(open(T+'laty2.py',encoding='utf8').read()) if os.path.exists(T+'laty2.py') else None
for o,a,b in LATY:
    assert s.count(a)==1,(s.count(a),o); s=s.replace(a,b)
if os.path.exists(T+'drzwi-popr.json') and 'bez' not in sys.argv: s=s.replace('/*DP*/{}',open(T+'drzwi-popr.json').read())
open(T+'hotel.js','w',encoding='utf8').write(s)
# meble, które muszą iść za oknami: [plik, stare, nowe]
MEB=[('B','OKN=[[10.125,11.625],[12.425,13.925],[15.4,17.75],[18.1,20.45]','OKN=[[9.975,11.475],[12.425,13.925],[15.55,17.625],[18.225,20.3]',1),
('B',"W('b_recznik',1.1,1.26,180,.95)","W('b_recznik',1.1,1.3,180,.95)",1),
('B','(i===2?[15.5,17.75]:i===3?[18.1,20.35]:OKN[i])','OKN[i]',1),
*[('D','{"id":"d_rurynis_670","x":%s,'%a,'{"id":"d_rurynis_670","x":%s,'%b,1) for a,b in ((36.02,36.45),(29.32,29.75),(22.62,23.05),(15.92,16.35))],
('D','{"id":"d_rurynis_638","x":33.85,"z":15.01','{"id":"d_rurynis_600","x":33.85,"z":15.2',1),
('D','"d_rurynis_638":{','"d_rurynis_600":{"w":6.0,"d":0.5,"h":0.6},"d_rurynis_638":{',1)]
exec(open(T+'meble2.py',encoding='utf8').read()) if os.path.exists(T+'meble2.py') else None
for l in 'ABCD': shutil.copy(Z+'wyp/%s.js'%l,T+'wyp/%s.js'%l)
for l,a,b,ile in MEB:
    p=T+'wyp/%s.js'%l; w=open(p,encoding='utf8').read(); assert w.count(a)==ile,(l,a,w.count(a)); open(p,'w',encoding='utf8').write(w.replace(a,b))
p=T+'wyp/D.js'; w=open(p,encoding='utf8').read(); w,ile=re.subn(r'\{"id":"d_filar","x":[^}]*\},?','',w); assert ile==30; open(p,'w',encoding='utf8').write(w)  # filarki pod niecką są w bryle
json.dump([l[0] for l in LATY]+['meble %s: %s → %s (%d×)'%m for m in MEB]+['meble D: 30 filarków d_filar usunięte, bo są w konstrukcji (0,5 × 0,5, do samego dna niecki)'],open(T+'zmiany.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
