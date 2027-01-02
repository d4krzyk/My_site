# Wejście D: moduł do hotelu. ../../v/bin/python wejscie_d.py -> wejscie.blend, wejscie.glb, rob/spr.txt
# Metry, układ hotelu: x w prawo, y w górę, z w głąb; w Blenderze (x-12,5; z; y), jak ../../hotel/hotel.blend. Podłoga holu = 0, teren = -0,6.
import bpy,math,os,sys,collections; from mathutils import Vector; from mathutils.geometry import tessellate_polygon
KW=os.path.dirname(os.path.abspath(__file__))+'/'; OS=12.5; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
OB={}; NAZWA='bryla'
def quad(m,P,UV,n=None,ton=1.):     # n: przybliżony kierunek normalnej (hotel x,y,z)
    V=[Vector((p[0]-OS,p[2],p[1])) for p in P]; k=Vector((0,0,0))
    for i in range(1,len(V)-1): k+=(V[i]-V[0]).cross(V[i+1]-V[0])
    if n and k.dot(Vector((n[0],n[2],n[1])))<0: V=V[::-1]; UV=UV[::-1]
    OB.setdefault(NAZWA,[]).append((m,V,UV,ton))
D_=lambda P:[sum(math.dist(p,q) for p,q in zip(P[:i],P[1:i+1])) for i in range(len(P))]
rh=lambda *a:(math.sin(sum(x*k for x,k in zip(a,(12.9898,78.233,37.719))))*43758.5453)%1
odb=lambda P:[(2*OS-x,z) for x,z in P]
XL,XP=10.9,14.1; Z0=0.
# ---------- deski: 2,4 x 1,2 m, 10 desek po 12 cm
def pasD(P,y0,y1,v0=0.,ton=1.,zewn=None):   # szalunek dookoła łamanej (x,z)
    d=D_(P)
    for i in range(len(P)-1):
        t=(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]); n=(t[1],0,-t[0]); n=n if not zewn else tuple(zewn*c for c in n)
        quad('deski-w',[(P[i][0],y0,P[i][1]),(P[i+1][0],y0,P[i+1][1]),(P[i+1][0],y1,P[i+1][1]),(P[i][0],y1,P[i][1])],[(d[i]/2.4,v0),(d[i+1]/2.4,v0),(d[i+1]/2.4,v0+(y1-y0)/1.2),(d[i]/2.4,v0+(y1-y0)/1.2)],n,ton)
def plaD(P,y,gora,ton=1.):
    for t in tessellate_polygon([[Vector((p[0],p[1],0)) for p in P]]): quad('deski-w',[(P[i][0],y,P[i][1]) for i in t],[((P[i][0]-OS)/2.4,(P[i][1])/1.2) for i in t],(0,1 if gora else -1,0),ton)
def pierscien(A,B,y,gora,ton=1.):           # pas między dwiema łamanymi o tej samej liczbie punktów
    for p,q,r,s in zip(A,A[1:],B,B[1:]): quad('deski-w',[(p[0],y,p[1]),(q[0],y,q[1]),(s[0],y,s[1]),(r[0],y,r[1])],[((c[0]-OS)/2.4,c[1]/1.2) for c in (p,q,s,r)],(0,1 if gora else -1,0),ton)
def zaok(x0,x1,zf,r,n=5): return [(x0,Z0)]+[(x0+r-r*math.cos(math.pi/2*i/n),zf+r-r*math.sin(math.pi/2*i/n)) for i in range(n+1)]+[(x1-r+r*math.sin(math.pi/2*i/n),zf+r-r*math.cos(math.pi/2*i/n)) for i in range(n+1)]+[(x1,Z0)]
F=.03
def bryla(x0,x1,zf,r,y0,y1,dol=True):       # płyta o zaokrąglonych rogach z fazką 3 cm u góry i u dołu
    A=zaok(x0,x1,zf,r); I=zaok(x0+F,x1-F,zf+F,r-F); pasD(A,y0+F,y1-F,0.); d=D_(A)
    for ya,yb,PA,PB,g in ((y1-F,y1,A,I,.5),(y0,y0+F,I,A,-.5)):
        for i in range(len(A)-1): t=(A[i+1][0]-A[i][0],A[i+1][1]-A[i][1]); quad('deski-w',[(PA[i][0],ya,PA[i][1]),(PA[i+1][0],ya,PA[i+1][1]),(PB[i+1][0],yb,PB[i+1][1]),(PB[i][0],yb,PB[i][1])],[(d[i]/2.4,.02),(d[i+1]/2.4,.02),(d[i+1]/2.4,.055),(d[i]/2.4,.055)],(t[1],g*math.hypot(*t),-t[0]),1.05 if g>0 else .97)
    plaD(I,y1,True); return I
# ---------- kamień: warstwy 0,45, płyty 0,90, ciągłe na narożnikach
def warstwa(P,y0,n,rog,y1=None,L=.9,h=.45):
    d=D_(P); LL=d[-1]; off=.225 if n%2 else .675; y1=y1 or y0+h; J=[]; q=rog-off
    while q>.02: J.append(q); q-=L
    q=rog+L-off
    while q<LL-.02: J.append(q); q+=L
    J=sorted([0,LL]+J)
    def pk(s):
        for i in range(len(P)-1):
            if s<=d[i+1]+1e-9 or i==len(P)-2: t=(s-d[i])/(d[i+1]-d[i]); return (P[i][0]+(P[i+1][0]-P[i][0])*t,P[i][1]+(P[i+1][1]-P[i][1])*t)
    for i,(a,b) in enumerate(zip(J,J[1:])):
        w=b-a; k=int(rh(n,i,round(P[0][0]*3))*8)%8; u0,v0=(k%2)*.5,(k//2)*.25; z=0 if i==len(J)-2 and i else L-w; z=0 if abs(w-L)<.01 else z; C=[a]+[q for q in d if a+1e-6<q<b-1e-6]+[b]
        for p,q in zip(C,C[1:]):
            A,B=pk(p+1e-7),pk(q-1e-7); t=(B[0]-A[0],B[1]-A[1]); s_=1 if P[0][0]<OS else -1; f=lambda s:u0+.5*(s-a+z)/L
            quad('kamien-w',[(A[0],y0,A[1]),(B[0],y0,B[1]),(B[0],y1,B[1]),(A[0],y1,A[1])],[(f(p),v0),(f(q),v0),(f(q),v0+.25*(y1-y0)/h),(f(p),v0+.25*(y1-y0)/h)],(-t[1]*s_,0,t[0]*s_),1+.05*(rh(k,n,i)*2-1))
# ---------- metal i szkło: jednolite barwy w małej teksturze (wejscie-metal: brąz, jasny brąz, lampa, szyba)
SW={'braz':(.125,.75),'pochwyt':(.375,.75),'lampa':(.625,.75),'ciemne':(.875,.75)}
def pudlo(m,x0,x1,y0,y1,z0,z1,bez=''):
    u,v=SW[m]
    for k,P,n in (('z',[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],(0,0,-1)),('Z',[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],(0,0,1)),('x',[(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],(-1,0,0)),('X',[(x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0)],(1,0,0)),('y',[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],(0,-1,0)),('Y',[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],(0,1,0))):
        if k not in bez: quad('wejscie-metal',P,[(u,v)]*4,n,{'x':.92,'X':.92,'y':.85}.get(k,1.))
def szyba(x0,x1,y0,y1,z): quad('wejscie-szyba',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,y0/3.2),(1,y0/3.2),(1,y1/3.2),(0,y1/3.2)],(0,0,-1))
def skrzydlo(x0,x1,h,z,poch=None,y0=.012):
    b=.11 if x1-x0>.6 else .06; g=.027
    for a,c in ((x0,x0+b),(x1-b,x1)): pudlo('braz',a,c,y0,h,z-g,z+g)
    pudlo('braz',x0+b,x1-b,y0,.24,z-g,z+g,'xX'); pudlo('braz',x0+b,x1-b,h-b,h,z-g,z+g,'xX'); szyba(x0+b,x1-b,.24,h-b,z)
    if poch:
        for s in (-1,1):
            c=z+s*.085; pudlo('pochwyt',poch-.02,poch+.02,.70,1.40,c-.018,c+.018)
            for y in (.80,1.30): pudlo('pochwyt',poch-.014,poch+.014,y-.014,y+.014,min(z+s*g,c),max(z+s*g,c),'zZ')
# ================= BRYŁA =================
GD=3.15; UK=3.60; GG=4.55                    # góra kamienia i spód uskoku; spód dachu = fuga elewacji; góra dachu
ZT=-.30                                      # lico tylnej ściany kamiennej
for n in range(7):                           # ściany: 1,40 m kamienia przy drzwiach i dwa ramiona 0,60 m, które niosą dach
    L=[(XL,-.005),(XL,ZT),(10.1,ZT),(10.1,-3.15),(9.5,-3.15),(9.5,Z0)]; r=D_(L)[3]
    for q in (L,odb(L)): warstwa(q,n*.45,n,r)
I2=bryla(7.8,17.2,-3.9,1.5,UK,GG); I1=bryla(8.25,16.75,-3.45,1.05,GD,UK)
# spody: szeroki pas pod dachem, obwódka uskoku, sufit między ścianami; miejsca zakryte ścianami są pominięte
pierscien(zaok(7.8+F,17.2-F,-3.9+F,1.5-F),zaok(8.25,16.75,-3.45,1.05),UK,False,.98)
R=zaok(8.25+F,16.75-F,-3.45+F,1.05-F); lewo=[p for p in R[1:-1] if p[0]<9.3]; plaD([(8.25+F,Z0)]+lewo+[(9.5,-3.45+F),(9.5,Z0)],GD,False); plaD(odb([(8.25+F,Z0)]+lewo+[(9.5,-3.45+F),(9.5,Z0)]),GD,False)
plaD([(9.5,-3.15),(9.5,-3.45+F),(15.5,-3.45+F),(15.5,-3.15)],GD,False); plaD([(10.1,ZT),(10.1,-3.15),(14.9,-3.15),(14.9,ZT)],GD,False); plaD([(XL,Z0),(XL,ZT),(XP,ZT),(XP,Z0)],GD,False)
for k in range(-2,3):                        # rząd pięciu płaskich lamp w suficie
    x,z,r=OS+k*.9,-1.75,.15; P=[(x+r*math.cos(math.pi*(i+.5)/4),z+r*math.sin(math.pi*(i+.5)/4)) for i in range(8)]; Q=[(x+(r+.03)*math.cos(math.pi*(i+.5)/4),z+(r+.03)*math.sin(math.pi*(i+.5)/4)) for i in range(8)]
    quad('wejscie-metal',[(a,GD-.03,b) for a,b in P],[SW['lampa']]*8,(0,-1,0))
    for i in range(8): j=(i+1)%8; quad('wejscie-metal',[(P[i][0],GD-.03,P[i][1]),(P[j][0],GD-.03,P[j][1]),(Q[j][0],GD,Q[j][1]),(Q[i][0],GD,Q[i][1])],[SW['braz']]*4,(Q[i][0]-x,-.5,Q[i][1]-z))
# podest i stopnie: cztery podstopnice po 15 cm, stopnice 36 cm, płyty 0,90 od osi
def pas(z0,z1,y,ko,r,x0=8.0,x1=17.0,pion=False):
    q=OS-(.45 if r%2 else 0); i=0
    while q>x0+1e-6: q-=.9
    while q<x1-1e-6:
        a,b=max(q,x0),min(q+.9,x1); k=(i+r)%2*.5; u=lambda x:k+.5*(x-q)/.9
        quad('stopnie',[(a,y[0],z0),(b,y[0],z0),(b,y[1],z0),(a,y[1],z0)] if pion else [(a,y,z0),(b,y,z0),(b,y,z1),(a,y,z1)],[(u(a),ko[0]),(u(b),ko[0]),(u(b),ko[1]),(u(a),ko[1])],(0,0,-1) if pion else (0,1,0),1+.05*(rh(i,r,4)*2-1)); q+=.9; i+=1
ZP=-4.5; TR,PD=(1-358/512,1-256/512),(1-401/512,1-358/512)
NAZWA='schody'
for r in range(5): z=ZP+r*.9; pas(z,min(z+.9,Z0),0.,(.5,.5+.5*(min(z+.9,Z0)-z)/.9),r)
quad('wejscie-metal',[(XL,.004,-.02),(XP,.004,-.02),(XP,.004,.22),(XL,.004,.22)],[SW['braz']]*4,(0,1,0))   # próg na styku podestu i podłogi holu, bez stopnia
for k in range(4):
    pas(ZP-.36*k,0,(-.15*(k+1),-.15*k),PD,k,pion=True)
    if k<3: pas(ZP-.36*(k+1),ZP-.36*k,-.15*(k+1),TR,k)
for a,b in ((7.55,8.0),(17.0,17.45)):        # policzki schodów: jedna bryła na wysokości podestu, fazka 3 cm
    zf=ZP-1.08-.15; pasD([(a,Z0),(a,zf),(b,zf),(b,Z0)],-.6,-F); P=[(a,Z0),(a,zf),(b,zf),(b,Z0)]; FL,FP=(F,0) if a<OS else (0,F); Q=[(a+FL,Z0),(a+FL,zf+F),(b-FP,zf+F),(b-FP,Z0)]     # od strony podestu bez fazki, żeby nie było szczeliny
    for i in range(3): t=(P[i+1][0]-P[i][0],P[i+1][1]-P[i][1]); quad('deski-w',[(P[i][0],-F,P[i][1]),(P[i+1][0],-F,P[i+1][1]),(Q[i+1][0],0,Q[i+1][1]),(Q[i][0],0,Q[i][1])],[(0,.02),(math.hypot(*t)/2.4,.02),(math.hypot(*t)/2.4,.055),(0,.055)],(t[1],math.hypot(*t),-t[0]),1.05)
    quad('deski-w',[(Q[0][0],0,Z0),(Q[1][0],0,Q[1][1]),(Q[2][0],0,Q[2][1]),(Q[3][0],0,Z0)],[(c[1]/2.4,(c[0]-a)/1.2) for c in Q],(0,1,0))
# drzwi: ościeżnica i pola stałe
NAZWA='drzwi'; ZD=-.06; HD=2.30
for a,b in ((XL,XL+.05),(XL+.50,XL+.55),(XP-.55,XP-.50),(XP-.05,XP)): pudlo('braz',a,b,0,GD,ZD-.05,ZD+.05,'yY')
for a,b in ((XL+.05,XL+.5),(XL+.55,XP-.55),(XP-.5,XP-.05)): pudlo('braz',a,b,HD+.01,HD+.10,ZD-.05,ZD+.05,'xX'); pudlo('braz',a,b,GD-.05,GD,ZD-.05,ZD+.05,'xXY'); szyba(a,b,HD+.10,GD-.05,ZD)
skrzydlo(XL+.05,XL+.5,HD+.01,ZD,y0=0); skrzydlo(XP-.5,XP-.05,HD+.01,ZD,y0=0)
for a,b in ((XL,XL+.012),(XP-.012,XP)): pudlo('braz',a,b,0,3.1,ZD+.05,.30,'yYz')     # wykładzina ościeża na grubości skorupy
pudlo('braz',XL+.012,XP-.012,3.095,3.15,ZD+.049,.30,'xXY')
NAZWA='skrzydlo-L'; skrzydlo(XL+.553,OS-.003,HD,ZD,OS-.07); NAZWA='skrzydlo-P'; skrzydlo(OS+.003,XP-.553,HD,ZD,OS+.07)
# ================= SIATKI, MATERIAŁY =================
import numpy as np; from PIL import Image
im=np.zeros((8,16,3)); BR=[(74,57,44),(140,116,92),(255,232,196),(35,30,27)]
for i,b in enumerate(BR): im[:,i*4:i*4+4]=b
Image.fromarray(im.astype('uint8')).save(KW+'t/wejscie-metal.png')
sz_=np.zeros((64,8,4)); v=1-(np.arange(64)+.5)/64; sz_[...,:3]=(np.array((49,41,35))+(np.array((160,146,128))-np.array((49,41,35)))*(v[:,None]**1.2))[:,None]; sz_[...,3]=120; Image.fromarray(sz_.astype('uint8'),'RGBA').save(KW+'t/wejscie-szyba.png')
MT={}
def mater(m):
    if m in MT: return MT[m]
    M=bpy.data.materials.new(m); M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0; b.inputs['Metallic'].default_value=0; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(KW+'t/'+m+'.png'); t.interpolation='Linear'
    if m=='wejscie-szyba': N.links.new(t.outputs[0],b.inputs['Base Color']); N.links.new(t.outputs[1],b.inputs['Alpha'])
    else:
        v=N.nodes.new('ShaderNodeVertexColor'); v.layer_name='ton'; x=N.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; N.links.new(t.outputs[0],x.inputs[6]); N.links.new(v.outputs[0],x.inputs[7]); N.links.new(x.outputs[2],b.inputs['Base Color'])
    M.use_backface_culling=m!='wejscie-szyba'; MT[m]=M; return M
import bmesh; RAP=[]; OBJ={}
for n,Q in OB.items():
    me=bpy.data.meshes.new('wejscie-'+n); bm=bmesh.new(); uv=bm.loops.layers.uv.new('uv'); kl=bm.loops.layers.float_color.new('ton'); ms=[]; pw={}
    for m,V,UV,t in Q:
        if m not in ms: ms.append(m)
        vs=[]
        for v in V:
            k=tuple(round(c,4) for c in v); 
            if k not in pw: pw[k]=bm.verts.new(k)
            vs.append(pw[k])
        if len(set(vs))<3: continue
        try: f=bm.faces.new(vs)
        except ValueError: print('podwójna',n,m,[tuple(v) for v in V][:2]); continue
        f.material_index=ms.index(m)
        for l,u in zip(f.loops,UV): l[uv].uv=u; l[kl]=(t**2.2,)*3+(1,)
    bm.normal_update()
    for f in bm.faces: f.smooth=True
    for e in bm.edges: e.smooth=len(e.link_faces)==2 and e.calc_face_angle(9)<math.radians(26)
    bm.to_mesh(me); bm.free(); [me.materials.append(mater(m)) for m in ms]; o=bpy.data.objects.new('wejscie-'+n,me); S.collection.objects.link(o); OBJ[n]=o; RAP.append((n,sum(len(p.vertices)-2 for p in me.polygons)))
for n,x in (('skrzydlo-L',XL+.553),('skrzydlo-P',XP-.553)):      # oś obrotu na zawiasie: obrót +90°/-90° wokół pionu otwiera do środka
    o=OBJ[n]; d=Vector((x-OS,ZD,0)); o.data.transform(__import__('mathutils').Matrix.Translation(-d)); o.location=d
if __name__=='__main__':
    print('trójkąty',RAP,sum(t for _,t in RAP)); bpy.ops.wm.save_as_mainfile(filepath=KW+'wejscie.blend'); bpy.ops.export_scene.gltf(filepath=KW+'wejscie.glb',export_format='GLB',export_yup=True,export_apply=True,export_vertex_color='MATERIAL',export_image_format='AUTO')
