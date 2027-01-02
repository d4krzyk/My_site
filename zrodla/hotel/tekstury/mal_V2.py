# TEKSTURY V2: dwa nowe drewna, dwa obicia, koc w kratę i trzy dywany (runo włos po włosie jak w mal_B2)
from pedzle import *; import sys, wlasne; from mal_B2 import runo,pole,oblok
def orzech(): wlasne.drewno('orzech',['#75482f','#6b402b','#7f5036','#714531'],'#472620','#9a6746','#2c1617',z=13)
def jasny(): wlasne.drewno('jasny',['#d9b78c','#d2ae84','#dfc098','#d5b28a'],'#b08760','#ecd5b2','#8d6349',z=23)
def sztruks():   # piaskowe obicie: prążki z krótkich, skośnych dotknięć, każdy prążek trochę krzywy
    S=256; p=Plotno(S,S,'#a88e6c',31); r=p.r; m=16; d=S/m; fal=p.szum(40)[:,0]*1.3
    for i in range(m):
        for y in np.arange(0,S,3.4): x=(i+.5)*d+fal[int(y)]+r.normal(0,.5); p.kreska(x,y,pi/2+r.normal(0,.35),r.uniform(7,11),d*r.uniform(.58,.72),p.odcien('#cdb48e' if r.random()<.8 else '#d9c3a0',.045,.015),kr=.7,suche=.15,wlos=.6,docisk=(.6,1,.6))
        for y in range(0,S,40): p.kreska((i+.32)*d+fal[y],y+r.uniform(-8,8),pi/2,r.uniform(26,50),2.6,p.odcien('#e6d5b6',.03),kr=.32,suche=.6)
    p.laserunek('#6a4a5a',50,.07); p.ogranicz(.25); p.faktura(.05); p.zapisz('obicie-p')
def buklet():   # musztardowe obicie: pętelki przędzy, każda to mały łuczek
    S=256; p=Plotno(S,S,'#93702f',33); r=p.r
    for _ in range(2600):
        x,y=r.uniform(0,S,2); a=r.uniform(0,2*pi); q=r.uniform(4,7); k=p.odcien(['#bd9546','#c9a254','#b0873b','#d4b069'][r.choice(4,p=[.4,.27,.23,.1])],.05,.015); b=a+pi/2
        p.pociagnij([(x+np.cos(t)*q*.62,y+np.sin(t)*q*.5) for t in np.linspace(a,a+pi*1.15,5)],q*.72,k,kr=.75,suche=.1,wlos=.4,docisk=(.6,1,.6))
    p.laserunek('#6a3f4a',50,.07); p.ogranicz(.2); p.faktura(.05); p.zapisz('obicie-m')
def krata():   # wełniany koc: szerokie pasma osnowy i wątku nakładane na siebie suchym pędzlem
    S=512; p=Plotno(S,S,'#e3d3b6',35); r=p.r; p.podmalowka(['#e3d3b6','#dac8a8','#eadcc3'],50,kr=.5,rozrzut=.2)
    for kat in (0,pi/2):
        for c,w,k in ((90,74,'#3f5080'),(205,20,'#96523c'),(330,96,'#a4604a'),(440,16,'#3f5080')):
            for _ in range(int(w*13)):
                u=c+r.normal(0,1)*w*.05+r.uniform(-w/2,w/2); v=r.uniform(0,S); x,y=(v,u) if kat==0 else (u,v); p.kreska(x,y,kat+r.normal(0,.03),r.uniform(18,46),r.uniform(3,5.5),p.odcien(k,.05),kr=.5,suche=.2,wlos=.45)
    for _ in range(5000): p.kreska(r.uniform(0,S),r.uniform(0,S),pi/4*(1 if r.random()<.8 else 3)+r.normal(0,.2),r.uniform(5,9),r.uniform(1.4,2.4),p.odcien('#f0e6d2' if r.random()<.5 else '#54405a',.04),kr=.16,suche=.3)
    p.ogranicz(.9); p.faktura(.06); p.zapisz('v2-krata')
G=['#3f5080','#4a5c8c','#364470']; PI=['#d6c3a2','#cbb591','#dfcfb2']; N=['#7690b6','#6a84ab','#86a0c2']; CE=['#a9674a','#b87456','#9a5a42']; BO=['#6d2836','#7a3140','#5f212f']; KR=['#e9dec6','#e2d5ba','#f0e7d3']; SZ=['#8f9d7c','#849272','#9aa888']; MU=['#c39c50','#b78f45','#cfaa60']
def _kon(p,M,PAL,J): runo(p,M,PAL,16000,(8,14),(4.4,7.6)); runo(p,M,J,1500,(7,12),(2.4,4.2),kr=.42,pod=False); p.laserunek('#6a5a78',60,.08); p.faktura(.05)
def dywanA():   # wielkie obłe łuki jak na tapecie w holu, ale granatowe i błękitne; kafel 1.2 m
    p=Plotno(512,512,'#3f5080',51)
    def F(X,Y):
        O=np.zeros(X.shape,int)
        for ox,oy in ((0,512),(256,768),(256,256),(512,512),(0,1024),(512,1024),(0,0),(512,0)):
            x,y=X-ox,Y-oy; 
            for q,(r_,k) in enumerate(((236,1),(204,0),(158,2),(120,1),(78,0),(44,3))): O[(oblok(x,y,-r_,r_,-r_,130,r_*.82)<0)&(y<0)&(y>-r_)&(np.abs(x)<r_)]=k
        return O
    M=pole(p,F,4); _kon(p,M,[G,PI,N,CE],[['#6076a8'],['#ebdfc6'],['#9db4d0'],['#c98a6a']]); p.zapisz('v2-dywan-a')
def dywanB():   # tkany pas za pasem: szerokie, łagodnie falujące pola, każde innej szerokości
    p=Plotno(512,512,'#d6c3a2',53)
    def F(X,Y):
        O=np.zeros(X.shape,int); t=X/512*2*pi; y=(Y+15*np.sin(t)+7*np.sin(2*t+1.1))%512
        for a,b,k in ((0,86,1),(86,106,0),(106,128,3),(196,214,3),(214,330,4),(330,352,0),(352,374,1),(440,462,3)): O[(y>=a)&(y<b)]=k
        return O
    M=pole(p,F,3.4); _kon(p,M,[PI,CE,BO,G,['#8a5a42','#96644a','#7d4f3a']],[['#ebdfc6'],['#c98a6a'],['#8a4350'],['#6076a8'],['#b08066']]); p.zapisz('v2-dywan-b')
def dywanC():   # duże otoczaki: każdy narysowany osobno, w kilku jaśniejszy środek
    p=Plotno(512,512,'#e9dec6',55); r=np.random.default_rng(8); C=[(110,95,96,74,.3,1),(330,70,108,66,-.2,2),(470,200,70,88,.1,1),(250,215,92,70,.5,3),(70,290,80,96,-.2,2),(395,330,96,82,.3,1),(215,400,104,72,-.3,2),(505,455,72,64,.2,3),(60,470,58,44,.1,1),(345,472,58,40,0,3)]
    def F(X,Y):
        O=np.zeros(X.shape,int)
        for cx,cy,a,b,f,k in C:
            for dx in (-512,0,512):
                for dy in (-512,0,512):
                    x,y=X-cx-dx,Y-cy-dy; u,v=x*np.cos(f)+y*np.sin(f),-x*np.sin(f)+y*np.cos(f); v=v+.0016*u*u*(1 if k!=2 else -1); d=(np.abs(u)/a*1.12)**2.7+(np.abs(v)/b*1.12)**2.7; O[d<1]=k
                    if k==2: O[d<.16]=1
        return O
    M=pole(p,F,5); _kon(p,M,[KR,SZ,['#5f7560','#6a806a','#566a57'],MU],[['#f6efdf'],['#aab798'],['#7d927c'],['#dcbb78']]); p.zapisz('v2-dywan-c')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
