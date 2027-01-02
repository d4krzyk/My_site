# UPADEK: bryły spadają w Blenderze (Bullet); python spad.py G|R|S -> wy-X.pkl (miejsce i obrót każdej bryły)
import bpy,pickle,sys,math,time
from mathutils import Vector,Quaternion,Euler
X=sys.argv[1]; D=pickle.load(open('sym_we.pkl','rb')); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
bpy.ops.rigidbody.world_add(); W=sc.rigidbody_world; col=bpy.data.collections.new('RB'); W.collection=col; W.substeps_per_frame=40; W.solver_iterations=18; sc.render.fps=25; KON=dict(G=230,R=370,S=210)[X]; W.point_cache.frame_end=KON; sc.frame_end=KON
b=lambda p:Vector((p[0]-12.5,p[2],p[1]))
def obj(n,V,F):
    m=bpy.data.meshes.new(n); m.from_pydata(V,[],F); m.update(); o=bpy.data.objects.new(n,m); sc.collection.objects.link(o); col.objects.link(o); return o
def staly(n,V,F,tar=.85):
    o=obj(n,V,F); r=o.rigid_body; r.type='PASSIVE'; r.collision_shape='MESH'; r.friction=tar; r.restitution=.05; r.use_margin=True; r.collision_margin=.005
def pudlo(x0,x1,y0,y1,z0,z1):
    V=[b((x,y,z)) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; o=obj('p',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); r=o.rigid_body; r.type='PASSIVE'; r.collision_shape='BOX'; r.friction=.8; r.restitution=.05; r.use_margin=True; r.collision_margin=.0
    o.data.transform(__import__('mathutils').Matrix.Translation(-b(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)))); o.location=b(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
for s,i,A,F in D['STAT']:
    if s==X: staly('s%d'%i,[b(a) for a in A],F)
pudlo(-70,90,-3,-.6,-70,70)
pudlo(7.8,17.2,3.15,4.55,-3.9,0)
if X=='G': pudlo(0,9,-.6,33,0,33.6); pudlo(9,25.2,-.6,33,18.5,33.6); pudlo(9,25.2,-.6,3.33,0,18.5); pudlo(.45,24.75,36.1,120,.35,33.6); pudlo(-.9,26.1,66,68.4,-1.2,0)
if X=='R': pudlo(.45,24.75,-.6,64.5,.35,33.6); pudlo(0,25.2,76,89.5,.6,33.6); pudlo(0,25.2,89,122,22.7,33.6); pudlo(-4.6,0,-.6,130,22.6,29.8); pudlo(7.8,17.2,76.75,97.5,-3.3,.2); pudlo(7.8,10.6,66,76,-3.3,0); pudlo(-.9,4,66,68.4,-1.2,0); pudlo(-.9,0,66,68.4,-1.2,4); pudlo(-.9,0,66,68.4,9.8,22.6); pudlo(18,20,66,68.4,-1.2,0)
if X=='S': pudlo(.45,24.75,-.6,122,.35,33.6); pudlo(-4.6,0,-.6,128,26.65,29.8); pudlo(-.9,0,66,68.4,0,22.9); pudlo(-3.9,0,-1.6,-.1,23.3,26.6)
L=[]
for i,d in enumerate(D['DYN']):
    if d['sim']!=X: continue
    o=obj('d%d'%i,[Vector((a[0],a[2],a[1])) for a in d['A']],[]); q=Quaternion((0,0,1),0)
    bm=__import__('bmesh').new(); [bm.verts.new((a[0],a[2],a[1])) for a in d['A']]; __import__('bmesh').ops.convex_hull(bm,input=bm.verts[:]); bm.to_mesh(o.data); bm.free()
    c=b(d['c']); v=Vector((d['v'][0],d['v'][2],d['v'][1])); q0=Quaternion((0,0,1),-math.radians(d['ob'])); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q0
    r=o.rigid_body; r.type='ACTIVE'; r.collision_shape='CONVEX_HULL'; r.mass=d['m']; r.friction=.82; r.restitution=.06; r.linear_damping=.06; r.angular_damping=.12; r.use_margin=True; r.collision_margin=.005; r.use_deactivation=True; r.deactivate_linear_velocity=.25; r.deactivate_angular_velocity=.35
    o.location=c
    L.append((i,o))
def sila(x,y,z,F,f0=1,f1=5,zas=9,pot=1.):   # krótki podmuch: gaz, para albo ciężar napierający od środka
    bpy.ops.object.effector_add(type='FORCE',location=b((x,y,z))); o=bpy.context.object; e=o.field; e.falloff_power=pot; e.use_max_distance=True; e.distance_max=zas; e.noise=0; e.flow=0
    for f,v in((f0,F),(f1,F),(f1+1,0)): e.strength=v; e.keyframe_insert('strength',frame=f)
if X=='G': sila(22.4,8.9,3.9,2.0e5,1,4); sila(19.8,45,2.2,2.2e4,1,6,4.5); sila(22.6,41.4,7.2,2.2e4,1,6,4.5); sila(19,20,9,2.5e4,1,10,11)
if X=='S':
    for y in range(6,92,8): sila(-1.8,y,25.2,.9e5*(1-y/130),1,4,8)
    sila(23,63,25.6,2.2e4,1,6,4.5)
if X=='R': sila(9,112,9,3.2e4,1,12,16); sila(2.4,38,8,2.2e4,1,6,4.5); sila(2.4,52.2,15.6,2.2e4,1,6,4.5); sila(5.4,55.7,2.3,2.2e4,1,6,4.5); sila(13,71,1.5,2.5e4,1,8,7)
print(X,len(L),'brył',flush=True); t=time.time(); dg=bpy.context.evaluated_depsgraph_get(); P0=None
def stan(): return {i:(list(o.evaluated_get(dg).matrix_world.translation),list(o.evaluated_get(dg).matrix_world.to_quaternion())) for i,o in L}
K={}
for f in range(1,KON+1):
    sc.frame_set(f)
    if f in(1,10,25,50,75) or f%50==0 or f>KON-2: K[f]=stan(); pickle.dump(K,open(f'wy-{X}.pkl','wb')); print(X,f,round(time.time()-t),'ruch',round(max((Vector(K[f][i][0])-Vector(P0[i][0])).length for i in K[f]),2) if P0 else '',flush=True); P0=K[f]
