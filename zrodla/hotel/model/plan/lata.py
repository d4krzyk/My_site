# Nakłada poprawki konstrukcyjne na KOPIĘ planu pl16 (oryginału nie rusza). Lista LATY jest jednocześnie listą zmian do planu.
import os,re,shutil
T=os.path.dirname(os.path.abspath(__file__))+'/'; Z=T+'../../../hotel/pl16/'
for f in ('sens.cjs','kol0.cjs','trasy.cjs','strefy.cjs'): shutil.copy(Z+f,T+f)
s=open(Z+'hotel.js',encoding='utf8').read()
LATY=[ # (opis, stare, nowe)
('Pokoje: ścianka łazienki przy przedpokoju 4 cm w stronę łazienki, żeby drzwi 0,95 miały po 10 cm muru',"p=i%2?a+1.25:a+.09,q=i%2?POLA[i+1]-.09:POLA[i+1]-1.25;","p=i%2?a+1.29:a+.09,q=i%2?POLA[i+1]-.09:POLA[i+1]-1.29;"),
('Parter: okienko szatni 1,0–2,3; kiosk ma od holu tylko okienko 5,35–6,85',"[[1.2,3,1,2.4,'p'],dr(3.2,.95),[5.05,6.1,1,2.4,'p'],dr(6.3),","[[1,2.3,1,2.4,'p'],dr(3.0,.95),[5.35,6.85,1,2.4,'p'],"),
('Parter: drzwi kiosku w ścianie szatnia–kiosk (z 4,4)',"for(const z of [4.4,7.4,12.6,18.4]) s('x',z,.4,7.05,.15);","for(const z of [4.4,7.4,12.6,18.4]) s('x',z,.4,7.05,.15,z===4.4?[dr(5.7,.95)]:[]);"),
('Parter: lada szatni w zarysie',"[6.9,7.55,1.2,3,.08,'m',.94]","[6.9,7.55,1,2.3,.08,'m',.94]"),
('Parter: lada kiosku w zarysie',"[6.9,7.55,5.05,6.1,.08,'m',.94]","[6.9,7.55,5.35,6.85,.08,'m',.94]"),
('Piętra 13–17: ściana x 10,0 → 9,77 (korytarz szerszy o 23 cm), bo stała 2 cm od drzwi apartamentu',"else if(t==='C'){ s('z',10,12.6,22.6,.2,[dr(12.95)]); s('x',14.4,.4,9.9,.15,[dr(3)]); s('x',18.6,.4,9.9,.15,[dr(5)]);","else if(t==='C'){ s('z',9.77,12.6,22.6,.2,[dr(12.95)]); s('x',14.4,.4,9.67,.15,[dr(3)]); s('x',18.6,.4,9.67,.15,[dr(5)]);"),
('Tył, parter: ławka szatni w zarysie krótsza',"[6.4,7.9,30.1,31,.75,'m']","[6.4,7.6,30.1,31,.75,'m']"),
('Tył: zarys umywalki przy ściance',"[7.5,8,30.1,30.7,.85,'l'],[8.3,8.7,","[7.2,7.7,30.1,30.7,.85,'l'],[8,8.4,"),
('Tył, piętra 0–33: ścianka x 8,1 → 7,79; kończyła się 20 cm od krawędzi w świetle okna 7,9–10,1, teraz staje na filarze',"s('z',8.1,29.9,33.3,.18);","s('z',7.79,29.9,33.3,.18);"),
('Piętra 7–12: ściana x 5,2 dochodziła do środka okna 3,8–7,0; teraz od z 2,6, a wnęka przy oknie (5,2–7,2 × 0,3–2,6) należy do sypialni',"s('z',5.2,.3,12.5,.15,[dr(5.4),dr(10.6)]);","s('z',5.2,2.6,12.5,.15,[dr(5.4),dr(10.6)]); s('x',2.6,5.2,7.2,.15);"),
('Piętra 13–17: ściana z 14,4 kończyła się w powietrzu w świetle wykusza; dostaje filar, wykusz ma dwa przejścia',"[[8.6,18.2,0,3.25,'p']]","[[8.6,14.25,0,3.25,'p'],[14.55,18.2,0,3.25,'p']]"),
('Piętro 33: ściana x 14,4 dociągnięta do ściany z 26,6 (7,5 cm szczeliny)',"s('x',26.6,14.4,KON-.33,.2,","s('z',14.4,26.6,27,.25); s('x',26.6,14.4,KON-.33,.2,"),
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
('Drzwi 0,95 m w świetle (w murze 1,01 na ościeżnicę), wysokość w świetle 2,25 na piętrach gości, 2,10 na zapleczu (piętra −1, 7, 18, 27, 33); tabela drzwi-popr.json',"const pietro=n=>uloz(n).map(w=>w.e&&!w.l?{...w,v1:w.v1>H?2*H:n===27?H:H}:w);","const DP=/*DP*/{}; const pietro=n=>uloz(n).map(w=>({...w,h:w.h.map(q=>{ const r=DP[[n,w.o,w.c,q[0].toFixed(3)].join('|')]; return r&&q[4]==='d'?[r[0],r[1],q[2],r[2],q[4]]:q; })})).map(w=>w.e&&!w.l?{...w,v1:w.v1>H?2*H:H}:w);"),
('Wykusz boczny: przejścia 3,25 → 3,0 m wysokości, równo ze spodem jego stropu (był uskok 25 cm)',"[[8.6,14.25,0,3.25,'p'],[14.55,18.2,0,3.25,'p']]","[[8.6,14.25,0,3,'p'],[14.55,18.2,0,3,'p']]"),
('Wykusz frontowy: przejście 3,25 → 3,0 m wysokości, równo ze spodem jego stropu',"[[8.3,16.7,0,3.25,'p']]","[[8.3,16.7,0,3,'p']]"),
('Piętro 18: drzwi maszynowni x 13,0–14,4 → 11,2–12,6; tuż za progiem był otwór kanału wentylacyjnego w stropie',"s('x',22.6,.4,17.7,.2,[dr(13,1.4)]); return L; }","s('x',22.6,.4,17.7,.2,[dr(11.2,1.4)]); return L; }"),
]
import json,sys
exec(open(T+'laty2.py',encoding='utf8').read()) if os.path.exists(T+'laty2.py') else None
for o,a,b in LATY:
    assert s.count(a)==1,(s.count(a),o); s=s.replace(a,b)
D_="""/* mebel idzie za ścianką 8,1 -> 7,79 */;{const K=WYP%s.KATALOG,U=WYP%s.UKLAD;for(const n in U)U[n].forEach(m=>{if(m.z>29.9&&m.z<33.3&&m.x>7&&m.x<8.7){ if(/_wc$/.test(m.id)) m.x=7.19; else if(m.id==='c_umywalka'){ m.x=7.4; m.z=33.06; m.obr=0; } else if(m.x>7.6) m.x=+(m.x-.31).toFixed(3); } if(m.id==='b_plafon'&&m.x===7.3&&m.z===31.5) m.x=7.19; }); }"""
if os.path.exists(T+'drzwi-popr.json') and 'bez' not in sys.argv: s=s.replace('/*DP*/{}',open(T+'drzwi-popr.json').read())
open(T+'hotel.js','w',encoding='utf8').write(s)
# meble, które muszą iść za oknami: [plik, stare, nowe]
MEB=[('A',"a_tablica_kluczy:k(2.82,","a_tablica_kluczy:k(2.04,",1),('A',"a_szafka_recepcji:k(2.4,","a_szafka_recepcji:k(1.92,",1),('A',"m('a_lada_okienka',6.79,2.1,90)","m('a_lada_okienka',6.79,1.65,90)",1),
('A',"...[3.1,5.1].flatMap(x=>[m('a_regal_kiosk',x,4.66,180),m('a_regal_kiosk',x,7.14,0)])","...[2.75,4.6].map(x=>m('a_regal_kiosk',x,4.66,180)),...[3.1,5.1].map(x=>m('a_regal_kiosk',x,7.14,0))",1),
('A',"m('a_lada_okienka',6.79,5.4,90),m('a_hoker',6.35,5.5,270)","m('a_lada_okienka',6.79,6.4,90),m('a_hoker',6.35,6.4,270)",1),
('A',"m('a_kasa',6.75,4.82,90,1)","m('a_kasa',6.75,7.06,90,1)",1),
('B',"for(const x of [7.2,8.21,9.22]) W('b_regal',x,14.475,180); for(const z of [15.5,16.51]) W('b_regal',9.9,z,90);","for(const x of [7.165,8.165,9.165]) W('b_regal',x,14.475,180); for(const z of [15.5,16.51]) W('b_regal',9.67,z,90);",1),
('B',"W('b_szafa',9.9,z,90); W('b_szafa',7.15","W('b_szafa',9.67,z,90); W('b_szafa',7.15",1),
('B','OKN=[[10.125,11.625],[12.425,13.925],[15.4,17.75],[18.1,20.45]','OKN=[[9.975,11.475],[12.425,13.925],[15.55,17.625],[18.225,20.3]',1),
('D','{"id":"d_rozdzielacz_pion","x":11.5,"z":22.24,"y":0,"obr":0}','{"id":"d_rozdzielacz_pion","x":10.4,"z":15,"y":0,"obr":270}',1),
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
for l in 'ABCD': open(T+'wyp/'+l+'.js','a',encoding='utf8').write('\n'+D_%(l,l))
json.dump([l[0] for l in LATY]+['meble %s: %s → %s (%d×)'%m for m in MEB]+['meble B, C, D (reguła na końcu plików): WC przy tylnej ścianie idzie za ścianką 8,1 → 7,79 (sedes, umywalka do rogu, wózek i szafki o 31 cm w lewo)']+['meble D: 30 filarków d_filar usunięte, bo są w konstrukcji (0,5 × 0,5, do samego dna niecki)'],open(T+'zmiany.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
