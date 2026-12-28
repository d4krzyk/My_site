# pilastry holu: ostre żłobki wyglądały jak fałdy zasłony, więc w gotowej bryle zostaje płaski słup z dwoma cienkimi rowkami (to samo miejsce i światło)
# po ponownym wypaleniu holu niepotrzebne, bo hol.py ma już nowy kształt
import json,numpy as np
F='www/h/hol.bin'; j=json.load(open('www/h/hol.json')); b=bytearray(open('hol.bin.przed2' if __import__('os').path.exists('hol.bin.przed2') else F,'rb').read()); n=j['n']
P=np.frombuffer(b,'<i2',n*4).reshape(n,4); N=np.frombuffer(b,'i1',n*4,n*8).reshape(n,4); I=np.frombuffer(b,'<u4',j['i'],n*24).reshape(-1,3)
x=P[:,0]/1000+12.5; z=-P[:,2]/1000; w=.52; g=[g for g in j['gr'] if g['m']=='tynk'][0]; T=I[g['s']//3:(g['s']+g['c'])//3]; ZM=set()
for sciana,s in ((7.35,1),(17.65,-1)):
    for zc in (4.56,8.86,17.9):
        for v in np.unique(T):
            a=(x[v]-sciana)*s; q=z[v]-zc
            if not(.045<a<.155 and abs(q)<w/2+.004): continue
            u=(q+w/2)/(w/3)*3; k=round(u)
            if abs(u-k)>.08: continue
            i=k%3; nb=q; na=.15
            if k in (0,9):   # bok słupa: punkt przy ścianie zostaje przy listwie, a krawędź idzie na lico
                na=.15
            elif i==0: na=.132
            elif i==1: nb=-w/2+w/3*(k//3+.045)
            else: nb=-w/2+w/3*(k//3+.955)
            ZM.add((int(v),sciana,s,zc,round(na,4),round(nb,4),k,round(float(a),3)))
print(len(ZM))
for v,sc,s,zc,na,nb,k,a in ZM:
    P[v,0]=round((sc+s*na-12.5)*1000); P[v,2]=round(-(zc+nb)*1000)
# normalne zmienionych ścianek liczone od nowa
Z={t[0] for t in ZM}; A=np.zeros((n,3)); Q=P[:,:3]/1000.
for t in T:
    if any(int(v) in Z for v in t):
        c=np.cross(Q[t[1]]-Q[t[0]],Q[t[2]]-Q[t[0]])
        for v in t: A[v]+=c
for v in Z:
    l=np.linalg.norm(A[v])
    if l>1e-9: N[v,:3]=np.round(A[v]/l*127)
open(F,'wb').write(b)

# wypalone światło miało na sobie ślad żłobków: na licu słupa zostaje średnia z tej samej wysokości, wygładzona
from PIL import Image
from scipy.ndimage import gaussian_filter
import os,shutil
if not os.path.exists('lm.przed2.png'): shutil.copy('www/h/lm.png','lm.przed2.png')
x=P[:,0]/1000+12.5; y=P[:,1]/1000; z=-P[:,2]/1000; L=np.frombuffer(b,'<u2',n*2,n*20).reshape(n,2)/65535
im=np.array(Image.open('lm.przed2.png').convert('RGBA')).astype(float); H,W=im.shape[:2]; ile=0
for sciana,s in ((7.35,1),(17.65,-1)):
    for zc in (4.56,8.86,17.9):
        R=[]
        for t in T:
            if not(((x[t]-sciana)*s>.045).all() and ((x[t]-sciana)*s<.16).all() and (abs(z[t]-zc)<w/2+.01).all()): continue
            Q=np.c_[z[t],y[t],np.ones(3)]
            if abs(np.linalg.det(Q))<1e-5: continue
            uv=np.c_[L[t,0]*W,(1-L[t,1])*H]; A=np.linalg.solve(Q,uv); d=uv[1:]-uv[0]; D=d[0,0]*d[1,1]-d[0,1]*d[1,0]
            if abs(D)<1e-6: continue
            Ai=np.linalg.pinv(A[:2].T); lo=np.floor(uv.min(0)).astype(int)-1; hi=np.ceil(uv.max(0)).astype(int)+1
            for v in range(max(0,lo[1]),min(H,hi[1]+1)):
                for u in range(max(0,lo[0]),min(W,hi[0]+1)):
                    q=np.array([u+.5,v+.5])-uv[0]; a=(q[0]*d[1,1]-q[1]*d[1,0])/D; c=(q[1]*d[0,0]-q[0]*d[0,1])/D
                    if a<-.25 or c<-.25 or a+c>1.25: continue
                    Z,Y=Ai@(np.array([u+.5,v+.5])-A[2]); R.append((v,u,Z,Y,min(a,c,1-a-c)>=0))
        if not R: continue
        R=np.array(R); iv,iu=R[:,0].astype(int),R[:,1].astype(int); K=im[iv,iu,:3]; by=np.clip((R[:,3]/.04).astype(int),0,199); ok=R[:,4]>0
        S=np.stack([np.bincount(by[ok],K[ok,c],200) for c in range(3)],1); C=np.bincount(by[ok],minlength=200)
        S=gaussian_filter(S,(2.5,0)); C=gaussian_filter(C.astype(float),2.5); M=S/np.maximum(C,1e-6)[:,None]
        G=C[by]>1e-3; im[iv[G],iu[G],:3]=M[by[G]]; ile+=G.sum()
Image.fromarray(im.clip(0,255).astype('uint8')).save('www/h/lm.png',optimize=True); print('światło słupów:',ile,'pikseli')
