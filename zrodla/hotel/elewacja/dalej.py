# Wersja daleka: ta sama siatka co ../../hotel (skorupa-daleka), tekstura wypieczona z gotowej wersji bliskiej (sama barwa, bez światła) -> t/daleka.png, t/daleka-swiatlo.png, hotel-daleka.glb
import bpy,bmesh,os,sys,math,numpy as np
K_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,K_); os.chdir(K_); import eksport
from mathutils import Vector
from PIL import Image
bpy.ops.wm.open_mainfile(filepath=K_+'elewacja.blend'); S=bpy.context.scene
for i in bpy.data.images:      # wybrany zestaw tekstur
    if i.filepath and os.path.basename(i.filepath).endswith('.png'): i.filepath=eksport.PNG(os.path.basename(i.filepath)[:-4]); i.reload()
W,H=2048,1024
# farba stref (kanał alfa koloru wierzchołków) wchodzi w wypiek dalekiej; w wersji bliskiej robi to gra z barwy.json
import json as _j; _B=_j.load(open('barwy.json')); _p=_B['palety'].get({'biala':'akcenty'}.get(os.environ.get('ZESTAW','biala'),os.environ.get('ZESTAW','biala')))
if _p:
    for o in bpy.data.objects:
        if o.type!='MESH' or 'ton' not in o.data.color_attributes: continue
        a=o.data.color_attributes['ton']; C=np.zeros(len(o.data.loops)*4); a.data.foreach_get('color',C); C=C.reshape(-1,4); k=np.round((1-C[:,3])*10).astype(int).clip(0,5); C[:,:3]*=(np.array([q or _B['biel'] for q in _p],float)/_B['biel'])[k]**2.2; a.data.foreach_set('color',C.ravel())
o=bpy.data.objects['skorupa-daleka']; [k.objects.unlink(o) for k in list(o.users_collection)]; bpy.data.collections['elewacja-gotowa'].objects.link(o); m=o.data; b=bmesh.new(); b.from_mesh(m)
import json; sys.path.insert(0,K_+'../../hotel/'); import dane as DN      # żebra na froncie wysunięcia: w wersji dalekiej konstruktora ich nie było, a rysują tę ścianę z daleka
for x in json.load(open(K_+'../../hotel/plan.json'))['ZX']:
    s=DN.WYS['zebro']; y0,y1=DN.f(x)+6.6,DN.f(x+s)+6.6; g=DN.D-1.75
    if g-y0<.7: continue
    V=[[b.verts.new((u-12.5,z,v)) for u,v in ((x,y0),(x+s,y1),(x+s,g),(x,g))] for z in (7.25,8.42)]; Q=[V[0]]+[[V[0][i],V[1][i],V[1][(i+1)%4],V[0][(i+1)%4]] for i in (0,1,3)]; c=Vector((x+s/2-12.5,7.84,(y0+g)/2))
    for q in Q: f=b.faces.new(q); f.normal_update(); (f.normal.dot(f.calc_center_median()-c)<0) and f.normal_flip(); f.smooth=False
bmesh.ops.delete(b,geom=[f for f in b.faces if max(v.co.z for v in f.verts)<-.55 or f.normal.z<-.9 and f.calc_center_median().z<-.5],context='FACES')
L=b.loops.layers.uv.verify(); UP=Vector((0,0,1)); wid=set(); gr=[]
for f in b.faces:
    if f in wid: continue
    G=[f]; wid.add(f)
    for q in G:
        for e in q.edges:
            for r in e.link_faces:
                if r not in wid and r.normal.angle(q.normal,9)<.01: wid.add(r); G.append(r)
    gr.append(G)
isl=[]
for G in gr:
    n=max(G,key=lambda f:f.calc_area()).normal; t=Vector((1,0,0)) if abs(n.z)>.999 else UP.cross(n).normalized(); g=n.cross(t).normalized(); P=[(l,l.vert.co.dot(t),l.vert.co.dot(g)) for f in G for l in f.loops]; x0,y0=min(p[1] for p in P),min(p[2] for p in P); w,h=max(p[1] for p in P)-x0,max(p[2] for p in P)-y0; isl.append((w,h,x0,y0,P))
def pak(d,zapis=False):     # układ pól: linia horyzontu, długie paski poziomo; d = piksele na metr
    SKY=np.zeros(W//2,int); O=2
    for w,h,x0,y0,P in sorted(isl,key=lambda q:(-min(q[0],q[1]),-max(q[0],q[1]))):
        ob=h>w; a,c=(h,w) if ob else (w,h); pw,ph=int(math.ceil(a*d))+2*O+1,int(math.ceil(c*d))+2*O+1; w2=(pw+1)//2
        if w2>W//2: return False
        M=np.lib.stride_tricks.sliding_window_view(SKY,w2).max(1); i=int(M.argmin()); y=int(M[i])
        if y+ph>H: return False
        SKY[i:i+w2]=y+ph
        if zapis:
            for l,u,v in P: U,V=((v-y0),(w-(u-x0))) if ob else (u-x0,v-y0); l[L].uv=((i*2+O+.5+U*d)/W,1-(y+O+.5+(c-V)*d)/H)
    return True
lo,hi=2.,12.
for _ in range(18):
    q=(lo+hi)/2; lo,hi=(q,hi) if pak(q) else (lo,q)
pak(lo,True); print('gęstość dalekiej px/m',round(lo,2),'pól',len(isl)); b.to_mesh(m); b.free()
a=m.color_attributes.get('ton') or m.color_attributes.new('ton','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.ones(len(m.loops)*4))
M=bpy.data.materials.new('h_daleka'); M.use_nodes=True; m.materials.clear(); m.materials.append(M); m.polygons.foreach_set('material_index',[0]*len(m.polygons)); N=M.node_tree
S.render.engine='CYCLES'; S.cycles.samples=24; S.render.threads_mode='FIXED'; S.render.threads=3; S.cycles.use_denoising=False; B=S.render.bake; B.use_selected_to_active=True; B.cage_extrusion=.6; B.max_ray_distance=3.2; B.margin=6; B.use_pass_direct=B.use_pass_indirect=False; B.use_pass_color=True
o.hide_render=False; o.hide_set(False)
for q in bpy.data.objects: q.select_set(q.type=='MESH' and q is not o)
o.select_set(True); bpy.context.view_layer.objects.active=o; o.name='daleka-gotowa'
for typ,naz in (('DIFFUSE','daleka'),('EMIT','daleka-swiatlo')):
    im=bpy.data.images.new(naz,W,H,float_buffer=False); im.colorspace_settings.name='sRGB'; t=N.nodes.new('ShaderNodeTexImage'); t.image=im; N.nodes.active=t; bpy.ops.object.bake(type=typ); im.filepath_raw=eksport.PNG(naz); im.file_format='PNG'; im.save(); N.nodes.remove(t)
A=np.asarray(Image.open(eksport.PNG('daleka')).convert('RGB'),float); u=np.zeros(len(m.loops)*2); print('średnia barwa',A[A.sum(-1)>0].mean(0).round(),'puste (czarne) piksele',(A.sum(-1)<6).mean().round(3))
from scipy.ndimage import binary_dilation as BD; A[BD(A.sum(-1)<6,iterations=2)]=[205,199,183]; Image.fromarray(A.astype('uint8')).save(eksport.PNG('daleka')); E=Image.open(eksport.PNG('daleka-swiatlo')).convert('RGB').resize((W//2,H//2),Image.BOX); E.save(eksport.PNG('daleka-swiatlo'))
N.nodes.clear(); N.nodes.new('ShaderNodeOutputMaterial'); p=N.nodes.new('ShaderNodeBsdfPrincipled'); p.name='Principled BSDF'; N.links.new(p.outputs[0],N.nodes[0].inputs[0]); bpy.data.images.remove(bpy.data.images['daleka']); bpy.data.images.remove(bpy.data.images['daleka-swiatlo']); eksport.materialy({'daleka':M},K_)
bpy.ops.wm.save_as_mainfile(filepath=K_+'elewacja-%s.blend'%os.environ.get('ZESTAW','biala'),compress=True); eksport.glb(K_+'hotel-daleka.glb',[o])
