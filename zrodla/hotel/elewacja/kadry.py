# Rendery: ../../v/bin/python kadry.py nazwa[,nazwa] [próbki] [skala]  -> rob/k-<nazwa>.png ; światło z ../wejscie/hotel.py
import bpy,sys,math,os
K_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,K_); os.chdir(K_)
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=K_+'elewacja-%s.blend'%os.environ.get('ZESTAW','krem')); S=bpy.context.scene; NP=int(sys.argv[2]) if len(sys.argv)>2 else 16; SK=float(sys.argv[3]) if len(sys.argv)>3 else 1
KADR={ # oko, cel, kąt, w, h, słońce
 'fl':((-75,30,-110),(14,64,14),60,760,1100,'f'),'fp':((112,40,-95),(20,64,14),60,760,1100,'f'),'tp':((105,45,118),(22,64,16),60,760,1100,'t'),'tl':((-75,40,118),(12,64,18),60,760,1100,'t'),
 'laka':((-7,1.6,-37),(13.2,17,0),58,1280,800,'f'),'prawy':((52,14,8),(25.2,20,20),50,1280,800,'p'),'wykusz':((27,71.5,-18),(12.2,76.8,-1),50,1280,800,'f'),'wykbok':((-20,52,2),(0,55,14),52,1000,760,'l'),
 'spod':((62,60,-22),(35,103,18),50,1000,1000,'p'),'spod2':((38,70,20),(36,103,21),66,1000,800,'p'),'tyl':((34,4,60),(18,6,36),50,1000,760,'t'),'tylk':((8,2,52),(6,5,34),55,1000,760,'t'),'dach':((-16,150,-20),(24,120,18),50,1300,820,'f'),'dachz':((6,124.1,2.5),(30,123,20),70,1200,760,'f'),
 'daleko':((-22,2,-157),(18,62,10),46,900,1000,'f'),'szyb':((-22,124,8),(0,116,26),50,1000,760,'l'),'szybd':((-22,3,12),(-2,6,26),55,1000,760,'l'),'naroz':((-5,1.7,-5),(1,2.6,1.5),55,1000,760,'f'),'loggia':((36,30,14),(25.2,31.5,17.9),42,1000,760,'p'),'lewy':((-46,60,-26),(0,66,14),56,1280,800,'l'),'rog':((-3,3.5,38),(1.5,4,33.6),60,1000,760,'t'),'bas':((36,124.5,20),(40,122.2,14),70,1000,760,'f'),'bas2':((16,124.5,14),(22,122.2,8),70,1000,760,'f'),'szybz':((-9,1,34),(-3,0,29),60,1000,760,'t'),'gorar':((-4,123.5,-6),(1,121.8,1),50,1000,760,'f'),'gora':((-14,112,-34),(14,112,0),50,1000,760,'f'),'pas':((-14,62,-14),(4,67,2),50,1000,760,'f')}
SL=dict(f=(.55,.62,-.72),t=(-.5,-.75,-.72),p=(-.7,.45,-.72),l=(.8,.35,-.72))
bpy.ops.mesh.primitive_plane_add(size=1600,location=(0,0,-.6)); g=bpy.context.object; M=bpy.data.materials.new('g'); M.use_nodes=True; q=M.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(.15,.17,.085,1); q.inputs['Specular IOR Level'].default_value=0; g.data.materials.append(M)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; N=W.node_tree; bg=N.nodes['Background']; t=N.nodes.new('ShaderNodeTexCoord'); s=N.nodes.new('ShaderNodeSeparateXYZ'); r=N.nodes.new('ShaderNodeValToRGB'); N.links.new(t.outputs['Generated'],s.inputs[0]); N.links.new(s.outputs[2],r.inputs[0]); N.links.new(r.outputs[0],bg.inputs[0]); r.color_ramp.elements[0].color=(.84,.84,.80,1); r.color_ramp.elements[1].color=(.66,.76,.84,1); r.color_ramp.elements[1].position=.8; bg.inputs[1].default_value=.95
q=bpy.data.lights.new('s','SUN'); q.energy=2.4; q.angle=.3; q.color=(1,.94,.85); so=bpy.data.objects.new('s',q); S.collection.objects.link(so); cd=bpy.data.cameras.new('c'); cd.clip_end=2000; co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co
S.render.engine='CYCLES'; S.cycles.samples=NP; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.cycles.transparent_max_bounces=8; S.render.threads_mode='FIXED'; S.render.threads=3; S.view_settings.view_transform='Standard'; S.view_settings.exposure=-.30; S.render.use_persistent_data=True
for k in sys.argv[1].split(','):
    dal=k.endswith('+'); e,c,fov,w,h,sl=KADR[k.rstrip('+')]; cd.angle=math.radians(fov); co.location=(e[0]-12.5,e[2],e[1]); co.rotation_euler=(Vector((c[0]-12.5,c[2],c[1]))-co.location).to_track_quat('-Z','Y').to_euler(); so.rotation_euler=Vector(SL[sl]).to_track_quat('-Z','Y').to_euler()
    for o in bpy.data.objects:
        if o.type=='MESH' and o is not g: o.hide_render=(o.name.startswith('daleka') or o.name=='skorupa-daleka')!=dal
    S.render.resolution_x,S.render.resolution_y=int(w*SK),int(h*SK); S.render.filepath=K_+'rob/k-%s.png'%k.replace('+','-dal'); bpy.ops.render.render(write_still=True)
