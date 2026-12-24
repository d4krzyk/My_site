# Światło w wierzchołkach bez smug: ścianki są dzielone równolegle do swoich krawędzi tam, gdzie cień się łamie,
# a przekątne trójkątów wybierane tak, żeby nie szły w poprzek cienia. Kształt bryły się nie zmienia.
import math,collections,multiprocessing as mp,numpy as np,bmesh
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
UP=Vector((0,0,1)); PROG,MINI,POZ=.05,.18,7
_f=None
def _licz(L): return [_f(Vector(q),Vector(n)) for q,n in L]
def rownolegle(f,L,pr=3):
    global _f; _f=f
    if len(L)<400: return _licz(L)
    k=max(50,len(L)//(pr*12)); C=[L[i:i+k] for i in range(0,len(L),k)]
    with mp.get_context('fork').Pool(pr) as p: return [x for q in p.map(_licz,C) for x in q]
def osie(n):
    if abs(n.z)>.98: return Vector((1,0,0)),Vector((0,1,0))
    t=UP.cross(n).normalized(); return t,n.cross(t).normalized()
def w_srodku(P,x,y):
    w=False
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a: w=not w
    return w
def pun(v,c,n,o): u=c-v; l=u.length; return v+o+n*.04+u*(min(.14,l*.35)/max(l,1e-6))
def linie(V):
    a,e=min(V),max(V); S={a+(e-a)/2}
    for d in (.25,.6,1.2,2.4,4.8): S|={a+d,e-d}
    for v in V: S|={v,v+.25,v-.25,v+.8,v-.8}
    W=[]
    for s in sorted(S):
        if a+MINI<=s<=e-MINI and (not W or s-W[-1]>=.14): W.append(s)
    while len(W)>11: i=min(range(1,len(W)-1),key=lambda i:W[i+1]-W[i-1]); W.pop(i)
    return W
def zagesc(b,o,licz,pomin=lambda f:False,limit=10**9):
    """b: bmesh, o: położenie obiektu; dzieli ścianki, w których światło między wierzchołkami odbiega od policzonego o więcej niż PROG"""
    F=[f for f in b.faces if not pomin(f)]; n0=len(b.faces); PAM={}
    for poz in range(POZ):
        Z=[]; L=[]; ID={}
        def pyt(q,n):
            k=(round(q.x,2),round(q.y,2),round(q.z,2),round(n.x,1),round(n.y,1),round(n.z,1))
            if k not in PAM and k not in ID: ID[k]=len(L); L.append((tuple(q),tuple(n)))
            return k
        for f in F:
            if not f.is_valid or f.calc_area()<.12: continue
            n=f.normal.copy(); t,g=osie(n); c=f.calc_center_median(); P=[(v.co.dot(t),v.co.dot(g)) for v in f.verts]; U=linie([p[0] for p in P]); W=linie([p[1] for p in P])
            if not U and not W: continue
            h=c.dot(n); u0,u1=min(p[0] for p in P),max(p[0] for p in P); w0,w1=min(p[1] for p in P),max(p[1] for p in P); S=[]
            for u in [u0+.05]+U+[u1-.05]:
                for w in [w0+.05]+W+[w1-.05]:
                    if w_srodku(P,u,w): S.append((u,w,pyt(t*u+g*w+n*(h+.04)+o,n)))
            if len(S)>3: Z.append((f,n,t,g,P,U,W,S,[pyt(pun(v.co,c,n,o),n) for v in f.verts]))
        for k,v in zip(ID,rownolegle(licz,L)): PAM[k]=v
        NOWE=[]; dz=0
        for f,n,t,g,P,U,W,S,KV in sorted(Z,key=lambda q:-q[0].calc_area()):
            A=np.array([(u,w) for u,w,_ in S]); Y=np.array([PAM[k] for *_,k in S]); YV=np.array([PAM[k] for k in KV]); X=np.full(len(A),np.nan)
            for tr in tessellate_polygon([[Vector((*p,0)) for p in P]]):
                (ax,ay),(bx,by),(cx,cy)=[P[i] for i in tr]; d=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
                if abs(d)<1e-9: continue
                l=((by-cy)*(A[:,0]-cx)+(cx-bx)*(A[:,1]-cy))/d; m=((cy-ay)*(A[:,0]-cx)+(ax-cx)*(A[:,1]-cy))/d; k=1-l-m; j=(l>-1e-6)&(m>-1e-6)&(k>-1e-6); X[j]=(l*YV[tr[0]]+m*YV[tr[1]]+k*YV[tr[2]])[j]
            R=np.abs(Y-X); R=R[~np.isnan(R)]
            if len(R)<3 or np.sort(R)[-2]<PROG: continue
            def dop(j):
                if j.sum()<4: return float(((Y[j]-Y[j].mean())**2).sum()) if j.any() else 0
                M=np.c_[np.ones(j.sum()),A[j]-A[j].mean(0)]; M=np.c_[M,M[:,1]*M[:,2]]; q=np.linalg.lstsq(M,Y[j],rcond=None)[0]; return float(((Y[j]-M@q)**2).sum())
            K=[(dop(A[:,i]<=s+1e-6)+dop(A[:,i]>=s-1e-6),i,s) for i,T in ((0,U),(1,W)) for s in T]; _,i,s=min(K); no=(t,g)[i]
            r=bmesh.ops.bisect_plane(b,geom=[f]+list(f.verts)+list(f.edges),dist=1e-4,plane_co=no*s,plane_no=no); G=[q for q in r['geom'] if isinstance(q,bmesh.types.BMFace)]; NOWE+=G; dz+=len(G)>1
        print('  zagęszczanie',poz,'próbek',len(L),'podzielone',dz,flush=True)
        if not dz or len(b.faces)>limit: break
        F=NOWE
    print('  ścianki',n0,'->',len(b.faces),flush=True)
def przekatne(b,o,licz,WV,pomin=lambda f:False):
    """triangulacja i wybór przekątnych według światła; WV(loop) -> jasność wierzchołka"""
    st=set(b.edges); FF=[f for f in b.faces if len(f.verts)>3 and not pomin(f)]; bmesh.ops.triangulate(b,faces=FF,quad_method='BEAUTY',ngon_method='BEAUTY'); zam=0; PAM={}
    for it in range(5):
        Z=[];L=[];ID={}
        for e in b.edges:
            if e in st or len(e.link_faces)!=2: continue
            f,g=e.link_faces; p,q=e.verts; r=next(l.vert for l in f.loops if l.vert not in(p,q)); s=next(l.vert for l in g.loops if l.vert not in(p,q)); n=f.normal; d1,d2=q.co-p.co,s.co-r.co; x=d1.cross(d2).dot(n)
            if abs(x)<1e-6: continue
            l=(r.co-p.co).cross(d2).dot(n)/x; m=(r.co-p.co).cross(d1).dot(n)/x
            if not(.02<l<.98 and .02<m<.98): continue
            c=p.co+d1*l; k=tuple(round(z,2) for z in c)+tuple(round(z,1) for z in n)
            if k not in PAM and k not in ID: ID[k]=len(L); L.append((tuple(c+n*.04+o),tuple(n)))
            Z.append((e,p,q,r,s,l,m,k,f))
        for k,v in zip(ID,rownolegle(licz,L)): PAM[k]=v
        ru=set(); DO=[]
        for e,p,q,r,s,l,m,k,f in Z:
            if any(g in ru for g in e.link_faces): continue
            W={l_.vert:WV[l_.vert,f.normal] if 0 else WV(l_) for g in e.link_faces for l_ in g.loops}; y=PAM[k]
            if abs(W[r]*(1-m)+W[s]*m-y)+.006<abs(W[p]*(1-l)+W[q]*l-y): DO.append(e); ru|=set(e.link_faces)
        if not DO: break
        zam+=len(DO); bmesh.ops.rotate_edges(b,edges=DO,use_ccw=False)
    print('  przekątne zamienione',zam,flush=True)
