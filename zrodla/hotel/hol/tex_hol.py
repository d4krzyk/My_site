# kamień, piaskowiec, deski w betonie, orzech: 1024 px -> styl gry 512 px
from tex_wspolne import *
import sys
N=1024; y,x=siatka(N); CO=sys.argv[1:] or ['posadzka','piask','deski','drewno','listwa','beton']
def spoina(out,d,w,gl_,barwa,sz=1.0): # wklęsła fuga: ciemna w środku, miękko zaokrąglona krawędź płyty
    k=np.exp(-(np.maximum(d-w*.5,0)/(w*.55*sz))**2); return mix(out,c(barwa),k*gl_)
if 'posadzka' in CO:
    # serpentynit: ciemna, zielonoczarna skała z chmurami, pokruszona i zabliźniona; jedna główna rodzina żył na ukos, druga cieńsza w poprzek
    def blok(s):
        a=fbm(N,120,s); b=fbm(N,30,s+7); ch=wez(a,b*26,fbm(N,40,s+9)*26); out=mix(c('141a19'),c('2d3935'),.45+.24*ch+.07*b)
        cie=gl(.4,1.5,wez(fbm(N,26,s+11),b*14,a*14)); out=mix(out,c('111615'),cie*.28)            # ciemniejsze gniazda
        z1,m1=zylki(N,(1,2),s+30,2.3,.9,.12); z2,m2=zylki(N,(2,3),s+60,1.1,1.0,.10); z3,_=zylki(N,(7,-4),s+90,.6,1.0,.05); obok=G(z1,30,mode='wrap'); obok/=obok.max()
        out=mix(out,c('52675d'),m1*.30+m2*.12); out=mix(out,c('9aa79b'),z1*.50); out=mix(out,c('74877b'),z2*.34); return mix(out,c('5f7167'),z3*.32*(.25+obok))
    B=[blok(1300+i*140) for i in range(3)]; r,k,d,_,_=cegielka(N,512,256); out=np.zeros((N,N,3)); q=np.random.default_rng(4)
    for i in range(4):
        for j in range(2):   # osiem płyt wyciętych z różnych miejsc bloków, część obrócona o 180 stopni
            b=B[(i+j*2)%3]; b=b[::-1,::-1] if (i+j)%2 else b; b=np.roll(b,tuple(q.integers(0,N,2)),(0,1)); m=(r==i)&(k==j); out[m]=(b*(.93+.15*((i*3+j*5)%8)/7))[m]
    out=spoina(out,d,3.2,.80,'0a0d0d'); zap(styl(out,512,12,.45,.35,1),'posadzka')
if 'piask' in CO:
    # piaskowiec: poziome warstewki osadu, miejscami ułożone skośnie, smugi żelaza, drobne ziarno; sześć płyt z różnych miejsc złoża
    H=N/3; r=(y//H).astype(int); xs=(x-np.where(r==1,256,0))%N; k=(xs//512).astype(int); dx=np.minimum(xs%512,512-xs%512); dy=np.minimum(y%H,H-y%H); d=np.minimum(dx,dy); out=np.zeros((N,N,3)); ziar=szum(N,1.1,5)
    for i in range(3):
        for j in range(2):
            s=400+(i*2+j)*31; q=np.random.default_rng(s); fal=fbm(N,170,s)*16+fbm(N,60,s+5)*4; nach=[.0,.13,-.05,.07,-.15,.03][i*2+j]; t=y+fal+((x+q.integers(0,900))%N-512)*nach
            pr=np.random.default_rng(s+1).normal(size=4096); w=lambda sk:G(pr,sk,mode='wrap'); f=lambda sk:(lambda a:np.interp((t+800)%4096,np.arange(4096),a/a.std()))(w(sk))
            wa=f(26)*.55+f(9)*.42+f(3)*.24; plat=.55+.45*gl(-.8,.8,fbm(N,90,s+9)); ch=fbm(N,140,s+13)
            o=mix(c('ab916b'),c('cdb791'),.52+.17*wa*plat+.13*ch+.16*q.uniform(-1,1)); zel=gl(1.0,2.2,f(20)+.5*ch); o=mix(o,c('a87f55'),zel*.34*plat); o*=(1+.017*ziar+.010*szum(N,2.4,6))[...,None]
            por=gl(2.5,3.3,szum(N,2.0,s+17)); o*=(1-.20*por)[...,None]; m=(r==i)&(k==j); out[m]=o[m]
    ny=szum(N,16,77)*1.1; out=spoina(out,np.maximum(0,d+ny*(d<14)*.6),3.6,.55,'5f4d38',1.1); yy=y%H; out*=(1+.09*np.exp(-((yy-9)/4)**2)-.09*np.exp(-((H-yy-9)/5)**2)*(dx>6))[...,None]; zap(styl(out,512,11,.5,.45,2),'piask')
if 'deski' in CO:
    # beton spod szalunku: 16 desek po 15 cm; słoje odciśnięte jako płytki relief, wypływka mleczka na styku desek, pęcherzyki powietrza, zacieki
    P=N//16; r=(y//P).astype(int); yy=y%P; rel=np.zeros((N,N)); ton=np.zeros((N,N)); styk=np.zeros((N,N)); q=np.random.default_rng(12)
    for i in range(16):
        m=r==i; s=700+i*17; st=int(q.integers(60,N-60)); sr=q.uniform(-.2,1.2)*P; szk=q.uniform(170,420); x0=q.uniform(0,N)
        dxx=(x-x0+N/2)%N-N/2; luk=np.sqrt((yy-sr)**2+(dxx*P/szk*.32)**2+18)+fbm(N,150,s,.12)*2.2+fbm(N,40,s+4,.10)*.8     # przekrój słojów: łuki wydłużone wzdłuż deski
        if i%4==1:                                                                                                       # sęk, słoje go opływają
            sx=q.uniform(0,N); e=(x-sx+N/2)%N-N/2; ry=P*.5; rr=np.hypot(e/2.1,yy-ry); luk+=9*np.exp(-(rr/11)**2)
        f=(luk/q.uniform(4.6,6.6))%1; sl=np.where(f<.72,f/.72,(1-f)/.28)-.5; wl=szum(N,1.0,s+8,.5)*.12; 
        a=(sl*.75+G(np.random.default_rng(s+9).normal(size=(N,N)),(.8,26),mode='wrap')*6); rel[m]=a[m]; ton[m]=q.uniform(-1,1); e=np.abs((x-st+N/2)%N-N/2); styk[m]=np.exp(-(e/2.2)**2)[m]
    b=fbm(N,120,71); zac=gl(.7,2,fbm(N,22,74,7)); cie=np.gradient(G(rel,.8,mode='wrap'),axis=0)
    out=mix(c('87847a'),c('aeaa9b'),.50+.13*ton+.10*b+.10*rel); out*=(1-.32*np.clip(cie,-.35,.35)-.028*zac+.012*szum(N,1,75))[...,None]
    d=np.minimum(yy,P-yy); wy=np.clip(szum(N,40,76,.05)*.5+.5,0,1); out*=(1-.24*np.exp(-((yy-1.5)/2.6)**2)+(.05+.10*wy)*np.exp(-((yy-(P-5))/3.0)**2)-.20*styk)[...,None]
    for _ in range(150): px,py=q.uniform(0,N,2); rr=q.choice([1.2,1.6,2.2,3.2],p=[.4,.3,.2,.1]); dd=np.hypot((x-px+N/2)%N-N/2,(y-py+N/2)%N-N/2); out*=(1-.38*np.exp(-(dd/rr)**2))[...,None]
    zap(styl(out,512,10,.45,.40,3),'deski')
if 'drewno' in CO:
    # orzech: cztery deski po 30 cm, każda z innego miejsca pnia; przekrój słojów jako łuki, ciemna linia późnego drewna, krótkie pory wzdłuż włókien
    out=np.zeros((N,N,3)); Q=N//4
    for i in range(4):
        q=np.random.default_rng(90+i*3); s=850+i*23; xx=x-i*Q; sr=[.45,-.25,.62,1.2][i]*Q; szk=[620,900,520,1100][i]; y0=q.uniform(0,N); dyy=(y-y0+N/2)%N-N/2
        luk=np.sqrt((xx-sr)**2+(dyy*Q/szk*.55)**2+300)+fbm(N,190,s,1.6)*9+fbm(N,46,s+4,4)*2.4; f=(luk/[17,14,19,15][i]+.6*szum(N,300,s+6)); g=f%1; sl=np.where(g<.80,(g/.80)**2.2,(1-g)/.20); sze=.6+.4*gl(-1,1,szum(N,60,s+7,3))
        wl=G(np.random.default_rng(s+9).normal(size=(N,N)),(34,.9),mode='wrap'); wl/=wl.std(); por=gl(1.7,2.6,(lambda a:a/a.std())(G(np.random.default_rng(s+10).normal(size=(N,N)),(7,.8),mode='wrap')))
        o=mix(c('694128'),c('341e13'),.40+.34*(sl-.35)*sze+.055*wl+.10*fbm(N,160,s+12,3)+.09*q.uniform(-1,1)); o*=(1-.17*por)[...,None]; m=(x//Q)==i; out[m]=o[m]
    d=np.minimum(x%Q,Q-x%Q); out*=(1-.42*np.exp(-(np.maximum(d-.8,0)/1.8)**2))[...,None]; zap(styl(out,512,11,.45,.40,4),'drewno')
if 'listwa' in CO:
    # czerwonobrązowy marmur (jak salome/bolechowice): chmury i cieniutkie, jasne żyłki; spoina na u=0
    a=fbm(N,170,61); b=fbm(N,48,64); ch=wez(a,b*30,fbm(N,60,66)*30); out=mix(c('391719'),c('5d2c2b'),.48+.22*ch+.08*b); z1,m1=zylki(N,(1,2),1500,2.6,.9,.15); z2,m2=zylki(N,(4,-3),1560,1.3,1.0,.05); out=mix(out,c('7a4a44'),m1*.28); out=mix(out,c('a88378'),z1*.34); out=mix(out,c('86574f'),z2*.26)
    d=np.minimum(x,N-x); out=spoina(out,d,6.5,.72,'1a0b0c'); zap(styl(out,256,10,.5,.40,5),'listwa')
if 'beton' in CO:
    # tynkowany beton stropu: chmury, zacierki, drobne pory; bez powtarzalnych plam
    b=fbm(N,150,71)*.6+fbm(N,46,72,.7)*.4; out=mix(c('918e82'),c('aba796'),.5+.24*b)*(1+.014*szum(N,1.1,73))[...,None]; q=np.random.default_rng(7)
    for _ in range(90): px,py=q.uniform(0,N,2); rr=q.uniform(1.2,2.6); dd=np.hypot((x-px+N/2)%N-N/2,(y-py+N/2)%N-N/2); out*=(1-.20*np.exp(-(dd/rr)**2))[...,None]
    zap(styl(out,512,9,.5,.45,6),'beton')
