# Narzędzia: zamknięte bryły w układzie hotelu (x, z, y) i ich suma solverem MANIFOLD Blendera
import bpy,bmesh,math
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
R=lambda v: round(float(v),4)
def pole(P): return sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))/2
def czysc(P):
    P=[(R(a),R(b)) for a,b in P]; Q=[p for i,p in enumerate(P) if p!=P[i-1]]
    return [q for i,q in enumerate(Q) if abs((q[0]-Q[i-1][0])*(Q[(i+1)%len(Q)][1]-q[1])-(q[1]-Q[i-1][1])*(Q[(i+1)%len(Q)][0]-q[0]))>1e-7]
def kawalki(O):
    """triangulacja wielokąta z dziurami: lokalne współrzędne (precyzja), kontrola krawędzi, zapas: własne obcinanie uszu z mostkami"""
    ox,oy=O[0][0]; pl=[(a-ox,b-oy) for o in O for a,b in o]; k=0; L=[]
    for o in O: L.append([Vector((*pl[k+i],0)) for i in range(len(o))]); k+=len(o)
    def dobre(t):
        E=set(); 
        for q in t:
            for e in zip(q,q[1:]+q[:1]):
                if e in E: return False
                E.add(e)
        k=0; brzeg=set()
        for o in O: m=len(o); brzeg|={(k+i,k+(i+1)%m) for i in range(m)}; k+=m
        return all(((b,a) in E)!=((a,b) in brzeg) for a,b in E) and brzeg<=E
    orient=lambda q: q if pole([pl[i] for i in q])>0 else (q[0],q[2],q[1])
    for skala in (1,8,.25):
        t=[orient(tuple(q)) for q in tessellate_polygon([[v*skala for v in o] for o in L])]
        if dobre(t): return t
    I=[]; k=0
    for o in O: I.append(list(range(k,k+len(o)))); k+=len(o)
    P=I[0]; kr=lambda a,b,c:(pl[b][0]-pl[a][0])*(pl[c][1]-pl[a][1])-(pl[b][1]-pl[a][1])*(pl[c][0]-pl[a][0])
    def przec(a,b,c,d): return kr(a,b,c)*kr(a,b,d)<-1e-12 and kr(c,d,a)*kr(c,d,b)<-1e-12
    for d in sorted(I[1:],key=lambda d:-max(pl[i][0] for i in d)):
        kraw=[(x,y) for q in [P]+I[1:] for x,y in zip(q,q[1:]+q[:1])]; best=None
        for j,b in enumerate(d):
            for i,a in enumerate(P):
                l=(pl[a][0]-pl[b][0])**2+(pl[a][1]-pl[b][1])**2
                if (best is None or l<best[0]) and l>1e-9 and not any(przec(a,b,x,y) for x,y in kraw if a not in(x,y) and b not in(x,y)) and not any(abs(kr(a,b,c))<1e-9 and 0<(pl[c][0]-pl[a][0])*(pl[b][0]-pl[a][0])+(pl[c][1]-pl[a][1])*(pl[b][1]-pl[a][1])<l for c in range(len(pl)) if c not in(a,b)): best=(l,i,j)
        _,i,j=best; P=P[:i+1]+d[j:]+d[:j+1]+P[i:]
    t=[]; n=0
    while len(P)>3 and n<len(P)*2:
        a,b,c=P[0],P[1],P[2]
        if kr(a,b,c)>1e-9 and not any(kr(a,b,x)>=-1e-12 and kr(b,c,x)>=-1e-12 and kr(c,a,x)>=-1e-12 for x in P if x not in(a,b,c)): t.append((a,b,c)); P=[P[0]]+P[2:]; P=P[1:]+P[:1]; n=0
        else: P=P[1:]+P[:1]; n+=1
    t.append(tuple(P[:3])); assert dobre(t),('triangulacja',O); return t
class Bryly(list):
    def dodaj(s,V,F,tag): s.append((V,F,tag))
    def pryzmat(s,P,lo,hi,os,tag,dziury=(),osc=None):
        """wielokąt z dziurami wyciągnięty wzdłuż osi: 'y' (x,z), 'z' (x,y), 'x' (z,y); osc(a,b): czy krawędź wielokąta to ościeże (osobny materiał)"""
        O=[czysc(P)]+[czysc(d) for d in dziury]; O[0]=O[0] if pole(O[0])>0 else O[0][::-1]; O[1:]=[d if pole(d)<0 else d[::-1] for d in O[1:]]
        pl=[p for o in O for p in o]; n=len(pl); A=sum(pole(o) for o in O)
        t=kawalki(O); B=sum(pole([pl[i] for i in q]) for q in t)
        assert abs(A-B)<1e-3 and A>1e-4,('tesselacja',A,B,O[0][:6],tag)
        M={'y':lambda a,b,w:(a,b,w),'z':lambda a,b,w:(a,w,b),'x':lambda a,b,w:(w,a,b)}[os]; V=[M(a,b,R(lo)) for a,b in pl]+[M(a,b,R(hi)) for a,b in pl]
        F=[(a,c,b) for a,b,c in t]+[(a+n,b+n,c+n) for a,b,c in t]; G=[tag]*len(F); k=0
        for o in O:
            m=len(o)
            for i in range(m): F.append((k+i,k+(i+1)%m,k+(i+1)%m+n,k+i+n)); G.append('oscieze|beton' if osc and osc(o[i],o[(i+1)%m]) else tag)
            k+=m
        if os=='z': F=[q[::-1] for q in F]
        s.dodaj(V,F,G)
    def pud(s,x0,x1,y0,y1,z0,z1,tag):
        assert x1>x0 and y1>y0 and z1>z0,(x0,x1,y0,y1,z0,z1,tag); s.pryzmat([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],y0,y1,'y',tag)
    def sciana(s,o,c,a,b,t,y0,y1,otw,tag,gora_b=None):
        """ściana z otworami; otw [u0,u1,v0,v1] od y0; otwór z v0=0 dochodzi do podłogi"""
        P=[(a,y0)]; D=[]; K=[]
        for u0,u1,v0,v1 in sorted(otw):
            u0=max(u0,a); u1=min(u1,b); v1=min(y0+v1,y1)
            if u1-u0<.02: continue
            K.append((R(u0),R(u1),R(y0+v0),R(v1)))
            if v0<=0: P+=[(u0,y0),(u0,v1),(u1,v1),(u1,y0)]
            else: D.append([(u0,y0+v0),(u1,y0+v0),(u1,v1),(u0,v1)])
        P+=[(b,y0),(gora_b or b,y1),(a,y1)]
        osc=lambda p,q:any(all(k[0]-1e-5<=e[0]<=k[1]+1e-5 and k[2]-1e-5<=e[1]<=k[3]+1e-5 for e in (p,q)) for k in K)
        s.pryzmat(P,c-t/2,c+t/2,'z' if o=='x' else 'x',tag,D,osc)
MATY={}
def mat(t):
    if t not in MATY: MATY[t]=bpy.data.materials.get(t) or bpy.data.materials.new(t)
    return MATY[t]
def siatka(V,F,T,nazwa):
    """T: tag „część|materiał” dla każdej ściany albo jeden"""
    me=bpy.data.meshes.new(nazwa); me.from_pydata([(R(x-12.5),R(z),R(y)) for x,z,y in V],[],[list(f) for f in F]); t=[T] if isinstance(T,str) else sorted(set(T))
    for q in t: me.materials.append(mat(q))
    if not isinstance(T,str): ix={q:i for i,q in enumerate(t)}; me.polygons.foreach_set('material_index',[ix[q] for q in T])
    me.update(); return me
def suma(B,nazwa='suma',op='UNION'):
    """suma (albo B[0] minus reszta); każda ścianka zachowuje materiał bryły, z której pochodzi"""
    K=bpy.data.collections.new('k_'+nazwa); O=[]
    for i,(V,F,t) in enumerate(B): o=bpy.data.objects.new('%s_%d'%(nazwa,i),siatka(V,F,t,'%s_%d'%(nazwa,i))); O.append(o); (K.objects if i else bpy.context.scene.collection.objects).link(o)
    m=O[0].modifiers.new('u','BOOLEAN'); m.operand_type='COLLECTION'; m.collection=K; m.operation=op; m.solver='MANIFOLD'; m.material_mode='TRANSFER'
    d=bpy.context.evaluated_depsgraph_get(); d.update(); me=bpy.data.meshes.new_from_object(O[0].evaluated_get(d)); me.name=nazwa
    for o in O: q=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(q)
    bpy.data.collections.remove(K); return me
def z_siatki(me): return [(v.co.x+12.5,v.co.y,v.co.z) for v in me.vertices],[tuple(p.vertices) for p in me.polygons],[me.materials[p.material_index].name for p in me.polygons]
def polacz(B,nazwa):
    """zwykłe złożenie brył w jedną siatkę (bez sumy)"""
    V,F,T=[],[],[]
    for v,f,t in B: k=len(V); V+=v; F+=[tuple(i+k for i in q) for q in f]; T+=[t]*len(f) if isinstance(t,str) else list(t)
    return siatka(V,F,T,nazwa)
def kol(n,rodz=None):
    k=bpy.data.collections.get(n) or bpy.data.collections.new(n); r=rodz or bpy.context.scene.collection
    if n not in r.children: r.children.link(k)
    return k
def obiekt(me,nazwa,k=None):
    me.name=nazwa; o=bpy.data.objects.new(nazwa,me); (k or bpy.context.scene.collection).objects.link(o); return o
def tr(me): return sum(len(p.vertices)-2 for p in me.polygons)
def w_wiel(P,x,z):
    c=False
    for i in range(len(P)):
        a,b=P[i],P[i-1]
        if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
