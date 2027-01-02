# PĘDZLE: malarski silnik tekstur (numpy). Płótno jest zawijane: wszystko, co wyjdzie za brzeg, wraca z drugiej strony, więc tekstura łączy się bez szwu.
# Jeden kształt narysowany prostokątem, linią albo łukiem z biblioteki = tekstura generyczna. Tu wszystko powstaje z pociągnięć.
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
pi=np.pi
def rgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)/255
def gladko(x,a,b): t=np.clip((x-a)/(b-a+1e-9),0,1); return t*t*(3-2*t)
class Plotno:
    def __init__(s,w,h=None,tlo='#c08040',ziarno=1):
        s.w,s.h=w,h or w; s.r=np.random.default_rng(ziarno); s.C=np.ones((s.h,s.w,3))*(rgb(tlo) if isinstance(tlo,str) else np.array(tlo)); s.maska=None
        s.pap=s.szum(1.1)*.55+s.szum(2.6)*.45   # faktura podobrazia, wspólna dla całego płótna
    # ---- szumy (zawijane) ----
    def szum(s,sig,sx=None):  # miękki szum -1..1; sig w pikselach; sx: inne rozmycie w poziomie
        n=gaussian_filter(s.r.standard_normal((s.h,s.w)),(sig,sx or sig),mode='wrap'); return n/(n.std()*2.2+1e-9)
    def chmury(s,sig,okt=3): return sum(s.szum(max(.6,sig/2**i))*.5**i for i in range(okt))/1.6
    # ---- mieszanie ----
    def odcien(s,k,jas=.04,ciep=.02):  # barwa z ręcznym rozrzutem: jaśniej = cieplej, ciemniej = chłodniej (w stronę śliwki)
        k=rgb(k) if isinstance(k,str) else np.asarray(k,float); j=np.clip(s.r.normal(0,jas),-1.3*jas,1.3*jas); c=j*.35+s.r.normal(0,ciep); return np.clip(k*(1+j)+np.array([c,c*.25,-c*.7])*k.mean(),0,1)
    def naloz(s,A,k,ys=None,xs=None):  # A: krycie; k: barwa albo pole barw
        if s.maska is not None: A=A*(s.maska if ys is None else s.maska[ys[:,None],xs[None]])
        if ys is None: s.C=s.C*(1-A[...,None])+(k if np.ndim(k)==3 else np.asarray(k))*A[...,None]
        else: q=s.C[ys[:,None],xs[None]]; s.C[ys[:,None],xs[None]]=q*(1-A[...,None])+(k if np.ndim(k)==3 else np.asarray(k))*A[...,None]
    # ---- POCIĄGNIĘCIE: P punkty ścieżki (x,y), sz szerokość, k barwa ----
    def pociagnij(s,P,sz,k,kr=.8,wlos=.5,suche=.3,brzeg=.18,docisk=(.86,1,.74),mokry=0,czest=None):
        # wlos: jak mocno widać włosie; suche: jak bardzo farba się kończy i łapie tylko fakturę płótna; brzeg: postrzępienie krawędzi; docisk: szerokość początek/środek/koniec; mokry: ciemniejszy brzeg kałuży (akwarela)
        P=np.asarray(P,float); P=_wygladz(P,max(2,int(4+len(P)*3))) if len(P)>2 else P; m=sz/2+2; x0,y0=np.floor(P.min(0)-m).astype(int); x1,y1=np.ceil(P.max(0)+m).astype(int)
        if x1-x0>=s.w*2 or y1-y0>=s.h*2: return
        X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); A_,B_=P[:-1],P[1:]; D=B_-A_; L=np.maximum(1e-6,np.hypot(*D.T)); c=np.r_[0,np.cumsum(L)]; best=np.full(X.shape,1e9); u=np.zeros(X.shape); v=np.zeros(X.shape)
        for i in range(len(L)):
            dx,dy=X-A_[i,0],Y-A_[i,1]; t=np.clip((dx*D[i,0]+dy*D[i,1])/L[i]**2,0,1); ex,ey=dx-t*D[i,0],dy-t*D[i,1]; d=ex*ex+ey*ey; q=d<best; best=np.where(q,d,best); u=np.where(q,(c[i]+t*L[i])/c[-1],u); v=np.where(q,np.sign(D[i,0]*ey-D[i,1]*ex)*np.sqrt(d),v)
        a,b,e=docisk; W=sz/2*np.where(u<.35,a+(b-a)*np.sin(u/.35*pi/2),b+(e-b)*gladko(u,.45,1)); w=v/np.maximum(W,.3)
        n=64; H=gaussian_filter(s.r.standard_normal((6,n)),(1.0,.9 if not czest else czest),mode=('nearest','wrap')); H=H/H.std(); uu=np.clip(u*5,0,5); vv=(w*.5+.5)*min(n-1,max(6,sz*1.1)); h=map_coordinates(H,[uu,vv],order=1,mode='wrap')
        ys,xs=(np.arange(y0,y1+1)%s.h),(np.arange(x0,x1+1)%s.w); pap=s.pap[ys[:,None],xs[None]]
        kraw=1+brzeg*(h*.5+pap*.5); al=gladko(kraw-np.abs(w),0,min(.9,1.6/max(W.max(),.8)+.08)); al*=1-wlos*gladko(h,.1,1.5)*.9
        sch=np.clip(suche*(u*1.25-.05),0,1); al*=1-gladko(sch*1.7+pap*.55+h*.35,.62,1.05) if suche>0 else 1
        al*=(u>0)|(best<(W*.8)**2); al*=(u<1)|(best<(W*.6)**2)
        if mokry: al*=1-mokry+mokry*(.45+.9*gladko(np.abs(w),.45,.92))
        kk=(k[None,None]*(1+h[...,None]*.035*wlos*2)).clip(0,1) if np.ndim(k)==1 else k
        if len(np.unique(xs))<len(xs) or len(np.unique(ys))<len(ys):  # dłuższe niż płótno: dziel na kafle
            for iy in range(0,len(ys),s.h):
                for ix in range(0,len(xs),s.w): sl=(slice(iy,iy+s.h),slice(ix,ix+s.w)); s.naloz(np.clip(al[sl]*kr,0,1),kk[sl] if kk.shape[:2]==al.shape else kk,ys[sl[0]],xs[sl[1]])
        else: s.naloz(np.clip(al*kr,0,1),kk,ys,xs)
    # ---- TECHNIKI (każda pokrywa całe płótno albo maskę) ----
    def podmalowka(s,k,sz=70,n=None,kat=0,rozrzut=.35,kr=.8,**o): # szeroki pędzel, na krzyż albo w jedną stronę
        for _ in range(n or int(s.w*s.h/(sz*sz)*2.2)):
            x,y=s.r.uniform(0,s.w),s.r.uniform(0,s.h); f=kat+s.r.normal(0,rozrzut); l=sz*s.r.uniform(1.3,2.6); s.kreska(x,y,f,l,sz*s.r.uniform(.6,1.1),s.odcien(k[s.r.integers(len(k))] if isinstance(k,(list,tuple)) else k,.05),kr=kr,**{**dict(suche=.25,wlos=.35),**o})
    def kreska(s,x,y,f,l,sz,k,luk=.12,**o): # jedno pociągnięcie z lekkim, ludzkim łukiem
        d=np.array([np.cos(f),np.sin(f)]); n=np.array([-d[1],d[0]]); g=s.r.normal(0,luk)*l; c=np.array([x,y]); s.pociagnij([c-d*l/2,c-d*l*.17+n*g*.8+n*s.r.normal(0,l*.012),c+d*l*.17+n*g,c+d*l/2+n*s.r.normal(0,l*.02)],sz,k,**o)
    def tapuj(s,k,sz=14,n=300,kr=.5,rozrzut=pi,kat=0,**o): # krótkie dotknięcia płaskim pędzlem (dabs)
        for _ in range(n): s.kreska(s.r.uniform(0,s.w),s.r.uniform(0,s.h),kat+s.r.uniform(-rozrzut,rozrzut),sz*s.r.uniform(.7,1.5),sz*s.r.uniform(.6,1.1),s.odcien(k[s.r.integers(len(k))] if isinstance(k,(list,tuple)) else k),kr=kr*s.r.uniform(.5,1),**{**dict(suche=.35,wlos=.4),**o})
    def suchym(s,k,sz=34,n=60,kat=0,rozrzut=.12,kr=.5,dl=3,**o): # suchy pędzel: łapie tylko wierzch faktury
        for _ in range(n): s.kreska(s.r.uniform(0,s.w),s.r.uniform(0,s.h),kat+s.r.normal(0,rozrzut),sz*dl*s.r.uniform(.6,1.4),sz*s.r.uniform(.5,1.2),s.odcien(k),kr=kr*s.r.uniform(.5,1),**{**dict(suche=.85,wlos=.9,brzeg=.4),**o})
    def gabka(s,k,sz=26,kr=.4,prog=.25,okt=3): # stempel gąbką: porowate plamy
        q=s.chmury(sz,okt)*.7+s.pap*.45+s.szum(3)*.3; s.naloz(gladko(q,prog,prog+.35)*kr,s.odcien(k,.02))
    def laserunek(s,k,sig=50,kr=.35,prog=0): s.naloz(gladko(s.chmury(sig),prog-.5,prog+.7)*kr*(1+s.pap*.25),s.odcien(k,.01))  # przezroczysta warstwa, szerokie plamy barwy
    def kaluze(s,k,sig=34,kr=.4,poz=.25,gr=.09): # akwarela: plama z ciemniejszym brzegiem, gdzie osiadł pigment
        q=s.chmury(sig,4); s.naloz((gladko(q,poz-gr,poz)*.45+np.exp(-((q-poz)/gr)**2)*.55)*kr,s.odcien(k,.01))
    def mokro(s,sila=10,sig=26): # mokre w mokre: rozciąga to, co już namalowane (nie gumką, tylko prądem wody)
        dx,dy=s.chmury(sig,2)*sila,s.chmury(sig,2)*sila; Y,X=np.mgrid[0:s.h,0:s.w]; s.C=np.stack([map_coordinates(s.C[...,i],[Y+dy,X+dx],order=1,mode='grid-wrap') for i in range(3)],-1)
    def szpachla(s,k,sz=40,n=70,kat=0,rozrzut=.6,kr=.75): # nóż malarski: płaska łata z grzbietem farby po jednej stronie
        for _ in range(n):
            x,y=s.r.uniform(0,s.w),s.r.uniform(0,s.h); f=kat+s.r.normal(0,rozrzut); q=s.odcien(k[s.r.integers(len(k))] if isinstance(k,(list,tuple)) else k,.05); l=sz*s.r.uniform(.9,2); w=sz*s.r.uniform(.5,.9); s.kreska(x,y,f,l,w,q,kr=kr,wlos=.12,suche=.2,brzeg=.1,docisk=(.95,1,.8),luk=.03)
            n_=np.array([-np.sin(f),np.cos(f)])*w*.47; s.kreska(x+n_[0],y+n_[1],f,l*.9,2.4,np.clip(q*1.13+.03,0,1),kr=.5,suche=.7,luk=.03); s.kreska(x-n_[0],y-n_[1],f,l*.9,2.2,q*.84,kr=.4,suche=.7,luk=.03)
    def rozprysk(s,k,n=60,r=(.7,2.2),kr=.6): 
        for _ in range(n): q=s.r.uniform(*r)*(1 if s.r.random()<.85 else 2); s.kreska(s.r.uniform(0,s.w),s.r.uniform(0,s.h),s.r.uniform(0,pi),q*1.2,q*1.8,s.odcien(k),kr=kr*s.r.uniform(.4,1),suche=0,wlos=0,docisk=(1,1,1))
    def plama(s,P,k,kr=1,brzeg=1.2,drga=2.2,sig=9): # kształt z obrysu wielokąta (punkty x,y), brzeg drżący jak od ręki; zwraca maskę
        P=np.asarray(P,float); x0,y0=np.floor(P.min(0)-8-drga*2).astype(int); x1,y1=np.ceil(P.max(0)+8+drga*2).astype(int); X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); g=s._drg(sig); ys,xs=np.arange(y0,y1+1)%s.h,np.arange(x0,x1+1)%s.w
        X=X+g[0][ys[:,None],xs[None]]*drga; Y=Y+g[1][ys[:,None],xs[None]]*drga; d=np.full(X.shape,1e9); zn=np.zeros(X.shape,bool)
        for a,b in zip(P,np.roll(P,-1,0)):
            e=b-a; t=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/max(1e-9,e@e),0,1); d=np.minimum(d,np.hypot(X-a[0]-t*e[0],Y-a[1]-t*e[1])); c=((a[1]>Y)!=(b[1]>Y))
            with np.errstate(all='ignore'): zn^=c&(X<(b[0]-a[0])*(Y-a[1])/(b[1]-a[1])+a[0])
        A=gladko(np.where(zn,d,-d)+s.pap[ys[:,None],xs[None]]*.6,-brzeg,brzeg); M=np.zeros((s.h,s.w)); np.maximum.at(M,(ys[:,None],xs[None]),A)
        if k is not None: s.naloz(M*kr,rgb(k) if isinstance(k,str) else np.asarray(k))
        return M
    def _drg(s,sig):
        s._dr=getattr(s,'_dr',{}); 
        if sig not in s._dr: s._dr[sig]=(s.szum(sig),s.szum(sig))
        return s._dr[sig]
    def w_masce(s,M): return _Maska(s,M)   # with p.w_masce(M): … maluje tylko wewnątrz kształtu
    # ---- koniec ----
    def faktura(s,kr=.05): L=s.pap-np.roll(s.pap,1,0)*.6-np.roll(s.pap,1,1)*.4; s.C=np.clip(s.C*(1+L[...,None]*kr),0,1)  # światło na grudkach farby
    def ogranicz(s,kontrast): m=s.C.mean((0,1)); g=gaussian_filter(s.C,(24,24,0),mode='wrap'); s.C=np.clip(s.C-(g-m)*(1-kontrast),0,1)  # zdejmuje duże plamy, które przy powtarzaniu tworzą widoczną siatkę
    def zapisz(s,n,kat='/tmp/hotel/tek/t/'): Image.fromarray((np.clip(s.C,0,1)*255+.5).astype('uint8')).save(kat+n+'.png'); return s
class _Maska:
    def __init__(s,p,M): s.p,s.M=p,M
    def __enter__(s): s.st=s.p.maska; s.p.maska=s.M if s.st is None else s.M*s.st
    def __exit__(s,*a): s.p.maska=s.st
def _wygladz(P,n): # Catmull-Rom przez punkty
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); t=np.linspace(0,len(P)-1-1e-6,n); i=t.astype(int); f=(t-i)[:,None]; a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]; return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
def podglad(nazwy,plik,kafel=2,px=512,kol=4,kat='/tmp/hotel/tek/'): # arkusz: każda tekstura powtórzona kafel×kafel, żeby było widać szwy i powtórzenia
    n=len(nazwy); R=-(-n//kol); O=Image.new('RGB',(kol*(px+8),R*(px+8)),'#222')
    for i,a in enumerate(nazwy):
        q=np.asarray(Image.open(kat+'t/'+a+'.png').convert('RGB')); q=np.tile(q,(kafel,kafel,1)); O.paste(Image.fromarray(q).resize((px,int(px*q.shape[0]/q.shape[1])),3).crop((0,0,px,px)),(i%kol*(px+8),i//kol*(px+8)))
    O.save(kat+'z/'+plik+'.png')
