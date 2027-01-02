# POWIERZCHNIE POKOI, komplet S1 (suche i reprezentacyjne): tynki, boazerie, tapety, posadzki, parkiety, wykładziny, kamień, kaseton.
# Każda inną techniką; wspólne są: paleta (cel w PAL), wykończenie `koniec` i siła kontrastu, żeby komplet wyglądał jak od jednego malarza.
from pedzle import *; import sys,json
S=512
PAL=dict(tynk='#f6f2ea',tynk_piasek='#e2d2b6',tynk_szalwia='#bfc8b3',tynk_niebieski='#afc0d0',tynk_granat='#3c4a72',tynk_ceglasty='#c28670',boazeria='#f3efe8',boazeria_miod='#c1804a',
 tapeta_luki='#dcc7a6',tapeta_fale='#647a9c',tapeta_liscie='#abb69d',tapeta_kola='#bcc8d3',tapeta_pasy='#efe9de',posadzka='#e0d5c5',lastryko_plyty='#d8ccbb',parkiet='#b0794b',jodelka='#9d6641',klepka='#c18a59',
 wykladzina_granat='#414f79',wykladzina_piasek='#cdb795',wykladzina_luki='#68283 3'.replace(' ',''),kamien='#dfd3bf',kaseton='#f5f2ec')
KAFEL=dict(tynk=2.4,tynk_piasek=2.4,tynk_szalwia=2.4,tynk_niebieski=2.4,tynk_granat=2.4,tynk_ceglasty=2.4,boazeria=1.2,boazeria_miod=1.2,tapeta_luki=1.2,tapeta_fale=1.2,tapeta_liscie=1.2,tapeta_kola=1.2,tapeta_pasy=1.2,
 posadzka=2.4,lastryko_plyty=1.6,parkiet=1.6,jodelka=1.6,klepka=1.6,wykladzina_granat=1.2,wykladzina_piasek=1.2,wykladzina_luki=1.6,kamien=2.4,kaseton=1.2)
def koniec(p,n,kon=.4,sila=1,fak=.04): # zdejmuje duże plamy, ustawia barwę z palety, kontrast i zapisuje
    p.ogranicz(kon); m=p.C.mean((0,1)); p.C=np.clip(m+(p.C-m)*sila,0,1); p.faktura(fak); c=rgb(PAL[n])
    for _ in range(3): p.C=np.clip(p.C+(c-p.C.mean((0,1))),0,1)
    p.zapisz('s-'+n.replace('_','-'))
def mur(r,wys,dmin,dmax,od=44): # warstwy różnej wysokości, kamienie różnej długości, spoina nigdy nad spoiną (także między ostatnią a pierwszą warstwą); zwraca [(x0,x1,y0,y1,warstwa)]
    Y=np.r_[0,np.cumsum(wys)]*S/sum(wys); st=[]
    dal=lambda a,L: all(min(abs(a-b)%S,S-abs(a-b)%S)>od for b in L)
    for i in range(len(wys)):
        for pr in range(4000):
            n=r.integers(int(np.ceil(S/dmax)),int(S/dmin)+1); d=r.uniform(dmin,dmax,n); d*=S/d.sum(); x=(r.uniform(0,S)+np.r_[0,np.cumsum(d)[:-1]])%S
            if d.min()<dmin*.93 or d.max()>dmax*1.07 or d.max()-d.min()<.12*dmin and dmax>dmin*1.2: continue
            if i and not all(dal(a,st[-1][0]) for a in x): continue
            if i==len(wys)-1 and i and not all(dal(a,st[0][0]) for a in x): continue
            break
        else: raise SystemExit('mur: brak układu')
        st.append((x,d))
    return [(a,a+q,Y[i],Y[i+1],i) for i,(x,d) in enumerate(st) for a,q in zip(x,d)]
def plyta(p,x0,x1,y0,y1,k,g=1.3,j=.9,drga=1.6,sig=16,brzeg=1.1,od=(.018,.004)): # nierówna płyta: każdy róg trochę gdzie indziej, boki lekko wygięte; zwraca maskę
    r=p.r; a=lambda:r.normal(0,j); e=lambda:r.uniform(.4,1.6)*g/1
    q=[(x0+e(),y0+e()),((x0+x1)/2,y0+g+a()*.6),(x1-e(),y0+e()),(x1-g+a()*.5,(y0+y1)/2),(x1-e(),y1-e()),((x0+x1)/2,y1-g+a()*.6),(x0+e(),y1-e()),(x0+g+a()*.5,(y0+y1)/2)]
    return p.plama(q,p.odcien(k,*od) if k is not None else None,1,brzeg,drga,sig)
def brzegi(M,sig=2.2): # pas przy krawędzi kształtu, do rozjaśnień i przygaszeń
    return np.clip(M-gaussian_filter(M,sig,mode='wrap'),0,1)*2*(M>.5)
def deseczka(p,A,B,sz,K,CIE,SWI,n=5,g=.9,kon=1,jas=.055): # jedna klepka od A do B: własny odcień, laserunki wzdłuż, słoje z ręki
    r=p.r; A,B=np.array(A,float),np.array(B,float); L=np.hypot(*(B-A)); d=(B-A)/L; m=np.array([-d[1],d[0]]); w=sz/2-g; e=lambda:r.normal(0,.35); q=lambda t,v:A+d*(t*L)+m*v
    o=[q(0,-w+e())+d*g,q(.5,-w+e()),q(1,-w+e())-d*g,q(1,w+e())-d*g,q(.5,w+e()),q(0,w+e())+d*g]; k=p.odcien(K[r.integers(len(K))],jas,jas/3); M=p.plama(o,k,1,.9,1.1,14); f=np.arctan2(d[1],d[0])+(pi if r.random()<.5 else 0)
    with p.w_masce(M):
        for _ in range(max(2,int(L*sz/900))): c=q(r.uniform(0,1),r.uniform(-w,w)); p.kreska(*c,f+r.normal(0,.03),r.uniform(.5,1.1)*L,sz*r.uniform(.35,.8),np.clip(k*r.uniform(.93,1.08),0,1),kr=.55,suche=.4,wlos=.6,luk=.02)
        wyg=r.normal(0,.09)*sz
        for v in np.linspace(-w,w,n)+r.normal(0,sz*.07,n):
            a=r.uniform(-.1,.45); b=min(1.1,a+r.uniform(.35,.9)); P=[q(t,v+wyg*np.sin(t*pi)+r.normal(0,.35)) for t in np.linspace(a,b,5)]; p.pociagnij(P,r.uniform(1.6,min(4.6,sz*.2)),p.odcien(CIE if r.random()<.62 else SWI,.05),kr=r.uniform(.2,.46)*kon,suche=r.uniform(.2,.6),wlos=.4,docisk=(.2,1,.15))
        b=brzegi(M,1.8); p.naloz(b*np.clip(.3+p.pap*.4,0,.6),rgb(SWI))
    return M
# ---------------- TYNKI ----------------
def tynk(): # szpachla: szerokie, prawie niewidoczne łaty, cienkie grzbiety gładzi; biel ma zostać bielą
    p=Plotno(S,S,'#f2efea',101); p.szpachla(['#f5f3ef','#efece8','#f3f0ea'],92,46,.35,.8,.5); p.mokro(5,30); p.suchym('#fbfaf7',50,20,.35,.7,.4,3); p.laserunek('#eae6e3',60,.15); koniec(p,'tynk',.15,.42,.012)
def tynk_piasek(): # szpachla, a po niej wilgotna gąbka: ziarnisty
    p=Plotno(S,S,'#e2d2b6',107); p.szpachla(['#e5d6bb','#dfcfb1','#e3d3b6'],70,110,-.4,.9,.35); p.mokro(6,26); p.gabka('#eee2ca',9,.3,.2); p.gabka('#d2c0a2',6,.25,.3); p.suchym('#efe4ce',40,30,-.4,.6,.25,3); koniec(p,'tynk_piasek',.15,.6,.03)
def tynk_szalwia(): # ławkowiec: krótkie skrzyżowane pociągnięcia szerokim pędzlem
    p=Plotno(S,S,'#bfc8b3',103); r=p.r
    for f in (.8,-.8,.7,-.75):
        for _ in range(95): p.kreska(*r.uniform(0,S,2),f+r.normal(0,.22),r.uniform(60,130),r.uniform(26,46),p.odcien(['#c4ccb8','#b8c2ac','#c1cab3','#bcc4b3'][r.integers(4)],.03),kr=.42,suche=.5,wlos=.6,luk=.1)
    p.suchym('#d2d8c6',30,26,.8,.7,.3,3); koniec(p,'tynk_szalwia',.25,.72,.03)
def tynk_niebieski(): # farba wapienna: rozwodnione warstwy, mokre w mokre
    p=Plotno(S,S,'#afc0d0',104); p.podmalowka(['#b3c3d2','#aabccd','#b1c1cf'],80,160,kr=.35,rozrzut=pi,wlos=.3); p.mokro(16,34)
    for q in (.15,-.1): p.kaluze('#9bb0c4',30,.22,q,.12)
    p.laserunek('#c6d3dd',30,.3,.1); p.mokro(10,22); p.suchym('#c8d4de',44,44,1.3,.6,.16,3); p.gabka('#9db1c5',5,.16,.3); koniec(p,'tynk_niebieski',.15,.62,.03)
def tynk_granat(): # kino: matowa farba kładziona wałkiem z barankiem: drobna, miękka skórka
    p=Plotno(S,S,'#3c4a72',105); r=p.r; p.podmalowka(['#404e78','#37446a','#3e4a70'],100,kat=pi/2,rozrzut=.1,kr=.55,wlos=.25); p.tapuj(['#46557f','#354267','#3f4d76'],10,2300,.42,wlos=.3,suche=.25); p.gabka('#55648d',4,.2,.45); p.laserunek('#33335c',50,.2); koniec(p,'tynk_granat',.25,.75,.04)
def tynk_ceglasty(): # gruba szpachla kładziona w łuk, wyraźniejsze grzbiety
    p=Plotno(S,S,'#c28670',106); r=p.r; p.szpachla(['#c58a74','#bd816c','#c48973','#c0836e'],50,230,.9,.9,.42); p.gabka('#cf9882',9,.25,.25); p.suchym('#d2a08b',30,40,.9,.8,.25,3); p.laserunek('#b0757a',40,.14); koniec(p,'tynk_ceglasty',.15,.55,.035)
# ---------------- BOAZERIE ----------------
def _boazeria(n,z,K,CIE,SWI,SPO,maluj,sila):
    p=Plotno(S,S,SPO,z); r=p.r; d=np.array([1,1.09,.95,1.05,.92,1.06,.97,1.08,.94,1.0]); r.shuffle(d); X=np.r_[0,np.cumsum(d)]*S/d.sum()
    for i in range(10):
        a,b=X[i],X[i+1]; w=b-a; q=[(a+1.3+r.normal(0,.4),y) for y in range(-30,S+40,90)]; k=p.odcien(K[r.integers(len(K))],*((.01,.0015) if n=='boazeria' else (.018,.006))); g=p._drg(40)[0]*1.3
        Xs=np.arange(S)[None]+.5; M=gladko(((Xs-a-1.2+g+30)%S)-30,-.9,.9)*(1-gladko(((Xs-a+g+30)%S)-30,w-2.0,w-.4)) # deska przez całą wysokość, krawędzie lekko falują razem z sąsiadką
        p.naloz(M,k)
        with p.w_masce(M): maluj(p,a,w,k)
        wr=((Xs-a+g+8)%S)-8; p.naloz(np.exp(-((wr-4)/2.2)**2)*np.clip(.5+p.szum(26)*.45,0,.8)*M,rgb(SWI)); p.naloz(np.exp(-((wr-w+4)/3.)**2)*np.clip(.42+p.szum(22)*.3,0,.7)*M,rgb(CIE))
    koniec(p,n,.35,sila,.03)
def boazeria(): # malowana na biało: farba olejna, włosie wzdłuż deski, w rowkach ciepła szarość
    def m(p,a,w,k):
        r=p.r
        for _ in range(9): p.kreska(a+r.uniform(0,w),r.uniform(0,S),pi/2+r.normal(0,.025),r.uniform(110,300),w*r.uniform(.3,.7),np.clip(k*r.uniform(.975,1.02),0,1),kr=.5,suche=.5,wlos=.5,luk=.012)
        for _ in range(3): p.kreska(a+r.uniform(5,w-5),r.uniform(0,S),pi/2+r.normal(0,.02),r.uniform(60,170),r.uniform(1.6,3),rgb('#e4e0dc'),kr=.28,suche=.6,luk=.02)
    _boazeria('boazeria',111,['#f2efea','#eeebe7','#f3f1ed'],'#d8d4d2','#fdfcfa','#c4bebc',m,.7)
def boazeria_miod(): # bejca i laserunki na sośnie: słoje osobno, tu i ówdzie wydłużony język
    def m(p,a,w,k):
        r=p.r
        for _ in range(7): p.kreska(a+r.uniform(0,w),r.uniform(0,S),pi/2+r.normal(0,.02),r.uniform(120,300),w*r.uniform(.3,.6),np.clip(k*r.uniform(.94,1.07),0,1),kr=.55,suche=.4,wlos=.6,luk=.012)
        fa,am=r.uniform(0,6),r.uniform(1,3.4)
        for x in np.arange(a+5,a+w-3,r.uniform(5.4,7.6)):
            y=r.uniform(0,S); x+=r.normal(0,1)
            for _ in range(2): l=r.uniform(130,300); p.pociagnij([(x+am*np.sin((y+t*l)/S*2*pi+fa)+r.normal(0,.5),y+t*l) for t in np.linspace(0,1,7)],r.uniform(1.8,4.4),p.odcien('#9a5a30' if r.random()<.6 else '#dba56c',.05),kr=r.uniform(.2,.42),suche=.45,wlos=.4,docisk=(.2,1,.1)); y+=l*1.1
        if r.random()<.45:
            cx,cy=a+w/2+r.normal(0,2),r.uniform(0,S)
            for q in range(3): h=5+q*5; t=cy-24-q*30; p.pociagnij([(cx-h,cy+60+q*20),(cx-h*.8,cy),(cx+r.normal(0,1.5),t),(cx+h*.85,cy+6),(cx+h,cy+64+q*18)],r.uniform(2,3.6),p.odcien('#9a5a30'),kr=.36,suche=.4,docisk=(.15,1,.2))
    _boazeria('boazeria_miod',112,['#c4844d','#bb7a44','#ca8c55','#bf7f4a'],'#96562f','#e6b57e','#6f3b28',m,.8)
# ---------------- TAPETY ----------------
def luski(p,kol,rz,R,sig=22,drga=3,j=2.2): # podział na zachodzące łuski; zwraca (środek, maska) każdej; wzór jest za każdym razem trochę inny
    dx,dy=S/kol,S/rz; g=p._drg(sig); Y,X=np.mgrid[0:S,0:S]+.5; X=X+g[0]*drga; Y=Y+g[1]*drga; r=p.r; J=r.normal(0,j,(rz,kol,2)); RR=R*(1+r.normal(0,.012,(rz,kol))); naj=np.full((S,S),-1e9); kto=np.full((S,S),-1)
    for i in range(-1,rz+int(R/dy)+2):
        for k in range(-1,kol+2):
            a,b=i%rz,k%kol; cx=(k+.5*(a%2))*dx+J[a,b,0]; cy=(i+1)*dy+J[a,b,1]; q=(np.hypot(X-cx,Y-cy)<RR[a,b])&(Y<cy+dy*.75)&(cy>naj); naj[q]=cy; kto[q]=a*kol+b
    W=[]
    for a in range(rz):
        for b in range(kol): M=gaussian_filter((kto==a*kol+b).astype(float),.75,mode='wrap'); W.append(((b+.5*(a%2))*dx+J[a,b,0],(a+1)*dy+J[a,b,1],M))
    return W
def tapeta_luki(): # szablon i gwasz: łuski w trzech bliskich piaskach, łuki dobite niedoładowanym pędzlem
    p=Plotno(S,S,'#d6bf9c',121); r=p.r; p.podmalowka(['#d9c3a1','#d2ba96'],80,kr=.5,rozrzut=pi)
    for cx,cy,M in luski(p,4,8,72):
        k=p.odcien(['#dcc7a6','#d9c3a1','#dfcbab'][r.integers(3)],.012,.006); p.naloz(M*.8,k)
        with p.w_masce(M):
            for _ in range(3): p.kreska(cx+r.normal(0,30),cy-r.uniform(5,55),r.uniform(0,pi),r.uniform(50,90),r.uniform(18,32),np.clip(k*r.uniform(.97,1.03),0,1),kr=.5,suche=.5,wlos=.6)
            for R,sz,kl in ((56,13,'#efe0c6'),(33,12,'#ebdabd')):
                a0,a1=pi+r.normal(0,.05)-.15,2*pi+r.normal(0,.05)+.15; T=np.linspace(a0,a1,9) if r.random()<.5 else np.linspace(a1,a0,9); e=1+r.normal(0,.02)
                p.pociagnij([(cx+np.cos(t)*R*e+r.normal(0,.7),cy+np.sin(t)*R+r.normal(0,.7)) for t in T],sz*r.uniform(.88,1.1),p.odcien(kl,.02,.008),kr=r.uniform(.68,.9),suche=r.uniform(.1,.5),wlos=.5,brzeg=.14,docisk=(.95,1,.9))
            p.plama([(cx+np.cos(t)*14*r.uniform(.93,1.07),cy-1+np.sin(t)*13*r.uniform(.93,1.07)) for t in np.linspace(0,2*pi,12)[:-1]],p.odcien('#efe0c6',.02,.006),r.uniform(.6,.85),1.4,1.6,8)
            b=brzegi(M,2.4); p.naloz(b*np.clip(.5+p.szum(9)*.6,0,.75),rgb('#b99f78'))
    koniec(p,'tapeta_luki',.4,.85,.04)
def tapeta_fale(): # wałek z gumowym wzorem: pionowe fale, farba miejscami niedobita, brzegi z zebranym kolorem
    p=Plotno(S,S,'#5e7598',122); p.podmalowka(['#61789a','#586e92','#667c9d'],90,kat=pi/2,rozrzut=.1,kr=.6,suche=.4,wlos=.5); g=p._drg(26); h=p._drg(7); Y,X=np.mgrid[0:S,0:S]+.5; X=X+g[0]*2.6+h[0]*.7; Y=Y+g[1]*5
    f=(X+20*np.sin(Y/S*4*pi)+3*np.sin(Y/S*2*pi+1))%S; T=S/4
    pas=lambda c,w:sum(gladko(w/2-np.abs((f-c-i*T-dr+S/2)%S-S/2)+p.pap*.8,-1.1,1.1) for i,dr in enumerate(p.r.normal(0,1.6,4)))
    smug=gaussian_filter(p.r.standard_normal((S,S)),(46,1.6),mode='wrap'); smug/=smug.std(); por=gladko(p.szum(2.2)*.8+p.pap*.5+p.szum(30)*.7+smug*.18,.55,1.0)
    for c,w,k,kr in ((30,46,'#7389aa',.85),(30,17,'#4f6488',.8),(87,20,'#8297b5',.8)):
        A=pas(c,w); r_=np.clip(A-gaussian_filter(A,2.5,mode='wrap'),0,1)*1.6; p.naloz(A*kr*(1-por*.75)*(1+smug*.05).clip(0,1),rgb(k)); p.naloz(r_*.4*(1-por),rgb(k)*.86)
    p.suchym('#94a6bf',40,10,pi/2,.05,.2,5); koniec(p,'tapeta_fale',.4,.82,.04)
def tapeta_liscie(): # akwarela: duże, proste liście, pigment osiada na brzegu, nerw wybrany mokrym pędzlem
    p=Plotno(S,S,'#adb89f',123); r=p.r; p.podmalowka(['#b0baa2','#a8b39a'],110,kr=.5,rozrzut=pi,wlos=.25); p.laserunek('#bcc4ae',50,.3); p.gabka('#a1ad93',5,.14,.3)
    kol,rz=4,3; dx,dy=S/kol,S/rz
    for i in range(kol):
        for j in range(rz):
            cx=(i+.5)*dx+r.normal(0,3); cy=(j+.5*(i%2)+.5)*dy+r.normal(0,4); f=-pi/2+(.42 if i%2 else -.42)+r.normal(0,.06); L=dy*r.uniform(.9,.98); W=dx*r.uniform(.43,.49); d=np.array([np.cos(f),np.sin(f)]); n=np.array([-d[1],d[0]]); c=np.array([cx,cy]); wy=r.normal(0,5)
            pr=lambda t:.5*(2*max(0,min(1,t))**.62*(1-max(0,min(1,t)))**.72)*1.52; q=lambda t,v:c+d*(t-.5)*L+n*(v+wy*np.sin(t*pi)); T=np.linspace(.0,1,20); ff=r.uniform(0,6,2)
            O=[q(t,W*pr(t)*(1+.05*np.sin(5*t+ff[0]))) for t in T]+[q(t,-W*pr(t)*(1+.05*np.sin(5*t+ff[1]))) for t in T[::-1]]; M=p.plama(O,None,1,1.3,2.2,14); k=p.odcien(['#95a487','#8c9c80','#9caa8d'][r.integers(3)],.02,.008)
            srod=gaussian_filter(M,9,mode='wrap'); p.naloz(M*(.62+.22*p.szum(16)).clip(.3,.9),k)
            with p.w_masce(M):
                p.naloz(np.clip(1.15-srod,0,1)*.34,rgb('#76876f')); p.naloz(gladko(srod+p.szum(14)*.3,.75,1.1)*.3,rgb('#b3bea2'))
                for v in (-1,1): p.kreska(*q(r.uniform(.35,.6),v*W*.3),f,L*.6,W*.5,p.odcien(k*.97,.02),kr=.3,suche=.3,luk=.05)
            p.pociagnij([q(t,r.normal(0,.7)) for t in (-.07,.1,.35,.6,.82)],r.uniform(5,6.6),p.odcien('#c6ceb7',.02),kr=.85,suche=.25,wlos=.3,docisk=(1,.8,.2))
            for t in (.26,.42,.58):
                for v in (-1,1): t2=t+r.normal(0,.015); p.pociagnij([q(t2,v*2),q(t2+.09,v*W*.42),q(t2+.15,v*W*pr(t2+.13)*.82)],r.uniform(3,4.2),p.odcien('#bfc8b0',.02),kr=.62,suche=.4,docisk=(1,.8,.2))
    koniec(p,'tapeta_liscie',.45,.8,.035)
def tapeta_kola(): # stempel z gąbki: tępe, zaokrąglone kształty, porowaty odcisk, każdy docisnięty inaczej
    p=Plotno(S,S,'#bcc8d3',124); r=p.r; p.podmalowka(['#c0cbd5','#b6c3cf'],90,kr=.5,rozrzut=pi,wlos=.35); p.gabka('#c8d2da',12,.2,.25); n=4; d=S/n
    def ob(cx,cy,R,e): a0=r.uniform(0,.3); T=np.arange(36)/36*2*pi; u=1+.035*np.sin(T+r.uniform(0,6))+.02*np.sin(3*T+r.uniform(0,6))+.012*np.sin(5*T+r.uniform(0,6)); q=R*(np.abs(np.cos(T))**e+np.abs(np.sin(T))**e)**(-1/e); return np.stack([cx+np.cos(T)*q*u,cy+np.sin(T)*q*u],1)
    for i in range(n):
        for j in range(n):
            cx,cy=(i+.5)*d+r.normal(0,1.6),(j+.5)*d+r.normal(0,1.6); odw=(i+j)%2; por=gladko(p.szum(1.7)*.7+p.pap*.5+p.szum(24)*.6-r.uniform(-.05,.2),.35,.85)
            for R,k,kr in (((57,'#a3b4c5',.75),(41,'#cad4dc',.85),(23,'#9bafc2',.75)) if odw else ((57,'#ccd6de',.8),(41,'#a9b9c9',.75),(23,'#ced8df',.85))):
                M=p.plama(ob(cx+r.normal(0,1),cy+r.normal(0,1),R*r.uniform(.97,1.02),2.9),None,1,1.4,2,8); p.naloz(M*kr*(1-por*.6),p.odcien(k,.02,.008)); p.naloz(brzegi(M,2)*.3*(1-por),rgb(k)*.88)
    koniec(p,'tapeta_kola',.4,.62,.04)
def tapeta_pasy(): # pasy od ręki: szeroki pędzel prowadzony z góry na dół, brzegi pływają, farba miejscami rzednie
    p=Plotno(S,S,'#f1ece4',125); r=p.r; p.gabka('#f6f2eb',14,.4,.2); p.suchym('#e9e3d9',40,20,pi/2,.04,.2,6)
    U=[(40,44,'#dfd4c4'),(98,9,'#cbbfb3'),(168,58,'#e4dacb'),(296,44,'#ddd1c0'),(354,9,'#cbbfb3'),(424,58,'#e3d8c8')]; Y,X=np.mgrid[0:S,0:S]+.5
    for x,w,k in U:
        fa,fb=r.uniform(0,6,2); sr=x+2.4*np.sin(Y/S*2*pi+fa)+1.1*np.sin(Y/S*6*pi+fb); sz=w*(1+.05*np.sin(Y/S*4*pi+fb)+.05*p.szum(30)); M=gladko(sz/2-np.abs((X-sr+S/2)%S-S/2)+p.pap*.9+p.szum(9)*.6,-1.5,1.5)
        rz=gaussian_filter(r.standard_normal((S,S)),(60,1.7),mode='wrap'); rz/=rz.std(); p.naloz(M*np.clip(.74+rz*.09+p.szum(40)*.16,.35,.95),rgb(k)); p.naloz(brzegi(M,2.2)*np.clip(.3+p.szum(16)*.4,0,.6),rgb(k)*.9)
        with p.w_masce(M):
            for _ in range(3 if w>12 else 1): p.kreska(x+r.uniform(-w,w)*.35,r.uniform(0,S),pi/2+r.normal(0,.012),r.uniform(150,320),w*r.uniform(.25,.5),np.clip(rgb(k)*r.uniform(.96,1.04),0,1),kr=.4,suche=.6,wlos=.7,luk=.006)
    koniec(p,'tapeta_pasy',.4,.85,.03)
# ---------------- POSADZKI ----------------
KO=[('#a8604f','#bf7d69'),('#c99a6c','#dcb489'),('#f8f3e8','#fffbf3'),('#9d9094','#b3a9a8'),('#83777f','#9c9196'),('#bba992','#cfc0aa')]
def okruchy(p,M,n,box,wag,rr=(2.6,4,6.5,9),pr=(.46,.34,.15,.05),kr=.8): # lastryko: każdy okruch łamany z ręki, tylko w obrębie swojej płyty
    r=p.r; Z=[]; x0,x1,y0,y1=box
    with p.w_masce(M):
        for _ in range(n*3):
            if len(Z)>=n: break
            x,y=r.uniform(x0,x1),r.uniform(y0,y1); q=r.choice(rr,p=pr)*r.uniform(.8,1.2)
            if any((x-a)**2+(y-b)**2<(q+c+2)**2 for a,b,c in Z): continue
            Z.append((x,y,q)); k=KO[r.choice(6,p=wag) if q<6 else r.choice([1,2,3,5])]; a=r.uniform(0,pi)
            if q<5: p.kreska(x,y,a,q*1.5,q*1.25,p.odcien(k[0],.05),kr=kr*r.uniform(.7,1),suche=0,wlos=.2,docisk=(.7,1,.5)); continue
            m=r.integers(4,7); f=np.sort(r.uniform(0,2*pi,m)); m_=p.plama(np.stack([x+np.cos(f)*q*r.uniform(.75,1.1,m),y+np.sin(f)*q*r.uniform(.6,.95,m)],1),p.odcien(k[0],.05),kr,1,1,6)
            with p.w_masce(m_): p.kreska(x-q*.2,y-q*.2,a,q*1.5,q*.8,p.odcien(k[1]),kr=.5,suche=.5)
def posadzka(): # duże płyty na mijankę, trzy wysokości rzędów; w każdej płycie osobny zaczyn i osobny rozrzut okruchów
    p=Plotno(S,S,'#c9bcab',131); r=p.r; p.gabka('#b9aa99',5,.4,.2)
    for x0,x1,y0,y1,i in mur(r,[1,.86,1.1,.93],205,300,70):
        M=plyta(p,x0,x1,y0,y1,['#e7ddce','#e3d8c7','#eae1d4'][r.integers(3)],1.1)
        with p.w_masce(M):
            for _ in range(9): p.kreska(r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(0,pi),r.uniform(60,120),r.uniform(24,44),p.odcien(['#e9dfd1','#e2d6c5','#ece4d8'][r.integers(3)],.015,.006),kr=.4,suche=.4,wlos=.35)
        okruchy(p,M,int((x1-x0)*(y1-y0)/330),(x0,x1,y0,y1),(.11,.16,.24,.19,.07,.23),kr=.68); p.naloz(brzegi(M,2)*np.clip(.45+p.szum(14)*.4,0,.7),rgb('#f6efe4'))
    p.laserunek('#a58c96',60,.06); koniec(p,'posadzka',.4,.85,.025)
def lastryko_plyty(): # mniejsze płyty 40 cm w dwóch bliskich odcieniach; drobniejszy, bardziej szary okruch, gęsty jak kasza
    p=Plotno(S,S,'#b9ada0',132); r=p.r; p.gabka('#a99c91',5,.4,.2); d=S/4; dy=[r.normal(0,1.6) for _ in range(4)]
    for j in range(4):
        jx=[r.normal(0,2.2) for _ in range(4)]
        for i in range(4):
            sh=.5*d*(j%2); x0,x1=i*d+sh+jx[i],(i+1)*d+sh+jx[(i+1)%4]; y0,y1=j*d+dy[j],(j+1)*d+dy[(j+1)%4]; c=(i+(j//2)+r.integers(0,2)*(j==2))%2; K=(['#ddd2c2','#dbd0c0'],['#d8ccbb','#d6cab9'])[c]; M=plyta(p,x0,x1,y0,y1,K[r.integers(2)],1.0,od=(.007,.002))
            with p.w_masce(M):
                for _ in range(5): p.kreska(r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(0,pi),r.uniform(50,100),r.uniform(20,36),p.odcien(K[r.integers(2)],.02,.006),kr=.4,suche=.5,wlos=.4)
                p.naloz(gladko(p.szum(1.9)+p.pap*.3,.62,.95)*.3,rgb('#a99a8b')); p.naloz(gladko(p.szum(1.9)+p.pap*.3,.68,1.)*.45,rgb('#f3ecdf'))
            okruchy(p,M,34,(x0,x1,y0,y1),(.07,.13,.2,.27,.1,.23),(2.4,3.4,5.4,7),(.4,.36,.18,.06),.62); p.naloz(brzegi(M,2)*np.clip(.4+p.szum(12)*.4,0,.6),rgb('#f0e8da'))
    koniec(p,'lastryko_plyty',.35,.72,.025)
W1=(['#bf814c','#b57643','#c78b56','#b97a47','#c08350'],'#8c4f2c','#dfa970')
def parkiet(): # kwadraty z pięciu klepek, na przemian wzdłuż i w poprzek
    p=Plotno(S,S,'#7a4630',141); r=p.r; n=6; d=S/n
    for j in range(n):
        for i in range(n):
            K=[W1[0][r.integers(5)],W1[0][r.integers(5)]]; w=r.uniform(.93,1.07,5); v=np.r_[0,np.cumsum(w)]*d/w.sum()
            for a,b in zip(v[:-1],v[1:]):
                m=(a+b)/2; x,y=i*d,j*d; deseczka(p,*(((x,y+m),(x+d,y+m)) if (i+j)%2 else ((x+m,y),(x+m,y+d))),b-a,K,W1[1],W1[2],4,.65)
    p.laserunek('#7a3f5a',70,.08); koniec(p,'parkiet',.45,.7,.035)
def jodelka(): # jodełka w pionowych słupkach: klepki pod kątem, ciemniejszy orzech
    p=Plotno(S,S,'#653826',142); n=5; b=3; w=S/(b*n*2**.5); q=2**-.5; K=['#ad6f41','#a4663a','#b5784a','#a96a40']; C=S/b
    obr=lambda u,v:((u+v)*w*q,(v-u)*w*q)   # układ kratki obrócony o 45 stopni
    W=[]
    for c in range(b):
        for a in range(b*n): W+=[(a,c,0),(a,c,1)]
    p.r.shuffle(W)
    for a,c,t in W: # przesunięcia: (1,1) jednostka = w dół kolumny, (n,-n) = następny słupek
        u0,v0=a+n*c,a-n*c
        A,B=((u0,v0+.5),(u0+n,v0+.5)) if t==0 else ((u0+.5,v0+1),(u0+.5,v0+1+n))   # pozioma i pionowa w układzie kratki
        A,B=[np.array([(x-y)*w*q,(x+y)*w*q]) for x,y in (A,B)]; o=np.floor(np.minimum(A,B)/S)*S; deseczka(p,A-o,B-o,w,K,'#7b4227','#cf9560',4,.7)
    p.laserunek('#6e3a55',70,.08); koniec(p,'jodelka',.45,.85,.035)
def klepka(): # długie deski (pionowo, słój wzdłuż v), styki czołowe w różnych miejscach
    p=Plotno(S,S,'#80503a',143); r=p.r; n=12; d=r.uniform(.94,1.06,n); X=np.r_[0,np.cumsum(d)]*S/d.sum(); st=0
    for i in range(n):
        st=(st+S*r.uniform(.33,.45))%S; m=1 if i%3==1 else 2; L=[S] if m==1 else [S*(t:=r.uniform(.42,.58)),S*(1-t)]; y=st
        for l in L: deseczka(p,((X[i]+X[i+1])/2,y),((X[i]+X[i+1])/2,y+l),X[i+1]-X[i],['#c98f5a','#c28852','#cc945f','#c58a57'],'#9c6238','#e7bd89',9,.75,1.05,.022); y+=l
    p.laserunek('#8a4c60',70,.07); koniec(p,'klepka',.4,.8,.035)
# ---------------- WYKŁADZINY ----------------
def runo(p,n,sz,barwa,kat=pi/2,roz=.5,dl=(8,14),kr=(.6,1),gl=.8): # dotknięcia na rozchwianej siatce, barwę każdego podaje wzór
    r=p.r; m=int(n**.5); d=S/m; Q=[(i,j) for i in range(m) for j in range(m)]; r.shuffle(Q)
    for i,j in Q: x,y=(i+.5+r.normal(0,.4))*d,(j+.5+r.normal(0,.4))*d; p.kreska(x,y,kat+r.normal(0,roz),r.uniform(*dl),sz*r.uniform(.8,1.2),barwa(x,y),kr=gl*r.uniform(*kr),suche=.1,wlos=.3,luk=.25,docisk=(.8,1,.35))
def wykladzina_granat(): # gładkie, strzyżone runo: krótkie dotknięcia, jaśniejsze końcówki
    p=Plotno(S,S,'#36436b',151); K=['#3f4d78','#39466e','#465583','#414f79']; r=p.r; runo(p,2900,8.5,lambda x,y:p.odcien(K[r.integers(4)],.05)); runo(p,1300,5,lambda x,y:p.odcien('#5a6a97',.06),dl=(5,10),gl=.55); p.laserunek('#32315c',40,.14); koniec(p,'wykladzina_granat',.3,.85,.04)
def wykladzina_piasek(): # pętelki bouclé: małe zawinięte dotknięcia w dwóch kierunkach, wyraźniejszy splot
    p=Plotno(S,S,'#b9a17d',152); K=['#cdb794','#c4ac87','#d6c2a1','#cab38f']; r=p.r; m=44; d=S/m
    for j in r.permutation(m):
        for i in range(m): x,y=(i+.5+.5*(j%2)+r.normal(0,.16))*d,(j+.5+r.normal(0,.16))*d; f=r.normal(0,.35); k=p.odcien(K[r.integers(4)],.045); p.pociagnij([(x-d*.5,y+d*.22),(x-d*.1,y-d*.3+r.normal(0,1)),(x+d*.5,y+d*.2)],d*r.uniform(.6,.78),k,kr=.85,suche=.05,wlos=.35,docisk=(.6,1,.5)); p.kreska(x,y-d*.22,f,d*.5,2.4,p.odcien('#e8d9bd',.04),kr=.35,suche=.3)
    p.laserunek('#a88a78',44,.12); koniec(p,'wykladzina_piasek',.3,.68,.04)
def wykladzina_luki(): # wzór tkany: ta sama ręka, ale łuki powstają z barwy pojedynczych kępek runa
    p=Plotno(S,S,'#57202b',153); r=p.r; F=np.zeros((S,S)); g=p._drg(20); Y,X=np.mgrid[0:S,0:S]+.5; X=X+g[0]*3; Y=Y+g[1]*3
    for cx,cy,M in luski(p,3,6,97,20,3,2):
        D=np.hypot((X-cx+S/2)%S-S/2,(Y-cy+S/2)%S-S/2)*(1+r.normal(0,.01)); f=np.where((D>62)&(D<83),1,np.where(D<34,.8,0))-.6*(D>91); F=np.where(M>.5,f,F)
    A,B,C=rgb('#612531'),rgb('#7f3943'),rgb('#4c1a26')
    def bar(x,y): v=F[int(y)%S,int(x)%S]; return p.odcien(A*(1-v)+B*v if v>=0 else A*(1+v)-C*v,.05,.015)
    runo(p,3600,8,bar,dl=(8,11),roz=.4); runo(p,5200,5.6,bar,dl=(5,9),roz=.45,gl=.85); p.laserunek('#46183a',44,.08); koniec(p,'wykladzina_luki',.4,.85,.04)
# ---------------- KAMIEŃ I SUFIT ----------------
def kamien(): # piaskowiec: każdy kamień osobno, poziome warstwy osadu suchym pędzlem i gąbka; spoina jaśniejsza niż cień
    p=Plotno(S,S,'#b8aa95',161); r=p.r; p.gabka('#a99a86',5,.4,.2); K=['#e2d6c2','#dacdb7','#e6dccb','#dccfbd','#d8ccb9']
    for x0,x1,y0,y1,i in mur(r,[1.2,.82,1.05,.76,.95],96,235,34):
        k=p.odcien(K[r.integers(5)],.022,.008); M=plyta(p,x0,x1,y0,y1,k,1.3,1.5,2.4,12,1.3); w,h=x1-x0,y1-y0; f=r.normal(0,.05)
        with p.w_masce(M):
            for _ in range(8): p.kreska(x0+r.uniform(0,w),y0+r.uniform(0,h),f+r.normal(0,.06),w*r.uniform(.4,.9),h*r.uniform(.12,.3),np.clip(k*r.uniform(.95,1.05),0,1),kr=.5,suche=.5,wlos=.7,luk=.03)
            for _ in range(3): p.kreska(x0+r.uniform(0,w),y0+r.uniform(0,h),f+r.normal(0,.05),w*r.uniform(.25,.6),r.uniform(2,4),p.odcien('#c6b59c'),kr=.35,suche=.6,luk=.05)
            p.gabka('#c9b9a2',4,.3,.42); p.gabka('#f2ead9',7,.35,.4)
        b=brzegi(M,2.6); p.naloz(b*np.clip(.5+p.szum(12)*.5,0,.8),rgb('#f3ebdc'))
    p.laserunek('#a58f92',60,.07); koniec(p,'kamien',.45,.8,.035)
def kaseton(): # biały sufit: gwasz, płyty 60 cm na mijankę z miękkim, wgłębionym polem
    p=Plotno(S,S,'#d3cfcd',162); r=p.r; d=S/2; dy=[r.normal(0,1.5),r.normal(0,1.5)]
    for j in range(2):
        for i in range(2):
            x0=i*d+j*d/2; y0,y1=j*d+dy[j],(j+1)*d+dy[(j+1)%2]; M=plyta(p,x0,x0+d,y0,y1,'#f3f1ed',1.2,.8,1.6,20,1.1,(.004,.001))
            with p.w_masce(M):
                for _ in range(10): p.kreska(x0+r.uniform(0,d),r.uniform(y0,y1),r.choice([0,pi/2])+r.normal(0,.1),r.uniform(90,180),r.uniform(26,46),p.odcien(['#f5f3f0','#f0eeea'][r.integers(2)],.004,.002),kr=.4,suche=.5,wlos=.25)
            e=30+r.normal(0,1); W=p.plama([(x0+e+8,y0+e),(x0+d-e-8,y0+e+r.normal(0,1)),(x0+d-e,y0+e+8),(x0+d-e+r.normal(0,1),y1-e-8),(x0+d-e-8,y1-e),(x0+e+8,y1-e+r.normal(0,1)),(x0+e,y1-e-8),(x0+e+r.normal(0,1),y0+e+8)],p.odcien('#ebe8e5',.004,.002),.9,2,2.2,16)
            with p.w_masce(W):
                p.naloz(brzegi(W,6)*np.clip(.7+p.szum(16)*.3,0,1),rgb('#d5d1d0'))
                for _ in range(7): p.kreska(x0+r.uniform(e,d-e),r.uniform(y0+e,y1-e),r.uniform(0,pi),r.uniform(70,130),r.uniform(26,44),p.odcien('#efedea',.004,.002),kr=.35,suche=.5,wlos=.2)
            z=np.clip(gaussian_filter(W,3,mode='wrap')-W,0,1)*2; p.naloz(z*np.clip(.6+p.szum(14)*.4,0,1),rgb('#fdfcfb')); p.naloz(brzegi(M,2.5)*np.clip(.5+p.szum(14)*.4,0,.8),rgb('#fdfcfb'))
    koniec(p,'kaseton',.6,.9,.02)
def arkusz(W,plik,px=700,m=1.0): # 1:1 (512) po lewej i 3×3 po prawej
    O=Image.new('RGB',(len(W)*520,1040),'#222')
    for i,n in enumerate(W):
        q=np.asarray(Image.open('t/s-'+n.replace('_','-')+'.png')); O.paste(Image.fromarray(q),(i*520,0)); O.paste(Image.fromarray(np.tile(q,(3,3,1))).resize((512,512),1),(i*520,520))
    O.save('z/S1-'+plik+'.png')
if __name__=='__main__':
    import time
    for n in sys.argv[1:] or list(PAL): t=time.time(); globals()[n](); print(n,round(time.time()-t,1),flush=True)
    json.dump({'s-'+k.replace('_','-'):v for k,v in KAFEL.items()},open('../pok/kafle-S1.json','w'),indent=1)
