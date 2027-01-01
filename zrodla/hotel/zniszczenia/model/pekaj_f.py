import math,numpy as np
H=3.6; ST=.26
def szum(x,y,z,s=0):   # łagodny, nierówny szum w metrach świata (-1..1)
    a=np.sin(x*.83+1.9*np.sin(z*.47+s)+y*.31+s*2.1)*np.sin(z*.71+1.7*np.sin(x*.39+y*.53)+s*1.3); b=np.sin(x*2.1+z*1.7+y*1.9+s)*np.sin(z*2.6-x*1.3+y*1.1+s*3); return .68*a+.32*b
# --- pola zniszczeń (metry; >0 = wyrwane) ---
GX={1:4.4,2:7.3,3:8.0,4:6.6,5:5.9,6:4.1,7:2.5}; GZ={1:5.2,2:9.3,3:8.9,4:7.6,5:7.0,6:4.9,7:3.2}
RX={26:1.6,27:2.8,28:4.0,29:5.2,30:6.6,31:8.0,32:9.4,33:11.2,34:12.6}; RZ_={26:1.9,27:3.3,28:4.8,29:6.3,30:7.8,31:9.4,32:11.2,33:13.2,34:14.8}
def tab(T,y):   # przebieg ciągły po wysokości: wartość pośrodku piętra
    k=sorted(T); q=y/H-.5; return float(np.interp(q,k,[T[i] for i in k],left=-3 if q<k[0]-.7 else T[k[0]],right=-3 if q>k[-1]+.7 else T[k[-1]]))
def rog(dx,dz,X,Z,n):
    if X<=0: return -9.
    return (1-((max(dx,0)/X)**n+(max(dz,0)/Z)**n)**(1/n))*min(X,Z)
def pole(x,y,z,rodz):
    d=-9.
    if y<33 and x>10 and z<20:
        k=1.16 if rodz=='w' and y<14.6 else 1.; yy=y-(1.2 if rodz=='s' else 0); d=max(d,rog(25.2-x,z,tab(GX,yy)*k,tab(GZ,yy)*k,1.75)+(1.05 if rodz=='e' else .75)*szum(x,y*1.2,z,1))
    if y>88 and x<19 and z<22:
        yy=y if rodz!='s' else y+.4; d=max(d,rog(x,z,tab(RX,yy),tab(RZ_,yy),1.45)+(1.15 if rodz=='e' else .8)*szum(x,y*1.1,z,4))
    return d
def pkt(m,u,v,w):
    k=m[0]
    if k=='fr': return (u,v,w)
    if k=='le': return (w,v,u)
    if k=='pr': return (25.2-w,v,u)
    if k=='s': return (u,m[1]-w,v)
    if k=='x': return (u,v,m[1]+w)          # ściana wzdłuż x; w rośnie w głąb
    if k=='z': return (m[1]+w,v,u)
    if k=='f':                              # dowolna pionowa płaszczyzna: początek, kierunek u, normalna do środka
        _,ox,oz,ux,uz,nx,nz=m; return (ox+ux*u+nx*w,v,oz+uz*u+nz*w)
    if k=='wyk':                            # rozwinięty łuk wykusza
        L=m[1]; i=min(max(np.searchsorted(L[:,0],u)-1,0),len(L)-2); a,b=L[i],L[i+1]; q=(u-a[0])/(b[0]-a[0]); nx,nz=a[3]+(b[3]-a[3])*q,a[4]+(b[4]-a[4])*q; return (a[1]+(b[1]-a[1])*q+nx*w,v,a[2]+(b[2]-a[2])*q+nz*w)
