# Techniki BARWIONE: malowane jasną szarością z ciepłem i chłodem, potem mnożone przez barwę części. Średnia jasność (liniowo) zawsze 0.6.
from pedzle import *; import sys
def koniec(p,n,kon=.5,fak=.05,SR=.6):
    p.ogranicz(kon); p.faktura(fak); L=np.where(p.C<=.04045,p.C/12.92,((p.C+.055)/1.055)**2.4); L=np.clip(L*SR/L.mean((0,1)),0,1); L=np.clip(L*SR/L.mean((0,1)),0,1); p.C=np.where(L<=.0031308,L*12.92,1.055*L**(1/2.4)-.055); p.zapisz(n)
def emalia(): # lakier kładziony szerokim, płaskim pędzlem; grzbiety farby i kilka przetarć
    p=Plotno(512,512,'#cbc7c6',21); p.podmalowka(['#cdc9c6','#c8c4c6','#d0ccc7'],90,kat=pi/2,rozrzut=.12,kr=.5,suche=.3,wlos=.4); p.suchym('#dcd8d0',44,24,pi/2,.08,.24,6); p.suchym('#b4adb8',40,16,pi/2,.08,.16,6)
    for _ in range(26): p.kreska(p.r.uniform(0,512),p.r.uniform(0,512),pi/2+p.r.normal(0,.1),p.r.uniform(50,190),p.r.uniform(1.6,3.4),p.odcien('#ece8de'),kr=.4,suche=.7,luk=.03)
    p.laserunek('#a898b0',60,.12); koniec(p,'emalia')
def ceramika(): # szkliwo: akwarela, mokre w mokre, miękkie kałuże i rozmyte bliki
    p=Plotno(512,512,'#d2cfce',22); p.laserunek('#c4c0cc',80,.2); p.laserunek('#dcd8cd',70,.25,.1); p.kaluze('#c0bdc8',60,.1,.12,.07); p.mokro(26,40)
    for _ in range(12): p.kreska(p.r.uniform(0,512),p.r.uniform(0,512),pi/2+p.r.normal(0,.12),p.r.uniform(70,150),p.r.uniform(26,44),rgb('#dcdad6'),kr=.28,suche=.2,wlos=.2,luk=.02)
    p.mokro(12,30); koniec(p,'ceramika',.3,.015)
def plastik(): # gwasz: kryjące, równe łaty z miękkim łączeniem
    p=Plotno(512,512,'#cbc7c7',23); p.podmalowka(['#cdc9c7','#c5c1c6','#d3cec8'],110,kat=.5,rozrzut=.7,kr=.55,suche=.1,wlos=.18,brzeg=.08); p.gabka('#dcd7cf',30,.18,.2); p.mokro(9,24); p.tapuj('#dcd8d1',26,30,.12,.5,.4,wlos=.2); koniec(p,'plastik',.3,.03)
def blacha(): # metal: długie, zimne i ciepłe pasma bardzo suchym pędzlem, wszystkie w jedną stronę; duże blaty zostają spokojne
    p=Plotno(512,512,'#c4c3c7',24); p.podmalowka(['#c6c5c8','#c0bfc6','#cac7c5'],80,kat=pi/2,rozrzut=.03,kr=.5,suche=.3,wlos=.45); p.suchym('#dedcda',46,26,pi/2,.02,.24,9,luk=.01); p.suchym('#a8a6b2',42,22,pi/2,.02,.2,9,luk=.01); p.laserunek('#d2c6ba',60,.14,.2); p.laserunek('#aeb2c4',70,.14)
    for _ in range(16): p.kreska(p.r.uniform(0,512),p.r.uniform(0,512),pi/2+p.r.normal(0,.03),p.r.uniform(90,260),p.r.uniform(1.6,3),rgb('#e6e4e0'),kr=.22,suche=.7,luk=.01)
    koniec(p,'blacha',.35,.03)
def tkanina(): # len: krzyżowe, krótkie kreski w dwóch kierunkach, nierówne nitki
    p=Plotno(512,512,'#c0babd',25); r=p.r; p.podmalowka(['#c9c4c2','#b9b2bb'],70,kr=.6,rozrzut=pi)
    for k,f,n in (('#a79fae',0,900),('#d9d3c8',pi/2,1000),('#cfc9c6',0,900),('#e2dcd0',pi/2,420),('#b3abb6',pi/2,500)):
        for _ in range(n): p.kreska(r.uniform(0,512),r.uniform(0,512),f+r.normal(0,.05),r.uniform(16,46),r.uniform(3.4,6.4),p.odcien(k,.05),kr=r.uniform(.25,.6),suche=.5,wlos=.6,luk=.03)
    p.laserunek('#9c90a8',60,.16); koniec(p,'tkanina',.45,.05)
def plusz(): # frotte i runo: tysiące małych, krzywych dotknięć
    p=Plotno(512,512,'#a9a2ac',26); r=p.r
    for k,n,j in (('#b4adb4',1700,.6),('#c8c2c0',1900,.65),('#ddd7cd',1100,.6),('#ece6da',420,.5)):
        for _ in range(n): p.kreska(r.uniform(0,512),r.uniform(0,512),pi/2+r.normal(0,.55),r.uniform(8,15),r.uniform(5,8.5),p.odcien(k,.05),kr=j*r.uniform(.6,1),suche=.1,wlos=.3,luk=.3,docisk=(.8,1,.3))
    p.laserunek('#94889f',50,.14); koniec(p,'plusz',.45,.05)
def skora(): # skóra: gąbka, a na niej sieć krótkich, urywanych zmarszczek
    p=Plotno(512,512,'#c2bcbd',27); r=p.r; p.podmalowka(['#c6c0be','#b8b0b8'],90,kr=.55,rozrzut=pi,wlos=.25); p.gabka('#d9d3ca',12,.45,.12); p.gabka('#a69cab',9,.4,.2)
    for _ in range(230):
        x,y=r.uniform(0,512,2); f=r.uniform(0,2*pi); l=r.uniform(14,46); P=[(x,y)]
        for _ in range(3): f+=r.normal(0,.55); P.append((P[-1][0]+np.cos(f)*l/3,P[-1][1]+np.sin(f)*l/3))
        p.pociagnij(P,r.uniform(1.8,3.2),rgb('#857a8c'),kr=r.uniform(.25,.5),suche=.3,docisk=(.3,1,.1)); p.pociagnij(np.array(P)+[-1.3,-1.8],2,rgb('#ebe5da'),kr=.3,suche=.5,docisk=(.3,1,.1))
    p.laserunek('#e8ddcc',50,.2,.2); koniec(p,'skora',.45,.05)
def papier(): # papier: kreda i ołówek na ziarnistym podłożu, lekkie zagniecenia
    p=Plotno(512,512,'#d0ccc6',28); p.gabka('#c0b9ba',5,.25,.1); p.laserunek('#c4b49e',50,.22); p.suchym('#e6e2d8',50,26,.5,.8,.5,3); 
    for _ in range(12): x,y=p.r.uniform(0,512,2); p.kreska(x,y,p.r.uniform(0,pi),p.r.uniform(80,180),2.6,rgb('#a79ea6'),kr=.25,suche=.6,luk=.05); p.kreska(x+2,y+2,0,60,2,rgb('#f2efe6'),kr=.2,suche=.6)
    koniec(p,'papier',.5,.07)
def lisc(): # liść: nerw środkowy i boczne, mokra akwarela; u w poprzek, v od nasady
    p=Plotno(256,256,'#bdbdb2',29); r=p.r; p.podmalowka(['#c4c4b6','#aeb2a8'],50,kr=.6,kat=pi/2,rozrzut=.4); p.kaluze('#8f978c',26,.35,.2)
    for s in (-1,1):
        for i in range(8):
            y=236-i*29+r.normal(0,4); p.pociagnij([(128,y),(128+s*42,y-22+r.normal(0,4)),(128+s*104,y-62+r.normal(0,7))],r.uniform(3,5),p.odcien('#e6e6d2'),kr=.6,suche=.4,docisk=(1,.7,.1)); p.pociagnij([(128,y-14),(128+s*50,y-40),(128+s*100,y-78)],r.uniform(12,20),p.odcien('#94998e'),kr=.3,suche=.5,docisk=(.6,1,.2))
    p.pociagnij([(129,260),(126,180),(129,90),(127,-4)],7,rgb('#ecebd6'),kr=.75,suche=.2,docisk=(1,.8,.3)); koniec(p,'lisc',1,.04)
def szklo(): # szyba i lustro: chłodna akwarela i ukośne, nierówne bliki
    p=Plotno(512,512,'#a9c6cd',30); p.laserunek('#7fa3b4',80,.45); p.laserunek('#d3e4e2',60,.45,.1); p.mokro(24,40)
    for x,w,k in ((90,62,.5),(150,16,.4),(330,34,.36),(372,9,.4)):
        for t in range(3): p.pociagnij([(x-150,560),(x+20+p.r.normal(0,4),300),(x+190,40),(x+260,-40)],w*p.r.uniform(.7,1),rgb('#eef6f2'),kr=k*.6,suche=.5,wlos=.5,docisk=(.8,1,.7))
    p.faktura(.02); p.zapisz('szklo')
def lakier(): # emalia piecowa (lodówki, urządzenia, wózki): prawie gładka, rozmyte przejścia i pojedyncze miękkie bliki; duże płaszczyzny zostają spokojne
    p=Plotno(512,512,'#cdcac8',35); p.podmalowka(['#cfccc8','#ccc9ca'],120,kat=1.2,rozrzut=.3,kr=.5,suche=.1,wlos=.15); p.mokro(14,40); p.gabka('#d8d4cc',60,.1,.12)
    for _ in range(9): p.kreska(p.r.uniform(0,512),p.r.uniform(0,512),1.2+p.r.normal(0,.1),p.r.uniform(70,170),p.r.uniform(5,12),rgb('#e2dfd8'),kr=.16,suche=.7,wlos=.6)
    koniec(p,'lakier',.3,.02)
def swiatlo(): # abażur: ciepły papier prześwietlony od środka
    p=Plotno(256,256,'#f6d79c',31); p.podmalowka(['#f4d6a0','#eecb8e','#f8e0b2'],50,kat=pi/2,rozrzut=.15,kr=.6,suche=.4); p.suchym('#f0c286',24,20,pi/2,.08,.35,4); p.suchym('#fdeecb',22,12,pi/2,.08,.5,4); p.faktura(.05); p.zapisz('swiatlo')
def listwa(): # ciemny bordowy lakier: warstwy laserunku, wytarte światło, cienkie długie rysy pędzla
    p=Plotno(512,512,'#62222d',32); p.podmalowka(['#6a2530','#58202b','#742c35'],70,kat=pi/2,rozrzut=.08,kr=.7,suche=.35,wlos=.6); p.suchym('#98494c',30,22,pi/2,.05,.35,7); p.suchym('#3c1622',34,18,pi/2,.05,.4,6); p.laserunek('#7d3247',60,.25,.1); p.ogranicz(.5); p.faktura(.05); p.zapisz('listwa')
def beton():
    p=Plotno(512,512,'#cfc8bf',33); p.szpachla(['#d3ccc2','#c6bfb8','#dbd4c8'],70,46,.2,.9,.5); p.gabka('#b1a8a8',8,.35,.35); p.gabka('#e6dfd2',14,.3,.25); p.kaluze('#a79fa4',60,.16,.35,.06)
    for _ in range(46): q=p.r.uniform(1.4,4); x,y=p.r.uniform(0,512,2); p.kreska(x,y,p.r.uniform(0,pi),q*1.4,q,rgb('#83797f'),kr=.6,suche=0); p.kreska(x+.8,y+q*.6,0,q*1.6,1.3,rgb('#efe9dc'),kr=.5,suche=0)
    p.ogranicz(.45); p.faktura(.06); p.zapisz('beton')
if __name__=='__main__':
    W=sys.argv[1:] or 'emalia ceramika plastik blacha tkanina plusz skora papier lakier lisc szklo swiatlo listwa beton'.split()
    for n in W: globals()[n]()
