from pedzle import *; import time
def drewno(n,BAZ,CIE,SWI,SPO,z=3,S=512):
    p=Plotno(S,S,BAZ[0],z); r=p.r; g=[0,.247,.503,.752,1]
    fal=[p.szum(60)[:,0]*2.2 for _ in range(4)]
    for i in range(4):
        a,b=g[i]*S,g[i+1]*S; w=b-a; Y=np.arange(0,S,40); L=[(a+fal[i][y],y) for y in range(0,S,32)]; R=[(b+fal[(i+1)%4][y],y) for y in range(0,S,32)]; M=np.zeros((S,S)); X=np.arange(S)[None]+.5; l=(a+fal[i])[:,None]; q=(b+fal[(i+1)%4])[:,None]
        M=gladko(X,l-.8,l+.8)*(1-gladko(X,q-.8,q+.8)); 
        if i==3: M=np.maximum(M,1-gladko(X,q-S-.8,q-S+.8))
        if i==0: M=np.maximum(M,gladko(X,l+S-.8,l+S+.8))
        with p.w_masce(M):
            p.naloz(np.ones((S,S)),p.odcien(BAZ[i%len(BAZ)],.02))
            c0=a+w*r.uniform(.4,.6)
            for _ in range(26): x=r.uniform(a-6,b+6); p.kreska(x,r.uniform(0,S),pi/2+r.normal(0,.03),r.uniform(120,300),r.uniform(16,34),p.odcien(BAZ[r.integers(len(BAZ))],.05),kr=.6,luk=.02,suche=.4,wlos=.6)
            # słoje: każdy to osobne, nierówne pociągnięcie wzdłuż pola przepływu; sęk albo "płomień" tylko na niektórych deskach
            typ=['plomien','prosto','sek','prosto'][i]; cy=r.uniform(.2,.8)*S
            def fx(x0,y):
                d=(x0-c0)/(w*.5); dy=((y-cy+S/2)%S-S/2)
                if typ=='sek': return x0+np.sign(d+1e-6)*17*np.exp(-(dy/46)**2)*np.exp(-abs(d)*1.1)+4*np.sin(y/S*2*pi+i)
                return x0+5*np.sin(y/S*2*pi+i*1.7)+2.5*np.sin(y/S*4*pi+x0*.05)
            xs=a+4
            while xs<b-2:
                x0=xs; ciem=r.random()<.62; y=r.uniform(0,S); 
                for _ in range(r.integers(2,4)):
                    l=r.uniform(120,330); P=[(fx(x0,y+t*l)+r.normal(0,.8),y+t*l) for t in np.linspace(0,1,8)]; p.pociagnij(P,r.uniform(2.2,6.5),p.odcien(CIE if ciem else SWI,.05),kr=r.uniform(.28,.62),suche=r.uniform(.2,.7),wlos=.4,docisk=(.2,1,.1)); y+=l*r.uniform(.8,1.5)
                xs+=r.uniform(4.5,12)
            if typ=='plomien':  # zagnieżdżone, ręczne języki, każdy inny i urwany gdzie indziej
                for q in range(6):
                    hx=6+q*8.5+r.normal(0,1.2); top=cy-26-q*r.uniform(24,34); dol=cy+40+q*r.uniform(18,30); gora=r.random()<.93
                    P=[(c0-hx*1.05+r.normal(0,1),dol),(c0-hx+r.normal(0,1.4),(cy+top)/2+30),(c0-hx*.55+r.normal(0,1.5),top+16+q*2),(c0+r.normal(0,3),top),(c0+hx*.6+r.normal(0,1.5),top+18+q*2),(c0+hx+r.normal(0,1.4),(cy+top)/2+36),(c0+hx*1.08,dol+r.uniform(-30,40))]
                    p.pociagnij(P,r.uniform(3.5,7),p.odcien(CIE if q%3 else SWI,.05),kr=r.uniform(.35,.6),suche=r.uniform(.1,.5),wlos=.5,docisk=(.15,1,.2))
            if typ=='sek':
                for q,k in ((15,CIE),(10,SPO),(5,CIE)): p.kreska(c0+r.normal(0,1),cy%S,pi/2,q*1.7,q*1.05,p.odcien(k,.03),kr=.75,suche=0,luk=.05,docisk=(.6,1,.6))
                p.kreska(c0-2,cy%S-3,pi/2,9,3,p.odcien(SWI),kr=.6)
            p.suchym(SWI,18,7,pi/2,.03,.4,6,luk=.02)
            p.naloz(np.exp(-((X-l-5)/5.)**2)*np.clip(.28+p.szum(18)*.3,0,.6),rgb(SWI)); p.naloz(np.exp(-((X-q+3)/5.)**2)*np.clip(.3+p.szum(18)*.25,0,.6),rgb(CIE))
    for i in range(4):  # szczelina między deskami: jedno drżące pociągnięcie, miejscami prawie znika
        for y0 in range(0,S,128): P=[(g[i]*S+fal[i][int(y0+t)%S]+r.normal(0,.35),y0+t) for t in np.linspace(-14,142,7)]; p.pociagnij(P,r.uniform(2.6,4),rgb(SPO),kr=r.uniform(.55,.85),suche=.15,wlos=.2,docisk=(.6,1,.6))
    p.laserunek('#7a3f5a',70,.10); p.laserunek('#ffd49a',60,.12,.2); p.ogranicz(.45); p.faktura(.05); p.zapisz(n)
def obicie(n,K,J,C,S=256,z=5): # gruby splot: osnowa i wątek, każda nitka to osobne dotknięcie
    p=Plotno(S,S,C,z); r=p.r; p.podmalowka([K,C],60,kr=.35,rozrzut=pi)
    p.C=p.C*.5+rgb(K)*.5
    m=20; d=S/m
    for j in range(m):
        for i in range(m):
            x,y=(i+.5)*d+r.normal(0,.8),(j+.5)*d+r.normal(0,.8); f=(0 if (i+j)%2 else pi/2)+r.normal(0,.09); k=p.odcien(K if r.random()<.86 else (rgb(J)+rgb(K))/2,.05,.02); p.kreska(x,y,f,d*r.uniform(1.0,1.3),d*r.uniform(.62,.82),k,kr=.85,suche=.15,wlos=.7,docisk=(.6,1,.6)); 
            if r.random()<.6: p.kreska(x-1,y-1.5,f,d*.7,2.4,p.odcien(J,.05),kr=.22,suche=.4)
    p.laserunek('#4a2a55',50,.06); p.ogranicz(.2); p.faktura(.05); p.zapisz(n)
def lastryko(S=512): # każdy okruch inny: łamany wielokąt, dwa odcienie, jaśniejsza krawędź
    p=Plotno(S,S,'#e4dac8',8); r=p.r; p.podmalowka(['#e5dbca','#e0d5c3','#e9e0d0'],90,kr=.4,rozrzut=pi); p.gabka('#cdbfae',9,.22,.3); KO=[('#9c4a48','#b86a5c'),('#c78f60','#dba97a'),('#f7f1e4','#fffaf0'),('#978a90','#ada2a6'),('#6f6470','#8b808a'),('#b7a58e','#cbbba4')]; Z=[]
    for _ in range(900):
        x,y=r.uniform(0,S,2); q=r.choice([3,4.5,7,11],p=[.42,.33,.18,.07])*r.uniform(.8,1.2)
        if any(min(abs(x-a),S-abs(x-a))**2+min(abs(y-b),S-abs(y-b))**2<(q+c+1.5)**2 for a,b,c in Z): continue
        Z.append((x,y,q)); m=r.integers(4,8); f=np.sort(r.uniform(0,2*pi,m)); k=KO[r.choice(6,p=[.16,.17,.24,.17,.08,.18])]; e=r.uniform(.6,1); a0=r.uniform(0,pi); P=np.stack([np.cos(f)*q*r.uniform(.7,1.1,m),np.sin(f)*q*e*r.uniform(.7,1.1,m)],1)@np.array([[np.cos(a0),np.sin(a0)],[-np.sin(a0),np.cos(a0)]])+[x,y]
        if q<4: p.kreska(x,y,a0,q*1.5,q*1.3,p.odcien(k[0],.06),kr=.75,suche=0,docisk=(.7,1,.5)); continue
        M=p.plama(P,p.odcien(k[0],.06),.88,1,1.2,5)
        with p.w_masce(M): p.kreska(x-q*.2,y-q*.25,a0,q*1.6,q*.8,p.odcien(k[1]),kr=.6,suche=.5)
    p.laserunek('#8d6f86',60,.07); p.ogranicz(.4); p.faktura(.03); p.zapisz('lastryko')

if __name__=='__main__':
    drewno('drewno',['#c07a42','#b46c38','#c98549','#b87240'],'#8a4527','#e2a566','#5a2a24')
    obicie('obicie','#a05a42','#bd7655','#74393a'); obicie('obicie-g','#3e4e78','#5a6c98','#2c3556',z=6); lastryko()
