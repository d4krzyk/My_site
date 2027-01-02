# BASEN PO 50 LATACH (w siatka2.py) i jego tekstury (python basen_r.py): deszczówka stoi w głębokiej części, muł i liście zeszły w rogi, brzeg wody wynika z mułu
import numpy as np,math
NX0,NX1,NZ0,NZ1=13.,40.,5.,24.; DNO=120.6; PLY=121.65; LUSTRO=121.02
def szm(x,y,s=0.): return np.sin(x*.31+1.9*np.sin(y*.23+s)+s)*np.sin(y*.37+1.6*np.sin(x*.19+2*s))+.45*np.sin(x*.93+1.5*np.sin(y*.71+s))*np.sin(y*1.07+1.3*np.sin(x*.61+3*s))+.22*np.sin(x*2.3+1.4*np.sin(y*1.9+s))*np.sin(y*2.7+1.2*np.sin(x*2.1+s))
def mul(x,z):      # wysokość mułu nad dnem: najwięcej w kątach od strony wiatru (prawy tylny i przy stopniach), reszta cienko
    d=lambda a,b,r:np.exp(-((x-a)**2+((z-b)*1.25)**2)/r**2); sc=np.minimum.reduce([x-13,40-x,24-z,np.where(x>22,z-12.2,9.)]); h=.95*d(40.3,24.6,8.2)+.62*d(40.5,12.,4.6)+.50*d(12.6,24.4,4.)+.30*np.exp(-np.maximum(sc,0)/.55)+.17*szm(x*1.25,z*1.25,1.)+.05*szm(x*5,z*5,2.)
    return DNO+np.maximum(h-.03,-.06)
if __name__=='__main__':      # tekstury
    from PIL import Image
    from scipy.ndimage import gaussian_filter as G
    CEL='../ruina4/tr/'; PM=30; W,Hh=int((NX1-NX0)*PM),int((NZ1-NZ0)*PM); rng=np.random.default_rng(77); xx,zz=np.meshgrid((np.arange(W)+.5)/PM+NX0,(np.arange(Hh)+.5)/PM+NZ0)
    def ziar(a,s): g=rng.random((int(Hh/a)+2,int(W/a)+2)); q=G(np.kron(g,np.ones((a,a)))[:Hh,:W],a*s); return (q-q.mean())/q.std()
    gr=lambda a,b,x:np.clip((x-a)/(b-a),0,1); mix=lambda A,B,m:A*(1-m[...,None])+np.asarray(B)*m[...,None]
    def liscie(I,ile,wsp,ciem=1.):      # pojedyncze liście: po 2–4 piksele, tam, gdzie je zwiało
        K=np.array([[.36,.25,.13],[.45,.33,.15],[.29,.21,.13],[.50,.40,.20]]); n=0
        while n<ile:
            y,x=rng.integers(1,I.shape[0]-3),rng.integers(1,I.shape[1]-3)
            if rng.random()>wsp[y,x]: continue
            k=K[rng.integers(4)]*ciem; I[y,x]=k; I[y+(rng.random()<.5),x+1]=k*.9; n+=1
            if rng.random()<.5: I[y+1,x]=k*.8
    # dno: płytki 25 cm, część odpadła całymi polami razem z klejem
    TI=.25; ix,iz=np.floor(xx/TI).astype(int),np.floor(zz/TI).astype(int); fx,fz=xx/TI-ix,zz/TI-iz; h=np.modf(np.abs(np.sin(ix*12.9898+iz*78.233))*43758.5)[0]; cx,cz=(ix+.5)*TI,(iz+.5)*TI
    br=szm(cx*1.5,cz*1.5,4.)+.35*(h-.5); od=br>.80; od|=(br>.50)&(h>.80); fug=(fx<.12)|(fz<.12)
    I=np.array([.47,.585,.585])*(.90+.16*h)[...,None]; I=mix(I,[.40,.46,.43],(fug*.75)); st=szm(xx*.9,zz*.9,7.)+.30*ziar(6,.5); I=mix(I,[.45,.43,.33],gr(-.35,1.0,st)*.62); I=mix(I,[.33,.36,.20],gr(.1,.9,st)*fug*.8)
    sus=(.49+.05*ziar(3,.5))[...,None]*np.array([1.,.95,.86]); I=np.where(od[...,None],sus,I); odg=np.roll(od,1,0)&~od; I=np.where((od&~np.roll(od,2,0))[...,None],I*.62,I); I=np.where(odg[...,None],I*1.10,I)
    d5=np.minimum(xx-13,np.minimum(zz-5,np.where(zz<12.2,22-xx,40-xx))); I=mix(I,[.29,.275,.17],np.clip(1.15-d5/(.55+.4*szm(xx*2,zz*2,3.)),0,1)*.85); I=mix(I,[.315,.345,.16],gr(.45,1.05,szm(xx*1.7,zz*1.7,9.)+1.1*np.exp(-d5/.5))*.75)
    for x0,z0,a,l in((14.5,5,1.2,7.2),(21.9,8.6,2.9,4.5)):      # pęknięcia niecki
        x,z=x0,z0
        for i in range(int(l*PM)): a+=(rng.random()-.5)*.5; x+=math.cos(a)/PM; z+=math.sin(a)/PM; q=(int((z-NZ0)*PM),int((x-NX0)*PM)); (0<=q[0]<Hh-1 and 0<=q[1]<W-1) and I.__setitem__((slice(q[0],q[0]+1+(rng.random()<.4)),q[1]),(.19,.18,.14))
    liscie(I,1500,np.clip(.06+np.exp(-d5/.8)*.9+.25*(st>.6),0,1)); Image.fromarray((I.clip(0,1)*255).astype(np.uint8)).save(CEL+'b-dno.png')
    # woda: ciemna, na brzegu prześwituje muł; kożuch glonów zepchnięty wiatrem w jedną stronę, postrzępiony, z oczkami
    g=LUSTRO-mul(xx,zz); I=np.zeros((Hh,W,3))+np.array([.118,.145,.100]); I*=(1+.10*szm(xx*.8,zz*.8,2.))[...,None]; I=mix(I,[.30,.285,.17],np.exp(-g.clip(0)/.10)*.85); I=mix(I,[.19,.20,.12],np.exp(-g.clip(0)/.30)*.6)
    wi=(xx-13)/27*.9+(zz-12.2)/11.8*.75; ob=szm(xx*1.05+.8*np.sin(zz*.7),zz*1.05,5.)+.42*szm(xx*3.1,zz*3.1,6.)+.20*ziar(4,.45)+.10*ziar(2,.5); brz=np.minimum.reduce([xx-13,24-zz,np.where(xx>22,zz-12.2,9)]); a=ob*.55+wi*1.05+.55*np.exp(-brz/.7)-1.22; a+=.35*np.exp(-g.clip(0)/.16)
    k=gr(.0,.03,a); I=mix(I,[.285,.310,.140],k); I=mix(I,[.350,.372,.180],gr(.22,.26,a+.18*ziar(5,.5))*k); I=mix(I,[.400,.408,.225],gr(.50,.54,a+.25*ziar(3,.5))*k*.8); I=np.where(((a>-.035)&(a<0))[...,None],I*.72,I)
    nit=np.abs(szm(xx*1.6+2.*np.sin(zz*.5),zz*1.6,8.)+.15*ziar(3,.5)); I=mix(I,[.27,.30,.13],((nit<.05)&(a>-.55)&(a<0))*.75); kr=(ziar(2,.4)>1.75)&(a>-.4); I=mix(I,[.33,.37,.15],kr*.9)
    liscie(I,620,np.clip(.03+.5*gr(-.3,.1,a)+np.exp(-brz/.6)*.6,0,1),.9); Image.fromarray((I.clip(0,1)*255).astype(np.uint8)).save(CEL+'b-woda.png')
    # ściany: cztery różne pasy po 12,8 m, u dołu osad i linie dawnych poziomów wody
    w,hh=640,80; O=[]
    for r in range(4):
        x,y=np.meshgrid((np.arange(w)+.5)/50,2.12-(np.arange(hh)+.5)/hh*2.12); ix,iy=np.floor(x/.25).astype(int),np.floor(y/.25).astype(int); h=np.modf(np.abs(np.sin(ix*12.9898+iy*78.233+r*3.1))*43758.5)[0]; X=(ix+.5)*.25; b=szm(X*1.9+r*9,iy*.6,r+1.); od=(b>.72)|((b>.42)&(h>.72)); fug=((x/.25)%1<.11)|((y/.25)%1<.14); I=np.array([.50,.61,.61])*(.90+.15*h)[...,None]; I=mix(I,[.42,.47,.43],fug*.7)
        I=np.where(od[...,None],np.array([.50,.475,.43])*(.93+.14*np.sin(x*9+y*13)[...,None]*.5),I); I=np.where((od&~np.roll(od,2,0))[...,None],I*.6,I)
        pz=.62+.05*np.sin(x*.49*2+r); I=mix(I,[.27,.255,.16],np.clip((pz-y)/.10+.5,0,1)*.80); 
        for q,s_ in((.86,.45),(1.02,.35),(1.31,.28)): I=mix(I,[.33,.31,.20],np.exp(-((y-q-.03*np.sin(x*1.3+q*9))/.028)**2)*s_)
        sm=np.zeros((hh,w)); 
        for _ in range(20):
            c=rng.random()*12.8; l=.3+rng.random()*1.3; s_=.03+.07*rng.random(); dd=np.abs((x-c+6.4)%12.8-6.4); sm=np.maximum(sm,np.clip(1.3-(dd/s_)**2,0,1)*np.clip(1-(2.1-y)/l,0,1)*(.4+.5*rng.random()))
        I=mix(I,[.30,.28,.19],sm); I=mix(I,[.31,.35,.16],np.clip(szm(x*2+r*5,y*2,6.)*1.3-.3,0,1)*np.clip(1.25-y*.75,0,1)*.8); O.append(I)
    Image.fromarray((np.concatenate(O).clip(0,1)*255).astype(np.uint8)).save(CEL+'b-sciana.png'); print('tekstury basenu',W,Hh)
else:
    pass
