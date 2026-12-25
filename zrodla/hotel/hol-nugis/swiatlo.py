# światło holu, wspólne dla podglądu (pod.py) i wypieku (wyp.py); hotel x,y(góra),z -> Blender (x-12.5, z, y)
import bpy, json, math
from mathutils import Vector
def daj(S,plik,PRZY=1.0):
    W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; b=W.node_tree.nodes['Background'].inputs; b[0].default_value=(.60,.74,.92,1); b[1].default_value=.03
    def ob(n,t,p,cel=None):
        l=bpy.data.lights.new(n,t); o=bpy.data.objects.new(n,l); o.location=(p[0]-12.5,p[2],p[1]); 
        if cel: o.rotation_euler=(Vector((cel[0]-12.5,cel[2],cel[1]))-o.location).to_track_quat('-Z','Y').to_euler()
        S.collection.objects.link(o); return l
    for x,y,z,r,e in json.load(open(plik))['lampy']:
        l=ob('l','POINT',(x,y,z)); duza=r>.2; l.energy=(165 if y>5 else 105)*e if duza else 60*e; l.color=(1,.965,.925) if duza else (1,.84,.66); l.shadow_soft_size=max(r,.05)
    # dzień: słońce przez drzwi kładzie jasną plamę na posadzce, niebo dopełnia chłodem
    s=bpy.data.lights.new('slonce','SUN'); s.energy=48; s.angle=.018; s.color=(1,.95,.86); o=bpy.data.objects.new('slonce',s); o.rotation_euler=Vector((.30,1,-.36)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
    a=ob('niebo','AREA',(12.5,1.6,3.42),(12.5,.9,9)); a.shape='RECTANGLE'; a.size=3.0; a.size_y=2.9; a.energy=420; a.color=(.72,.86,1)
    # mozaika: listwa z lampami nad ramą
    a=ob('mozaika','AREA',(12.5,6.26,11.95),(12.5,4.7,12.44)); a.shape='RECTANGLE'; a.size=6.6; a.size_y=.08; a.energy=150; a.color=(1,.95,.86)
    # klucze: światło schowane za gzymsem regału
    a=ob('klucze','AREA',(17.18,2.98,8.8),(17.5,1.7,8.8)); a.shape='RECTANGLE'; a.size=2.4; a.size_y=.06; a.energy=26; a.color=(1,.80,.55)
