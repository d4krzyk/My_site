# Podział czystej bryły na części, stolarka, szyby, wersja daleka, eksport.  ../v/bin/python czesci.py   (po bryla.py) -> hotel.blend, wyp/*.glb, drzwi.json, czesci.json
import sys,os,json,pickle,math,time,collections
K_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,K_)
import bpy,bmesh,numpy as np
from math import floor
from rdzen import *; from dane import *
import rdzen
from bryla import luk
T0=time.time(); g=lambda *a:print(*a,'%.1fs'%(time.time()-T0),flush=True)
bpy.ops.wm.open_mainfile(filepath=K_+'rob/beton.blend'); MATY.clear(); Q_=pickle.load(open(K_+'rob/czesci.pkl','rb')); PL=json.load(open(K_+'plan.json')); MB=json.load(open(K_+'meble.json'))
WP=[(w,luk(w,WYK['szyba'])) for w in WYKUSZE]; KL=(10.925,14.275,27.025,33.3)
def gdzie(x,y,z,tag):
    """część budynku dla ścianki, której próbka powietrza leży w (x,y,z)"""
    cz=tag.split('|')[0]; p=floor((y+.0001)/H); wW=WIEZA['wew']
    if wW[0]-.05<x<wW[1]+.05 and 33.45<z<40.38 and -3.65<y<WIEZA['top']+.01 and not cz.startswith('wieza-pas'): return 'trzon',min(p,34)
    if cz in('szyb','szyb-otwor','belka-gorna','zebro','pas','filar-tyl','wys-belka','wys-spod','wys-listwa','wys-poprzeczka','wieza-dach','wieza-pas','loggia'):
        if cz=='szyb' and x>-3.86 and 23.34<z<29.06 and y<D+5.9: return 'szyb-wind',None
        if cz=='wys-spod' and y>f(x)+.4 and 25.2<x<47 and 8.6<z<33.4: return 'pietro',p
        wpas=cz=='pas' and y>PAS['y'][1]-.01 and w_wiel(WP[0][1]+[(WP[0][1][-1][0],.3),(WP[0][1][0][0],.3)],x,z)     # podłoga pierwszego piętra wykusza to wierzch pasa
        if not(cz=='szyb' and 0<x) and not wpas: return 'skorupa',None
    if cz.startswith('wej-') and z<.22: return 'skorupa',None
    if y>D-.001 or (cz=='niecka' and w_wiel(BAS,x,z) and y>D-1.85): return 'dach',None
    if cz=='fundament' and y<-3.61 or (y<TEREN+.0001 and not(.2<x<25 and .15<z<33.45) and not -3.9<x<.3): return 'fundament',None
    if -3.95<x<.22 and 22.9<z<29.5 and y>-.75 and not(x<-3.85): return 'szyb-wind',None
    if .22<=x<=24.98 and .22<=z<=33.38 and y>-3.61: return ('trzon' if KL[0]-.03<x<KL[1]+.03 and KL[2]-.03<z<KL[3]+.09 else 'pietro'),min(p,33)
    if 24.98<x<47 and 8.6<z<33.4 and y>max(f(x)+.25,D-34): return 'pietro',min(p,33)
    for w,G in WP:
        if w_wiel(G+([(G[-1][0],.3),(G[0][0],.3)] if w['n']=='front' else [(.3,G[-1][1]),(.3,G[0][1])]),x,z) and Y(w['p0'])-.01<y<Y(w['p1'])-.5: return 'pietro',p
    return 'skorupa',None
WN={'schody':'schody|lastryko','oscieze':'oscieze|beton','prog':'prog|detale','belka-holu':'belka|beton','podciag':'belka|beton','slup':'slup|beton','filarek':'slup|beton','kratka':'kratka|detale','niecka':'niecka|beton','wej-mur':'wej-mur|kamien'}
def mat_wn(tag,n,strefa):
    """wnętrza: część i materiał według funkcji ścianki, nie według bryły, z której powstała"""
    c=tag.split('|')[0]
    if c in WN: return WN[c]
    if n.z>.9: return 'podloga|wykladzina'
    if n.z<-.9: return 'sufit|tynk'
    return ('klatka-sciana' if strefa=='trzon' else 'sciana')+'|tynk'
me=bpy.data.meshes['_beton']; b=bmesh.new(); b.from_mesh(me); TAG=[m.name for m in me.materials]; b.faces.ensure_lookup_table(); G=collections.defaultdict(list); cz=[None]*len(b.faces); tg=[None]*len(b.faces)
from mathutils.geometry import tessellate_polygon as TP
def srodek(q):
    """punkt na pewno wewnątrz ścianki: środek największego trójkąta"""
    if len(q.verts)==3: return q.calc_center_median()
    V=[v.co for v in q.verts]
    if len(V)==4: 
        return (V[0]+V[1]+V[2])/3 if (V[1]-V[0]).cross(V[2]-V[0]).length>(V[2]-V[0]).cross(V[3]-V[0]).length else (V[0]+V[2]+V[3])/3
    T=TP([V]); t=max(T,key=lambda t:(V[t[1]]-V[t[0]]).cross(V[t[2]]-V[t[0]]).length); return (V[t[0]]+V[t[1]]+V[t[2]])/3
SR=[]
for i,q in enumerate(b.faces):
    c=srodek(q)+q.normal*.02; SR.append(c); x,y,z=c.x+12.5,c.z,c.y; t=TAG[q.material_index]; k=gdzie(x,y,z,t); cz[i]=k; tg[i]=mat_wn(t,q.normal,k[0]) if k[0] in('pietro','trzon') else t; G[k].append(i)
g('klasy',{str(k):len(v) for k,v in G.items() if k[0] not in('pietro','trzon')})
# numery pomieszczeń: spójne obszary ścianek wnętrza, rozdzielone progami i ościeżami
pok=[-1]*len(b.faces); nr=collections.Counter(); wn=lambda i:cz[i][0] in('pietro','trzon') and tg[i].split('|')[0] not in('prog','oscieze')
for i in range(len(pok)):
    if pok[i]>=0 or not wn(i): continue
    k=cz[i]; n=nr[k]; nr[k]+=1; st=[i]; pok[i]=n
    while st:
        a=st.pop()
        for e in b.faces[a].edges:
            for q in e.link_faces:
                j=q.index
                if pok[j]<0 and wn(j) and cz[j]==k: pok[j]=n; st.append(j)
SC=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
def nazwa(k): return k[0] if k[1] is None else '%s-%s'%(k[0],'m1' if k[1]<0 else '%02d'%k[1])
def uvki(m):
    u=m.uv_layers.new(name='UVMap'); 
    for p in m.polygons:
        n=p.normal; a=max(range(3),key=lambda i:abs(n[i]))
        for l in p.loop_indices: c=m.vertices[m.loops[l].vertex_index].co; u.data[l].uv=((c.x+12.5)/3.6,c.y/3.6) if a==2 else ((c.y if a==0 else c.x+12.5)/3.6,c.z/3.6)
def gladko(m,kat=35): m.shade_smooth(); m.set_sharp_from_angle(angle=math.radians(kat))
KO={n:kol(n) for n in('skorupa','pietra','trzon','dach','wejscie','stolarka','porecze','szyby-ramy','stal-woda','daleka')}; WZ={}; CZ=[]
def dodaj(m,naz,kl,**k): m.update(); o=obiekt(m,naz,KO[kl]); CZ.append(o); [o.__setitem__(a,w) for a,w in k.items()]; return o
for k in sorted(G,key=lambda k:(k[0],-9 if k[1] is None else k[1])):
    F=G[k]; dy=R(k[1]*H) if k[1] is not None else 0; ix={}; V=[]; P=[]; naz=nazwa(k)
    for i in F:
        L=[]
        for v in b.faces[i].verts:
            if v.index not in ix: ix[v.index]=len(V); V.append((round(v.co.x,4),round(v.co.y,4),round(v.co.z-dy,4)))
            L.append(ix[v.index])
        P.append(L)
    # piętra powtarzalne: te same ścianki (położenie, materiał) -> jedna siatka
    klucz=None
    if k[1] is not None: klucz=(k[0],tuple(sorted((tuple(sorted(V[j] for j in L)),tg[i]) for i,L in zip(F,P))))
    if klucz in WZ and klucz: o=obiekt_=bpy.data.objects.new(naz,WZ[klucz]); KO['trzon' if k[0]=='trzon' else 'pietra'].objects.link(o); CZ.append(o)
    else:
        m=bpy.data.meshes.new(naz); m.from_pydata(V,[],P); T=[tg[i] for i in F]; U=sorted(set(T)); [m.materials.append(mat(t)) for t in U]; I={t:j for j,t in enumerate(U)}; m.polygons.foreach_set('material_index',[I[t] for t in T])
        a=m.attributes.new('pomieszczenie','INT','FACE'); a.data.foreach_set('value',[pok[i] for i in F]); m.update(); uvki(m); gladko(m) if k[1] is None else m.shade_flat()
        o=dodaj(m,naz,{'pietro':'pietra','trzon':'trzon','dach':'dach'}.get(k[0],'skorupa'))
        if klucz: WZ[klucz]=m
    o.location.z=dy; o['pietro']=k[1] if k[1] is not None else -99
g('części',len(CZ)); b.free()
# wejście: osobny moduł
for n in('przedsionek',):
    m=bpy.data.meshes[n]; q=bmesh.new(); q.from_mesh(m); bmesh.ops.remove_doubles(q,verts=q.verts[:],dist=2e-4); bmesh.ops.dissolve_limit(q,angle_limit=.0005,verts=q.verts[:],edges=q.edges[:],use_dissolve_boundaries=False,delimit={'MATERIAL'})
    bmesh.ops.recalc_face_normals(q,faces=q.faces[:]); styk=[u for u in q.faces if (n=='wejscie' and (u.normal.y>.99 and u.calc_center_median().y>-.06 or u.normal.z<-.99 and abs(u.calc_center_median().z)<.002)) or (n=='przedsionek' and (u.normal.z<-.99 and u.calc_center_median().z<.01 or u.normal.y<-.99 and u.calc_center_median().y<.301))]
    bmesh.ops.delete(q,geom=styk,context='FACES'); q.to_mesh(m); q.free(); T=[x.name for x in m.materials]; m.materials.clear(); [m.materials.append(mat(t.split('.')[0])) for t in T]; uvki(m); m.shade_flat(); dodaj(m,'wejscie' if n=='wejscie' else 'wejscie-przedsionek','wejscie')
# szyby: jeden prostokąt na okno, rodzaj w nazwie materiału; ramy, stal, woda
for wej in(0,1):
    V,F,T=[],[],[]
    for P,r in Q_['SZ']:
        if (r in('wejscie','przedsionek'))!=bool(wej): continue
        c=np.mean(P,0); a,b_,c_=map(Vector,P[:3]); n=(b_-a).cross(c_-a); x,z,_=c    # normalna na zewnątrz budynku
        zw=Vector((0,-1,0)) if r in('szerokie','szczelina','wysuniecie-skos','wysuniecie-szczelina') and z<9 else Vector((0,1,0)) if z>33 else Vector((0,0,-1)) if r=='wielkie' and abs(n.normalized().z)>.3 else Vector((x-17,z-12,0)) if r=='wykusz' and 0 else Vector((1 if x>20 else -1,0,0))
        if r=='wykusz': zw=Vector((0,-1,0)) if x>5 else Vector((-1,0,0))
        if r=='wykusz' and abs(n.normalized().dot(zw))<.05: w0=(12.5,0) if x>5 else (0,13.4); zw=Vector((x-w0[0],z-w0[1],0))
        if n.dot(zw)<0 or True: pass
        # układ (x,z,y) -> Blender jest taki sam, więc orientacja przechodzi wprost
        L=list(P) if n.dot(zw)>=0 else list(P)[::-1]; k=len(V); V+=L; F.append(tuple(range(k,k+len(L)))); T.append('szyba-%s|%s'%(r,'szklo' if r in('wielkie','wykusz','wejscie','przedsionek','wewnetrzne') else 'okna'))
    m=siatka(V,F,T,'szyby'); uvki(m); dodaj(m,'wejscie-szyby' if wej else 'szyby','wejscie' if wej else 'szyby-ramy')
RA=[q for q in Q_['RAMY'] if 'wejscia' not in str(q[2])]; m=polacz(RA,'ramy'); uvki(m); dodaj(m,'ramy','szyby-ramy'); m=polacz([q for q in Q_['RAMY'] if 'wejscia' in str(q[2])],'wr'); uvki(m); dodaj(m,'wejscie-ramy','wejscie')
def tag0(q): return (q[2] if isinstance(q[2],str) else q[2][0]).split('|')[0]
for n in('prowadnica','kabina','drabinka'): m=suma([q for q in Q_['STAL'] if tag0(q)==n],n); uvki(m); dodaj(m,'stal-'+n,'stal-woda')
m=siatka([(x,z,D-.12) for x,z in BAS],[tuple(range(6))],'woda|basen','woda'); m.flip_normals() if m.polygons[0].normal.z<0 else 0; uvki(m); dodaj(m,'woda','stal-woda')
exec(open(K_+'stolarka.py',encoding='utf8').read())
exec(open(K_+'porecze.py',encoding='utf8').read())
# ---------- WERSJA DALEKA ----------
B=Bryly(); t='daleka|plyty'; be='daleka|beton'; B.pud(0,25.2,TEREN-.4,D+1.1,0,33.6,t); q0=20.0; B.pryzmat([(q0,f(SZ)),(SZ,f(SZ)),(KON,f(KON)),(KON,D+1.1),(q0,D+1.1)],8.4,33.6,'z',be)
for z in WYS['belki']: B.pryzmat([(25.1,f(25.1)+.5),(KON,f(KON)+.5),(KON,D-9.9),(KON-1.2,D-11.6),(SZ+4,D-32.6),(25.1,D-41.2)],8.6 if z==8.75 else z,33.4 if z>32 else z+.9,'z','daleka|deski')
B.pryzmat(PAS['obrys'][:11]+[(-.9,34.9)],*PAS['y'],'y',be) if 0 else B.pryzmat([(-.9,-1.2),(26.1,-1.2),(26.1,34.9),(21.7,34.9),(21.7,40.87),(20.37,42.2),(14.83,42.2),(13.5,40.87),(13.5,34.9),(-.9,34.9)],*PAS['y'],'y',be)
for x,p in zip(ZEBRA_F['x'],ZEBRA_F['dol']): B.pud(x,x+.6,Y(p),D-2.3,-.95,.1,be)
for a,b_ in ZEBRA_L['okna']:
    for u in(a-.32,b_): B.pud(-.75,.1,68.3,D-2.3,R(u),R(u+.32),be)
for q in BELKI: B.pud(*q,be)
B.pud(q0,KON,D-1.8,D+.9,7.1,8.5,be)
for w in WYKUSZE:
    L=luk(w)[::4]; L=L+([(L[-1][0],.15),(L[0][0],.15)] if w['n']=='front' else [(.15,L[-1][1]),(.15,L[0][1])]); I=luk(w,.3)[::4]; I=I+([(I[-1][0],.15),(I[0][0],.15)] if w['n']=='front' else [(.15,I[-1][1]),(.15,I[0][1])])
    B.pryzmat(I,Y(w['p0'])-1.6,Y(w['p1'])-.1,'y','daleka|szklo')
    if w['n']=='front': B.pryzmat(L,PAS['y'][0],Y(w['p0'])+.1,'y',be)
    else: [B.pryzmat([(.1,Y(w['p0'])-1.9),(-.12,Y(w['p0'])-1.9),(-.8,Y(w['p0'])-1.0),(-2.35,Y(w['p0'])-.5),(.1,Y(w['p0'])-.5)],R(z-.2),R(z+.2),'z',be) for z in WYK['wsp_bok']['z']]
    for p in range(w['p0'],w['p1']+1): B.pryzmat(L,Y(p)-.6,Y(p)+(.35 if p==w['p1'] else .95),'y',be)
S_=SZYB; dk='daleka|deski'; B.pryzmat(S_['A']+[(.1,25.75)],-1.0,S_['hA'],'y',dk); B.pryzmat(S_['B']+[(.1,26.65)],-1.0,S_['hB'],'y',dk); B.pryzmat([(14.4,33.5),(14.4,40.5),(15.2,41.3),(20,41.3),(20.8,40.5),(20.8,33.5)],TEREN-.4,WIEZA['top']+.4,'y',t)
for a,b_ in TYL_FILARY['x']: B.pud(a,b_,7.2,D,33.5,34.25,be)
for a,b_ in LOGGIE['p']: B.pud(25.1,25.85,Y(a)-.1,Y(b_)+.2,15.3,20.55,t)
B.pryzmat([(7.8,.1),(7.8,-2.85),(8.6,-3.6),(9.3,-3.9),(15.7,-3.9),(16.4,-3.6),(17.2,-2.85),(17.2,.1)],3.6,4.55,'y',be); B.pud(8.4,16.6,3.15,3.7,-3.3,.1,be); [B.pud(A,A+.6,-.05,3.2,-3.15,.1,be) for A in(9.5,14.9)]; B.pud(7.55,17.45,-1,0,-5.2,.1,be)
m=suma(B,'daleka'); q=bmesh.new(); q.from_mesh(m); bmesh.ops.remove_doubles(q,verts=q.verts[:],dist=2e-4); bmesh.ops.dissolve_limit(q,angle_limit=.0005,verts=q.verts[:],edges=q.edges[:],use_dissolve_boundaries=False,delimit={'MATERIAL'}); q.to_mesh(m); q.free(); T=[x.name for x in m.materials]; m.materials.clear(); [m.materials.append(mat(x.split('.')[0])) for x in T]; uvki(m); gladko(m); dodaj(m,'skorupa-daleka','daleka')
# ---------- ZAPIS ----------
LI=[]
for o in CZ: LI.append(dict(n=o.name,siatka=o.data.name,trojkaty=tr(o.data),y=round(o.location.z,3),materialy=[x.name for x in o.data.materials]))
json.dump(LI,open(K_+'czesci.json','w'),ensure_ascii=False,indent=1); g('obiekty',len(CZ),'trójkąty',sum(x['trojkaty'] for x in LI))
KO['daleka'].hide_render=True; bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=K_+'hotel.blend',compress=True); g('hotel.blend')
if 'bez' not in sys.argv:
    os.makedirs(K_+'wyp',exist_ok=True)
    def eks(naz,obs):
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in obs]; bpy.ops.export_scene.gltf(filepath=K_+'wyp/%s.glb'%naz,use_selection=True,export_format='GLB',export_yup=True,export_attributes=True,export_extras=True,export_animations=False,export_apply=False)
    KO['daleka'].hide_render=False; ob=lambda *n:[o for c in n for o in KO[c].objects]
    eks('skorupa',ob('skorupa','szyby-ramy')); eks('wejscie',ob('wejscie')); eks('dach',ob('dach','stal-woda')); eks('trzon',ob('trzon')); eks('stolarka',ob('stolarka')); eks('porecze',ob('porecze')); eks('skorupa-daleka',ob('daleka'))
    for o in KO['pietra'].objects: eks(o.name,[o])
    g('glb')
