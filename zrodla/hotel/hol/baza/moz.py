# MOZAIKA: rysunek z płaszczyzn, potem kafelki układane po konturach (Voronoi w metryce kwadratowej, obróconej wg najbliższej krawędzi)
import numpy as np, sys
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as edt
W,H=1840,570; SK=200   # 9,2 x 2,85 m, 200 px na metr
im=Image.new('RGB',(W,H)); D=ImageDraw.Draw(im); q=lambda P,k:D.polygon([(x*SK,H-y*SK) for x,y in P],fill='#'+k)
CX,CY=4.6,.50
# niebo: pasy promieni od słońca, barwa zależy od kąta i odległości
yy,xx=np.mgrid[0:H,0:W]; X=xx/SK-CX; Y=(H-yy)/SK-CY; r=np.hypot(X,Y); a=np.degrees(np.arctan2(Y,X))
pr=((a/7.5).astype(int))%2; pal=[['d9c79c','c2a877'],['b9b48e','a39f78'],['8fa19b','7d9290'],['6c868c','5c767f'],['52696c','475d61']]; idx=np.clip(((r-1.0)/.80).astype(int)+pr*0,0,4)
hx=lambda h:np.array([int(h[i:i+2],16) for i in (0,2,4)])
A=np.zeros((H,W,3),'uint8')
for i in range(5):
    for p in range(2): A[(idx==i)&(pr==p)]=hx(pal[i][p])
im.paste(Image.fromarray(A))
# ziemia: pola schodzące się do słońca
def pole(x0,x1,y0,y1,k): q([(x0,0),(x1,0),(CX+(x1-CX)*.42,y1) if 0 else (x1,y1),(x0,y0)],k)
# łąka: jedno pole przez całą szerokość, horyzont lekko opada ku słońcu; zagony zbiegają się pod nim
hor=lambda x:.50+.022*(x-CX)**2*(.62 if x<CX else .70)
XS=np.linspace(0,9.2,40); q([(0,0)]+[(x,hor(x)) for x in XS]+[(9.2,0)],'6b7043')
for i in range(-9,10):
    x0,x1=CX+i*.62-.17,CX+i*.62+.17; t0=CX+i*.10; k='565b38' if i%2 else '7f7b4a'; x0+=i*.42; x1+=i*.42; q([(x0,-.02),(x1,-.02),(t0+.03,hor(t0)-.02),(t0-.03,hor(t0)-.02)],k)
q([(CX-1.15,hor(CX)-.0),(CX+1.15,hor(CX)-.0),(CX+.8,hor(CX)-.055),(CX-.8,hor(CX)-.055)],'cdb57e')   # odblask słońca na trawie
# ELEKTROWNIA po prawej: dwie chłodnie, hala, komin; każda bryła z jasnej i ciemnej połowy
def chlodnia(x,y,w,h,s=1):
    L=[];Rr=[]
    for i in range(9):
        t=i/8; ww=w*(.5-.17*np.sin(np.pi*min(1,t*1.08)*.62)*1.0); L.append((x-ww,y+h*t)); Rr.append((x+ww,y+h*t))
    q(L+Rr[::-1],'7c7a6c'); q(L+[(x-.10*w,y+h),(x-.02*w,y)],'cdbf9b'); q([(x-.10*w,y+h),(x+.12*w,y+h),(x+.16*w,y),(x-.02*w,y)],'a69d81'); q([(L[-1][0],y+h),(Rr[-1][0],y+h),(Rr[-1][0],y+h-.07),(L[-1][0],y+h-.07)],'6b2b2c')
def para(x,y,k):
    for i,(dx,dy,rr) in enumerate([(0,.12,.17),(.16,.30,.22),(.42,.46,.27),(.76,.58,.25)]):
        P=[(x+dx+np.cos(f)*rr*1.25,y+dy+np.sin(f)*rr*.72) for f in np.linspace(0,2*np.pi,8)[:-1]]; q(P,'e0d6b8' if (i+k)%2 else 'c9c3a8')
para(7.55,1.98,0); para(8.55,1.78,1); chlodnia(7.55,.60,.94,1.40); chlodnia(8.55,.70,.84,1.14)
# hala turbin: szedowy dach, pas okien, jasna ściana szczytowa; za nią reaktor z kopułą i komin
q([(6.86,.60),(6.88,2.02),(6.97,2.02),(7.00,.60)],'a4504a'); q([(6.93,.60),(6.93,2.02),(6.97,2.02),(7.00,.60)],'5a2426')
for y in (1.62,1.84): q([(6.875,y),(6.975,y),(6.977,y-.07),(6.873,y-.07)],'e0d6b8')
R0=[(6.52+np.cos(t)*.25,1.22+np.sin(t)*.22) for t in np.linspace(0,np.pi,9)]; q([(6.27,.60),(6.27,1.22)]+R0[::-1]+[(6.77,1.22),(6.77,.60)],'8f9a94'); q([(6.27,.60),(6.27,1.22)]+R0[::-1][:5]+[(6.50,1.22),(6.50,.60)],'d3cbb0'); q([(6.27,1.20),(6.77,1.20),(6.77,1.13),(6.27,1.13)],'6b2b2c')
q([(5.62,.52),(5.62,.90),(7.02,.90),(7.02,.56)],'cbb88f'); q([(5.62,.52),(5.62,.64),(7.02,.66),(7.02,.56)],'8d7a58')
for i in range(5): x=5.62+i*.28; q([(x,.90),(x+.28,.90),(x+.0,1.08)],'6b2b2c'); q([(x+.0,1.08),(x+.0,.90),(x+.07,.90),(x+.05,1.045)],'b7c4c2')
for i in range(7): x=5.68+i*.19; q([(x,.70),(x,.83),(x+.12,.83),(x+.12,.70)],'2f434d')
# LUDZIE po lewej: idą do słońca; tułów, ręce i nogi z płaszczyzn, światło z prawej
SK_L,SK_D='d8b48c','a0714f'
def glowa(x,y,s,wl,wd=None):
    P=[(-.070,-.02),(-.082,.10),(-.05,.185),(.02,.20),(.075,.155),(.085,.07),(.105,.035),(.075,.015),(.062,-.045),(.0,-.065)]; q([(x+a*s,y+b*s) for a,b in P],SK_L); q([(x+a*s,y+b*s) for a,b in [(-.070,-.02),(-.082,.10),(-.05,.185),(-.012,.19),(-.005,.05),(-.02,-.055)]],SK_D)
    q([(x+a*s,y+b*s) for a,b in [(-.085,.0),(-.115,.10),(-.09,.215),(.01,.25),(.09,.20),(.085,.145),(-.01,.165),(-.045,.09),(-.055,.01)]],wl)
    if wd: q([(x+a*s,y+b*s) for a,b in [(-.085,.0),(-.115,.10),(-.17,-.10),(-.12,-.20),(-.06,-.05)]],wl)
    q([(x+.030*s,y+.090*s),(x+.072*s,y+.088*s),(x+.070*s,y+.068*s),(x+.032*s,y+.068*s)],'2c2a2c')
def reka(P,w0,w1,k,dl=SK_L):
    P=np.array(P,float)
    for (a,b),(wa,wb) in zip(zip(P[:-1],P[1:]),((w0,(w0+w1)/2),((w0+w1)/2,w1))):
        d=b-a; n=np.array([-d[1],d[0]])/np.hypot(*d); q([a+n*wa,b+n*wb,b-n*wb,a-n*wa],k)
    e=P[-1]; d=(P[-1]-P[-2])/np.hypot(*(P[-1]-P[-2])); n=np.array([-d[1],d[0]]); q([e+n*w1*1.0,e+n*w1*1.5+d*.06,e+n*w1*.9+d*.15,e-n*w1*.8+d*.16,e-n*w1*1.4+d*.05,e-n*w1*1.0],dl)
def czlowiek(x,y,s,kl,kd,nl,nd,wl,rece,spod=False,dlon=SK_L,wd=None):
    P=lambda L:[(x+a*s,y+b*s) for a,b in L]
    for R_ in rece[:1]: reka([(x+a*s,y+b*s) for a,b in R_],.055*s,.038*s,kd,dlon if len(rece)==1 else SK_D)
    if spod: q(P([(-.13,.80),(.13,.80),(.25,.32),(-.22,.30)]),nl); q(P([(-.13,.80),(-.01,.80),(-.03,.31),(-.22,.30)]),nd); q(P([(-.10,.31),(-.03,.31),(-.05,.03),(-.11,.03)]),SK_D); q(P([(.07,.31),(.14,.315),(.17,.03),(.11,.03)]),SK_L); q(P([(-.12,.04),(-.04,.04),(.03,0),(-.12,0)]),'2c2a2c'); q(P([(.10,.04),(.18,.04),(.26,0),(.10,0)]),'2c2a2c')
    else: q(P([(-.13,.82),(.02,.82),(-.10,.42),(-.17,.04),(-.27,.05),(-.21,.45)]),nd); q(P([(-.03,.82),(.14,.82),(.18,.44),(.19,.04),(.08,.04),(.07,.44)]),nl); q(P([(-.28,.06),(-.17,.05),(-.10,0),(-.28,0)]),'2c2a2c'); q(P([(.07,.05),(.19,.05),(.28,0),(.07,0)]),'2c2a2c')
    q(P([(-.13,.80),(.14,.80),(.17,1.08),(.20,1.33),(.06,1.40),(-.10,1.40),(-.21,1.32),(-.17,1.06)]),kl); q(P([(-.13,.80),(-.02,.80),(-.04,1.10),(-.02,1.40),(-.10,1.40),(-.21,1.32),(-.17,1.06)]),kd); q(P([(-.035,1.37),(.05,1.37),(.05,1.50),(-.03,1.50)]),SK_D)
    glowa(x+.02*s,y+1.55*s,s*1.12,wl,wd)
    for R_ in rece[1:]: reka([(x+a*s,y+b*s) for a,b in R_],.060*s,.040*s,kl,dlon)
czlowiek(.62,.10,1.10,'56707a','3b515c','3a3c3c','2a2c2e','3a2a20',[[(-.15,1.30),(-.30,1.02),(-.16,.80)],[(.14,1.30),(.36,1.42),(.50,1.72)]])
czlowiek(1.36,.16,1.04,'c8b48a','9a8560','7a2f30','521f23','6b4327',[[(-.12,1.28),(-.22,1.00),(-.30,.78)],[(.14,1.30),(.33,1.12),(.50,1.24)]],spod=True,wd=1)
czlowiek(2.06,.14,1.14,'7a2f30','551f24','46503a','323a2b','2a2320',[[(-.15,1.32),(-.16,1.60),(-.06,1.80)],[(.15,1.32),(.24,1.58),(.12,1.80)]])
czlowiek(2.08,1.60,.56,'e0d2ac','bda57c','8a3734','5a2426','3a2a20',[[(.12,1.28),(.42,1.48),(.66,1.86)]],dlon='e07fae')   # dziecko na ramionach; jedna różowa dłoń
czlowiek(2.84,.10,.94,'7f8a58','5b6540','cdbf9b','a08f69','2f2622',[[(-.12,1.28),(-.24,1.02),(-.18,.80)],[(.14,1.30),(.38,1.36),(.60,1.54)]],spod=True,wd=1)
# snop zboża w rogu, kłosy po prawej
for i,x in enumerate(np.linspace(8.62,9.12,5)):
    y=.40+.10*(i%2); D.line([(x*SK,H),(x*SK,H-y*SK)],fill='#8f7440',width=7)
    for t in range(3): q([(x-.07,y+t*.085+.06),(x,y+t*.085),(x+.07,y+t*.085+.06),(x,y+t*.085+.10)],'d6bd78' if t%2 else 'b99a55')
im.save('t/moz-rys.png')
# KAFELKI
img=np.asarray(im).astype(float); g=np.hypot(*np.gradient(G(img.mean(2),1.0))); e=np.zeros((H,W),bool)
for k in range(3): c=img[...,k]; e[:,1:]|=np.abs(np.diff(c,axis=1))>10; e[1:]|=np.abs(np.diff(c,axis=0))>10
dist=edt(~e); ds=G(dist,3); gy,gx=np.gradient(ds); 
c2=G(gx*gx-gy*gy,5); s2=G(2*gx*gy,5); kat=.5*np.arctan2(s2,c2)
T=13.0  # bok kafelka w px (6,5 cm)
rng=np.random.default_rng(3); nx,ny=int(W/T),int(H/T); P=np.stack(np.meshgrid((np.arange(nx)+.5)*W/nx,(np.arange(ny)+.5)*H/ny),-1).reshape(-1,2)+rng.uniform(-3,3,(nx*ny,2)); M=len(P); K=13; dy,dx=np.mgrid[-K:K+1,-K:K+1]
def licz(P):
    D=np.full((H,W),1e9); L=np.zeros((H,W),int); ci=np.clip(P.round().astype(int),0,[W-1,H-1]); th=kat[ci[:,1],ci[:,0]]
    for i in range(M):
        cx,cy=ci[i]; y0,y1,x0,x1=max(0,cy-K),min(H,cy+K+1),max(0,cx-K),min(W,cx+K+1); X=np.arange(x0,x1)[None]-P[i,0]; Y=np.arange(y0,y1)[:,None]-P[i,1]; c,s=np.cos(th[i]),np.sin(th[i]); d=np.maximum(abs(X*c+Y*s),abs(-X*s+Y*c)); S=D[y0:y1,x0:x1]; m=d<S; S[m]=d[m]; L[y0:y1,x0:x1][m]=i
    return D,L
Yg,Xg=np.mgrid[0:H,0:W]
for it in range(14):
    D_,L=licz(P); w=np.where(dist<1.6,.03,1.0)   # środki kafelków uciekają od konturów
    n=np.bincount(L.ravel(),w.ravel(),M)+1e-6; P=np.stack([np.bincount(L.ravel(),(w*Xg).ravel(),M)/n,np.bincount(L.ravel(),(w*Yg).ravel(),M)/n],1)
D_,L=licz(P); ci=np.clip(P.round().astype(int),0,[W-1,H-1]); kol=np.stack([np.bincount(L.ravel(),(np.where(dist<1.6,.05,1)*img[...,k]).ravel(),M)/np.maximum(1e-6,np.bincount(L.ravel(),np.where(dist<1.6,.05,1).ravel(),M)) for k in range(3)],1); srod=img[ci[:,1],ci[:,0]]; kol=srod
kol=kol*(1+rng.normal(0,.075,(M,1)))*(1+rng.normal(0,.022,(M,1))*np.array([1,.25,-1])); out=kol[L]
br=np.zeros((H,W),bool); br[:,1:]|=L[:,1:]!=L[:,:-1]; br[1:]|=L[1:]!=L[:-1]; f=edt(~br); fg=np.clip((f-0.6)/1.5,0,1)[...,None]; gora=(np.roll(f,-2,0)-np.roll(f,2,0)); out=out*(1+.06*np.clip(gora,-1.5,1.5)[...,None])
out=out*fg+np.array([74,70,62])*(1-fg); Image.fromarray(np.clip(out,0,255).astype('uint8')).resize((1024,320),Image.LANCZOS).save('t/mozaika.png'); print(M)
