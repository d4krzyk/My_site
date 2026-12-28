# przenosi drążki z gazetami z narożnika na wolną ścianę obok wind (bryła i światło holu zostają te same)
import json,numpy as np,shutil,os
F='www/h/hol.bin'; j=json.load(open('www/h/hol.json')); shutil.copy(F,'hol.bin.przed') if not os.path.exists('hol.bin.przed') else None
b=bytearray(open('hol.bin.przed','rb').read()); n=j['n']; P0=bytes(b); P=np.frombuffer(b,'<i2',n*4).reshape(n,4); N=np.frombuffer(b,'i1',n*4,n*8).reshape(n,4); I=np.frombuffer(b,'<u4',j['i'],n*24).reshape(-1,3)
if not os.path.exists('lm.przed.png'): shutil.copy('lm.wypalone.png','lm.przed.png')
x=P[:,0]/1000+12.5; y=P[:,1]/1000; z=-P[:,2]/1000
ok=(x>7.351)&(x<7.85)&(y>.30)&(y<2.2)&(z>22.03)&(z<23.1); T=ok[I].all(1)
for g in j['gr']:
    if g['m'] in ('drewno','listwa','tapeta','boazeria','beton'): T[g['s']//3:(g['s']+g['c'])//3]=False
v=np.unique(I[T]); inne=np.unique(I[~T]); print('trójkątów',T.sum(),'wierzchołków',len(v),'wspólnych',len(np.intersect1d(v,inne)),x[v].min(),x[v].max(),y[v].min(),y[v].max(),z[v].min(),z[v].max())
k=0
for g in j['gr']:
    c=T[g['s']//3:(g['s']+g['c'])//3].sum()
    if c: print(g['m'],c)
# przód +x ma patrzeć w stronę wejścia (−z planu, czyli +Z świata): (dx,dZ)->(−dZ,dx)
CX,CZ=7.40,29.65
dx=P[v,0]/1000+12.5-7.35; dZ=P[v,2]/1000+22.55
P[v,0]=np.round((CX-12.5-dZ)*1000); P[v,2]=np.round((-CZ+dx)*1000); a=N[v,0].copy(); N[v,0]=-N[v,2]; N[v,2]=a
open(F,'wb').write(b)

# cień wieszaka na tapecie: światło tego kawałka ściany bierzemy z miejsca tuż obok
from PIL import Image
L=np.frombuffer(b,'<u2',n*2,n*20).reshape(n,2)/65535; im=np.array(Image.open('lm.przed.png').convert('RGBA')).astype(float); H,W=im.shape[:2]; src=im.copy(); ile=0
for g in j['gr']:
    if g['m'] not in ('tapeta','boazeria','drewno'): continue
    for t in I[g['s']//3:(g['s']+g['c'])//3]:
        if not (abs(x[t]-7.35)<.05).all() or z[t].max()<21.95 or z[t].min()>22.75 or y[t].max()<.6: continue
        Q=np.c_[z[t],y[t],np.ones(3)]
        if abs(np.linalg.det(Q))<1e-5: continue
        uv=np.c_[L[t,0]*W,(1-L[t,1])*H]; A=np.linalg.solve(Q,uv); Ai=np.linalg.pinv(np.c_[A[:2]].T); lo=np.floor(uv.min(0)).astype(int); hi=np.ceil(uv.max(0)).astype(int)
        for v in range(max(0,lo[1]),min(H,hi[1]+1)):
            for u in range(max(0,lo[0]),min(W,hi[0]+1)):
                Z,Y=Ai@(np.array([u+.5,v+.5])-A[2])
                if not(21.92<Z<22.74 and .62<Y<2.25): continue
                k=min(1,(Z-21.92)/.12,(2.25-Y)/.2,(Y-.62)/.15)
                p=np.array([21.86-(Z-21.92)*.35,Y,1])@A; U,V=int(np.clip(p[0],0,W-1)),int(np.clip(p[1],0,H-1))
                if src[V,U,:2].sum()>8: im[v,u,:3]=src[v,u,:3]*(1-k)+np.maximum(src[V,U,:3],src[v,u,:3])*k; ile+=1
Image.fromarray(im.clip(0,255).astype('uint8')).save('lm.wypalone.png',optimize=True); print('światło tapety:',ile,'pikseli')
