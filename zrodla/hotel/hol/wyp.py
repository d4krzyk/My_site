# wypiek światła i eksport: v/bin/python wyp.py [bez] (bez = sama geometria)
import bpy, numpy as np, json, sys, time, math
KAT='/tmp/claude-0/s/111232509825/scratchpad/bl/wnetrza/'; T0=time.time(); BEZ='bez' in sys.argv; PR=int(next((a[1:] for a in sys.argv if a[0]=='p' and a[1:].isdigit()),96)); ROZ=1536
bpy.ops.wm.open_mainfile(filepath=KAT+'hol0.blend'); ob=bpy.data.objects['hol']; me=ob.data; S=bpy.context.scene
N=np.load(KAT+'norm.npz')['n']; N=N[:,[0,2,1]]  # hotel -> blender
# kolejność wierzchołków ma zgadzać się z normalną
fn=np.zeros(len(me.polygons)*3); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); st=np.array([p.loop_start for p in me.polygons])
zle=(fn*N[st]).sum(1)<0; print('odwrócone ściany',zle.sum(),'z',len(zle))
bpy.context.view_layer.objects.active=ob; ob.select_set(True)
N=-N if zle.mean()>.5 else N   # przejście hotel->blender odwraca skrętność wszystkiego
me.normals_split_custom_set([tuple(v) for v in N])
lm=me.uv_layers.new(name='lm'); me.uv_layers.active=lm; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0016,rotate=True); bpy.ops.object.mode_set(mode='OBJECT'); print('uv',round(time.time()-T0,1))
if not BEZ:
    S.render.engine='CYCLES'; S.cycles.samples=PR; S.cycles.use_denoising=False; S.cycles.max_bounces=5; S.cycles.diffuse_bounces=4; S.render.threads_mode='FIXED'; S.render.threads=3
    sys.path.insert(0,KAT); import swiatlo; swiatlo.daj(S,KAT+'lampy.json')
    # zasłony tylko do wypieku (nie trafiają do gry): zamykają od zewnątrz tylny korytarz, przez jego styki wpadało słońce
    zaslony=[[(-.3,3.346,22.62),(18.2,3.346,22.62),(18.2,3.346,30.2),(-.3,3.346,30.2)],[(-.3,-.2,22.3),(-.3,-.2,30.2),(-.3,3.346,30.2),(-.3,3.346,22.3)],[(-.3,-.2,30.2),(18.2,-.2,30.2),(18.2,3.346,30.2),(-.3,3.346,30.2)],[(18.2,-.2,12.8),(18.2,-.2,30.2),(18.2,3.346,30.2),(18.2,3.346,12.8)],[(-.3,-.2,22.3),(6.9,-.2,22.3),(6.9,3.346,22.3),(-.3,3.346,22.3)],[(-.3,-.12,22),(18.2,-.12,22),(18.2,-.12,30.2),(-.3,-.12,30.2)]]
    zm=bpy.data.meshes.new('zaslony'); zm.from_pydata([(x-12.5,z,y) for q in zaslony for x,y,z in q],[],[[4*i+k for k in range(4)] for i in range(len(zaslony))]); zo=bpy.data.objects.new('zaslony',zm); S.collection.objects.link(zo); zo.select_set(False)
    im=bpy.data.images.new('lm',ROZ,ROZ,float_buffer=True)
    for m in me.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n; n.select=True
    S.render.bake.use_pass_direct=S.render.bake.use_pass_indirect=True; S.render.bake.use_pass_color=False; S.render.bake.margin=3; bpy.ops.object.bake(type='DIFFUSE'); print('wypiek',round(time.time()-T0,1))
    A=np.array(im.pixels[:],dtype='f4').reshape(ROZ,ROZ,4)[...,:3]; np.save(KAT+'lm.npy',A); print('jasność',np.percentile(A.mean(2)[A.mean(2)>0],[5,25,50,75,95,99]).round(3))
# trójkąty; wierzchołki łączone, gdy wszystko się zgadza
me.calc_loop_triangles(); nl=len(me.loops); L=np.zeros(nl,int); me.loops.foreach_get('vertex_index',L); C=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',C); C=C.reshape(-1,3)[L]
def uv(n): a=np.zeros(nl*2); me.uv_layers[n].data.foreach_get('uv',a); return a.reshape(-1,2)
P=np.stack([C[:,0],C[:,2],-C[:,1]],1); Nn=np.stack([N[:,0],N[:,2],-N[:,1]],1); U=uv('uv'); M=uv('lm')
K=np.concatenate([np.round(P*1000),np.round(Nn*127),np.round(U*4096),np.round(np.clip(M,0,1)*65535)],1).astype(np.int64); Q,idx,inv=np.unique(K,axis=0,return_index=True,return_inverse=True); inv=inv.ravel()
T=np.zeros(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',T); T=T.reshape(-1,3); mt=np.zeros(len(T),int); me.loop_triangles.foreach_get('material_index',mt)
pf=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); z=(pf*Nn[T].sum(1)).sum(1)<0; T[z]=T[z][:,::-1]; print('odwrócone trójkąty',z.sum())
o=np.argsort(mt,kind='stable'); T=inv[T[o]]; mt=mt[o]; n=len(Q); gr=[]; 
for i,m in enumerate(me.materials):
    w=np.where(mt==i)[0]
    if len(w): gr.append({'m':m.name,'s':int(w[0]*3),'c':int(len(w)*3)})
b=np.zeros((n,4),'<i2'); b[:,:3]=Q[:,:3]; nb=np.zeros((n,4),'i1'); nb[:,:3]=np.clip(Q[:,3:6],-127,127)
d=b.tobytes()+nb.tobytes()+(Q[:,6:8]/4096).astype('<f4').tobytes()+Q[:,8:10].astype('<u2').tobytes()+T.astype('<u4').tobytes(); open(KAT+'www/hol.bin','wb').write(d); json.dump({'n':n,'i':int(T.size),'gr':gr,'lampy':[[round(x-12.5,2),round(y,2),round(-z,2),r,e] for x,y,z,r,e in json.load(open(KAT+'lampy.json'))['lampy']]},open(KAT+'www/hol.json','w')); print('wierzch.',n,'trójk.',T.size//3,'KB',len(d)//1024,round(time.time()-T0,1))
if not BEZ:
    from scipy.ndimage import gaussian_filter as G, median_filter
    A=np.load(KAT+'lm.npy'); pus=A.sum(2)<=0; B=np.stack([median_filter(A[...,k],3) for k in range(3)],2); B[pus]=A[pus]; w=(~pus).astype('f4'); B=np.stack([G(B[...,k]*w,.7)/np.maximum(G(w,.7),1e-4) for k in range(3)],2)
    from PIL import Image; Image.fromarray((np.sqrt(np.clip(B/4,0,1))*255+.5).astype('uint8')[::-1]).save(KAT+'www/lm.png')
