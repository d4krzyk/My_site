# WŁASNE MALUNKI CZĘŚCI D2: tarcze zegarów, rulony dywanów, płótna w pasy, drelich, kafelki, woda, kartki, wykrój. python mal_D2.py [nazwy]
from pedzle import *; import sys
def luk(p,cx,cy,r,a,b,n=14,dr=1.2): return [(cx+np.cos(t)*r+p.r.normal(0,dr),cy+np.sin(t)*r+p.r.normal(0,dr)) for t in np.linspace(a,b,n)]
def tarcza(n,z,luki): # akwarela na kremowym papierze, kreski podziałki stawiane pędzelkiem, każda inna; bez cyfr
    S=256; p=Plotno(S,S,'#efe7d6',z); r=p.r; c=S/2; p.podmalowka(['#f2ebdc','#ece4d5','#f4eee2'],90,kr=.4,rozrzut=pi,wlos=.2,suche=.1); p.laserunek('#ddcfb9',40,.3); p.mokro(14,30)
    for _ in range(3): a=r.uniform(0,2*pi); p.pociagnij(luk(p,c,c,117,a,a+5.2,26,1.6),r.uniform(10,15),p.odcien('#b9a99c'),kr=.35,suche=.4,docisk=(.4,1,.2))   # przyciemniony brzeg pod obręczą
    A0,A1=pi*.78,pi*2.22
    for a,b,k in luki: p.pociagnij(luk(p,c,c,78,A0+(A1-A0)*a,A0+(A1-A0)*b,12,1.),r.uniform(13,16),p.odcien(k,.03),kr=.82,suche=.25,wlos=.45,docisk=(.8,1,.7)); p.pociagnij(luk(p,c,c,82,A0+(A1-A0)*(a+.02),A0+(A1-A0)*(b-.05),10,1.2),5,np.clip(rgb(k)*1.25+.05,0,1),kr=.35,suche=.7)
    for i in range(9):
        t=A0+(A1-A0)*i/8+r.normal(0,.018); d=i%4==0; r0=(70 if d else 80)+r.normal(0,2); r1=104+r.normal(0,2); u=np.array([np.cos(t),np.sin(t)]); q=np.array([-u[1],u[0]])*r.normal(0,1.2); p.pociagnij([c+u*r1,c+u*(r0+r1)/2+q,c+u*r0],(9 if d else 5.5)*r.uniform(.85,1.15),p.odcien('#3a3440',.06),kr=.92,suche=.1,wlos=.3,docisk=(1,.9,.6))
    p.faktura(.05); p.zapisz(n)
def zwoj(n,K,J,z,B=('#b8996f','#a98a62','#c6aa82'),L='#6b4c3c'): # czoło zwiniętego dywanu: spirala z juty i runa, prowadzona wieloma krótkimi pociągnięciami
    S=256; p=Plotno(S,S,B[0],z); r=p.r; c=S/2; p.podmalowka(list(B),40,kr=.5,rozrzut=pi)
    obr=5.2; sp=lambda t,o=0:np.array([c+np.cos(t)*(12+t/(2*pi)*21+o),c+np.sin(t)*(12+t/(2*pi)*21+o)*.985]); t=0; fal=p.szum(30)
    while t<2*pi*obr:
        l=r.uniform(.5,1.1)*min(1.6,60/(12+t*3.3)); q=np.linspace(t-.08,t+l,6); w=r.normal(0,.5); p.pociagnij([sp(x,w+r.normal(0,.5)) for x in q],r.uniform(12.5,15),p.odcien(K,.09),kr=.92,suche=.12,wlos=.6,docisk=(.8,1,.7)); 
        if r.random()<.7: p.pociagnij([sp(x,-3+r.normal(0,.6)) for x in q[1:]],r.uniform(2.5,4.5),p.odcien(J,.08),kr=.5,suche=.5,wlos=.6)
        p.pociagnij([sp(x,8.6+r.normal(0,.5)) for x in q],r.uniform(2.6,4.4),p.odcien(L,.08),kr=r.uniform(.45,.8),suche=.3); t+=l*.85
    for _ in range(260): a=r.uniform(0,2*pi); d=np.sqrt(r.random())*122; p.kreska(c+np.cos(a)*d,c+np.sin(a)*d,a+r.normal(0,.5),r.uniform(5,9),r.uniform(2.5,4.5),p.odcien(J if r.random()<.5 else '#d9c29b',.08),kr=r.uniform(.12,.38),suche=.3)
    p.faktura(.05); p.zapisz(n)
def plotno_(p,jas='#f3ecdd',cie='#8a7c88',n=1300): # nitki lnu na wierzchu koloru
    r=p.r; S=p.w
    for _ in range(n): p.kreska(r.uniform(0,S),r.uniform(0,S),(0 if r.random()<.5 else pi/2)+r.normal(0,.05),r.uniform(10,26),r.uniform(2.4,4.4),p.odcien(jas if r.random()<.6 else cie,.05),kr=r.uniform(.05,.2),suche=.5,wlos=.6,luk=.03)
def pasy(n,K,J,z,W=((.0,.17),(.27,.15),(.50,.19),(.78,.13))): # płótno leżakowe: każdy pas malowany z ręki w kilku nakładających się ruchach, inna szerokość, falujący brzeg
    S=512; p=Plotno(S,S,'#ece2cd',z); r=p.r; p.podmalowka(['#efe6d3','#e5d9c3','#f3ecdc'],80,kr=.5,kat=pi/2,rozrzut=.2)
    for x,w in W:
        x,w=x*S+w*S/2,w*S; g=p.szum(46)[:,3]*4.5; h=p.szum(30)[:,9]*3
        for q in range(-1,2):
            y=r.uniform(0,S)
            while y<S*2.2: l=r.uniform(150,300); p.pociagnij([(x+q*w*.29+(g if q<1 else g*.6+h)[int(y+t*l)%S]+r.normal(0,.7),y+t*l) for t in np.linspace(0,1,8)],w*r.uniform(.40,.47),p.odcien(K,.06),kr=.86,suche=.12,wlos=.45,docisk=(.93,1,.9)); y+=l*.8
        for _ in range(7): y=r.uniform(0,S); p.kreska(x+r.uniform(-.35,.35)*w,y,pi/2+r.normal(0,.03),r.uniform(60,170),r.uniform(5,12),p.odcien(J,.05),kr=.3,suche=.7,wlos=.8,luk=.02)
        for s in (-1,1):  # cienka towarzysząca nitka, tylko miejscami
            if r.random()<.6: y=0
            else: continue
            while y<S: l=r.uniform(90,170); p.pociagnij([(x+s*(w*.5+13)+g[int(y+t*l)%S]+r.normal(0,.6),y+t*l) for t in np.linspace(0,1,6)],r.uniform(3,5.5),p.odcien(K,.08),kr=.6,suche=.5); y+=l*.95
    plotno_(p,n=2600); p.ogranicz(.75); p.faktura(.05); p.zapisz(n)
def drelich(): # pokrowiec materaca: potrójne niebieskie nitki na kremowym lnie, suchy pędzelek
    S=512; p=Plotno(S,S,'#e9e0cc',61); r=p.r; p.podmalowka(['#ece3d0','#e2d7c2','#f1eadb'],70,kr=.55,rozrzut=pi)
    for i,x0 in enumerate((44,126,216,300,384,470)):
        g=p.szum(50)[:,5]*3.5
        for d,w in ((-19,7),(0,17),(19,6.5)):
            y=r.uniform(0,90)-90
            while y<S: l=r.uniform(80,190); p.pociagnij([(x0+d+g[int(y+t*l)%S]+r.normal(0,.6),y+t*l) for t in np.linspace(0,1,7)],w*r.uniform(.8,1.2),p.odcien('#5673a0',.09),kr=r.uniform(.8,.95),suche=r.uniform(.05,.3),wlos=.5,docisk=(.9,1,.85)); y+=l*r.uniform(.8,.93)
    plotno_(p,n=2600); p.ogranicz(.6); p.faktura(.05); p.zapisz('d2-drelich')
def kafle(): # szkliwione płytki: każda to osobna kałuża akwareli o krzywym brzegu, fuga prześwituje spod spodu
    S=512; p=Plotno(S,S,'#e6e2d6',62); r=p.r; p.gabka('#cfc8bd',10,.4,.1); m=4; d=S/m; K=['#a9c1d4','#a2bbd0','#b2c8d8','#9db6cd','#aec3d2']
    for j in range(m):
        for i in range(m):
            x,y=(i+.5)*d,(j+.5)*d; h=d/2-3.4; q=[(sx*h+r.normal(0,1.3),sy*h+r.normal(0,1.3)) for sx,sy in ((-1,-.86),(-.86,-1),(0,-1),(.86,-1),(1,-.86),(1,0),(1,.86),(.86,1),(0,1),(-.86,1),(-1,.86),(-1,0))]; k=p.odcien(K[r.integers(5)],.035)
            M=p.plama([(x+a,y+b) for a,b in q],k,.96,1.3,1.4,12)
            with p.w_masce(M):
                for _ in range(3): p.kreska(x+r.normal(0,18),y+r.normal(0,18),r.uniform(0,pi),d*r.uniform(.7,1.2),d*r.uniform(.3,.5),np.clip(k*r.uniform(.93,1.09),0,1),kr=.4,suche=.1,wlos=.15,mokry=.5)
                L=[(x+a*.955,y+b*.955) for a,b in q]; L+=L[:2]; p.pociagnij(L,5,k*.80,kr=.38,suche=.3,wlos=.2)
                if r.random()<.45: continue
                f=r.uniform(-.9,.2); p.kreska(x-d*r.uniform(.12,.25),y-d*r.uniform(.12,.27),f,d*r.uniform(.25,.5),r.uniform(5,10),rgb('#e8f0f2'),kr=.5,suche=.35,wlos=.3,docisk=(.3,1,.2))
    p.faktura(.03); p.zapisz('d2-kafle')
def woda(): # basen: mokra akwarela i sieć jasnych, kołyszących się pętli światła malowanych pędzelkiem
    S=512; p=Plotno(S,S,'#6fb0cc',63); r=p.r; p.podmalowka(['#74b5cf','#64a5c6','#82bfd4'],110,kr=.6,rozrzut=.5,wlos=.2); p.laserunek('#4d8db8',70,.4,.1); p.laserunek('#9ad0dc',50,.35,.1); p.kaluze('#5597bf',44,.25,.2); p.mokro(16,40)
    from scipy.spatial import Voronoi
    P=[]
    while len(P)<30:
        q=r.uniform(0,S,2)
        if all(np.hypot(*(np.abs(q-a)-S*(np.abs(q-a)>S/2)))>62 for a in P): P.append(q)
        if r.random()<.0005: break
    T=np.array([a+np.array([i,j])*S for a in P for i in (-1,0,1) for j in (-1,0,1)]); V=Voronoi(T); 
    for a,b in V.ridge_vertices:
        if a<0 or b<0: continue
        A,B=V.vertices[a],V.vertices[b]; m=(A+B)/2
        if not(0<=m[0]<S and 0<=m[1]<S): continue
        if r.random()<.13: continue
        n_=np.array([-(B-A)[1],(B-A)[0]]); g=r.normal(0,.13); w=r.uniform(3,8)
        for w_,k,kr in ((w*2.6,'#a9dce2',.28),(w,'#e2f5f1',.62)): p.pociagnij([A,A*.7+B*.3+n_*g*.8,A*.3+B*.7+n_*g*.9,B],w_,p.odcien(k,.03),kr=kr*r.uniform(.6,1),suche=.35,wlos=.4,docisk=(1,r.uniform(.45,.8),1))
    p.mokro(5,16); p.tapuj('#eafaf6',9,26,.45,.5,.1); p.ogranicz(.6); p.faktura(.03); p.zapisz('d2-woda')
def kartki(): # cztery pionowe kartki: falki ołówkiem, rysunek domu kredkami, lista z ptaszkami, plan z barwnymi plamami; żadnych liter
    p=Plotno(512,768,'#efe9dc',64); r=p.r; X,Y=256,384; p.gabka('#dcd3c3',7,.3,.1); p.suchym('#faf6ec',40,30,.4,.8,.4,3)
    for x,y,k in ((0,Y,'#ecd6a2'),(X,Y,'#c9d6e2')): 
        M=np.zeros((768,512)); M[y:y+Y,x:x+X]=1
        with p.w_masce(M): p.naloz(np.ones((768,512))*.85,rgb(k)); p.podmalowka([k],90,34,kr=.4,rozrzut=1.2,suche=.15); p.gabka('#f3ecdc',9,.25,.2)
    def falka(x0,x1,y,k='#6d6676',w=3.4):
        x=x0
        while x<x1-12: l=min(r.uniform(18,46),x1-x); f=r.uniform(0,3); p.pociagnij([(x+t*l,y+np.sin(t*l*.5+f)*r.uniform(2.4,5)) for t in np.linspace(0,1,9)],w*r.uniform(.8,1.2),p.odcien(k,.08),kr=.75,suche=.3,wlos=.3); x+=l+r.uniform(6,12)
    for j in range(8): falka(34,222-(80 if j==7 else r.uniform(0,40)),84+j*34+r.normal(0,2))
    M=lambda P:[(X+a,b) for a,b in P]
    p.plama(M([(20,262),(80,246),(150,258),(236,240),(236,340),(20,340)]),'#a9a27c',.8,3,3); [p.kreska(X+r.uniform(34,220),r.uniform(272,328),r.normal(-1.4,.3),r.uniform(12,24),4,p.odcien('#8b8a66',.08),kr=.5,suche=.5) for _ in range(26)]
    p.plama(M([(82,172),(170,168),(172,286),(84,288)]),'#cf9a6c',.85,2.4,2.4); p.plama(M([(66,176),(126,112),(188,172)]),'#4f638c',.88,2.4,2.4); p.plama(M([(114,222),(138,221),(139,288),(115,288)]),'#6b4a4a',.85,2,1.6); p.kreska(X+99,206,.1,15,14,rgb('#e9dfb8'),kr=.8); p.kreska(X+155,204,0,14,14,rgb('#e9dfb8'),kr=.8)
    for q in range(12): p.kreska(X+r.uniform(30,226),r.uniform(44,96),r.normal(.05,.08),r.uniform(40,80),r.uniform(6,12),p.odcien('#8fb0cc',.06),kr=.5,suche=.8,wlos=.9)
    for j in range(6): y=Y+76+j*46+r.normal(0,3); p.pociagnij([(34,y-3),(42,y+8),(60,y-14)],5,rgb('#a34f45'),kr=.85,suche=.1); falka(78,200+r.uniform(-30,22),y)
    for j in range(5): y=Y+66+j*62; p.pociagnij([(X+28,y+r.normal(0,2)),(X+128,y+r.normal(0,3)),(X+228,y+r.normal(0,2))],3.2,p.odcien('#7d7a8c'),kr=.6,suche=.4)
    for x in (28,96,162,228): p.pociagnij([(X+x+r.normal(0,2),Y+62),(X+x+r.normal(0,3),Y+190),(X+x+r.normal(0,2),Y+316)],3.2,p.odcien('#7d7a8c'),kr=.6,suche=.4)
    for i,j,k in ((0,0,'#5f80ac'),(1,1,'#c0823f'),(2,0,'#c0823f'),(2,2,'#5f80ac'),(0,3,'#a8614f'),(1,2,'#f0e8d4')): p.kreska(X+62+i*66,Y+97+j*62,r.normal(0,.2),44,30,p.odcien(k,.05),kr=.75,suche=.3,wlos=.4)
    p.faktura(.06); Image.fromarray((np.clip(p.C,0,1)*255+.5).astype('uint8')).resize((512,512),3).save('/tmp/hotel/tek/t/d2-kartki.png')
def wykroj(): # papierowy wykrój: przerywana linia kredką krawiecką i kilka znaczków
    S=256; p=Plotno(S,S,'#ecdfc6',65); r=p.r; p.gabka('#d8c8ab',6,.3,.1); p.suchym('#f6eddb',36,16,.5,.8,.4,3); p.laserunek('#cdb48e',50,.2)
    P=_wygladz(np.array([(38,34),(120,22),(206,40),(186,110),(160,150),(196,214),(110,232),(34,222),(46,130),(38,34)],float),60); i=0
    while i<57: p.pociagnij(P[i:i+3]+r.normal(0,.6,(len(P[i:i+3]),2)),r.uniform(3.4,5),p.odcien('#4f6a96',.06),kr=.8,suche=.3); i+=r.integers(3,5)
    p.pociagnij([(112,60),(116,130),(110,196)],3.4,rgb('#9a5047'),kr=.7,suche=.3); [p.pociagnij([(112+s*12,176),(110,198)],3.4,rgb('#9a5047'),kr=.7,suche=.2) for s in (-1,1)]; p.faktura(.05); p.zapisz('d2-wykroj')
W={'tarcza':lambda:tarcza('d2-tarcza',51,[(.72,.98,'#a8463c')]),'tarcza2':lambda:tarcza('d2-tarcza2',52,[(.02,.34,'#6d8fb6'),(.70,.98,'#b5563f')]),'zwoj-c':lambda:zwoj('d2-zwoj-c','#9c4c38','#c4775c',53),'zwoj-g':lambda:zwoj('d2-zwoj-g','#35446e','#6278a6',54),'zwoj-m':lambda:zwoj('d2-zwoj-m','#b98a3a','#dbb468',55),'zwoj-n':lambda:zwoj('d2-zwoj-n','#5f86b4','#93b4d2',56),
 'zwoj-p':lambda:zwoj('d2-zwoj-p','#4f74a6','#7d9fc8',59,('#ece2cd','#e2d6bf','#f1e9d8'),'#8d8296'),'pasy-n':lambda:pasy('d2-pasy-n','#4f74a6','#7d9fc8',57),'pasy-c':lambda:pasy('d2-pasy-c','#a9553f','#cc8064',58,((.0,.17),(.25,.18),(.50,.16),(.75,.17))),'drelich':drelich,'kafle':kafle,'woda':woda,'kartki':kartki,'wykroj':wykroj}
if __name__=='__main__':
    from pedzle import _wygladz
    L=sys.argv[1:] or list(W)
    for n in L: W[n](); print(n,flush=True)
    podglad(['d2-'+n for n in L],'D2-mal',2 if len(L)<5 else 1,360,5)
