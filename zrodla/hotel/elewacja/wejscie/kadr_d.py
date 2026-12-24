# Podgląd wejścia D: ../../v/bin/python kadr_d.py <gra|prog|wprost|bok> [próbki] -> rob/D-<kadr>.png. Kadry, światło i postać jak w ../wejscie/wejscie.py; same matowe materiały, bez odbić.
import os,sys,json,math; KD=os.path.dirname(os.path.abspath(__file__))+'/'; KAD=sys.argv[1]; PR=int(sys.argv[2]) if len(sys.argv)>2 else 24
exec(compile(open(KD+'wejscie_d.py').read(),KD+'wejscie_d.py','exec'),{'__name__':'modul','__file__':KD+'wejscie_d.py'})
import bpy; MOD=list(bpy.data.objects); OT=90 if KAD=='prog' else 0
for o in MOD: o.location.x+=12.5; o.rotation_euler.z=math.radians({'wejscie-skrzydlo-L':OT,'wejscie-skrzydlo-P':-OT}.get(o.name,0))
s=open(KD+'../proba.py').read(); s=s.replace("bpy.ops.wm.read_factory_settings(use_empty=True); ",''); exec(s[:s.index('# ================= FRONT')]); G_=s[s.index('ZEB=['):s.index("sciana('x',0,[0,3.6,7.2]")]; exec(G_)
def ofr(n): return ofront(n)
sciana('x',0,GF,2,6,ofr); sciana('x',0,[0,3.6,7.2,9.5],0,1,lambda n:[]); sciana('x',0,[15.5,18,21.6,25.2],0,1,lambda n:[]); sciana('x',0,GF,1,2,lambda n:[])
sciana('z',25.2,[0,2.9,5.8,8.7,11.775,14.85],0,6,lambda n:[(3.9,5.4,1,2.9,'n')] if n>1 else [])
for x,n in ZEB: pas('beton',[(x,0),(x,-.95),(x+.6,-.95),(x+.6,0)],n*H-.3,24,ton=1.02); poz('beton',R4(x,x+.6,-.95,0),n*H-.3)
quad('beton',[(9.5,3.15,.001),(15.5,3.15,.001),(15.5,3.6,.001),(9.5,3.6,.001)],[(0,.1),(1,.1),(1,.2),(0,.2)])
for a,b in ((-.05,7.55),(17.45,25.25)): pas('beton',[(a,-.05),(b,-.05)],-.6,0,ton=.9); poz('beton',R4(a,b,-.05,0),0)
# wnętrze holu za drzwiami (nie należy do modułu)
for x in (10.9,14.1):
    for j in range(5):
        for i in range(3): a,b,y0,y1=.3+i*1.2,.3+i*1.2+1.2,j*.75,min(j*.75+.75,3.15); (y1>y0) and quad('piask',[(x,y0,a),(x,y0,b),(x,y1,b),(x,y1,a)],[((i+j)%2*.5,(j%3)/3),((i+j)%2*.5+.5,(j%3)/3),((i+j)%2*.5+.5,(j%3)/3+(y1-y0)/2.25),((i+j)%2*.5,(j%3)/3+(y1-y0)/2.25)])
quad('posadzka',[(10.9,.001,.22),(14.1,.001,.22),(14.1,.001,3.9),(10.9,.001,3.9)],[(0,0),(3.2/2.4,0),(3.2/2.4,3.68/2.4),(0,3.68/2.4)]); quad('posadzka',[(6,.001,3.9),(19,.001,3.9),(19,.001,12),(6,.001,12)],[(-4.9/2.4,3.68/2.4),(8.1/2.4,3.68/2.4),(8.1/2.4,4.9),(-4.9/2.4,4.9)]); quad('gladki',[(10.9,3.15,.3),(14.1,3.15,.3),(14.1,3.15,3.9),(10.9,3.15,3.9)],[(0,0),(1,0),(1,1),(0,1)])
for x in (10.9,11.4,13.55,14.05): skrz(x,x+.05,0,3.15,3.6,3.68,'BR')
skrz(10.9,14.1,2.3,2.4,3.6,3.68,'BR'); quad('CIEPLE',[(6,0,12),(19,0,12),(19,6,12),(6,6,12)],[(0,0)]*4)
w=open(KD+'../wejscie/wejscie.py').read(); KW=KD+'../wejscie/'; OS=12.5; _k=w[w.index("J=json.load"):w.index("# ================= MATERIA")]; exec(_k.replace("OS+2.75,-3.05,-28","OS+1.55,-3.75,-24").replace("'Roughness'].default_value=.9","'Roughness'].default_value=1").replace("default_value=.1;","default_value=0;")) if KAD!='bok' else None
def material(m):
    M=bpy.data.materials.new('T-'+m); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
    if m in('BR','CIEPLE'): k={'BR':(.069,.041,.025,1),'CIEPLE':(.36,.25,.14,1)}[m]; b.inputs['Base Color'].default_value=k; b.inputs['Emission Color'].default_value=k; b.inputs['Emission Strength'].default_value=1. if m!='BR' else 0; return M
    t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load((KD+'../../wnetrza/t/' if m in('piask','posadzka') else KD+'t/')+m+'.png'); v=N.nodes.new('ShaderNodeVertexColor'); v.layer_name='ton'; x=N.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; N.links.new(t.outputs[0],x.inputs[6]); N.links.new(v.outputs[0],x.inputs[7]); N.links.new(x.outputs[2],b.inputs['Base Color'])
    if m=='okna': e=N.nodes.new('ShaderNodeTexImage'); e.image=bpy.data.images.load(KD+'t/okna-swiatlo.png'); N.links.new(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.6
    if m=='zacieki': T_=N.nodes.new('ShaderNodeBsdfTransparent'); N.links.new(t.outputs[0],T_.inputs[0]); N.links.new(T_.outputs[0],N.nodes['Material Output'].inputs[0])
    return M
mm=bpy.data.materials['wejscie-metal'].node_tree; tx=[n for n in mm.nodes if n.type=='TEX_IMAGE'][0]     # tylko lampa świeci (w grze: kolor bez światła)
g=mm.nodes.new('ShaderNodeSeparateColor'); mm.links.new(tx.outputs[0],g.inputs[0]); q=mm.nodes.new('ShaderNodeMath'); q.operation='GREATER_THAN'; q.inputs[1].default_value=.8; mm.links.new(g.outputs[0],q.inputs[0]); b=mm.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.86,.64,1); mm.links.new(q.outputs[0],b.inputs['Emission Strength'])
KADR={'gra':((8.4,1.05,-14.0),(12.5,2.65,0),56),'prog':((10.95,1.55,-4.55),(12.62,1.52,.2),62),'wprost':((12.5,3.05,-40),(12.5,3.05,0),0),'bok':((21,1.4,-11),(13,2.6,-1.5),52)}; e,c,fov=KADR[KAD]
_p=w[w.index("for m,(V,F,U,C) in TX"):w.index("for x,y,zz in LAM")]; exec(_p)
LA=[(12.5+k*.9,3.0,-1.75) for k in range(-2,3)]
for x,y,zz in LA: q=bpy.data.lights.new('l','POINT'); q.energy=9; q.color=(1,.82,.60); q.shadow_soft_size=.12; lo=bpy.data.objects.new('l',q); lo.location=(x,zz,y); S.collection.objects.link(lo)
cd=bpy.data.cameras.new('c'); cd.clip_end=900; co=bpy.data.objects.new('c',cd); co.location=(e[0],e[2],e[1]); co.rotation_euler=(Vector((c[0],c[2],c[1]))-co.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(co); S.camera=co
if fov: cd.angle=math.radians(fov)
else: cd.type='ORTHO'; cd.ortho_scale=12.4
S.render.engine='CYCLES'; S.cycles.samples=PR; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.render.threads_mode='FIXED'; S.render.threads=2; S.view_settings.view_transform='Standard'; S.view_settings.exposure=-.08; S.render.resolution_x=1200; S.render.resolution_y=750; S.render.filepath=KD+f'rob/D-{KAD}.png'; bpy.ops.render.render(write_still=True)
