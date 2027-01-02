# Rendery bryły: ../v/bin/python widok.py nazwa [nazwa...]  -> rob/w-<nazwa>.png ; neutralny beton, przyciemnione zagłębienia, przekrój = ciemna ścianka od środka
import bpy,sys,math,os
K_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,K_)
from mathutils import Vector
from dane import *
bpy.ops.wm.open_mainfile(filepath=K_+'hotel.blend'); S=bpy.context.scene
SZK=[]
def M(n,c,r=.9,cien=True,em=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); d=t.nodes.new('ShaderNodeBsdfDiffuse')
    if cien:
        a=t.nodes.new('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value=1.2; a.samples=6; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=[v*.42 for v in c[:3]]+[1]; x.inputs[7].default_value=(*c,1); t.links.new(a.outputs['AO'],x.inputs[0]); t.links.new(x.outputs[2],d.inputs[0])
    else: d.inputs[0].default_value=(*c,1)
    g=t.nodes.new('ShaderNodeNewGeometry'); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.035,.03,.035,1); mx=t.nodes.new('ShaderNodeMixShader'); szk=t.nodes.new('ShaderNodeEmission'); vm=t.nodes.new('ShaderNodeVectorMath'); vm.operation='DOT_PRODUCT'; vm.inputs[1].default_value=(.35,.55,.76); ma=t.nodes.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=.28; ma.inputs[2].default_value=.78; t.links.new(g.outputs['Normal'],vm.inputs[0]); t.links.new(vm.outputs['Value'],ma.inputs[0]); t.links.new(ma.outputs[0],szk.inputs[1])
    if cien: t.links.new(x.outputs[2],szk.inputs[0])
    else: szk.inputs[0].default_value=(*c,1)
    SZK.append((t,mx,d,szk)); t.links.new(g.outputs['Backfacing'],mx.inputs[0]); t.links.new(d.outputs[0],mx.inputs[1]); t.links.new(e.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0]); return m
be=M('be',(.62,.6,.56)); sz=M('sz',(.10,.14,.17),cien=False); st=M('st',(.16,.17,.18),cien=False); wo=M('wo',(.12,.38,.42),cien=False); dr=M('dr',(.42,.24,.14),cien=False); fu=M('fu',(.2,.22,.24),cien=False); po=M('po',(.52,.42,.33)); ka=M('ka',(.60,.50,.37))
for m in bpy.data.meshes:
    for i,q in enumerate(m.materials):
        n=q.name; m.materials[i]=sz if n.startswith('szyba') else wo if n.startswith('woda') else dr if n.startswith('skrz') else fu if n.startswith(('futr','rama','slupek|','prog')) else st if n.startswith(('prow','kab','drab','kratka')) else ka if 'kamien' in n else po if n.startswith('podloga') else be
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,.9,1); W.node_tree.nodes['Background'].inputs[1].default_value=.75
L=bpy.data.lights.new('s','SUN'); L.energy=2.6; L.angle=.05; L.color=(1,.95,.86); lo=bpy.data.objects.new('s',L); S.collection.objects.link(lo)
p=bpy.data.meshes.new('ziemia'); p.from_pydata([(-300,-300,TEREN),(300,-300,TEREN),(300,300,TEREN),(-300,300,TEREN)],[],[(0,1,2,3)]); p.materials.append(M('zi',(.36,.38,.33),cien=False)); zo=bpy.data.objects.new('ziemia',p); S.collection.objects.link(zo)
C=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',C); S.collection.objects.link(co); S.camera=co; S.render.engine='CYCLES'; S.cycles.samples=12; S.cycles.use_denoising=True; S.cycles.max_bounces=3; S.render.threads_mode='FIXED'; S.render.threads=3; S.view_settings.view_transform='Standard'; S.view_settings.exposure=-.45; C.clip_end=2000
P=lambda x,y,z:Vector((x-12.5,z,y)); SL={'fl':(-.55,.7,-1),'fp':(1,.75,-.8),'tp':(.7,.8,1),'tl':(-1,.8,.6),'g':(-.4,1,-.35)}
# nazwa: (oko, cel, kąt albo -szerokość rzutu, w, h, słońce, cięcie od oka, chowane kolekcje)
def rz(o,c,s,w,h,sl='fl',ob=None,bez=()): return (o,c,-s,w,h,sl,ob,bez)
WI={'fl':((-95,32,-120),(17,62,14),53,760,1000,'fl',None,()),'fp':((125,32,-105),(19,62,14),54,760,1000,'fp',None,()),'tp':((120,55,135),(20,61,16),53,760,1000,'tp',None,()),'tl':((-105,45,125),(14,61,18),53,760,1000,'tl',None,()),
'front':rz((23.5,63,-100),(23.5,63,0),66,700,1420,'fp'),'tyl':rz((23.5,63,140),(23.5,63,30),66,700,1420,'tl'),'lewy':rz((-100,63,17),(0,63,17),62,640,1420,'tl'),'prawy':rz((160,63,17),(40,63,17),62,640,1420,'fp'),
'dach':rz((22,260,20.01),(22,120,20),62,1300,960,'g'),'dachs':((-14,146,-22),(22,121,18),52,1300,820,'g',None,()),
'wej':((21,3.2,-17),(12.6,4.6,0),52,1000,760,'fl',None,()),'wejp':((12.5,1.7,-13),(12.5,3.2,0),55,1000,760,'fl',None,()),'wys':((62,52,-26),(33,102,18),46,1000,1000,'fp',None,()),'wyk':((-5,84,-17),(13,82,-1),58,1000,760,'fl',None,()),
'szyb':((-22,128,12),(0,120,26),50,1000,760,'tl',None,()),'tylb':((34,4,60),(18,6,36),50,1000,760,'tp',None,()),'wykb':((-20,58,2),(0,56,14),52,1000,760,'tl',None,()),'dol':((-24,3,-14),(3,5,8),52,1000,760,'fl',None,()),
'px':rz((23.5,58.6,16.9),(23.5,58.6,30),64,1000,2120,'fl',.01),'pxf':rz((23.5,58.6,30.8),(23.5,58.6,40),64,1000,2120,'fl',.01),'pz':rz((12.51,58.6,17),(0,58.6,17),62,970,2120,'fp',.01)}
for n in range(-1,34): WI['p%d'%n]=rz((18,Y(n)+2.0,18),(18,Y(n),18.001),66,1400,1000,'g',.01)
WI['p34']=rz((18,D+2.0,18),(18,D,18.001),66,1400,1000,'g',.01)
if __name__=='__main__':
    for n in sys.argv[1:]:
        sk=n.endswith('+'); o,c,k,w,h,sl,ob,bez=WI[n.rstrip('+')]; co.location=P(*o); d=P(*c)-P(*o); co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); C.type='PERSP' if k>0 else 'ORTHO'
        if abs(d.normalized().z)>.99: co.rotation_euler=(0,0,0)     # rzut z góry: front (z=0) u dołu
        if k>0: C.angle=math.radians(k)
        else: C.ortho_scale=max(-k,-k*h/w) if h>w else -k
        C.clip_start=ob or .1; lo.rotation_euler=Vector(SL[sl]).xzy.to_track_quat('Z','Y').to_euler() if 0 else Vector((SL[sl][0],SL[sl][2],SL[sl][1])).to_track_quat('Z','Y').to_euler(); q=n[0]=='p' and n!='prawy'
        L.energy=0 if q else 2.6; W.node_tree.nodes['Background'].inputs[1].default_value=1.5 if q else .75; zo.hide_render=n.startswith('p') and n!='prawy'
        for t,mx,d_,sk_ in SZK: t.links.new((sk_ if q else d_).outputs[0],mx.inputs[1])
        pz=int(n[1:]) if q and n[1:].lstrip('-').isdigit() else 99
        for ob_ in bpy.data.objects:
            if ob_.type=='MESH' and ob_.name!='ziemia': pp=ob_.get('pietro',-99); ob_.hide_render=ob_.name=='skorupa-daleka' or (pz<34 and ((pp!=-99 and pp>pz) or ob_.name=='dach'))
        S.cycles.max_bounces=0 if q else 3
        S.render.resolution_x,S.render.resolution_y=w,h; S.render.filepath=K_+'rob/w-%s.png'%n; bpy.ops.render.render(write_still=True)
