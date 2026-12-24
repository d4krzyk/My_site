# Balustrady obu klatek: słupki co trzy stopnie, pochwyt i dwie poprzeczki; jedna siatka na klatkę, kopie na piętrach (uruchamia czesci.py)
def drazek(B_,p,q,w,h):
    """pręt od p do q (x,z,y środka spodu); pionowe końce"""
    d=(q[0]-p[0],q[1]-p[1]); l=math.hypot(*d); n=(-d[1]/l*w/2,d[0]/l*w/2); V=[(c[0]+s*n[0],c[1]+s*n[1],c[2]+y) for c in(p,q) for s,y in((-1,0),(1,0),(1,h),(-1,h))]; F=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    v=sum(np.dot(V[f[0]],np.cross(V[f[i]],V[f[i+1]])) for f in F for i in(1,2)); B_.dodaj([(a,b,c) for a,b,c in V],F if v>0 else [f[::-1] for f in F],PT)
PT='porecz|detale-stal'; POZ=((.86,.05,.045),(.48,.025,.025),(.12,.025,.025))
def slupek(B_,x,z,y,h): B_.pud(x-.02,x+.02,y-.01,y+h,z-.02,z+.02,PT)
def laczniki(B_,P,y,dy=0):
    for i,(h,w,g_) in enumerate(POZ):
        for a,b_ in zip(P,P[1:]): drazek(B_,(*a,y+h+dy),(*b_,y+h+dy),w,g_)
def biegp(B_,x,zs,zl,ys):
    n=SCHODY['ile']; r=H/2/n; t=(zl-zs)/(n-1); W=lambda z:ys+r+(z-zs)/t*r; s=1 if zl>zs else -1
    for i in(0,3,6,9): z=zs+(i+.5)*t; slupek(B_,x,z,ys+(i+1)*r,W(z)-ys-(i+1)*r+.88)
    for h,w,g_ in POZ: drazek(B_,(x,zs-s*.04,W(zs-s*.04)+h),(x,zl+s*.04,W(zl+s*.04)+h),w,g_)
for naz,(x0,x1,z0,z1),zl,gora in(('glowna',SCHODY['biegi'],R(SCHODY['biegi'][3]-SCHODY['spocznik']),D),('tylna',WIEZA['biegi'],39.0,D)):
    m_=(x0+x1)/2; c1,c2=m_-SCHODY['dusza']/2-.06,m_+SCHODY['dusza']/2+.06; r=H/2/SCHODY['ile']; B_=Bryly(); biegp(B_,c1,z0,zl,0); biegp(B_,c2,zl,z0,H/2)
    for z,y in((z0-.04,0),(zl+.04,H/2)):
        for x in(c1,c2): slupek(B_,x,z,y,.88+r+.03)
        laczniki(B_,[(c1,z),(c2,z)],y,r)
    me=suma(B_,'porecz'); q=bmesh.new(); q.from_mesh(me); bmesh.ops.remove_doubles(q,verts=q.verts[:],dist=2e-4); bmesh.ops.dissolve_limit(q,angle_limit=.001,verts=q.verts[:],edges=q.edges[:]); q.to_mesh(me); q.free(); me.materials.clear(); me.materials.append(mat(PT)); me.polygons.foreach_set('material_index',[0]*len(me.polygons)); me.name='porecz-'+naz; uvki(me); me.shade_flat()
    for p in range(-1,34): o=bpy.data.objects.new('porecz-%s-%s'%(naz,'m1' if p<0 else '%02d'%p),me); o.location.z=Y(p); o['pietro']=p; KO['porecze'].objects.link(o); CZ.append(o)
    B_=Bryly(); zk=28.64 if naz=='glowna' else z0-.04; P=[(x0-.02,zk),(c1,zk)]+([(c1,z0-.04)] if zk>z0 else [])+[(c2,z0-.04)]     # góra klatki: barierka nad otworem biegu w dół
    for x,z in P[1:]+[(x0+.55,zk)]: slupek(B_,x,z,gora,1.06)
    laczniki(B_,P,gora,r); me=suma(B_,'porecz-gora-'+naz); me.materials.clear(); me.materials.append(mat(PT)); me.polygons.foreach_set('material_index',[0]*len(me.polygons)); uvki(me); me.shade_flat(); o=dodaj(me,'porecz-gora-'+naz,'porecze'); o['pietro']=34
g('poręcze',tr(bpy.data.objects['porecz-glowna-05'].data),tr(bpy.data.objects['porecz-tylna-05'].data))
