# JEDNA BRYŁA: suma wszystkich części mebla (biblioteka manifold3d). Znikają ściany ukryte w środku, zostaje zamknięta skorupa.
# scal(cz) -> (siatki, info): siatki = [(materiał, kolor, V n×8 [x y z nx ny nz u v], T m×3)], info = {'bryly': ile oddzielnych brył, 'luzne': [(objętość cm³, środek)], 'otwarte': [części z dziurą], 'tr'}
import bpy, numpy as np, manifold3d as m3
from collections import defaultdict
CIENKIE=('lisc',)   # jednostronne liście: z natury osobne blaszki
def _tr(P,f):
    from mathutils import Vector; from mathutils.geometry import tessellate_polygon
    if len(f)==3: return [tuple(f)]
    if len(f)==4:
        q=[P[v] for v in f]; n1=np.cross(q[1]-q[0],q[2]-q[0]); n2=np.cross(q[2]-q[0],q[3]-q[0])
        if np.dot(n1,n2)>0: return [(f[0],f[1],f[2]),(f[0],f[2],f[3])]
        return [(f[1],f[2],f[3]),(f[1],f[3],f[0])]
    nw=sum((np.cross(P[f[a]]-P[f[0]],P[f[(a+1)%len(f)]]-P[f[0]]) for a in range(len(f))),np.zeros(3)); O=[]
    O=[tuple(f[k] for k in t) for t in tessellate_polygon([[Vector(P[v]) for v in f]])]
    if np.dot(sum((np.cross(P[q[1]]-P[q[0]],P[q[2]]-P[q[0]]) for q in O),np.zeros(3)),nw)<0: O=[q[::-1] for q in O]
    return O if len(O)==len(f)-2 else [(f[0],f[k],f[k+1]) for k in range(1,len(f)-1)]
def _domknij(F):  # dopisuje denka tam, gdzie część ma otwarty brzeg
    E=defaultdict(int)
    for f in F:
        for a,b in zip(f,list(f[1:])+[f[0]]): E[a,b]+=1
    N={b:a for (a,b) in E if (b,a) not in E}; L=[]
    while N:
        s,n=N.popitem(); l=[s,n]
        while l[-1] in N: l.append(N.pop(l[-1]))
        if l[-1]!=l[0] or len(l)<4: return None
        L.append(l[:-1])
    return L
def scal(cz):
    import baza2 as B
    czesci=[]; osobne=[]; otw=[]; U=None; mat={}
    for i,(P,F,mt,uv,kat,kol) in enumerate(cz):
        P=np.asarray(P,float); F=[[int(v) for v in f] for f in F]; nn=[]
        # scal identyczne wierzchołki, żeby część była szczelna
        _,rep,inv=np.unique(np.round(P,6),axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); G=[]; UVG={}
        for j,f in enumerate(F):
            g=[int(inv[v]) for v in f]; zost=[a for a,v in enumerate(g) if v!=g[a-1]]; g=[g[a] for a in zost]
            if len(set(g))>2: G.append((j,g)); UVG[j]=[uv[j][a] for a in zost] if uv is not None else None
        Q=P[rep]
        kap=[] if mt in CIENKIE else _domknij([g for _,g in G])
        fn=lambda g:sum((np.cross(Q[g[a]]-Q[g[0]],Q[g[(a+1)%len(g)]]-Q[g[0]]) for a in range(len(g))),np.zeros(3))
        FF=[(j,g,fn(g)) for j,g in G]+[(-1,g,fn(g)) for g in (kap or [])]
        # normalne: ważone polem, rozdzielone na krawędziach ostrzejszych niż kat
        KV=defaultdict(list); c=np.cos(np.radians(kat))
        for q,(j,g,n) in enumerate(FF):
            for v in g: KV[v].append(q)
        un=[n/max(1e-12,np.linalg.norm(n)) for *_,n in FF]; V=[];T=[];ID=[]; SL=B.slojeuv(Q,[g for _,g,_ in FF],mt) if uv is None else None
        for q,(j,g,n) in enumerate(FF):
            if np.linalg.norm(n)<1e-10: continue
            uvs=None
            if uv is not None and j>=0: uvs=[tuple(q_) for q_ in UVG[j]]
            elif mt in('kolory','lisc','metal'): ko=kol if kol is not None else {'kolory':24,'lisc':16,'metal':22}[mt]; uvs=[((ko%8+.5)/8,1-(ko//8+.5)/8)]*len(g)
            elif SL: uvs=SL[q]
            else: uvs=[B._rzut(Q[v],un[q],mt) for v in g]
            o={}
            for v,t in zip(g,uvs):
                s=sum((FF[r][2] for r in KV[v] if np.dot(un[r],un[q])>c),np.zeros(3)); s=s/max(1e-12,np.linalg.norm(s)); o[v]=len(V); V.append((*Q[v],*s,*t)); ID.append(v)
            T+=[tuple(o[v] for v in t) for t in _tr(Q,g)]
        if not T: continue
        V=np.array(V); T=np.array(T)
        if mt in CIENKIE: osobne.append((mt,kol,V,T)); continue
        ID=np.array(ID); _,p1,iv=np.unique(ID,return_index=True,return_inverse=True); do=p1[iv.ravel()]; od=np.arange(len(ID)); r=od!=do; me=m3.Mesh(vert_properties=V.astype(np.float32),tri_verts=T.astype(np.uint32),merge_from_vert=od[r].astype(np.uint32),merge_to_vert=do[r].astype(np.uint32))
        try: M=m3.Manifold(me)
        except Exception as e: M=None; e_=str(e)
        if M is None or M.is_empty() or M.status()!=m3.Error.NoError or kap is None: otw.append((i,mt)); osobne.append((mt,kol,V,T)); continue
        if M.volume()<0: otw.append((i,mt+' wywrócona')); osobne.append((mt,kol,V,T)); continue
        M=M.as_original(); mat[M.original_id()]=(mt,kol); czesci.append(M)
    S=[]; luz=[]; n=0
    if czesci:
        U=m3.Manifold.batch_boolean(czesci,m3.OpType.Add); K=U.decompose(); n=len(K); K=sorted(K,key=lambda k:-k.volume()); luz=[(round(k.volume()*1e6,1),tuple(((np.array(k.bounding_box()[:3])+np.array(k.bounding_box()[3:]))/2).round(2).tolist())) for k in K[1:]]
        me=U.to_mesh(); V=np.array(me.vert_properties,float); T=np.array(me.tri_verts); R=list(me.run_index); O=list(me.run_original_id); D=defaultdict(list)
        for a in range(len(O)): D[mat[O[a]]].append(T[R[a]//3:R[a+1]//3])
        for k,t in D.items(): t=np.concatenate(t); u,iv=np.unique(t,return_inverse=True); S.append((*k,V[u],iv.reshape(-1,3)))
    S+=osobne
    return S,{'bryly':n,'luzne':luz,'otwarte':otw,'tr':sum(len(t) for *_,t in S)}
if __name__=='__main__':   # python scal.py A2 [id…]
    import sys,time,importlib; f=sys.argv[1]; I=sys.argv[2:]; sys.argv=['x']; importlib.import_module(f); from baza2 import MEBLE,czesci; t=time.time(); z=0;N=0
    for n in list(MEBLE):
        if (I and n not in I) or (not I and MEBLE[n].__module__ not in (f,'__main__')): continue
        cz=czesci(MEBLE[n]); p=sum(len(x)-2 for q in cz for x in q[1]); S,o=scal(cz); N+=1; zl=o['bryly']>1 or o['otwarte']; z+=bool(zl); 
        if zl or I: print(n,'tr',p,'->',o['tr'],'| brył',o['bryly'],'| nie dotyka reszty:',o['luzne'][:5] or '-','| otwarte części:',o['otwarte'][:6] or '-')
    print('rzeczy',N,'do poprawy',z,'czas',round(time.time()-t,1))
