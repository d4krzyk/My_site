# TEKSTURY B2: dywany (runo stawiane włos po włosie), chodnik, woda, klawisze, plecionka
from pedzle import *; import sys
def _fala(p,sig,a): return p.szum(sig)*a
def runo(p,M,PAL,n=9000,l=(7,13),g=(4.2,7.5),kat=pi/2,roz=.55,kr=.75,pod=True):   # M: mapa numerów barw; każdy kłaczek bierze barwę z miejsca, w którym rośnie, więc granice pól są wełniane, a nie wycięte
    r=p.r; h,w=M.shape
    if pod:   # osnowa: ciemniejszy, plamisty spód każdego pola, żeby między kłaczkami nie było widać obcej szarości
        for i,k in enumerate(PAL): p.naloz(gaussian_filter((M==i).astype(float),1.6,mode='wrap')*(.9+.1*p.pap),rgb(k[0])*(.80+.08*p.szum(5)[...,None]))
    for _ in range(n):
        x,y=r.uniform(0,p.w),r.uniform(0,p.h); i=M[int(y+r.normal(0,1.2))%h,int(x+r.normal(0,1.2))%w]; k=PAL[i]; k=k[r.integers(len(k))]
        p.kreska(x,y,kat+r.normal(0,roz),r.uniform(*l),r.uniform(*g),p.odcien(k,.055,.018),kr=kr*r.uniform(.6,1),suche=.12,wlos=.3,luk=.3,docisk=(.8,1,.35))
def pole(p,F,drga=5,sig=26):   # siatka współrzędnych z ręcznym drżeniem: F(x,y) zwraca numer barwy
    Y,X=np.mgrid[0:p.h,0:p.w].astype(float); X=X+p.szum(sig)*drga+p.szum(7)*1.1; Y=Y+p.szum(sig)*drga+p.szum(7)*1.1; return F(X,Y)
def oblok(X,Y,x0,x1,y0,y1,r):   # tępy prostokąt o mocno zaokrąglonych, nierównych rogach: odległość (ujemna w środku)
    cx,cy,a,b=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2-r,(y1-y0)/2-r; dx,dy=np.maximum(abs(X-cx)-a,0),np.maximum(abs(Y-cy)-b,0); return np.hypot(dx,dy)+np.minimum(np.maximum(abs(X-cx)-a,abs(Y-cy)-b),0)-r
G=['#3f5080','#4a5c8c','#364470']; PI=['#d6c3a2','#cbb591','#dfcfb2']; N=['#7690b6','#6a84ab','#86a0c2']; CE=['#a9674a','#b87456','#9a5a42']; MU=['#cda45a','#bf974f','#d8b26c']; BO=['#6d2836','#7a3140','#5f212f']; BJ=['#7f3947','#8a4350','#76323f']
def dywan():   # pokój: 1.76 x .88 m w pasie kafla 1.8 m; dwa zachodzące na siebie tępe obłe okienka jak z telewizora lat 70.
    p=Plotno(512,512,'#8c8a90',41); s=512/1.8; m=lambda v:256+v*s
    def F(X,Y):
        O=np.zeros(X.shape,int); O[oblok(X,Y,m(-.76),m(.76),m(-.37),m(.37),.16*s)<0]=1
        for x0,x1,a,b in ((-.69,-.02,-.30,.30),(.05,.69,-.30,.30)):
            d=oblok(X,Y,m(x0),m(x1),m(a),m(b),.15*s); O[d<0]=2 if x0<0 else 0
            for q,k in ((.075,1),(.135,0 if x0<0 else 2),(.205,3 if x0<0 else 1)): O[oblok(X,Y,m(x0+q*1.05),m(x1-q*1.05),m(a+q),m(b-q),(.15-q*.25)*s)<0]=k
        O[(abs(Y-256)>.52*s)]=1; return O
    M=pole(p,F,3.2); runo(p,M,[G,PI,N,CE],15000,(6,11),(3.6,6.2)); runo(p,M,[[*G,'#6076a8'],['#ebdfc6'],['#9db4d0'],['#c98a6a']],1500,(6,10),(2.4,4),kr=.45,pod=False); p.laserunek('#6a5a78',60,.08); p.faktura(.05); p.zapisz('b2-dywan')
def dywanD():   # apartament: 3.24 m; wielkie tępe łuki wychodzące z jednego rogu, jeden w drugim
    p=Plotno(512,512,'#8c8a90',43); s=512/3.24; m=lambda v:256+v*s
    def F(X,Y):
        A,B=abs(X-256)/s,abs(Y-256)/s; d0=np.maximum(np.maximum(A-1.49,B-1.08),(A*.70+B*.714-1.515))*s; O=np.zeros(X.shape,int); O[d0<0]=1; w=d0<-.05*s
        # od prawego dolnego rogu rozchodzą się obłe pola o rosnącym boku i różnych szerokościach
        for r_,k in ((2.62,0),(2.40,1),(2.24,3),(1.86,1),(1.72,2),(1.40,1),(1.27,0),(.98,1),(.86,3),(.50,1)):
            d=oblok(X,Y,m(1.75-r_),m(2.4),m(1.40-r_*.80),m(2.2),min(.42,r_*.36)*s); O[(d<0)&w]=k
        return O
    M=pole(p,F,4); runo(p,M,[G,PI,N,CE],19000,(5,9),(3.2,5.4)); runo(p,M,[['#6076a8'],['#ebdfc6'],['#9db4d0'],['#c98a6a']],2200,(5,8),(2,3.4),kr=.45,pod=False); p.laserunek('#6a5a78',70,.08); p.faktura(.05); p.zapisz('b2-dywan-luki')
def chodnik():   # korytarz: kafel 1.16 m w poprzek całej szerokości; bordo ton w ton, tępe ogniwa jak łańcuch, z boku jasna linia
    p=Plotno(512,512,'#6d2836',45); s=512/1.16; m=lambda v:256+v*s
    def F(X,Y):
        O=np.zeros(X.shape,int); a=abs(X-256); O[(a>.415*s)&(a<.458*s)]=1
        for k in (-1,0,1):
            for j,c in enumerate((-.29,.29)):
                d=oblok(X,Y,m(-.27+.03*j),m(.25+.03*j),m(c-.235)+k*512,m(c+.245)+k*512,.15*s); O[d<0]=2
                for q,v in ((.075,0),(.14,2)): O[oblok(X,Y,m(-.27+.03*j+q),m(.25+.03*j-q),m(c-.235+q)+k*512,m(c+.245-q)+k*512,(.15-q*.35)*s)<0]=v
        return O
    M=pole(p,F,4); runo(p,M,[BO,PI,BJ],15000,(8,14),(4.6,8)); runo(p,M,[['#8a4350'],['#e6d8bc'],['#985360']],1300,(7,12),(2.6,4.4),kr=.4,pod=False); p.laserunek('#3c1a30',60,.10); p.ogranicz(.85); p.faktura(.05); p.zapisz('b2-chodnik')
def woda():   # akwarela mokre w mokre: kałuże błękitu i miękka, nierówna siatka światła na dnie
    p=Plotno(512,512,'#a3c3d6',47); r=p.r; p.laserunek('#7fa9c6',90,.55); p.laserunek('#bcd6e0',70,.5,.1); p.laserunek('#8bb3cd',34,.35,.2); p.mokro(26,40)
    for _ in range(34):   # światło: krótkie, wygięte pociągnięcia, które czasem się spotykają
        x,y=r.uniform(0,512,2); f=r.uniform(0,2*pi); P=[(x,y)]; z=r.normal(0,.35)
        for _ in range(7): f+=z*.6+r.normal(0,.5); P.append((P[-1][0]+np.cos(f)*r.uniform(20,40),P[-1][1]+np.sin(f)*r.uniform(14,28)))
        p.pociagnij(P,r.uniform(8,15),p.odcien('#d2e6ea',.03),kr=r.uniform(.25,.5),suche=.25,wlos=.2,docisk=(.15,1,.15),mokry=.5)
    p.mokro(26,18); p.mokro(8,9); p.ogranicz(.6); p.faktura(.015); p.zapisz('b2-woda')
def klawisze():   # pięć białych klawiszy na kaflu (.655 m): każdy pomalowany osobno, wzdłuż, trochę innym odcieniem kości; szpary od ręki
    p=Plotno(256,256,'#efe7d8',49); r=p.r; w=256/5
    for i in range(5):
        k=['#f3ecdf','#ece2d0','#f1e9da','#eadfcc','#f0e6d6'][i]
        for _ in range(26): p.kreska((i+.5)*w+r.uniform(-w*.42,w*.42),r.uniform(0,256),pi/2+r.normal(0,.03),r.uniform(60,190),r.uniform(6,14),p.odcien(k,.025,.01),kr=.6,suche=.4,wlos=.45,luk=.015)
        p.kreska((i+.24)*w,r.uniform(60,200),pi/2,r.uniform(90,170),3.4,rgb('#fffaf0'),kr=.5,suche=.6,luk=.02); p.kreska((i+.88)*w,r.uniform(60,200),pi/2,r.uniform(150,230),4,rgb('#cbbca8'),kr=.35,suche=.5,luk=.02)
    for i in range(5):
        for y0 in range(0,256,64): p.pociagnij([(i*w+r.normal(0,.5),y0+t) for t in np.linspace(-8,72,5)],r.uniform(2.6,3.8),rgb('#54474c'),kr=r.uniform(.7,.95),suche=.1,wlos=.2,docisk=(.7,1,.7))
    p.faktura(.03); p.zapisz('b2-klawisze')
def plecionka():   # wiklina: pręty idą raz nad, raz pod słupkami; każdy pręt to osobne, wygięte pociągnięcie z ciemnym spodem
    p=Plotno(256,256,'#6e4a34',51); r=p.r; nx,ny=8,18; dx,dy=256/nx,256/ny; WI=['#c4935c','#b9844e','#cfa26c','#ad7845','#c08a58']
    p.podmalowka(['#6a4632','#5c3c2e'],50,kr=.6)
    for i in range(nx): p.pociagnij([((i+.5)*dx+r.normal(0,1),y) for y in range(-10,280,40)],8,rgb('#8e6240'),kr=.8,suche=.2)
    for j in range(ny):
        y=(j+.5)*dy
        for i in range(nx):
            if (i+j)%2: continue
            x=(i+.5)*dx+r.normal(0,1); q=y+r.normal(0,.7); g=dy*r.uniform(1.12,1.38); L=dx*r.uniform(.98,1.10); k=p.odcien(WI[r.integers(5)],.06); P=[(x-L,q+2.4),(x-L*.45,q-.9),(x,q-1.8+r.normal(0,.5)),(x+L*.45,q-.8),(x+L,q+2.6)]
            p.pociagnij(np.array(P)+[0,2.4],g*.95,rgb('#5a3a2c'),kr=.5,suche=0,docisk=(.35,1,.35)); p.pociagnij(P,g*.86,k,kr=.95,suche=.08,wlos=.5,docisk=(.55,1,.55)); p.pociagnij(np.array(P)[1:4]-[0,g*.2],g*.26,rgb('#e8c795'),kr=r.uniform(.3,.65),suche=.5,docisk=(.2,1,.2))
    p.laserunek('#7a4a52',50,.10); p.faktura(.05); p.zapisz('b2-plecionka')
def waz():   # zwinięty wąż strażacki: jedna długa spirala parcianej taśmy, każdy zwój kładziony osobno, krawędzie ciemniejsze, splot w poprzek
    p=Plotno(256,256,'#c9b79a',53); r=p.r; p.podmalowka(['#8a7a68','#7c6c5e'],50,kr=.7,rozrzut=pi); f=0; q=46.
    while q<124:
        n=7; F_=np.linspace(f,f+r.uniform(.9,1.3),n); R=q+np.linspace(0,(F_[-1]-F_[0])*2.05,n)+r.normal(0,.35,n); P=np.stack([128+np.cos(F_)*R,128+np.sin(F_)*R],1); p.pociagnij(P,r.uniform(9.5,11.2),p.odcien(['#d8c8aa','#cdbb9a','#e0d2b6'][r.integers(3)],.03),kr=.95,suche=.1,wlos=.5,docisk=(.95,1,.92)); p.pociagnij(P*1.0+0,r.uniform(2,3),rgb('#efe5ce'),kr=.4,suche=.6)
        for t in range(9): k=r.uniform(0,1); a=F_[0]+(F_[-1]-F_[0])*k; b=q+(F_[-1]-F_[0])*2.05*k; p.kreska(128+np.cos(a)*b,128+np.sin(a)*b,a+r.normal(0,.1),9,1.8,rgb('#a8967c'),kr=.35,suche=.4)
        q=R[-1]; f=F_[-1]-.05
    p.laserunek('#7a5a5a',40,.08); p.faktura(.05); p.zapisz('b2-waz')
if __name__=='__main__':
    for n in sys.argv[1:] or 'dywan dywanD chodnik woda klawisze plecionka waz'.split(): globals()[n]()
