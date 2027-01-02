# Składanie: suma betonu -> czyszczenie -> cięcie na piętrach i fugach -> podział ścianek na obiekty (uruchamia bryla.py)
import collections,numpy as np
for p in range(-1,34): pietro(p)
bg,wb=SCHODY['biegi'],WIEZA['biegi']
for p in range(-1,34): schody(p,(*bg,R(bg[3]-SCHODY['spocznik']))); schody(p,(*wb,39.0))
elewacja(); szyb(); wieza(); wysuniecie(); parter(); dach(); podciagi(); wej,prz_=wejscie(); g('brył',len(B)); assert not LOG,LOG
me=suma(B); g('suma',tr(me)); b=bmesh.new(); b.from_mesh(me); TAG=[m.name for m in me.materials]
def czyste(b): bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=2e-4); bmesh.ops.dissolve_limit(b,angle_limit=.0005,verts=b.verts[:],edges=b.edges[:],use_dissolve_boundaries=False,delimit={'MATERIAL'})
czyste(b)
# zamknięte puste przestrzenie, do których nie prowadzą drzwi (szacht wentylacyjny w wieży, klin pod wysunięciem, piony przy łazienkach): nikt ich nie zobaczy, więc ich wewnętrzne ścianki znikają
def wyspy(b):
    wid=set(); W=[]
    for f0 in b.faces:
        if f0 in wid: continue
        L=[f0]; wid.add(f0)
        for q in L:
            for e in q.edges:
                for r in e.link_faces:
                    if r not in wid: wid.add(r); L.append(r)
        W.append((sum(f.calc_center_median().dot(f.normal)*f.calc_area()/3 for f in L) if 0 else sum(L_[0].vert.co.dot(L_[1].vert.co.cross(L_[2].vert.co))/6 for f in L for L_ in [(f.loops[0],f.loops[i],f.loops[i+1]) for i in range(1,len(f.loops)-1)]),L))
    return W
PUSTE=[]
for v,L in wyspy(b):
    if v<0: P=[u.co for f in L for u in f.verts]; PUSTE.append((round(-v,2),[round(min(c[i] for c in P)+(12.5 if i==0 else 0),2) for i in range(3)],[round(max(c[i] for c in P)+(12.5 if i==0 else 0),2) for i in range(3)])); bmesh.ops.delete(b,geom=L,context='FACES')
    elif v<2e-4: print('okruch z obliczeń usunięty',v); bmesh.ops.delete(b,geom=L,context='FACES')     # resztka zaokrągleń, poniżej 0,2 litra
    elif v<1: LOG.append(('osobny kawałek',v,[tuple(round(c,3) for c in u.co) for f in L for u in f.verts][:6],TAG[L[0].material_index]))
bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context='VERTS'); print('puste przestrzenie',sorted(PUSTE,reverse=True)); assert not LOG,LOG; g('czyste',sum(len(f.verts)-2 for f in b.faces)); X_=lambda v:v.co.x+12.5
# cięcie: ścianki zewnętrzne na poziomach pięter i fugach; nowe wierzchołki dostają też sąsiedzi, więc nie ma styków w T
def tnij(co,no,F):
    F=[f for f in F if f.is_valid]; E={e for f in F for e in f.edges}; V={v for f in F for v in f.verts}
    if F: bmesh.ops.bisect_plane(b,geom=list(V)+list(E)+F,dist=1e-4,plane_co=co,plane_no=no)
CIECIA=[Y(p) for p in range(-1,34)]
for y in CIECIA:
    tnij((0,0,y),(0,0,1),[q for q in b.faces if abs(q.normal.z)<.9 and min(v.co.z for v in q.verts)<y-1e-4 and max(v.co.z for v in q.verts)>y+1e-4])
g('piętra',sum(len(f.verts)-2 for f in b.faces))
SC=dict(front=(1,0,-1,lambda q:q.normal.y<-.99 and abs(q.verts[0].co.y)<1e-3),tyl=(1,0,1,lambda q:q.normal.y>.99 and abs(q.verts[0].co.y-33.6)<1e-3),prawy=(0,1,1,lambda q:q.normal.x>.99 and abs(q.verts[0].co.x-12.7)<1e-3),lewy=(0,1,-1,lambda q:q.normal.x<-.99 and abs(q.verts[0].co.x+12.5)<1e-3))
for n,(ax,az,_,war) in SC.items():
    grupy=collections.defaultdict(list)
    for p in range(0,34): grupy[tuple(FUGI[n](p))].append(p)
    wsp=(lambda v:v.co.x+12.5) if ax else (lambda v:v.co.y)
    for L,ps in grupy.items():
        y0,y1=Y(min(ps)),Y(max(ps)+1)
        for u in L: tnij((u-12.5,0,0) if ax else (0,u,0),(1,0,0) if ax else (0,1,0),[q for q in b.faces if war(q) and 'plyty' in TAG[q.material_index] and y0<q.calc_center_median().z<y1 and min(map(wsp,q.verts))<u-1e-4 and max(map(wsp,q.verts))>u+1e-4])
g('fugi',sum(len(f.verts)-2 for f in b.faces))
tnij((0,.22,0),(0,1,0),[q for q in b.faces if 'cokol' in TAG[q.material_index] and q.normal.z>.9 and min(v.co.y for v in q.verts)<.2 and max(v.co.y for v in q.verts)>1])   # podłoga holu kończy się na drzwiach wejściowych
o_=lambda q:'oscieze' in TAG[q.material_index] or 'wej-' in TAG[q.material_index]
for co,no in (((0,.22,0),(0,1,0)),((0,33.38,0),(0,1,0)),((.22-12.5,0,0),(1,0,0)),((24.98-12.5,0,0),(1,0,0)),((0,8.6,0),(0,1,0)),((0,33.4,0),(0,1,0)),((47-12.5,0,0),(1,0,0)),((SZ-12.5,0,f(SZ)+.25),(-25/22,0,1))):
    c,n_=Vector(co),Vector(no).normalized(); tnij(co,no,[q for q in b.faces if (o_(q) or abs(no[2])>.5) and min((v.co-c).dot(n_) for v in q.verts)<-1e-3 and max((v.co-c).dot(n_) for v in q.verts)>1e-3 and (abs(no[1])<.5 or co[1] not in(8.6,33.4) or q.verts[0].co.x>12.7) and (abs(no[2])<.5 or (q.verts[0].co.x>12.7 and 8.5<q.calc_center_median().y<33.5 and -.6<(q.calc_center_median()-c).dot(n_)<.6))])

for _ in range(3): bmesh.ops.dissolve_degenerate(b,dist=6e-4,edges=b.edges[:]); bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context='VERTS')
for f in b.faces:
    if f.calc_area()<1e-6: print('ZERO',TAG[f.material_index],[tuple(round(c,4) for c in v.co) for v in f.verts])
for e in b.edges:
    if not e.is_manifold: print('NIEM',[tuple(round(c,4) for c in v.co) for v in e.verts],[(TAG[f.material_index],len(f.verts),round(f.calc_area(),5)) for f in e.link_faces])
print('zerowe ścianki',sum(f.calc_area()<1e-6 for f in b.faces))
print('manifold: otwarte',sum(e.is_boundary for e in b.edges),'niemanif',sum(not e.is_manifold for e in b.edges),'luźne',sum(not v.link_faces for v in b.verts))
b.to_mesh(me); me.update(); me.name='_beton'; me.use_fake_user=True; prz_.use_fake_user=True
# ościeża cięte w płaszczyźnie szyby: część zewnętrzna do skorupy, wewnętrzna do piętra
import pickle; pickle.dump(dict(SZ=SZ_,RAMY=list(RAMY),STAL=list(STAL),OTW=OTW),open(K_+'rob/czesci.pkl','wb')); bpy.ops.wm.save_as_mainfile(filepath=K_+'rob/beton.blend'); g('zapis')
