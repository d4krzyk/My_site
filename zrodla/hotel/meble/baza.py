# baza wspólna modeli mebli. Każdy mebel: def nazwa(): buduje w układzie lokalnym, środek podstawy w (0,0,0), y w górę, PRZÓD w stronę -z, metry
# użycie: from baza import *  ;  @mebel def krzeslo(): ...  ;  arkusz('czesc') na końcu renderuje podgląd meble/czesc.png i zapisuje meble/czesc.json
import bpy, bmesh, math, numpy as np, sys, json, os as _os, time
from math import pi, sin, cos, tan
KAT='/tmp/claude-0/s/111232509825/scratchpad/bl/'; T0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
MAT=['piask','posadzka','deski','beton','drewno','obicie','dywan','listwa','lastryko','kolory','zegar','mozaika','metal','swiatlo','lisc','szklo']
SK={'piask':2.4,'posadzka':2.4,'deski':2.4,'beton':2.4,'drewno':1.2,'obicie':.8,'listwa':1.2,'lastryko':.8,'metal':1,'swiatlo':1,'szklo':1}
CZ=[]  # części: (wierzchołki hotelowe x,y,z; ściany; materiał; uv albo None; kąt wygładzania)
def dodaj(V,F,mat,uv=None,kat=50,kolor=None): CZ.append((np.array(V,float),F,mat,uv,kat,kolor))
def z_bm(bm,mat,kat=50,kolor=None,uvf=None):
    bm.verts.ensure_lookup_table(); bm.verts.index_update(); dodaj([v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],mat,None if uvf is None else [[uvf(v.co) for v in f.verts] for f in bm.faces],kat,kolor); bm.free()
def fazuj(bm,b,seg=1,kat=40):
    e=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(kat)]
    if b>0: bmesh.ops.bevel(bm,geom=e,offset=b,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
def sciany(bm): bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
_sc=sciany
def sciany(bm):
    _sc(bm); bm.normal_update()
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
def pud(x0,x1,y0,y1,z0,z1,mat,b=.012,seg=1,kolor=None,mac=None,bez=()):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0))
    if bez:
        N={'d':(0,-1,0),'g':(0,1,0),'l':(-1,0,0),'p':(1,0,0),'f':(0,0,-1),'t':(0,0,1)}; bm.normal_update(); r=[f for f in bm.faces if any(sum(a*c for a,c in zip(f.normal,N[k]))>.9 for k in bez)]; bmesh.ops.delete(bm,geom=r,context='FACES')
    fazuj(bm,min(b,.45*min(x1-x0,y1-y0,z1-z0)),seg)
    if mac: 
        for v in bm.verts: v.co=mac(v.co)
    sciany(bm); z_bm(bm,mat,50,kolor)
# płyta z otworami: siatka po liniach cięcia, jedna zamknięta bryła; os: 'x' ściana wzdłuż x (stałe z), 'z' wzdłuż z (stałe x)
def sciana(os,c,a,b,y0,y1,g,otw,mat,faza=.018,bez_g=True):
    U=sorted({a,b,*[u for o in otw for u in o[:2]]}); V=sorted({y0,y1,*[v for o in otw for v in o[2:4]]}); pel=lambda i,j: 0<=i<len(U)-1 and 0<=j<len(V)-1 and not any(o[0]<=(U[i]+U[i+1])/2<=o[1] and o[2]<=(V[j]+V[j+1])/2<=o[3] for o in otw)
    P=(lambda u,v,w:(u,v,c+w)) if os=='x' else (lambda u,v,w:(c+w,v,u)); bm=bmesh.new(); W={}
    def w(i,j,k):
        if (i,j,k) not in W: W[i,j,k]=bm.verts.new(P(U[i],V[j],(-g/2,g/2)[k]))
        return W[i,j,k]
    for i in range(len(U)-1):
        for j in range(len(V)-1):
            if not pel(i,j): continue
            for k in (0,1): bm.faces.new([w(i,j,k),w(i+1,j,k),w(i+1,j+1,k),w(i,j+1,k)])
            for (di,dj,p,q) in ((-1,0,(i,j),(i,j+1)),(1,0,(i+1,j),(i+1,j+1)),(0,-1,(i,j),(i+1,j)),(0,1,(i,j+1),(i+1,j+1))):
                if not pel(i+di,j+dj): bm.faces.new([w(*p,0),w(*q,0),w(*q,1),w(*p,1)])
    sciany(bm); bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts,edges=bm.edges); fazuj(bm,faza); z_bm(bm,mat)
# sufit kasetonowy: pole wysokości na siatce
def kaseton(X,Z,yb,ym,yp,szer,mb,mp):  # X,Z: osie belek [(środek, szer, dolna krawędź)], yp: płyta
    xs=sorted({v for c,s,_ in X for v in (c-s/2,c+s/2)}); zs=sorted({v for c,s,_ in Z for v in (c-s/2,c+s/2)})
    def h(i,j):
        x,z=(xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2; return min([yp]+[q for c,s,q in X if abs(x-c)<s/2]+[q for c,s,q in Z if abs(z-c)<s/2])
    for mat,war in ((mp,lambda q:q>=yp-1e-6),(mb,lambda q:q<yp-1e-6)):
        bm=bmesh.new(); W={}
        def w(i,j,y):
            k=(i,j,round(y,4)); 
            if k not in W: W[k]=bm.verts.new((xs[i],y,zs[j])); 
            return W[k]
        nx,nz=len(xs)-1,len(zs)-1
        for i in range(nx):
            for j in range(nz):
                q=h(i,j)
                if war(q): bm.faces.new([w(i,j,q),w(i+1,j,q),w(i+1,j+1,q),w(i,j+1,q)])
                if mat==mb:
                    for di,dj,p,r in ((1,0,(i+1,j),(i+1,j+1)),(0,1,(i,j+1),(i+1,j+1))):
                        if i+di<nx and j+dj<nz:
                            q2=h(i+di,j+dj)
                            if abs(q-q2)>1e-6: bm.faces.new([w(*p,q),w(*r,q),w(*r,q2),w(*p,q2)])
        if mat==mb: 
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces); 
            f=max(bm.faces,key=lambda f:-f.calc_center_median().y+abs(f.normal.y)*9)
            if f.normal.y>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
            fazuj(bm,.02)
        else:
            for f in bm.faces:
                f.normal_update()
                if f.normal.y>0: f.normal_flip()
        z_bm(bm,mat)
def obrot(prof,cx,cz,n,mat,kolor=None,kat=40,y=0,f0=0,mac=None): # profil [(r,y)]
    n=8; kat=50 if mat!='metal' else 40; f0=f0 or pi/8
    V=[];F=[]; m=len(prof)
    for i in range(n):
        a=f0+2*pi*i/n
        for r,h in prof: V.append((cx+cos(a)*r,y+h,cz+sin(a)*r))
    for i in range(n):
        for j in range(m-1):
            a,b=i*m+j,((i+1)%n)*m+j; q=[a,a+1,b+1,b]
            if prof[j][0]<1e-6: q=[a,a+1,b+1]
            elif prof[j+1][0]<1e-6: q=[a,a+1,b]
            F.append(q)
    if mac: V=[mac(v) for v in V]
    dodaj(V,F,mat,None,kat,kolor)
def rura(P,r,n,mat,kolor=None,kon=True):
    n=4 if n<7 else 5
    P=[np.array(p,float) for p in P]; V=[];F=[]; R=r if hasattr(r,'__len__') else [r]*len(P); u=None
    for i,p in enumerate(P):
        d=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d); 
        if u is None: u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0])
        u=u-d*np.dot(u,d); u/=np.linalg.norm(u); v=np.cross(d,u)
        for k in range(n): a=2*pi*k/n; V.append(p+(u*cos(a)+v*sin(a))*R[i])
    for i in range(len(P)-1):
        for k in range(n): a,b=i*n+k,i*n+(k+1)%n; F.append([a,b,b+n,a+n])
    if kon: F.append(list(range(n))[::-1]); F.append([(len(P)-1)*n+k for k in range(n)])
    dodaj(V,F,mat,None,50,kolor)
def wyciag(P,y0,y1,mat,b=.01,seg=1,gora=True,dol=False,kolor=None): # wielokąt (x,z) w górę
    bm=bmesh.new(); A=[bm.verts.new((x,y0,z)) for x,z in P]; B=[bm.verts.new((x,y1,z)) for x,z in P]; n=len(P)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],B[(i+1)%n],B[i]])
    bm.faces.new(B); bm.faces.new(A[::-1]); sciany(bm); fazuj(bm,b,seg,35); 
    if not dol:
        bm.normal_update(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.y<-.95],context='FACES')
    z_bm(bm,mat,50,kolor)
# miękka poduszka: sześcian z siatką, zaokrąglony i lekko napompowany
def poducha(x0,x1,y0,y1,z0,z1,mat,r=.06,pomp=.02,n=4,mac=None,kolor=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); d=min(x1-x0,y1-y0,z1-z0)
    for v in bm.verts:
        g=v.co.y>0; k=.94 if g else 1.0; v.co=((x0+x1)/2+v.co.x*(x1-x0)*k,(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)*k)
    bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(r*.85,d*.36),segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    if mac:
        for v in bm.verts: v.co=mac(v.co)
    sciany(bm); z_bm(bm,mat,50,kolor)

MEBLE={}
def mebel(f): MEBLE[f.__name__]=f; return f
def czesci(f):
    CZ.clear(); f(); return list(CZ)
def _rzut(v,nn,mat):
    k=int(np.argmax(np.abs(nn))); s=SK.get(mat,1); return [(v[2]/s,v[1]/s),(v[0]/s,v[2]/s),(v[0]/s,v[1]/s)][k]
def siatka(cz,nazwa,dx=0,dz=0):  # części -> obiekt Blendera (hotel x,y,z -> x,z,y)
    V=[];F=[];FM=[];UV=[];off=0
    for P,Fs,mat,uv,kat,kol in cz:
        P=np.asarray(P)
        for i,f in enumerate(Fs):
            q=P[f]; n=sum((np.cross(q[a],q[(a+1)%len(f)]) for a in range(len(f))),np.zeros(3)); l=np.linalg.norm(n)
            if l<1e-10: continue
            if kol is not None and mat in('kolory','lisc','metal'): u=[((kol%8+.5)/8,1-(kol//8+.5)/8)]*len(f)
            elif mat in('kolory','metal'): c=3 if mat=='kolory' else 22; u=[((c%8+.5)/8,1-(c//8+.5)/8)]*len(f)
            elif uv is not None: u=list(uv[i])
            else: u=[_rzut(P[v],n/l,mat) for v in f]
            F.append([off+v for v in f][::-1]); UV+=u[::-1]; FM.append(MAT.index(mat))
        V+=[(p[0]+dx,p[2]+dz,p[1]) for p in P]; off+=len(P)
    me=bpy.data.meshes.new(nazwa); me.from_pydata(V,[],F)
    for m in MAT:
        M=bpy.data.materials.get(m)
        if not M:
            M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.8; p=KAT+'t/'+m+'.png'; p=p if _os.path.exists(p) else KAT+'t/kolory.png'
            if m=='swiatlo': b.inputs['Base Color'].default_value=(1,.86,.62,1); b.inputs['Emission Color'].default_value=(1,.82,.55,1); b.inputs['Emission Strength'].default_value=1
            elif m!='szklo': t=M.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(p); M.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
            else: b.inputs['Base Color'].default_value=(.45,.6,.62,1)
        me.materials.append(M)
    me.polygons.foreach_set('material_index',FM); l=me.uv_layers.new(name='uv'); l.data.foreach_set('uv',np.array(UV,float).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update()
    try: me.set_sharp_from_angle(angle=math.radians(38))
    except Exception: pass
    o=bpy.data.objects.new(nazwa,me); bpy.context.scene.collection.objects.link(o); return o
def arkusz(plik,kol=6,wys=230):
    from mathutils import Vector
    S=bpy.context.scene; poz=0; opis={}; nz=[a for a in sys.argv[1:] if a in MEBLE] or list(MEBLE); x=z=0; mz=0; ob=[]; rz=[[]]
    for n in nz:
        c=czesci(MEBLE[n]); P=np.concatenate([np.asarray(q[0]) for q in c]); a,b=P.min(0),P.max(0); w=b-a; tr=sum(len(f)-2 for q in c for f in q[1]); opis[n]={'w':round(float(w[0]),2),'h':round(float(b[1]),2),'d':round(float(w[2]),2),'tr':tr,'od':round(float(a[1]),3)}
        if x+w[0]>7.5: x=0; z-=mz+.9; mz=0
        o=siatka(c,n,x-a[0],z); x+=w[0]+.5; mz=max(mz,w[2]); 
    json.dump(opis,open(KAT+'meble/'+plik+'.json','w'),indent=0); print(json.dumps(opis))
    bpy.ops.mesh.primitive_plane_add(size=60); g=bpy.context.object; M=bpy.data.materials.new('p'); M.use_nodes=True; M.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.23,.24,.24,1); g.data.materials.append(M)
    S.render.engine='CYCLES'; S.cycles.samples=12; S.cycles.use_denoising=True; S.render.threads_mode='FIXED'; S.render.threads=2; W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1); W.node_tree.nodes['Background'].inputs[1].default_value=.55; S.view_settings.view_transform='Standard'
    s=bpy.data.lights.new('s','SUN'); s.energy=2.6; s.angle=.15; s.color=(1,.9,.75); so=bpy.data.objects.new('s',s); so.rotation_euler=(.75,-.45,0); S.collection.objects.link(so)
    gl=-z+mz+1.2; c=bpy.data.cameras.new('c'); c.type='ORTHO'; S.render.resolution_x=1400; S.render.resolution_y=int(1400*min(1.6,(gl*.62+1.9)/8.6)); c.ortho_scale=8.6*max(1,S.render.resolution_y/1400); k=bpy.data.objects.new('c',c); cx,cy=3.75,(z-mz/2)/2+.2; k.location=(cx-6,cy-22,16+.5); k.rotation_euler=(Vector((cx,cy,.45))-k.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(k); S.camera=k; S.render.filepath=KAT+'meble/'+plik+'.png'; bpy.ops.render.render(write_still=True)
