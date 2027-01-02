# KONTROLA TEKSTUR gotowej bryły: rozciągnięcie, gęstość, rozmazanie, widoczne szwy (liczone z prawdziwych pikseli tekstury), słoje w poprzek, gołe kolory, cieniówka bez nakładania
import numpy as np, os; from PIL import Image; from scipy.ndimage import gaussian_filter
from uvm import KAFEL,BARWIONE
TEK=os.environ.get('TEK','/tmp/claude-0/s/111232509825/scratchpad/tek/t/'); _I={}
def obr(t):
    if t not in _I:
        f=TEK+t+'.png'; q=np.asarray(Image.open(f).convert('RGB'),float)/255 if os.path.exists(f) else np.full((8,8,3),.7); m=max(1,q.shape[0]/256); _I[t]=gaussian_filter(q,(1.2*m,1.2*m,0),mode='wrap')
    return _I[t]
def probka(t,uv): q=obr(t); h,w=q.shape[:2]; return q[((1-uv[:,1])*h).astype(int)%h,(uv[:,0]*w).astype(int)%w]
def sprawdz(n,M,uv2,vm,tt,inf):
    U=[]; pole=0; roz=0; ges=0; maz=0; mx=1; szw=0; naj=[]; nroz=[]
    G=[m[0] for m in M if m[0] in('kolory','metal')]
    if G: U.append('goły kolor bez tekstury')
    for mt,kol,V,T in M:
        P=V[:,:3][T]; Q=V[:,6:8][T]; e1,e2=P[:,1]-P[:,0],P[:,2]-P[:,0]; nn=np.cross(e1,e2); ar=np.linalg.norm(nn,axis=1)/2; ok=ar>1e-7; pole+=ar.sum()
        if mt in('lisc','szklo','swiatlo','dywan') : continue
        k=np.array({'p-narzuta':(1.5,1.),'p-kapa':(1.5,1.),'p-krata':(1.5,1.),'p-kratka-r':(1.5,1.),'p-zygzak':(1.5,1.),'p-chodnik':(2.9,.906),'p-adamaszek':(.30,.45),'p-gobelin':(1.7,1.15)}.get(mt,(KAFEL.get(mt,1),)*2)); l1=np.linalg.norm(e1,axis=1); x=e1/np.maximum(l1,1e-12)[:,None]; nu=nn/np.maximum(2*ar,1e-12)[:,None]; y=np.cross(nu,x); a11=l1; a21=(e2*x).sum(1); a22=(e2*y).sum(1); d1=(Q[:,1]-Q[:,0])*k; d2=(Q[:,2]-Q[:,0])*k
        with np.errstate(all='ignore'):
            J1=d1/a11[:,None]; J2=(d2-J1*a21[:,None])/a22[:,None]; a=(J1**2).sum(1); c=(J2**2).sum(1); b=(J1*J2).sum(1); r=np.sqrt(((a-c)/2)**2+b*b); s1=np.sqrt((a+c)/2+r); s2=np.sqrt(np.maximum((a+c)/2-r,0))
        an=np.where(ok,s1/np.maximum(s2,1e-6),1); g=np.where(ok,np.sqrt(s1*s2),1); szer=np.minimum(l1,2*ar/np.maximum(l1,1e-9)); bad=(an>1.6)&ok&(ar>2e-5); roz+=ar[bad].sum(); zl=[(round(float(ar[i]*1e4)),mt,round(float(an[i]),1),tuple(P[i].mean(0).round(2).tolist())) for i in np.where(bad)[0]]; nroz+=zl; maz+=ar[(an>4)&ok].sum(); ges+=ar[ok&((g<.45)|(g>4.2))&(ar>2e-5)].sum(); mx=max(mx,float((an[ok&(ar>1e-4)]).max()) if (ok&(ar>1e-4)).any() else 1)
        # szwy na miękkich krawędziach
        E={}; R=np.round(V[:,:3],4); 
        for i,t in enumerate(T):
            if ok[i]:
                for q in range(3): u,w=t[q],t[(q+1)%3]; pu,pw=tuple(R[u]),tuple(R[w]); E.setdefault((pu,pw) if pu<pw else (pw,pu),[]).append((i,u,w) if pu<pw else (i,w,u))
        for key,L in E.items():
            if len(L)!=2: continue
            (i,u,w),(j,x_,z_)=L
            if nu[i]@nu[j]<.9 or np.abs(V[u,3:6]-V[x_,3:6]).max()>.12: continue
            q0=np.array([V[u,6:8],V[w,6:8]]); q1=np.array([V[x_,6:8],V[z_,6:8]]); dd=np.abs((q0-q1+.5)%1-.5).max()
            if dd<.012: continue
            l=np.linalg.norm(V[u,:3]-V[w,:3]); t=np.linspace(.05,.95,max(3,min(24,int(l/.01))))[:,None]; de=np.abs(probka(mt,q0[0]+(q0[1]-q0[0])*t)-probka(mt,q1[0]+(q1[1]-q1[0])*t)).mean(1); s=l*(de>.085).mean()
            if s>.03: szw+=s; naj.append((round(float(s)*100),mt,tuple(((V[u,:3]+V[w,:3])/2).round(2).tolist())))
    if maz>pole*.002 and maz>4e-4: U.append(f'ROZMAZANE {maz*1e4:.0f} cm²')
    if roz>pole*.02 and roz>1e-3: U.append(f'ROZCIĄGNIĘTE {roz*1e4:.0f} cm² ({roz/pole*100:.0f}%): '+', '.join(f'{a} cm² {b} ×{x} przy {c}' for a,b,x,c in sorted(nroz,reverse=True)[:3]))
    if ges>pole*.03 and ges>1e-3: U.append(f'ZŁA GĘSTOŚĆ {ges*1e4:.0f} cm² ({ges/pole*100:.0f}%)')
    if szw>.25+.06*pole: U.append(f'SZWY {szw*100:.0f} cm: '+', '.join(f'{a} cm {b} przy {c}' for a,b,c in sorted(naj,reverse=True)[:3]))
    if inf['dwa']>12: U.append(f"cieniówka nakłada się na siebie: {inf['dwa']} pikseli")
    if inf['mm']>(32 if inf.get('R',256)<512 else 36): U.append(f"cieniówka za rzadka ({inf['mm']} mm)")
    if os.environ.get('NROZ'): print('   ',[a for a in sorted(nroz,key=lambda a:-a[2]) if a[2]>2][:8])
    return U,f"{'/'.join(sorted({m[0] for m in M}))} rozc.max {mx:.2f} szwy {szw*100:.0f} cm cień {inf['R']}px {inf['mm']}mm"
