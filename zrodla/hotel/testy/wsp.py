# wspólne: części -> bryły manifold3d, grupowanie części w „rzeczy”
from karty import LINIE
import re,bpy,pickle,json,sys,numpy as np,manifold3d as m3; from collections import defaultdict
S='/tmp/hotel/'
# funkcje budujące SAMODZIELNY przedmiot (nie część mebla)
RZECZ={'ks','ksiazka','ksiazka_plaska','pudlo','sloj','butla','kubek','walizka','plaszcz','bagaz','ciasto','garnek','reczniki','recznik','paczka','butelka','szklanka','kregiel','but','mis','talerz','dzban','zlozone','karta','karton','stos','kopula'}
WYJ={('C1','talerz'),('C2','sloj'),('C1','mis_')}   # ta sama nazwa, inna rola (talerz perkusji)
def _domk(F):
    E=defaultdict(int)
    for f in F:
        for a,b in zip(f,f[1:]+f[:1]): E[a,b]+=1
    N={b:a for (a,b) in E if (b,a) not in E}; L=[]
    while N:
        s,n=N.popitem(); l=[s,n]
        while l[-1] in N: l.append(N.pop(l[-1]))
        if l[-1]!=l[0] or len(l)<4: return None
        L.append(l[:-1])
    return L
def troj(P,f):
    if len(f)==3: return [tuple(f)]
    from mathutils import Vector; from mathutils.geometry import tessellate_polygon
    nw=sum((np.cross(P[f[a]]-P[f[0]],P[f[(a+1)%len(f)]]-P[f[0]]) for a in range(len(f))),np.zeros(3)); O=[tuple(f[k] for k in t) for t in tessellate_polygon([[Vector(P[v]) for v in f]])]
    if len(O)!=len(f)-2: O=[(f[0],f[k],f[k+1]) for k in range(1,len(f)-1)]
    s=sum((np.cross(P[q[1]]-P[q[0]],P[q[2]]-P[q[0]]) for q in O),np.zeros(3)); return O if s@nw>=0 else [q[::-1] for q in O]
def bryla(V,F):
    """(manifold albo None, trójkąty na scalonych wierzchołkach)"""
    _,rep,inv=np.unique(np.round(V,5),axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); Q=V[rep]; G=[]
    for f in F:
        g=[int(inv[v]) for v in f]; g=[v for a,v in enumerate(g) if v!=g[a-1]]
        if len(set(g))>2: G.append(g)
    k=_domk(G); T=[t for g in G+(k or []) for t in troj(Q,g)]
    if not T: return None,Q,np.zeros((0,3),int)
    T=np.array(T)
    if k is None: return None,Q,T
    try: M=m3.Manifold(m3.Mesh(vert_properties=Q.astype(np.float32),tri_verts=T.astype(np.uint32)))
    except Exception: return None,Q,T
    if M.status()!=m3.Error.NoError or M.is_empty(): return None,Q,T
    if M.volume()<0: T=T[:,::-1]; M=m3.Manifold(m3.Mesh(vert_properties=Q.astype(np.float32),tri_verts=np.ascontiguousarray(T).astype(np.uint32)))
    return M,Q,T
def suma(L): return L[0] if len(L)==1 else m3.Manifold.batch_boolean(L,m3.OpType.Add)
def pud(M): b=np.array(M.bounding_box()); return b[:3],b[3:]
def grubosc(M):   # najmniejszy wymiar bryły przecięcia = jak głęboko jedno weszło w drugie (przybliżenie po osiach własnych)
    V=np.array(M.to_mesh().vert_properties)[:,:3]
    if len(V)<4: return 0
    q=V-V.mean(0); _,_,R=np.linalg.svd(q,full_matrices=False); return float(min(np.ptp(q@R.T,axis=0).min(),np.ptp(V,axis=0).min()))
class Rz: pass
def linia(c,n): return next((t[1] for t in c['tag'] if t[0]==n),0) or next((t[1] for t in c['tag'][::-1] if re.match(r'_?[abcdwng]_\w+$|_krzeslo|_szafa',t[0])),0)
def rzeczy(n,cz,plik):
    """dzieli części mebla: szkielet (rzecz=None) i osobne przedmioty"""
    L_=defaultdict(int); G={}
    for i,c in enumerate(cz):
        ln=linia(c,n); wl=next((q for q in LINIE.get(n,[]) if (ln in q[0] if isinstance(q[0],tuple) else q[0]==ln) and (len(q)<4 or any(t[0]==q[3] for t in c['tag']))),None)
        if wl: L_[wl[0]]+=1; kl=(wl[1],(wl[0],(L_[wl[0]]-1)//wl[2]))
        k=[t for t in c['tag'] if t[0] in RZECZ and (plik,t[0]) not in WYJ]
        if not wl:
            kl=None if not k else (k[-1][0],k[-1][2])
            if 'stos' in n and not k:   # stos: każde wywołanie wbudowanego mebla to osobna rzecz
                w=[t for t in c['tag'] if t[0]!=n and (re.match('[abcdw]?_?(w_)?_?krzeslo|w_krzeslo',t[0]))]; kl=(w[-1][0],w[-1][2]) if w else None
        r=G.get(kl)
        if r is None: r=G[kl]=Rz(); r.nazwa=kl and kl[0]; r.cz=[]; r.linia=next((t[1] for t in c['tag'] if t[0]==n),0)
        r.cz.append(i)
    return G
def wczytaj(p): return pickle.load(open(S+f'test/d/{p}.pkl','rb'))
