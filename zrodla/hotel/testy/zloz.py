import json,glob,re; from PIL import Image; from collections import Counter,defaultdict
UW=json.load(open('../uw/uwagi.json')); I=json.load(open('ids.json')); L=json.load(open('../kat/lista.json')); NM={a:b for g in L for a,b in g[1]}
G=json.load(open('../pok/pokoje.json')); R=[r for g in G for r in g[1]]; RN={r['id']:r['n'] for r in R}
KO={'km':'Miód','ko':'Orzech','kl':'Lakier i rurka'}
for r in RN:
    if r[:2] in KO and r[2]=='_': RN[r]+=', '+KO[r[:2]]
M={}; P={}
for f in glob.glob('d/m-*.json'): M.update(json.load(open(f)))
for f in glob.glob('d/p-*.json'): P.update(json.load(open(f)))
O=json.load(open('d/o.json'))
def il(n,a,b,c): return f'{n} {a if n==1 else b if n%10 in(2,3,4) and n%100 not in(12,13,14) else c}'
NZ={'blat':'blat','plaszcz':'płaszcz','szklanka':'szklanka','w_krzeslo':'krzesło','ksiazka':'książka','ks':'książka','butla':'butelka','sloj':'słoik','slój':'słoik','reczniki':'stos ręczników','zlozone':'złożona pościel','pudlo':'pudło','mis':'miś','talerz':'talerz','karton':'karton','worek':'worek','kregiel':'kręgiel','but':'but','karta':'karta','recznik':'ręcznik','kopula':'przykrycie'}
pl=lambda t:re.sub(r'[\wąćęłńóśźż]+',lambda m:NZ.get(m[0],m[0]),t)
def model(U):
    c=defaultdict(list); [c[u[1]].append(u[2]) for u in U if u[0]=='B']; X=[]
    for k,L_ in c.items():
        mm=[int(x) for t in L_ for x in re.findall(r'na (\d+) mm',t)]; mx=f', najgłębiej {max(mm)/10:.1f} cm'.replace('.',',') if mm else ''
        if k in('przenikanie przedmiotów','przedmiot w meblu'):
            kto=list(dict.fromkeys(pl(re.sub(r' wchodzi w część.*','',re.sub(r' na \d+ mm','',t)) if 'część' in t else re.sub(r' na \d+ mm','',t)) for t in L_)); kto=[re.sub(r'(.*) wchodzi w (.*)',lambda m:m[1]+' i '+m[2] if m[1]!=m[2] else m[1]+' w drugi egzemplarz',x) for x in kto]; X.append(('Przenikanie',('; '.join(kto[:3])+(' w głąb mebla' if k=='przedmiot w meblu' else ''))+(f' ({len(L_)} miejsc)' if len(L_)>4 else f' ({il(len(L_),"miejsce","miejsca","miejsc")})')+mx))
        elif k=='przedmioty wbudowane w mebel': X.append(('Przedmioty na stałe',pl(L_[0]).replace('×',' ×')))
        elif k=='pochylona atrapa': X.append(('Udawane pochylenie',f'{pl(L_[0].split(" ")[0])}: pochylenie wymodelowane na stałe, bez policzonego oparcia'+(f' ({len(L_)}×)' if len(L_)>1 else '')))
        elif k=='brak głębi':
            g=[float(x) for t in L_ for x in re.findall(r'tylko ([\d.]+) cm',t)]; X.append(('Brak wnętrza',f'{il(len(L_),"otwór","otwory","otworów")} to czarna płytka {min(g):.0f}'.replace('to czarna płytka 0','to czarna płytka 0,5')+(f'–{max(g):.0f}' if max(g)-min(g)>=1 else '')+' cm w głąb'))
        elif k=='przebicie na wylot': X.append(('Przenikanie',f'części przechodzą na wylot przez bryłę ({il(len(L_),"miejsce","miejsca","miejsc")})'))
        elif k=='ruch': X.append(('Nie działa','; '.join(re.sub(r' o część.*','o ramę',t).replace('zaczepiao','zaczepia o') for t in L_)))
        elif k=='kran': X.append(('Nie działa','woda z kranu trafia na brzeg, a nie do misy'))
        else: X.append(('Nie pasuje do postaci','; '.join(t.replace('.',',') for t in L_)))
    return X
KAT={'kolizja mebli':'Kolizja','kolizja z parapetem':'Kolizja','wchodzi w ścianę':'Kolizja','poza pokojem':'Rzecz z sąsiedniego pokoju','identyczna zawartość':'Powtórka','sprzęt odwrócony':'Zły kierunek','przodem do ściany':'Zły kierunek','krzesło tyłem lub bokiem do stołu':'Zły kierunek','zastawione drzwi':'Zastawione drzwi','nie da się podejść':'Brak dojścia','brak przejścia':'Brak dojścia','lewituje':'Lewituje','nie pasuje do pokoju':'Bez sensu tutaj','chodnik nie w osi drzwi':'Dywan','dywan poza podłogą':'Dywan','szczelina przy ścianie':'Szczelina','zasłonięte okno':'Zastawione okno'}
nm=lambda t:re.sub(r'\b[abcdgnw]_[A-Za-z0-9_]+',lambda m:(lambda x:x[0].lower()+x[1:])(NM.get(m[0],{'w_fotel':'Fotel'}.get(m[0],m[0]))),t)
ST={'n':'ściana północna','s':'ściana południowa','w':'ściana zachodnia','e':'ściana wschodnia'}
def czysc(t):
    t=nm(t); t=re.sub(r'^do (.*?) nie ma dojścia',r'\1: nie ma dojścia',t); t=re.sub(r' \(([nsew]), [\d.–]+\)',lambda m:', '+ST[m[1]],t); t=re.sub(r' \(([nsew])\)',lambda m:', '+ST[m[1]],t); t=re.sub(r'drzwiami ([nsew]) [\d.–]+',lambda m:'drzwiami, '+ST[m[1]],t); t=re.sub(r'w ścianę ([nsew]) ','w ścianę ',t); t=re.sub(r'^(.*?) wchodzi w (?!ścianę|parapet)(.*?) na ([\d.]+ cm)',r'\1 i \2: nachodzą na siebie na \3',t); t=re.sub(r'(\d)\.(\d)',r'\1,\2',t); return pl(re.sub(r'([^\W\d])×(\d)',r'\1 ×\2',t))
def pokoj(U):
    c=Counter((KAT.get(u[1],u[1]),czysc(u[2])) for u in U if u[0]=='B'); return [(a,b+(f' (×{n})' if n>1 else '')) for (a,b),n in c.items()]
def otw(U): return [('Otwór',f'{czysc(u[2])}') for u in U if u[1] in('mebel nachodzi na otwór','za blisko narożnika','skrzydła drzwi zderzają się')]
def zdj(n,kat): 
    k=I.index(n); im=Image.open(f'a/{k//30:02d}.png').convert('RGB'); x,y=k%30%6*303,k%30//6*303; im.crop((x,y+16,x+300,y+300)).save(f'strona/m/{n}.jpg',quality=84); return f'm/{n}.jpg'
ME=[]
for n in I:
    X=model(M.get(n,[])); 
    if X or n in UW: ME.append(dict(id=n,n=NM[n],i=zdj(n,'m'),e=X,u=n in UW))
PO=[]
for k,r in enumerate(R):
    n=r['id']; X=pokoj(P[n])+list(dict.fromkeys(otw(O[n]))); im=Image.open(f'pk/{k//10}.png').convert('RGB'); x,y=k%10%2*644,round(k%10//2*438.2); im.crop((x,y+18,x+640,y+434)).save(f'strona/p/{n}.jpg',quality=82)
    if X or n in UW: PO.append(dict(id=n,n=RN[n],i=f'p/{n}.jpg',e=X,u=n in UW))
OT=[]
C=Counter(u[1] for U in O.values() for u in U); PK=lambda t:len({k for k,U in O.items() if any(u[1]==t for u in U)})
W=[('k7',(360,190,640,590),'parapet','Parapety migoczą','Drewno parapetu i tynk leżą dokładnie w tej samej płaszczyźnie, więc przebijają się nawzajem.','nakładające się powierzchnie'),
('k5',(350,170,790,640),'okna','Okna bez obramowania','Tynk kończy się gołą krawędzią, a lamperia i listwa urywają się kilka centymetrów przed oknem.','brak opaski'),
('k6',(430,280,830,680),'listwy','Listwy nie dochodzą do otworów','Listwa kończy się 1,2 cm przed opaską drzwi, a przy oknach nawet 8 cm.','przerwa w listwie'),
('k2',(310,190,720,710),'klamka','Klamka tylko namalowana','Drzwi mają klamkę na obrazku. Powinna być prawdziwa, na wysokości dłoni postaci (ok. 1,05 m).','brak prawdziwej klamki'),
('k1',(470,320,690,680),'prog','Szpara pod drzwiami','Podłoga kończy się przy ścianie, a drzwi są cofnięte, więc pod nimi widać jasny pasek.','brak progu'),
('k3',(210,400,540,760),'okienko','Okienka w ścianie','Boki obramowania schodzą do samej podłogi, a okienko nie ma półki.','opaska do podłogi pod okienkiem')]
for f,b,n,t,o,k in W: im=Image.open(f+'.png').convert('RGB').crop(b); im.save(f'strona/o/{n}.jpg',quality=88); OT.append(dict(id='o_'+n,n=t,i=f'o/{n}.jpg',e=[('',o),('Gdzie',f'{il(C[k],"miejsce","miejsca","miejsc")}, {il(PK(k),"pokój","pokoje","pokoi")}')],u=0))
SY=[('Lodówki jak z Ameryki lat 50.','Zaokrąglone, z chromowanymi uchwytami. W PRL były proste, kanciaste i niskie.',['b_lodowka','c_lodowka','a_lodowka','d_lodowka']),
('Szafa grająca w stylu lat 40.','Łuk ze świecącymi rurami to amerykański wzór. Proponuję prostą skrzynię z lat 70.',['c_szafa_grajaca']),
('Umywalki w kształcie misek na blacie','To współczesna moda. W PRL były wpuszczone w blat albo wisiały na ścianie.',['c_umywalki2']),
('Wanna na nóżkach','Wygląda na przedwojenną. Proponuję zabudowaną, z płytkami z przodu; wtedy znika też kłopot z nogami.',['b_wanna']),
('Pałacowe i bajkowe kształty','Wygięte nogi konsoli, falowany pas nad ekranem, łuki parawanu i serce w krzesełku nie pasują do prostych mebli PRL.',['b_konsola','c_ekran_kina','b_parawan','c_krzeselko']),
('Ten sam obrazek wszędzie','Słońce, żaglówka i tęcza powtarzają się na gazetach, plakatach, flipperze i w kiosku. Potrzebne są różne, z epoki.',['c_gablota','a_stojak_gazety','c_stojak_gazet','a_regal_kiosk','c_fliper']),
('Jedna lampka w całym hotelu','Toczona nóżka i plisowany klosz stoją w recepcji, pokojach i gabinetach. Przydadzą się 3–4 wzory z lat 70.',['a_lampka','b_lampka','c_lampka']),
('Ubrania bez rękawów','W szatni wiszą worki, a nie płaszcze, a na wieszaku personelu ubrania mają jeden gruby pasek.',['c_wieszak_szatnia','d_wieszak']),
('Buty na półce jak kapcie z klinów','Nie przypominają butów postaci i są za duże na przegródkę.',['c_regal_butow'])]
for t,o,L_ in SY: [zdj(n,'m') for n in L_]
SY=[dict(id='s_%d'%i,n=t,e=[('',o)],ii=[(f'm/{n}.jpg',NM[n]) for n in L_],u=0) for i,(t,o,L_) in enumerate(SY,1)]
D=dict(o=OT,m=ME,p=PO,s=SY); json.dump(D,open('strona/dane.json','w'),ensure_ascii=False,indent=0)
B=lambda n:any(u[0]=='B' for u in M.get(n,[])); wyk=[n for n in UW if (n in M and B(n)) or (n in P and any(u[0]=='B' for u in P[n]+O[n]))]; print(len(ME),len(PO),'nowe meble',sum(B(n) and n not in UW for n in I),'nowe pokoje',sum(1 for r in PO if r['e'] and not r['u']),'uwagi wykryte',len(wyk),'z',len(UW),'niewykryte',[n for n in UW if n not in wyk])

import base64,os
json.dump({f'{d}/{f}':base64.b64encode(open(f'strona/{d}/{f}','rb').read()).decode() for d in 'mpo' for f in os.listdir('strona/'+d)},open('strona/obrazy.json','w'),indent=0)
