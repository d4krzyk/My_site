# ZBIORNIKI FILTRÓW BASENU po zawaleniu (w siatka2.py): każdy w innym stanie. Płaszcz ma własną teksturę (python zbiorniki.py), wgniecenia i rozdarty szew są w bryle
import numpy as np,math
def plaszcz(R=.72,H=1.62,n=16,wgn=(),spl=1.,rozd=None,m=None):
    """obrót profilu wokół osi y; wgn: (kąt, wysokość, głębokość, promień); spl: spłaszczenie w osi z; rozd: (kąt, szerokość) pęknięty szew"""
    pr=[(0.02,0.),(.42,.035),(.74,.13),(.94,.28),(1.,.46),(1.,.72),(1.,.98),(1.,1.24),(.94,1.42),(.74,1.54),(.42,1.60),(.02,1.62)]; V=[];U=[]; m=len(pr)
    for i,(r,y) in enumerate(pr):
        for j in range(n+1):
            a=j/n*6.2832; rr=r*R; yy=y*H/1.62
            for ka,hy,gl,pro in wgn:
                d=math.hypot(((a-ka+3.1416)%6.2832-3.1416)*R,yy-hy); rr-=gl*max(0,1-(d/pro)**2)**1.3*(1 if r>.5 else r)
            V.append([math.cos(a)*rr,yy,math.sin(a)*rr*spl]); U.append((j/n*2,-(.02+.96*(1-yy/H))))
    V=np.array(V); T=[]
    for i in range(m-1):
        for j in range(n):
            if rozd and 2<=i<=8 and abs(((j+.5)/n*6.2832-rozd[0]+3.1416)%6.2832-3.1416)<rozd[1]*(1-abs(i-5)/5.5): continue
            a,b,c,d=i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j; T+=[[a,c,b],[a,d,c]]
    if rozd:      # brzegi rozdarcia wywinięte
        for i in range(2,10):
            for j in range(n+1):
                q=((j/n*6.2832-rozd[0]+3.1416)%6.2832-3.1416); s=rozd[1]*(1-abs(i-5.5)/5.5)
                if abs(q)<s*1.7: V[i*(n+1)+j]*=np.array([1+.16*(1-abs(q)/s/1.7),1,1+.16*(1-abs(q)/s/1.7)])
    return V,np.array(T),np.array(U)
if __name__=='__main__':
    from PIL import Image
    from scipy.ndimage import gaussian_filter as G
    from basen_r import szm
    gr=lambda a,b,x:np.clip((x-a)/(b-a),0,1); mix=lambda A,B,m:A*(1-m[...,None])+np.asarray(B)*m[...,None]
    for nz,s,rd in(('z-stal',3,.0),('z-rdza',8,.62)):
        rng=np.random.default_rng(s); w,h=192,112; x,y=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h); X=np.cos(x*6.2832)*3.1; Z=np.sin(x*6.2832)*3.1
        f=szm(X*1.7+s,y*9+Z*.6,1.)+.5*szm(Z*3+s,y*17+X,2.)+.22*G(rng.normal(size=(h,w)),1.2,mode='wrap')*3; f+=rd+.55*np.exp(-((y-.93)/.09)**2)+.45*np.exp(-((y-.06)/.07)**2)+.30*np.exp(-((y-.30)/.02)**2)+.30*np.exp(-((y-.76)/.02)**2)
        I=np.array([.415,.500,.545])*(1+.07*szm(X*2,y*6,5.))[...,None]; I=mix(I,[.53,.56,.55],gr(.0,.9,szm(X*1.1,y*4,8.))*.45); sz=(np.abs(y-.30)<.012)|(np.abs(y-.76)<.012); I=np.where(sz[...,None],I*.80,I)
        sm=np.zeros((h,w))
        for _ in range(26):
            c,y0,l,q=rng.random(),.28+.5*rng.random()*(rng.random()<.6),.15+.5*rng.random(),.004+.010*rng.random(); d=np.abs((x-c+.5)%1-.5); sm=np.maximum(sm,np.clip(1.3-(d/q)**2,0,1)*((y>y0)*np.clip(1-(y-y0)/l,0,1))*(.5+.5*rng.random()))
        I=mix(I,[.42,.28,.17],sm*.75); I=np.where(((f>.50)&(f<.58))[...,None],I*1.16,I); k=gr(.58,.60,f); I=mix(I,[.36,.215,.125],k); I=mix(I,[.27,.155,.10],gr(.85,.89,f)*k); I=mix(I,[.47,.30,.17],gr(.55,.9,G(rng.normal(size=(h,w)),1.5,mode='wrap')*4)*k*.7)
        Image.fromarray(((I*1.28).clip(0,1)*255).astype(np.uint8)).save(f'../ruina4/tr/{nz}.png')
    print('tekstury zbiorników')
