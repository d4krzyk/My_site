# Panorama kłębiastych chmur dla świata Nugis: 2048x512, u = pełny obrót, v = 0..75 stopni; RGB + krycie. Każda chmura to skupisko kul z jednym światłem.
import numpy as np
from PIL import Image
r=np.random.default_rng(7); W,H=2048,512; px=W/360.; C=np.zeros((H,W,3)); A=np.zeros((H,W))
L=np.array([-.50,.72,.48]); L/=np.linalg.norm(L)
def chmura(cx,by,sz,wy,dal):      # środek (stopnie), podstawa, szerokość, wysokość, 0 blisko - 1 daleko
    S=[]; n=int(46*sz/30)+16
    for i in range(n):
        t=r.uniform(-1,1); t=np.sign(t)*abs(t)**1.15; top=wy*np.exp(-(t*1.55+.25*np.sin(cx))**2)*(1-.12*r.random()); y=r.uniform(0,1)**.8*top; q=(.12+.20*r.random())*wy*(1.12-.55*y/wy)*(1-.35*abs(t)); S.append((t*sz/2,y,q))
    for k in range(3):            # drobniejsze kłęby na brzegu większych
        for x,y,q in list(S[:n]):
            if r.random()<.75: a=r.uniform(.05,3.09); S.append((x+np.cos(a)*q*.86,y+np.sin(a)*q*.86,q*r.uniform(.28,.5)))
    x0=int((cx-sz*.75)*px); x1=int((cx+sz*.75)*px); yt=min(int((by+wy*1.45)*px),H-1); h=yt-int((by-1)*px); X=np.arange(x0,x1); Yp=np.arange(int((by-1)*px),yt); gx,gy=np.meshgrid(X/px-cx,Yp/px-by)
    Z=np.full(gx.shape,-9.); N=np.zeros(gx.shape+(3,))
    for x,y,q in S:
        d=q*q-(gx-x)**2-(gy-y)**2; z=np.where(d>0,np.sqrt(np.maximum(d,0))+q*.15,-9); m=z>Z; Z[m]=z[m]; N[m]=np.stack([(gx-x)/q,(gy-y)/q,np.sqrt(np.maximum(d,0))/q],-1)[m]
    a=(Z>-1)*np.clip((gy+.05*wy)/(.16*wy),0,1); hh=np.clip(gy/wy,0,1.2)
    l=(N*L).sum(-1)*.62+.34+.42*hh-.10; t=np.clip((l-.52)/.34,0,1); t=t*t*(3-2*t); t2=np.clip((l-.14)/.36,0,1)
    c=np.array([.50,.70,.92])*(1-t2)[...,None]+np.array([.74,.87,.98])*t2[...,None]; c=c*(1-t)[...,None]+np.array([1,.997,.98])*t[...,None]
    hz=np.array([.74,.91,.98]); f=np.clip(dal*.62+.35*(1-np.clip(gy/(wy*.45),0,1))*.8,0,.8)[...,None]; c=c*(1-f)+hz*f
    ix=np.mod(X,W); iy=H-1-Yp; ok=(iy>=0)&(iy<H); G=np.ix_(iy[ok],ix); a=a[ok]; c=c[ok]; C[G]=C[G]*(1-a[...,None])+c*a[...,None]; A[G]=A[G]*(1-a)+a
for i in range(26): chmura(r.uniform(0,360),r.uniform(1.5,3),r.uniform(16,30),r.uniform(3,6.5),.85)
for i,cx in enumerate(np.arange(0,360,30)+r.uniform(-7,7,12)): chmura(cx,r.uniform(2,4),r.uniform(26,42),r.uniform(8,16),.42)
for cx,s,w in ((18,58,30),(103,46,22),(171,62,34),(246,50,25),(322,44,20)): chmura(cx,r.uniform(3,5),s,w,.06)
for i in range(11): chmura(r.uniform(0,360),r.uniform(38,58),r.uniform(7,15),r.uniform(1.8,3.6),.12)
C=np.where(A[...,None]>.001,C/np.maximum(A,.001)[...,None],1.); Image.fromarray((np.clip(np.concatenate([C,A[...,None]],-1),0,1)*255+.5).astype('uint8')).save('nug/chmury.webp',quality=88,exact=True)
