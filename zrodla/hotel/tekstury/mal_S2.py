# POWIERZCHNIE S2: mokre, sportowe, techniczne, drzwi i widok za oknem. Każdy materiał inną techniką (opis przy funkcji).
from pedzle import *; import sys,json,time
from scipy.ndimage import distance_transform_edt
KAT='/tmp/hotel/'; KAF={}
def pole(p,sig): return p.szum(sig)
def rama(p,x0,y0,x1,y1,sc=2.5,lu=.8): # krzywy czworokąt: każdy róg i każdy bok trochę inny
    r=p.r; c=lambda: sc*r.uniform(.5,1.5); l=lambda: r.normal(0,lu); a,b,d,e=c(),c(),c(),c(); mx,my=(x0+x1)/2,(y0+y1)/2
    return [(x0+a+l()*.3,y0+l()),(mx+l()*3,y0+l()),(x1-b,y0+l()),(x1+l(),y0+b),(x1+l(),my),(x1+l(),y1-d),(x1-d,y1+l()),(mx+l()*3,y1+l()),(x0+e,y1+l()),(x0+l(),y1-e),(x0+l(),my),(x0+l(),y0+a)]
def siatka(p,kol,rz,fuga,drg=.8,mij=.5): # rzędy na mijankę; fuga ma w każdym miejscu inną szerokość
    r=p.r; dx,dy=p.w/kol,p.h/rz; Y=np.arange(rz+1)*dy+np.r_[r.normal(0,drg,rz),0]; Y[-1]=Y[0]+p.h; O=[]
    for j in range(rz):
        X=(np.arange(kol+1)+(j%2)*mij)*dx+r.normal(0,drg,kol+1); X[-1]=X[0]+p.w
        for i in range(kol): f=lambda: fuga/2*r.uniform(.7,1.3); O.append((X[i]+f(),Y[j]+f(),X[i+1]-f(),Y[j+1]-f()))
    return O
def glab(Mt): q=np.pad(Mt>.5,24,mode='wrap'); return distance_transform_edt(q)[24:-24,24:-24]
# ---------- GLAZURA: akwarela na szkliwie. Równe kwadraty, cienka jasna fuga; barwnik odpływa od brzegów, a w środku zostaje rozmyty refleks ----------
def glazura(n,K,FUG,z,ciem='#6f7fa6',sw=.5):
    p=Plotno(512,512,FUG,z); r=p.r; p.podmalowka([FUG],40,kr=.5,rozrzut=pi); K=rgb(K); Mt=np.zeros((512,512))
    for x0,y0,x1,y1 in siatka(p,8,8,2.3,.6,0):
        k=p.odcien(K,.009,.0015); w=x1-x0; cx,cy=(x0+x1)/2,(y0+y1)/2; M=p.plama(rama(p,x0,y0,x1,y1,1.3,.3),k,1,1,.7,9); Mt=np.maximum(Mt,M)
        with p.w_masce(M):
            for _ in range(2): p.kreska(cx+r.normal(0,w*.15),cy+r.normal(0,w*.15),r.uniform(0,pi),w*r.uniform(.5,.9),w*r.uniform(.5,.8),p.odcien(k*r.choice([.982,1.015]),.005,.002),kr=.4,suche=.05,wlos=.08,mokry=.4,luk=.2)
            q=r.uniform(.4,.55)*w; p.kreska(cx+r.normal(0,w*.08),cy+r.normal(0,w*.08),r.uniform(0,pi),q*.7,q*1.25,np.clip(k*.95+rgb(ciem)*.02,0,1),kr=r.uniform(.1,.28),suche=0,wlos=.03,mokry=.7,brzeg=.25,luk=.3,docisk=(.7,1,.7))
    p.mokro(2.4,9)
    for i in range(64): # refleks: krótki, miękki, prawie na każdej płytce trochę inny
        if r.random()<.72: x,y=(i%8+.5)*64+r.normal(0,5),(i//8+.5)*64+r.normal(-7,5); f=-.75+r.normal(0,.16); l=r.uniform(14,30); L=np.clip(K*1.07+.06,0,1); p.kreska(x,y,f,l,r.uniform(5,10),L,kr=r.uniform(.18,.4),suche=.1,wlos=.1,brzeg=.1,docisk=(.3,1,.2)); p.kreska(x+8,y+8,f,l*.6,3,L,kr=r.uniform(.1,.35),suche=.1,docisk=(.3,1,.2))
    D=glab(Mt); a=pole(p,16); p.naloz(np.exp(-((D-2.2)/1.7)**2)*np.clip(sw+a*.45,.05,.95)*Mt,np.clip(K*1.06+.05,0,1)); p.naloz(np.exp(-((D-6-a*1.5)/1.8)**2)*np.clip(.12+a*.18,0,.3)*Mt,np.clip(K*.91,0,1))
    p.ogranicz(.35); p.faktura(.014); p.zapisz(n)
def g_biala(): glazura('s-glazura-biala','#f4f2ee','#bfc2c7',101,'#b9bfd0',.45)
def g_piasek(): glazura('s-glazura-piasek','#e2d0b5','#f0e6d4',102,'#b08a90',.22)
def g_niebieska(): glazura('s-glazura-niebieska','#9ab0cb','#c9d5e3',103,'#6f7fa6',.22)
def g_szalwia(): glazura('s-glazura-szalwia','#b5bfab','#dbe0d2',104,'#7a8f9c',.22)
# ---------- GRES: gwasz. Matowa, kryjąca farba, drobiny wstemplowane gąbką ----------
def gres(n,K,FUG,z,DR):
    p=Plotno(512,512,FUG,z); r=p.r; p.tapuj(rgb(FUG)*.96,8,200,.4); Mt=np.zeros((512,512)); K=rgb(K)
    for x0,y0,x1,y1 in siatka(p,8,8,3,.5):
        k=p.odcien(K,.011,.002); w=x1-x0; cx,cy=(x0+x1)/2,(y0+y1)/2; M=p.plama(rama(p,x0,y0,x1,y1,1.6,.4),k,1,1.1,.9,8); Mt=np.maximum(Mt,M); f=r.uniform(0,pi)
        with p.w_masce(M):
            for _ in range(4): p.kreska(cx+r.normal(0,w*.25),cy+r.normal(0,w*.25),f+r.normal(0,.25),w*r.uniform(.7,1.2),w*r.uniform(.25,.45),p.odcien(k*r.choice([.978,1.018]),.006,.002),kr=.36,suche=.45,wlos=.4)
    with p.w_masce(Mt):
        p.gabka(K*1.07,4,.24,.3,2); p.gabka(K*.88,3.2,.22,.42,2)
        for k,m in DR:
            for _ in range(m): q=r.uniform(1.2,2.5); p.kreska(*r.uniform(0,512,2),r.uniform(0,pi),q*1.5,q,p.odcien(k,.05),kr=r.uniform(.2,.5),suche=0,wlos=0,docisk=(.8,1,.5))
    D=glab(Mt); a=pole(p,12); p.naloz(np.exp(-((D-1.6)/1.6)**2)*np.clip(.15+a*.4,0,.5)*Mt,K*.9); p.naloz(np.exp(-((D-4.5)/2)**2)*np.clip(a*.5,0,.4)*Mt,np.clip(K*1.08,0,1))
    p.ogranicz(.3); p.faktura(.035); p.zapisz(n)
def gres_p(): gres('s-gres','#cfc4b2','#b9afa2',111,(('#9d9389',240),('#ece4d5',220),('#b39c86',80)))
def gres_c(): gres('s-gres-ceglasty','#b08572','#c6b0a2',112,(('#94675a',220),('#cba892',220),('#8e6a6a',60)))
# ---------- MOZAIKA: mokry gwasz, kostka po kostce; każda ucięta inaczej ----------
def mozaika():
    p=Plotno(512,512,'#c9d3de',121); r=p.r; p.podmalowka(['#c6d0dc','#d3dbe2'],50,kr=.6,rozrzut=pi); KK=['#86a2ca','#7893bf','#96b0d2','#6885b4','#a9c0da','#7f9ac2','#5a78a9']; W=[.27,.22,.21,.09,.05,.15,.01]; n=20; dy=512/n; fal=[p.szum(44)[0]*1.6 for _ in range(n)]; fal.append(fal[0])
    Mt=np.zeros((512,512))
    for j in range(n):
        s=r.uniform(.88,1.13,n+(j%3==1)); X=np.r_[0,np.cumsum(s)]/s.sum()*512+r.uniform(0,40)
        for a,b in zip(X[:-1],X[1:]):
            F=lambda x,q: fal[q][int(x)%512]; f=lambda: r.uniform(.9,1.7); u=lambda: r.normal(0,.55); y0,y1=j*dy,(j+1)*dy; P=[(a+f()+u(),y0+F(a,j)+f()+u()*.7),(b-f()+u(),y0+F(b,j)+f()+u()*.7),(b-f()+u(),y1+F(b,j+1)-f()+u()*.7),(a+f()+u(),y1+F(a,j+1)-f()+u()*.7)]
            k=p.odcien(KK[r.choice(7,p=W)],.05,.01); M=p.plama(P,k,1,1.1,1.2,5); Mt=np.maximum(Mt,M); cx,cy=(a+b)/2,(y0+y1)/2
            with p.w_masce(M):
                p.kreska(cx+r.normal(0,3),cy+r.normal(0,3),r.uniform(0,pi),dy*.9,dy*r.uniform(.3,.6),np.clip(k*r.choice([.9,1.1]),0,1),kr=.45,suche=.3,wlos=.3)
                if r.random()<.4: p.kreska(cx+r.normal(0,4),cy+r.normal(0,4),r.uniform(-.6,.6),dy*.35,2.6,np.clip(k*1.12+.08,0,1),kr=.5,suche=.2,docisk=(.4,1,.2))
    D=glab(Mt); a=pole(p,10); p.naloz(np.exp(-((D-1.6)/1.4)**2)*np.clip(.3+a*.5,0,.7)*Mt,rgb('#c0d2e8')); p.mokro(1.2,12); p.ogranicz(.4); p.faktura(.03); p.zapisz('s-mozaika'); KAF['s-mozaika']=.8
# ---------- BETON: szpachla w łukach, każde pole zacierane w inną stronę ----------
def beton():
    p=Plotno(512,512,'#b9b3ad',131); r=p.r; Mt=np.zeros((512,512)); fal=[p.szum(60)[0]*2.6 for _ in range(4)]
    for j in range(2):
        for i in range(2):
            x0=i*256+j*128; y0=j*256; F=lambda a,q: fal[q][int(a)%512]; X=np.linspace(0,256,9)
            P=[(x0+t+1.5,y0+F(x0+t,j)+1.5) for t in X]+[(x0+256-1.5+F(y0+t,2+(i+1)%2)*(0<t<256),y0+t) for t in X[1:-1]]+[(x0+t-1.5,y0+256+F(x0+t,(j+1)%2)-1.5) for t in X[::-1]]+[(x0+1.5+F(y0+t,2+i)*(0<t<256),y0+t) for t in X[::-1][1:-1]]
            k=p.odcien('#bab4ae',.02,.008); M=p.plama(P,k,1,1.2,1.4,8); Mt=np.maximum(Mt,M)
            with p.w_masce(M):
                f0=r.uniform(0,pi)
                for _ in range(74): # łuk ręki z pacą
                    x,y=x0+r.uniform(-10,266),y0+r.uniform(-10,266); f=f0+r.normal(0,.8); l=r.uniform(60,150); s=r.choice([-1,1])*r.uniform(.12,.3); d=np.array([np.cos(f),np.sin(f)]); m=np.array([-d[1],d[0]]); q=p.odcien(['#c1bbb4','#b1aba7','#bab4ad','#c8c2ba'][r.integers(4)],.02,.008); w=r.uniform(24,50)
                    L=lambda t,o: np.array([x,y])+d*l*t+m*(s*l*(1-4*t*t)+o); T=(-.5,-.2,.15,.5); p.pociagnij([L(t,0) for t in T],w,q,kr=.42,suche=.35,wlos=.3,brzeg=.1,docisk=(.9,1,.8))
                    if r.random()<.5: p.pociagnij([L(t*.9,w*.46) for t in T],1.9,np.clip(q*1.1+.02,0,1),kr=.35,suche=.75,docisk=(.3,1,.2)); p.pociagnij([L(t*.8,-w*.46) for t in T],1.8,q*.86,kr=.3,suche=.75,docisk=(.3,1,.2))
    with p.w_masce(Mt): p.gabka('#a39d9b',7,.24,.36); p.gabka('#cfc9c0',12,.22,.28)
    p.naloz((1-Mt)*.75,rgb('#7d767a')); D=glab(Mt); a=pole(p,16); p.naloz(np.exp(-((D-3)/1.6)**2)*np.clip(.3+a*.6,0,.7)*Mt,rgb('#d3cdc4'))
    for _ in range(40): q=r.uniform(1.4,2.6); p.kreska(*r.uniform(0,512,2),r.uniform(0,pi),q*1.6,q,rgb('#8b8486'),kr=r.uniform(.3,.6),suche=0)
    p.ogranicz(.35); p.faktura(.05); p.zapisz('s-beton'); KAF['s-beton']=2.4
# ---------- ŚLAD DESEK: suche odbicie słojów w jasnym betonie; między deskami wyciśnięty, urywany grzbiet ----------
def deski_beton():
    p=Plotno(512,512,'#d6d1c9',132); r=p.r; n=12; dy=512/n; fal=[p.szum(70)[0]*1.7 for _ in range(n)]; fal.append(fal[0]); Y,X=np.mgrid[0:512,0:512]+.5
    for j in range(n):
        o=lambda c: (Y-c+256)%512-256; a,b=j*dy+fal[j][None],(j+1)*dy+fal[j+1][None]; M=gladko(o(a),-1,1)*(1-gladko(o(b),-1,1)); k=p.odcien('#d7d2ca',.013,.002); cy=(j+.5)*dy; st=(j*197+r.uniform(-30,30))%512
        with p.w_masce(M):
            p.naloz(np.ones((512,512))*.9,k)
            for _ in range(16): p.kreska(r.uniform(0,512),cy+r.uniform(-dy/2,dy/2),r.normal(0,.025),r.uniform(130,300),r.uniform(9,20),p.odcien(k*r.choice([.97,1.025]),.012,.003),kr=.45,luk=.015,suche=.5,wlos=.8)
            ys=-dy/2+3; sx=r.uniform(0,512); sek=r.random()<.42; sy=r.uniform(-7,7)
            while ys<dy/2-2:
                x=r.uniform(0,512)
                for _ in range(r.integers(1,3)):
                    l=r.uniform(90,260); T=np.linspace(0,1,8); P=[]
                    for t in T: q=x+t*l; dd=((q-sx+256)%512-256); P.append((q,cy+ys+(np.sign(ys-sy)*8*np.exp(-(dd/34)**2)*np.exp(-abs(ys-sy)/11) if sek else 0)+1.8*np.sin(q/512*4*pi+j*1.3)+r.normal(0,.4)))
                    c=r.random()<.6; p.pociagnij(P,r.uniform(1.6,3.4),p.odcien('#b8b1ad' if c else '#eae6de',.03,.006),kr=r.uniform(.22,.5),suche=r.uniform(.4,.8),wlos=.4,docisk=(.2,1,.1)); x+=l*r.uniform(1,1.5)
                ys+=r.uniform(3.6,7)
            if sek: p.kreska(sx,cy+sy,.1,13,8,rgb('#bdb6b1'),kr=.6,suche=.1,docisk=(.6,1,.6)); p.kreska(sx+1,cy+sy,.1,6,3.4,rgb('#a29a98'),kr=.5,suche=0)
            p.pociagnij([(st+r.normal(0,1),cy-dy/2-2),(st+r.normal(0,1),cy),(st+r.normal(0,1),cy+dy/2+2)],2.4,rgb('#a59d9b'),kr=.6,suche=.1); p.pociagnij([(st+2.6,cy-dy/2),(st+2.4+r.normal(0,.6),cy),(st+2.6,cy+dy/2)],2,rgb('#eeeae2'),kr=.55,suche=.4)
    for j in range(n):
        for x0 in range(0,512,128):
            T=np.linspace(-10,140,7); q=lambda d: [(x0+t,j*dy+fal[j][int(x0+t)%512]+d+r.normal(0,.35)) for t in T]
            p.pociagnij(q(1.6),r.uniform(1.6,2.8),rgb('#9f9896'),kr=r.uniform(.35,.65),suche=.3,docisk=(.5,1,.5))
            p.pociagnij(q(-.8),r.uniform(1.8,3),rgb('#f0ece4'),kr=r.uniform(.4,.75),suche=.5,docisk=(.4,1,.4))
    p.gabka('#c3bcb7',5,.16,.42); p.ogranicz(.3); p.faktura(.05); p.zapisz('s-deski-beton'); KAF['s-deski-beton']=1.8
# ---------- SOSNA: przezroczyste laserunki na jasnym gruncie; cienkie słoje kładzione mokrym czubkiem pędzla ----------
def sosna():
    p=Plotno(512,512,'#e0bd8d',141); r=p.r; n=10; g=np.r_[0,np.sort(np.arange(1,n)/n+r.normal(0,.006,n-1)),1]*512; fal=[p.szum(80)[:,0]*1.5 for _ in range(n)]; fal.append(fal[0]); Y,X=np.mgrid[0:512,0:512]+.5; SEK={2:(.31,-.2),6:(.72,.15),9:(.12,.05)}
    for i in range(n):
        o=lambda c: (X-c+256)%512-256; M=gladko(o(g[i]+fal[i][:,None]),-.9,.9)*(1-gladko(o(g[i+1]+fal[i+1][:,None]),-.9,.9)); w=g[i+1]-g[i]; cx=(g[i]+g[i+1])/2; k=p.odcien('#debb8c',.028,.012); s=SEK.get(i)
        with p.w_masce(M):
            p.naloz(np.ones((512,512)),k)
            for _ in range(11): p.kreska(cx+r.uniform(-w/2,w/2),r.uniform(0,512),pi/2+r.normal(0,.02),r.uniform(160,330),r.uniform(12,26),p.odcien(['#d3a672','#e8caa0','#d9b081'][r.integers(3)],.03),kr=.3,mokry=.35,luk=.012,suche=.25,wlos=.35)
            xs=-w/2+2; c0=r.uniform(-.2,.2)*w; faz=r.uniform(0,6)
            def fx(x,y):
                q=x+2.2*np.sin(y/512*2*pi+faz)+1.2*np.sin(y/512*4*pi+faz*2)
                if s: dy=((y-s[0]*512+256)%512-256); dx=x-s[1]*w; q+=(1 if dx>0 else -1)*9*np.exp(-(dy/30)**2)*np.exp(-abs(dx)/13)
                return cx+q
            while xs<w/2-1:
                y=r.uniform(0,512); gr=1-abs(xs-c0)/w
                for _ in range(2): l=r.uniform(150,360); p.pociagnij([(fx(xs,y+t*l)+r.normal(0,.35),y+t*l) for t in np.linspace(0,1,9)],r.uniform(1.6,3.6)*(.7+gr*.6),p.odcien('#bf8350' if r.random()<.75 else '#f3dcb6',.04),kr=r.uniform(.2,.5),suche=r.uniform(.1,.5),wlos=.25,docisk=(.2,1,.1)); y+=l*r.uniform(.9,1.3)
                xs+=r.uniform(3.6,8.5)
            if s: a,b=cx+s[1]*w,s[0]*512; [p.kreska(a+r.normal(0,.6),b,pi/2+.1,q*1.45,q,rgb(kk),kr=.7,suche=0,wlos=.2,docisk=(.6,1,.6)) for q,kk in ((11,'#b67a4b'),(7.5,'#8f5639'),(3.4,'#b98058'))]
            p.naloz(np.exp(-((o(g[i]+fal[i][:,None])-3.6)/2.6)**2)*np.clip(.35+pole(p,16)*.4,0,.7),rgb('#f3dfbd'))
    for i in range(n):
        for y0 in range(0,512,128): p.pociagnij([(g[i]+fal[i][int(y0+t)%512]+r.normal(0,.3),y0+t) for t in np.linspace(-12,140,7)],r.uniform(1.9,3.2),rgb('#84513a'),kr=r.uniform(.5,.8),suche=.15,wlos=.2,docisk=(.6,1,.6))
    p.laserunek('#b06a5a',70,.08); p.ogranicz(.35); p.faktura(.04); p.zapisz('s-sosna'); KAF['s-sosna']=1.2
# ---------- KOREK: gąbka i tysiące przyciśniętych okruchów, ciepłe i ciemne na przemian ----------
def korek():
    p=Plotno(512,512,'#a47c59',151); r=p.r; p.gabka('#8c5f41',6,.5,.1); KK=['#b8906b','#ad835f','#c39d77','#a27a58','#cdaa84','#927053']
    for q0,m in ((15,900),(10,1700),(6,1500)):
        for _ in range(m):
            q=q0*r.uniform(.6,1.2); x,y=r.uniform(0,512,2); f=r.uniform(0,pi); k=p.odcien(KK[r.choice(6,p=[.24,.24,.17,.18,.07,.1])],.05); p.kreska(x,y,f,q*r.uniform(.7,1.3),q*r.uniform(.6,.9),k,kr=r.uniform(.6,.9),suche=.15,wlos=.3,brzeg=.45,docisk=(.6,1,.5),luk=.2)
    for _ in range(420): q=r.uniform(1.8,4); p.kreska(*r.uniform(0,512,2),r.uniform(0,pi),q*r.uniform(1.4,2.8),q*.75,p.odcien('#6b4433',.05),kr=r.uniform(.35,.75),suche=.1,brzeg=.4,docisk=(.5,1,.3),luk=.3)
    for _ in range(260): q=r.uniform(2,4.5); p.kreska(*r.uniform(0,512,2),r.uniform(0,pi),q*1.6,q*.7,p.odcien('#e3c199',.04),kr=.45,suche=.4)
    p.laserunek('#7a4a58',50,.06); p.ogranicz(.25); p.faktura(.05); p.zapisz('s-korek'); KAF['s-korek']=.8
# ---------- PŁYTA AKUSTYCZNA: kreda na gładkiej farbie, dziurki stawiane palcem maczanym w farbie ----------
def perforacja():
    p=Plotno(512,512,'#ded6ca',161); r=p.r; Mt=np.zeros((512,512)); n=26; d=512/n
    for x0,y0,x1,y1 in siatka(p,2,2,4,1.2):
        k=p.odcien('#ded6ca',.014,.006); M=p.plama(rama(p,x0,y0,x1,y1,4,1),k,1,1.1,1.3,8); Mt=np.maximum(Mt,M); f=r.choice([0,pi/2])
        with p.w_masce(M):
            for _ in range(26): p.kreska(r.uniform(x0,x1),r.uniform(y0,y1),f+r.normal(0,.08),r.uniform(90,220),r.uniform(20,44),p.odcien(['#e4dccf','#d8d0c5','#e0d8cd'][r.integers(3)],.015,.006),kr=.45,suche=.5,wlos=.5,luk=.04)
    p.naloz((1-Mt)*.6,rgb('#a2978f')); D=glab(Mt); a=pole(p,14); p.naloz(np.exp(-((D-2.4)/1.6)**2)*np.clip(.4+a*.5,0,.8)*Mt,rgb('#f1ebe0'))
    fx,fy=p.szum(50)*3.2,p.szum(50)*3.2
    for j in range(n):
        for i in range(n):
            x,y=(i+.5)*d,(j+.5)*d; a,b=int(y)%512,int(x)%512; x+=fx[a,b]+r.normal(0,.85); y+=fy[a,b]+r.normal(0,.85); q=r.uniform(4.4,6.4); f=r.uniform(0,pi)
            if D[int(y)%512,int(x)%512]<6: continue
            p.kreska(x+.4,y+1,f,q*.9,q*1.45,rgb('#f2ece1'),kr=.55,suche=0,wlos=.1,docisk=(.8,1,.7)); p.kreska(x,y,f,q*r.uniform(.4,.7),q,p.odcien('#6d615f',.07,.01),kr=r.uniform(.78,.95),suche=0,wlos=.1,brzeg=.3,docisk=(.8,1,.7),luk=.2)
    p.ogranicz(.4); p.faktura(.04); p.zapisz('s-perforacja'); KAF['s-perforacja']=1.2
# ---------- FARBA OLEJNA: szeroki, twardy pędzel; mokre grzbiety po włosiu, warstwa kładziona krzyżem i ściągnięta w dół ----------
def olejna(n,K,z,kat=pi/2):
    p=Plotno(512,512,K,z); r=p.r; K=rgb(K); J=np.clip(K*1.06+.02,0,1); C=K*.94
    p.podmalowka([K,(K+C)/2,(K+J)/2],70,kat=kat+pi/2,rozrzut=.25,kr=.4,wlos=.6,suche=.6,docisk=(.3,1,.3))
    for _ in range(96): p.kreska(*r.uniform(0,512,2),kat+r.normal(0,.05),r.uniform(260,470),r.uniform(34,64),p.odcien([K,J,C][r.integers(3)],.016,.004),kr=.42,suche=.8,wlos=.85,luk=.02,czest=.6,brzeg=.5,docisk=(.12,1,.3))
    for _ in range(70): x,y=r.uniform(0,512,2); f=kat+r.normal(0,.04); l=r.uniform(70,220); w=r.uniform(1.6,3); p.kreska(x,y,f,l,w,np.clip(K*1.13+.045,0,1),kr=r.uniform(.25,.5),suche=.65,luk=.015,docisk=(.3,1,.1)); p.kreska(x+w,y+4,f,l*.8,w*.9,K*.86,kr=r.uniform(.2,.38),suche=.65,luk=.015,docisk=(.3,1,.1))
    p.suchym(np.clip(K*1.1+.03,0,1),40,14,kat,.05,.22,5); p.laserunek(K*np.array([.88,.86,.95]),60,.1); p.ogranicz(.3); p.faktura(.045); p.zapisz(n); KAF[n]=1.6
def o_szalwia(): olejna('s-olejna-szalwia','#a8b39d',176)
def o_piasek(): olejna('s-olejna-piasek','#d8c3a0',172)
def o_niebieska(): olejna('s-olejna-niebieska','#8aa3c3',173)
# ---------- GUMA: gładki gwasz mokre w mokre i granulki strzepnięte z pędzla ----------
def guma():
    p=Plotno(512,512,'#8f8b8a',181); r=p.r; p.podmalowka(['#918d8c','#8c8888','#94908e'],60,kr=.4,rozrzut=pi,wlos=.3,suche=.5,docisk=(.3,1,.3)); p.mokro(12,24); p.gabka('#7f7b7d',4,.35,.25,2); p.gabka('#9c999b',5,.3,.3,2)
    for k,m,q0 in (('#6d6b74',620,3.2),('#aeaaaa',560,3.2),('#6f86ac',170,3.6),('#b98572',120,3.4),('#d3ccc2',150,3)):
        for _ in range(m): q=q0*r.uniform(.7,1.4); p.kreska(*r.uniform(0,512,2),r.uniform(0,pi),q*r.uniform(1,2),q,p.odcien(k,.05),kr=r.uniform(.45,.85),suche=.05,wlos=.1,brzeg=.45,docisk=(.6,1,.4),luk=.3)
    p.ogranicz(.25); p.faktura(.04); p.zapisz('s-guma'); KAF['s-guma']=1.6
# ---------- WIDOK: plakatowa tempera. Płaskie fale nieba i trzy pasma pagórków; góra i dół z zapasem, potem przycięte ----------
def widok():
    p=Plotno(512,512,'#b4cfe8',191); r=p.r; Z=128; X=np.arange(-20,540,20.)
    def fala(y,am,k,faz=None,ok=(1,2,3)):
        f=r.uniform(0,2*pi,3); h=sum(am/(i+1)*np.sin(X/512*2*pi*o+f[i]) for i,o in enumerate(ok)); G=[(x,Z+y+q+r.normal(0,.5)) for x,q in zip(X,h)]; H=np.interp(np.arange(512)+.5,X,[g[1] for g in G]); Y=np.arange(512)[:,None]+.5; M=gladko(Y+p._drg(9)[1]*1.4,H-1.1,H+1.1); k=rgb(k); p.naloz(M,k)
        with p.w_masce(M):
            for _ in range(30): p.kreska(r.uniform(0,512),Z+y+r.uniform(-10,60),r.normal(0,.07),r.uniform(110,260),r.uniform(12,30),p.odcien(k,.018,.006),kr=.5,suche=.4,wlos=.4,luk=.05)
        return G,k
    p.podmalowka(['#a9c7e6','#b1cde9'],60,kr=.6,rozrzut=.08,wlos=.3)
    for y,a,k in ((22,9,'#b9d2ea'),(52,11,'#c6dbed'),(84,9,'#d4e3ef'),(112,8,'#e0eaf0'),(138,5,'#ebeff0')):
        G,k=fala(y,a,k); p.pociagnij([(x,y_-1) for x,y_ in G[1:-1]],4.5,np.clip(k*1.04+.02,0,1),kr=.45,suche=.3,docisk=(1,1,1))
    for y,a,k,o in ((168,9,'#bccbd6',(1,2,4)),(190,10,'#a9bdbf',(1,3,4)),(214,9,'#9fb49f',(1,2,3))):
        G,k=fala(y,a,k,ok=o)
        for _ in range(7): i=r.integers(2,len(X)-6); p.pociagnij([(x,y_+r.uniform(9,13)) for x,y_ in G[i:i+5]],r.uniform(5,9),np.clip(k*1.05+.015,0,1),kr=.4,suche=.4,docisk=(.2,1,.2))
    p.C=gaussian_filter(p.C,(.8,.8,0),mode='wrap'); p.faktura(.02); p.C=p.C[Z:Z+256]; p.zapisz('s-widok')
# ---------- DRZWI: 0,95×2,25 m na 512×1024 (piksel nie jest kwadratowy: 539 px/m w poziomie, 455 w pionie) ----------
SX,SY=512/.95,1024/2.25
def pr(x0,x1,d0,d1): return x0*SX,1024-d1*SY,x1*SX,1024-d0*SY   # metry: od lewej i od dołu -> piksele
def slojek(p,box,pion,BAZ,CIE,SWI,gest=1,plomien=False): # kawałek drewna: podmalówka i słoje wzdłuż
    r=p.r; x0,y0,x1,y1=box; f=pi/2 if pion else 0; L,W=(y1-y0,x1-x0) if pion else (x1-x0,y1-y0); at=lambda u,v: (x0+v,y0+u) if pion else (x0+u,y0+v)
    p.podm=p.odcien(BAZ[r.integers(len(BAZ))],.02); p.naloz(np.ones((p.h,p.w)),p.podm); faz=r.uniform(0,6); am=min(5,W*.05)
    for _ in range(int(L*W/2600)+5): x,y=at(r.uniform(0,L),r.uniform(0,W)); p.kreska(x,y,f+r.normal(0,.025),r.uniform(.3,.7)*min(L,400),r.uniform(14,32),p.odcien(BAZ[r.integers(len(BAZ))],.045),kr=.55,luk=.02,suche=.4,wlos=.6)
    vc=W*(plomien or .5); uc=L*(.36 if L>300 else .6)
    def g(v,u):
        q=v+am*np.sin(u/260+faz)+am*.4*np.sin(u/95+faz*2+v*.03)
        if plomien: dx=v-vc; q+=(1 if dx>0 else -1)*(1-np.exp(-abs(dx)/4))*W*.075*np.exp(-((u-uc)/(L*.17))**2)*np.exp(-abs(dx)/(W*.16))
        return q
    v=3.
    while v<W-2:
        u=r.uniform(-60,L*.4)
        for _ in range(r.integers(2,4)): l=r.uniform(.3,.75)*min(L,460); p.pociagnij([at(u+t*l,g(v,u+t*l)+r.normal(0,.7)) for t in np.linspace(0,1,8)],r.uniform(2.2,6),p.odcien(CIE if r.random()<.6 else SWI,.05),kr=r.uniform(.25,.55),suche=r.uniform(.2,.7),wlos=.4,docisk=(.2,1,.1)); u+=l*r.uniform(.8,1.4)
        v+=r.uniform(5,13)/gest

def krawedz(p,x0,y0,x1,y1,k,sz,kr,o=0,su=.25): # cztery osobne pociągnięcia dookoła, każde urwane gdzie indziej
    r=p.r
    for a,b in (((x0-o,y0-o),(x1+o,y0-o)),((x1+o,y0-o),(x1+o,y1+o)),((x1+o,y1+o),(x0-o,y1+o)),((x0-o,y1+o),(x0-o,y0-o))):
        a,b=np.array(a),np.array(b); n=max(3,int(np.hypot(*(b-a))/110)); T=np.linspace(0,1,n+1)
        for i in range(n): p.pociagnij([a+(b-a)*t+r.normal(0,.7,2) for t in np.linspace(max(0,T[i]-.02),min(1,T[i+1]+.02),4)],sz*r.uniform(.8,1.2),rgb(k),kr=kr*r.uniform(.7,1),suche=su,wlos=.3,docisk=(.8,1,.8))
def klamka(p,x,d): # prosty szyld i dźwignia; metal suchym pędzlem
    r=p.r; X,Y=x*SX,1024-d*SY; a,b=.021*SX,.085*SY; S='#a9a7ad'; J='#e2dfda'; C='#66606b'
    p.plama([(X-a-1,Y-b*.95),(X,Y-b-3),(X+a+4,Y-b*.95),(X+a+4,Y+b*1.0),(X+2,Y+b+5),(X-a-1,Y+b)],'#53302a',.55,2.2,1.5)
    M=p.plama([(X-a,Y-b*.93),(X-a*.5,Y-b),(X+a*.55,Y-b),(X+a,Y-b*.93),(X+a*1.03,Y+b*.94),(X+a*.5,Y+b),(X-a*.5,Y+b*1.01),(X-a*.97,Y+b*.93)],S,1,1,1.2)
    with p.w_masce(M):
        for _ in range(16): p.kreska(X+r.uniform(-a,a),Y+r.uniform(-b,b),pi/2+r.normal(0,.05),b*r.uniform(.6,1.3),r.uniform(4,8),p.odcien([S,J,'#8e8b96'][r.integers(3)],.03),kr=.55,suche=.5,wlos=.7)
    q=Y-b*.32; l=.118*SX; h=.0125*SY; p.pociagnij([(X,q+h*1.0),(X+l*.6,q+h*1.1),(X+l,q+h*1.3)],h*2,rgb('#53302a'),kr=.45,suche=0,brzeg=.1)
    p.kreska(X,q,0,h*2.2,h*3.1,rgb('#8f8c96'),kr=1,suche=0,docisk=(.8,1,.8)); 
    p.pociagnij([(X-3,q),(X+l*.5,q-1),(X+l*.86,q),(X+l,q+3)],h*2.1,rgb(S),kr=1,suche=0,wlos=.2,brzeg=.1,docisk=(1,1,.8)); p.pociagnij([(X,q-h*.35),(X+l*.5,q-h*.45),(X+l*.9,q-h*.2)],h*.7,rgb('#f1eeea'),kr=.8,suche=.3,docisk=(.4,1,.2)); p.pociagnij([(X+2,q+h*.7),(X+l*.6,q+h*.65),(X+l*.95,q+h*.9)],h*.5,rgb(C),kr=.55,suche=.4)
    p.kreska(X,Y+b*.5,pi/2,9,4.4,rgb('#3b3038'),kr=.9,suche=0,docisk=(1,1,.6))
def prost(p,x0,y0,x1,y1,c=0,dr=0): # poszarpany prostokąt jako maska; dr: krzywizna boków
    r=p.r; k=[]; Q=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for a,b in zip(Q,Q[1:]+Q[:1]): a,b=np.array(a,float),np.array(b,float); k+=[tuple(a+(b-a)*t+r.normal(0,dr,2)) for t in np.linspace(.03,.97,5)]
    return p.plama(k,None,1,1.2,1.2,10)
def drzwi():
    p=Plotno(512,1024,'#c07a42',201); r=p.r; B,C,S=['#c07a42','#b7713b','#c98549','#ba7440'],'#8a4527','#e2a566'; w=.145
    CZ=[(pr(-.03,w,-.05,2.3),1),(pr(.95-w,.98,-.05,2.3),1),(pr(w,.95-w,2.09,2.3),0),(pr(w,.95-w,.90,1.13),0),(pr(w,.95-w,-.05,.23),0)]
    for b,pi_ in CZ:
        with p.w_masce(prost(p,*b,dr=.6)): slojek(p,b,pi_,B,C,S)
    for d0,d1 in ((1.13,2.09),(.23,.90)):
        x0,y0,x1,y1=b=pr(w,.95-w,d0,d1)
        with p.w_masce(prost(p,*b,dr=1)): 
            slojek(p,b,1,['#ad6836','#a5602f','#b57040','#aa6635'],'#7a3b23','#cf9055',.8)
        o=30; c=(x0+o,y0+o*.86,x1-o,y1-o*.86); krawedz(p,*c,'#6f3421',9,.35,2,.4)
        with p.w_masce(prost(p,*c,dr=1.4)): slojek(p,c,1,['#c57f46','#bd7740','#cd8b50','#c07a42'],C,S,1,.36 if d1>2 else .66)
        krawedz(p,*c,'#eab982',4.6,.6,-3,.5); krawedz(p,x0,y0,x1,y1,'#5a2a24',5,.8,-2,.15); krawedz(p,x0,y0,x1,y1,'#e6ae72',3.8,.5,3.5,.5)
    for x in (w,.95-w):
        for a,b in ((-.02,.23),(.90,1.13),(2.09,2.27)): X=x*SX; p.pociagnij([(X+r.normal(0,.6),1024-(a+(b-a)*t)*SY) for t in (0,.35,.7,1)],2.6,rgb('#6a3324'),kr=.6,suche=.2,docisk=(.8,1,.8))
    for x,d,q in ((.145+.056+.543*.36,1.13+.96*.60,1),(.145+.056+.543*.66,.23+.67*.43,.8)): # dwa małe sęki
        X,Y=x*SX,1024-d*SY
        for w_,k in ((13,'#96552f'),(8.5,'#5f2f26'),(4,'#8a4a2e')): p.kreska(X+r.normal(0,.6),Y+r.normal(0,.6),pi/2+.1,w_*1.7*q,w_*q,rgb(k),kr=.75,suche=0,wlos=.2,docisk=(.6,1,.6))
    p.laserunek('#7a3f5a',110,.08); p.laserunek('#ffd49a',90,.10,.2); klamka(p,.078,1.03); p.faktura(.045); p.zapisz('s-drzwi')
def drzwi_zap():
    p=Plotno(512,1024,'#a8ae9f',202); r=p.r; K=rgb('#a8ae9f'); p.podmalowka([K,K*.97,np.clip(K*1.03,0,1)],80,kat=0,rozrzut=.15,kr=.35,wlos=.6,suche=.6,docisk=(.3,1,.3))
    for _ in range(150): p.kreska(r.uniform(0,512),r.uniform(0,1024),pi/2+r.normal(0,.035),r.uniform(320,640),r.uniform(36,66),p.odcien(K*r.choice([.96,1,1.04]),.016,.004),kr=.42,suche=.8,wlos=.85,luk=.012,czest=.6,brzeg=.5,docisk=(.12,1,.3))
    for _ in range(80): x,y=r.uniform(0,512),r.uniform(0,1024); l=r.uniform(90,260); p.kreska(x,y,pi/2+r.normal(0,.03),l,r.uniform(1.6,3),np.clip(K*1.13+.04,0,1),kr=.4,suche=.65,luk=.012,docisk=(.3,1,.1)); p.kreska(x+2.5,y,pi/2+r.normal(0,.03),l*.8,2,K*.85,kr=.3,suche=.65,luk=.012,docisk=(.3,1,.1))
    x0,y0,x1,y1=pr(.055,.895,.05,.36); p.plama([(x0-2,y0-1),(x1+3,y0),(x1+3,y1+4),(x0-2,y1+4)],'#59605f',.6,2,1.6); b=(x0,y0,x1,y1)
    with p.w_masce(prost(p,*b,dr=.9)):
        p.naloz(np.ones((1024,512)),rgb('#a9a8ae'))
        for _ in range(80): p.kreska(r.uniform(x0,x1),r.uniform(y0,y1),r.normal(0,.03),r.uniform(120,300),r.uniform(8,22),p.odcien(['#b3b1b5','#9b99a2','#c6c3c2','#a9a7ad'][r.integers(4)],.02,.01),kr=.5,suche=.6,wlos=.8,luk=.015)
        for _ in range(14): p.kreska(r.uniform(x0,x1),r.uniform(y0,y1),r.normal(0,.5),r.uniform(20,60),1.8,rgb('#e9e6e2'),kr=.4,suche=.6,luk=.1)
    krawedz(p,*b,'#e4e1dd',3.4,.6,-3,.5); krawedz(p,*b,'#77747f',2.6,.55,-.5,.3)
    for x in (.082,.475,.868):
        for d in (.082,.328): X,Y=x*SX+r.normal(0,1.2),1024-d*SY+r.normal(0,1.2); p.kreska(X,Y,0,5,8.5,rgb('#6f6c77'),kr=.85,suche=0,docisk=(.8,1,.8)); p.kreska(X-.5,Y-1,0,4,5,rgb('#dcd9d6'),kr=.8,suche=0); p.kreska(X,Y-.6,r.uniform(0,pi),5,1.6,rgb('#6a6671'),kr=.8,suche=0)
    klamka(p,.078,1.03); p.laserunek('#7d7787',110,.06); p.faktura(.045); p.zapisz('s-drzwi-zaplecze')
WS='g_biala g_piasek g_niebieska g_szalwia gres_p gres_c mozaika beton deski_beton sosna korek perforacja o_szalwia o_piasek o_niebieska guma widok drzwi drzwi_zap'.split()
KAFLE={**{'s-glazura-'+a:1.2 for a in ('biala','piasek','niebieska','szalwia')},'s-gres':1.6,'s-gres-ceglasty':1.6,'s-mozaika':.8,'s-beton':2.4,'s-deski-beton':1.8,'s-sosna':1.2,'s-korek':.8,'s-perforacja':1.2,**{'s-olejna-'+a:1.6 for a in ('szalwia','piasek','niebieska')},'s-guma':1.6}
if __name__=='__main__':
    for n in sys.argv[1:] or WS: t=time.time(); globals()[n](); print(n,round(time.time()-t,1),flush=True)
    json.dump(KAFLE,open(KAT+'pok/kafle-S2.json','w'),indent=1)
