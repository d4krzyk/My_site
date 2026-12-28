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
if not os.path.exists('lm.przed2.png'): shutil.copy('lm.wypalone.png','lm.przed2.png')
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
Image.fromarray(im.clip(0,255).astype('uint8')).save('lm.wypalone.png',optimize=True); print('światło słupów:',ile,'pikseli')

# drzwi holu: bez pionowej fugi przy klamce (wyglądała jak błąd tekstury), skrzydło to jedna gładka tafla; portale wind w kolorze aluminium, jak ościeżnice wind na innych piętrach
Uv=np.frombuffer(b,'<f4',n*2,n*12).reshape(n,2); Vm={g['m']:np.unique(I[g['s']//3:(g['s']+g['c'])//3]) for g in j['gr']}; ile=0
for os_,c,s,L_ in (('z',7.2,1,[(3.065,4.015),(9.55,10.5),(18.85,19.8)]),('z',17.8,-1,[(6.565,7.515),(10.085,11.035)]),('x',26.9,-1,[(11.95,13.25)]),('x',29.8,-1,[(4.4,5.7),(9,9.95)]),('z',14.4,-1,[(24.6,25.55)])):
    V=Vm['drewno']; u_=(z if os_=='z' else x)[V]; w_=(((x if os_=='z' else z)[V])-c)*s
    for a_,b_ in L_:
        m_=(a_+b_)/2; U_=[b_-.268] if b_-a_<1.2 else [m_-.272]+([m_+.272] if m_-.002-a_>.8 else [])
        if b_-a_>=1.2 and m_-.002-a_+.002<=.8: U_=[]
        for um in U_:
            q=V[(abs(u_-um)<.0165)&(w_>.038)&(w_<.0565)&(y[V]<2.26)]; ile+=len(q)
            for v in q:
                P[v,2 if os_=='z' else 0]=round(-um*1000) if os_=='z' else round((um-12.5)*1000)
                if abs(((x if os_=='z' else z)[v]-c)*s-.055)<.009:
                    P[v,0 if os_=='z' else 2]=round((c+s*.055-12.5)*1000) if os_=='z' else round(-(c+s*.055)*1000); N[v,:3]=(s*127,0,0) if os_=='z' else (0,0,-s*127)
V=Vm['metal']; q=V[(x[V]>.39)&(x[V]<.65)&(((z[V]>23.1)&(z[V]<25.4))|((z[V]>27)&(z[V]<29.3)))&(abs(Uv[V,0]-.5625)<.01)&(abs(Uv[V,1]-.8125)<.01)]; Uv[q]=(.1875,.3125)
# uskoki bordowych ram przejść: wąskie ścianki między deskami miały wypalone czarne światło i wyglądały jak szpary; biorą światło z lica tej samej ramy
Lw=np.frombuffer(b,'<u2',n*2,n*20).reshape(n,2); lm_=np.array(Image.open('lm.wypalone.png').convert('RGB')).astype(float); T=I[[g for g in j['gr'] if g['m']=='listwa'][0]['s']//3:][:[g for g in j['gr'] if g['m']=='listwa'][0]['c']//3]
jas=lambda t:np.mean([lm_[min(H-1,int((1-q[1]/65535)*H)),min(W-1,int(q[0]/65535*W))].mean() for q in [Lw[t].astype(float).mean(0),*(Lw[t].astype(float)*.7+Lw[t].astype(float).mean(0)*.3)]]); cz=0
for x0,x1 in ((7.32,7.43),(17.57,17.68)):
    for z0,z1 in ((13.7,14.1),(16.7,17.1)):
        K=[t for t in T if (x[t]>x0).all() and (x[t]<x1).all() and (z[t]>z0).all() and (z[t]<z1).all()]; J_=np.array([jas(t) for t in K]); med=np.percentile(J_,60); ciem={int(v) for t,q in zip(K,J_) if q<med*.5 for v in t}; cel=Lw[K[int(np.argmin(abs(J_-med)))]].astype(float).mean(0).astype(int)
        wsp={int(v) for t,q in zip(K,J_) if q>=med*.5 for v in t}; V_=np.array(sorted(ciem-wsp),int); Lw[V_]=cel; cz+=len(V_); print('rama',round(med),len(K),(J_<med*.5).sum(),len(V_))
print('fugi drzwi:',ile,'portale:',len(q)); open(F,'wb').write(b)
