import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter as G, map_coordinates
R=np.random.default_rng(7)
def szum(n,s,seed,ay=1.0):
    r=np.random.default_rng(seed).normal(size=(n,n)); a=G(r,(s*ay,s),mode='wrap'); return (a-a.mean())/a.std()
def fbm(n,s,seed,ay=1.0): return szum(n,s,seed,ay)*.6+szum(n,s/2,seed+1,ay)*.3+szum(n,s/4,seed+2,ay)*.16
def zap(a,p): Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save('t/'+p+'.png')
def mix(a,b,t): t=np.clip(t,0,1)[...,None]; return np.array(a)*(1-t)+np.array(b)*t
c=lambda h:np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
def fuga(n,xs,ys,w=1.0):
    pass
# żyły: cienka linia tam, gdzie wygięty szum przechodzi przez zero
def zyly(n,s,seed,w):
    a=fbm(n,s,seed); gy,gx=np.gradient(a); return np.exp(-(np.abs(a)/(np.hypot(gx,gy)*w+1e-4))**2)
N=256
# PIASKOWIEC 2,4 m: płyty 1,2 x 0,8 na mijankę; ciepły, z poziomym, falującym uwarstwieniem
yy,xx=np.mgrid[0:N,0:N].astype(float); H=N/3; out=np.zeros((N,N,3))
base=fbm(N,20,11,.35); ziar=szum(N,.8,15); fal=fbm(N,26,18)
for r in range(3):
    for k in range(2):
        x0=k*128+(64 if r%2 else 0); m=((yy//H)==r)&(((xx-x0)%256)<128); q=np.random.default_rng(100+r*7+k); of=q.uniform(0,99); t=q.uniform(-1,1)
        war=np.sin((yy+fal*5+of*9)*.33)*.5+np.sin((yy*1.7+fal*9+of*5)*.21)*.5
        col=mix(c('a88f6c'),c('cbb48e'),.52+.15*base+.07*war+.15*t); col=col*(1+.008*ziar[...,None])*(1,1+.006*t,1-.02*t); out[m]=col[m]
dy=np.minimum(yy%H,H-yy%H); rz=(yy//H).astype(int); dx=((xx-np.where(rz%2,64,0))%128); dx=np.minimum(dx,128-dx); d=np.minimum(dx,dy)
out*=(1-.34*np.exp(-(d/.8)**2)-.07*np.exp(-(d/4)**2))[...,None]; hi=np.exp(-((((yy%H)-2.2)/1.0)**2))*.07; out+=hi[...,None]; zap(out,'piask')
# POSADZKA 2,4 m: ciemny kamień, zielonoczarny, jasne żyły; co druga płyta obrócona
def kamien(seed,rot):
    q=np.random.default_rng(seed); a=fbm(N,34,seed); im=Image.new('L',(N*4,N*4),0); D=ImageDraw.Draw(im)
    for k in range(5):
        x,y=q.uniform(0,N*4,2); f=q.uniform(.5,1.1); L=[(x,y)]
        for _ in range(9): f2=f+q.uniform(-.7,.7); x+=np.cos(f2)*q.uniform(50,130); y+=np.sin(f2)*q.uniform(50,130); L.append((x,y))
        for ox in (-N*4,0,N*4):
            for oy in (-N*4,0,N*4): D.line([(u+ox,v+oy) for u,v in L],fill=int(q.uniform(70,170)),width=int(q.integers(4,9)))
    z=np.asarray(im.resize((N,N),Image.LANCZOS))/255.; b=mix(c('171c1c'),c('28302d'),.45+.22*a); b=mix(b,c('77827a'),z*.62); return np.rot90(b) if rot else b
A,B=kamien(31,0),kamien(47,1); s=((xx//128)+(yy//128))%2; out=np.where(s[...,None]>0,A,B*1.10); d=np.minimum(np.minimum(xx%128,128-xx%128),np.minimum(yy%128,128-yy%128)); out*=(1-.45*np.exp(-(d/.8)**2))[...,None]; zap(out,'posadzka')
# ciemna listwa (brązowoczerwony kamień)
a=fbm(128,10,61); zap(mix(c('3d1a1c'),c('5c2b2a'),.5+.22*a)*(1+.02*szum(128,.8,62)[...,None])+zyly(128,14,66,.8)[...,None]*.05,'listwa')
# BETON gładki 2,4 m
b=fbm(N,26,71)*.5+szum(N,60,72)*.5; out=mix(c('8f8c80'),c('aca897'),.5+.2*b)*(1+.02*szum(N,.9,73)[...,None])
for i in range(46):
    x,y=R.integers(0,N,2); rr=R.uniform(.5,1.2); dd=np.hypot((xx-x+128)%256-128,(yy-y+128)%256-128); out*=(1-.22*np.exp(-(dd/rr)**2))[...,None]
zap(out,'beton')
# DESKI: odcisk szalunku, deski 15 cm poziomo (16 px)
out=np.zeros((N,N,3)); g=fbm(N,20,81,.06)
for i in range(16):
    q=np.random.default_rng(200+i); of=int(q.integers(0,N)); gg=np.roll(g,of,1); t=q.uniform(-1,1); y=yy-i*16; m=(yy//16)==i; st=int(q.integers(20,236)); dd=np.minimum(np.abs(xx-st),256-np.abs(xx-st))
    col=mix(c('858275'),c('b0ab99'),.5+.20*gg+.16*t+.10*b); col=col*(1-.20*np.exp(-(y/1.1)**2)+.10*np.exp(-((y-14.2)/1.1)**2)-.16*np.exp(-(dd/.7)**2))[...,None]; out[m]=col[m]
zap(out,'deski')
# DREWNO orzech 1,2 m, słoje pionowo
g=fbm(N,26,91).T; war=np.sin((xx+fbm(N,38,95)*9)*.36)*.5+np.sin((xx*.8+fbm(N,30,96)*14)*.13)*.5; fl=fbm(N,7,99,9); out=mix(c('3a2115'),c('71452a'),.48+.15*war+.05*fl+.06*g); out*=(1-.03*np.clip(szum(N,.7,97,14),0,3))[...,None]
for k in range(0,N,64): out*=(1-.16*np.exp(-((xx-k)/.8)**2))[...,None]
zap(out,'drewno')
# OBICIE: butelkowa zieleń, welur; DYWAN: bordo
a=fbm(128,12,111); zap(mix(c('27382f'),c('45604d'),.5+.13*a),'obicie')
n=256; y,x=np.mgrid[0:n,0:n]/n*2-1; r=np.hypot(x,y); an=np.arctan2(y,x); a=fbm(n,14,121)
out=mix(c('4c1a21'),c('682a2d'),.5+.2*a)
def pas(m,k):
    global out; out=out*(1-m[...,None]*.92)+(c(k)*(1+.05*a[...,None]))*m[...,None]*.92
S=lambda v,w=.012:1/(1+np.exp(-v/w))
pas(S(r-.88)*S(.915-r),'b59f7c'); pas(S(.80-r)*S(r-.775),'2c3a33')
kl=np.abs(((an/(2*np.pi)*16)%1)-.5)*2; pas(S(kl-1.35*(.72-r)/.40-.12,.03)*S(.72-r)*S(r-.32),'9c8765'); pas(S(.26-r),'2c3a33'); pas(S(.19-r)*S(r-.14),'b59f7c')
out*=(1+.015*szum(n,.8,123)[...,None]); zap(out,'dywan')
# LASTRYKO
out=np.ones((128,128,3))*c('5b5a54'); im=Image.fromarray((np.ones((128*4,128*4,3))*c('55554f')*255).astype('uint8')); D=ImageDraw.Draw(im)
for i in range(900):
    x,y=R.uniform(0,512,2); s=R.uniform(3,11); k=['8f8b7d','37393a','b9b19c','6e3a36','4a5a52'][R.integers(0,5)]; P=[(x+np.cos(f)*s*R.uniform(.6,1),y+np.sin(f)*s*R.uniform(.6,1)) for f in np.linspace(0,6.28,6)[:-1]]
    for ox in (-512,0,512):
        for oy in (-512,0,512): D.polygon([(p+ox,q+oy) for p,q in P],fill='#'+k)
im.resize((128,128),Image.LANCZOS).save('t/lastryko.png')
# KOLORY: 8x8 próbek po 16 px dla drobiazgów
P=['c9c4b4','8b8a86','55575a','1b1c1e','5b1f24','2e3f36','6d7f86','b9a98a', '3b2418','6a4129','e8e2d0','96703f','39424a','a33a3a','7d8a6a','3f5a34', '56743f','6f8f52','2b3d27','d8d2bd','9a8f7a','4a4d4c','c4c9c6','77716a']
im=Image.new('RGB',(128,128)); D=ImageDraw.Draw(im); [D.rectangle((i%8*16,i//8*16,i%8*16+15,i//8*16+15),fill='#'+k) for i,k in enumerate(P)]; im.save('t/kolory.png')
# ZEGAR 128
im=Image.new('RGB',(512,512),'#d9d2bd'); D=ImageDraw.Draw(im)
for i in range(60):
    f=i/60*2*np.pi; l=(.80 if i%5==0 else .90); w=18 if i%5==0 else 5; D.line([(256+np.sin(f)*235*l,256-np.cos(f)*235*l),(256+np.sin(f)*235*.97,256-np.cos(f)*235*.97)],fill='#23262a',width=w)
for f,l,w in ((7.35/12,.52,22),(21/60,.78,14)): D.line([(256-np.sin(f*6.283)*40,256+np.cos(f*6.283)*40),(256+np.sin(f*6.283)*235*l,256-np.cos(f*6.283)*235*l)],fill='#23262a',width=w)
D.ellipse((240,240,272,272),fill='#5b1f24'); im.resize((128,128),Image.LANCZOS).save('t/zegar.png')
