# Kładzie tekstury na modelu model/hotel.blend (kopia ../../hotel z wejściem D w jednej bryle) i zapisuje elewacja.blend oraz hotel-elewacja.glb, hotel-dach.glb, hotel-wejscie-zastepnik.glb
# ../../v/bin/python teksturuj.py    (wcześniej: tekstury_h.py)   Oryginału nie zmienia.
import sys,os,json,math,heapq,collections
K_=os.path.dirname(os.path.abspath(__file__))+'/'; HO=K_+'model/'; sys.path.insert(0,HO); sys.path.insert(0,K_)
import bpy,bmesh,numpy as np
from mathutils import Vector
from PIL import Image
from dane import *
import eksport
os.chdir(K_); PO=json.load(open('pola.json')); PL,OKN=PO['plyty'],PO['okna']; R=lambda v:round(float(v),4)
_s=open(HO+'bryla.py',encoding='utf8').read(); from math import pi,sin,cos; exec(_s[_s.index('def luk('):_s.index('def do_sciany')])
bpy.ops.wm.open_mainfile(filepath=HO+'hotel.blend')
MA=['plyty','beton','gladki','deski','taras','basen','okna','szklo','woda','kamien-w','stopnie']; UP=Vector((0,0,1))
rh=lambda *a:(math.sin(sum(x*k for x,k in zip(a,(12.9898,78.233,37.719,53.71))))*43758.5453)%1
ZM=np.asarray(Image.open(K_+'../t/zmiennosc.png').convert('RGB'),float)[...,0]/255; from scipy.ndimage import gaussian_filter as GF; ZM=GF(ZM,9,mode='wrap'); ZM=(ZM-ZM.mean())/ZM.std()
def plama(x,z,y): return ZM[int(-y/57.6*512)%512,int((x+z)/28.8*512)%512]      # łagodna zmiana odcienia zależna tylko od miejsca w świecie: bez szwu na narożnikach
# ================= 1. JEDNA SIATKA: skorupa + fundament + szyb + dach =================
b=bmesh.new(); TAG=[]; lz=b.faces.layers.int.new('zrodlo'); lt=b.faces.layers.int.new('tag')
for zr,n in enumerate(('skorupa','fundament','szyb-wind','dach')):
    m=bpy.data.objects[n].data; k=len(b.faces); b.from_mesh(m); b.faces.ensure_lookup_table(); N=[q.name for q in m.materials]
    for i,p in enumerate(m.polygons):
        t=N[p.material_index]; 
        if t not in TAG: TAG.append(t)
        f=b.faces[k+i]; f[lt]=TAG.index(t); f[lz]=int(n=='dach')
bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=1.5e-4); b.normal_update()
cz=lambda f:TAG[f[lt]].split('|')[0]
XZ=lambda c:(c.x+12.5,c.y,c.z)      # -> x, z, y hotelu
zak=[f for f in b.faces if max(v.co.z for v in f.verts)<-1.05 or (f.calc_center_median().z<-3 and abs(f.normal.z)>.9)]
bmesh.ops.delete(b,geom=zak,context='FACES'); print('usunięte pod ziemią',len(zak))
def tnij(co,no,F):
    c,n=Vector(co),Vector(no).normalized(); F=[f for f in F if min((v.co-c).dot(n) for v in f.verts)<-1e-3 and max((v.co-c).dot(n) for v in f.verts)>1e-3]
    if F: bmesh.ops.bisect_plane(b,geom=list({v for f in F for v in f.verts})+list({e for f in F for e in f.edges})+F,dist=1e-4,plane_co=co,plane_no=no)
tnij((SZ-12.5,0,0),(1,0,0),[f for f in b.faces if f.normal.y>.99 and abs(f.calc_center_median().y-33.6)<.003 and cz(f)=='attyka'])
# siatka płyt: ściana -> fugi na piętrze
def siatka_plyt(s,p):
    if s=='front': return [0]+(FUGI['front'](2) if p<2 else FUGI['front'](min(p,33)))+[25.2]
    if s=='prawy': return [0]+FUGI['prawy'](0)+[33.6]
    if s=='lewy': return [0]+FUGI['lewy'](0)+[22.6,29.8,33.6]
    if s=='tyl' and p>33: return [0,2.15,4.3,6.5,7.6,14.4,20.8,22.4,24.5,25.2]
    if s=='tyl': return [0,3.6,7.2,10.8,14.4,20.8,21.6,25.2] if p<2 else [0,2.15,4.3,6.5,7.9,10.1,11.5,13.7,14.4,20.8,22.3,24.5,25.2]
    if s=='filar': return [0,2.15,4.3]
    if s in('wiezaL','wiezaP'): return [33.5 if p>33 else 33.6,37.05,40.5]
    if s=='wiezaT': return [16.7,20.0]

WNT=[(4.3,6.5),(7.9,10.1),(11.5,13.7),(22.3,24.5)]      # wnęki z tyłu
def sciana(f):
    """na której ścianie płyt leży ścianka; None = to nie jest ściana z płyt"""
    c,n=cz(f),f.normal; x,z,y=XZ(f.calc_center_median())
    if abs(n.z)>.01 or y<-.05 and not c.startswith('wieza'): return None
    if c.startswith('sciana') or c in('attyka','wieza','wieza-dach','dach'):
        if n.y<-.99 and abs(z)<.003: return 'front'
        if n.x>.99 and abs(x-25.2)<.003 and z<33.61: return 'prawy'
        if n.x<-.99 and abs(x)<.003 and not 22.55<z<29.85: return 'lewy'
        if n.y>.99 and abs(z-33.6)<.003 and not c.startswith('wieza') and (x<14.4 or 20.8<x<25.2): return 'tyl'
    if c in('wieza','wieza-dach'):
        if n.x<-.99 and abs(x-14.4)<.003: return 'wiezaL'
        if n.x>.99 and abs(x-20.8)<.003: return 'wiezaP'
        if n.y>.99 and abs(z-41.3)<.003 and x>16.7: return 'wiezaT'
    if c=='filar-tyl' and n.y>.99 and x<4.3: return 'filar'
wsp=lambda s,co:co.y if s in('prawy','lewy','wiezaL','wiezaP') else co.x+12.5
for y in (D,D+H,D+2*H,D+3*H): tnij((0,0,y),(0,0,1),[f for f in b.faces if abs(f.normal.z)<.01 and (sciana(f) or cz(f) in('szyb','wieza','wieza-dach') or f.normal.x>.99 and f.calc_center_median().x>34.69)])
for s in ('front','prawy','lewy','tyl','filar','wiezaL','wiezaP'):
    os_=s in('prawy','lewy','wiezaL','wiezaP')
    for p in range(-1,36):
        F=[f for f in b.faces if sciana(f)==s and math.floor(f.calc_center_median().z/H+1e-4)==p]
        for u in siatka_plyt(s,p)[1:-1]: F=[f for f in F if f.is_valid]; tnij((0,u,0) if os_ else (u-12.5,0,0),(0,1,0) if os_ else (1,0,0),F); F=[f for f in b.faces if sciana(f)==s and math.floor(f.calc_center_median().z/H+1e-4)==p]
# odcisk desek: żebra pocięte na poziomach pięter (tam jest przerwa robocza), spody pasów na odcinki o jednym kierunku desek
for p in range(4,35): tnij((0,0,p*H),(0,0,1),[f for f in b.faces if cz(f)=='zebro' and abs(f.normal.z)<.02])
for z in (0,18,33.6,40.5): tnij((0,z,0),(0,1,0),[f for f in b.faces if cz(f)=='pas' and f.normal.z<-.9])
# fugi pasa od frontu liczone od osi wykusza (12,5): jedna pośrodku łuku, dwie na jego bokach, dalej symetrycznie w obie strony
for x in (1.7,5.3,8.9,12.5,16.1,19.7,23.3): tnij((x-12.5,0,0),(1,0,0),[f for f in b.faces if cz(f)=='pas' and f.normal.z<-.9 and f.calc_center_median().y<0])
# ---- WEJŚCIE D w bryle: kamień i stopnie pocięte na płyty projektanta, UV i odcień przeniesione z jego siatki
with bpy.data.libraries.load(K_+'../surowa/wejscie.blend') as (zr_,do_): do_.objects=[n for n in zr_.objects if n.startswith('wejscie-')]
WZ=[]; WO={o.name.split('.')[0]:o for o in do_.objects}
for n_ in ('wejscie-bryla','wejscie-schody'):
    m=WO[n_].data; U_=m.uv_layers[0].data; T_=m.color_attributes[0].data
    for p in m.polygons:
        q=m.materials[p.material_index].name.split('.')[0]
        if q in('kamien-w','stopnie'): WZ.append((q,p.normal.copy(),[m.vertices[i].co.copy() for i in p.vertices],[U_[i].uv.copy() for i in p.loop_indices],T_[p.loop_start].color[0]))
def plaszcz(f): return [w for w in WZ if w[1].dot(f.normal)>.999 and abs((f.calc_center_median()-w[2][0]).dot(f.normal))<.012]
KAM=lambda f:cz(f)=='wej-mur' and abs(f.normal.z)<.1; STO=lambda f:cz(f)=='wej-schody' and (f.normal.z>.9 or f.normal.y<-.9) and f.calc_center_median().z>-.61
for x in (-4.5,4.5): tnij((x,0,0),(1,0,0),[f for f in b.faces if cz(f) in('wej-schody','wej-policzek')])
for k in range(1,8): tnij((0,0,k*.45),(0,0,1),[f for f in b.faces if KAM(f)])
for z in [-4.5+.9*k for k in range(1,5)]: tnij((0,z,0),(0,1,0),[f for f in b.faces if STO(f) and f.normal.z>.9])
tnij((0,0,-.6),(0,0,1),[f for f in b.faces if cz(f) in('wej-schody','wej-policzek') and abs(f.normal.z)<.1])
for q,n,P,_,_ in WZ:
    os2=0 if abs(n.x)<.5 else 1; os1=1 if n.z>.9 else 2; lo,hi=min(p[os1] for p in P),max(p[os1] for p in P); no=Vector([float(i==os2) for i in range(3)])
    for u in (min(p[os2] for p in P),max(p[os2] for p in P)):
        if os2==1 and u>-.02: continue
        co=[0,0,0]; co[os2]=u; tnij(co,no,[f for f in b.faces if (KAM(f) if q=='kamien-w' else STO(f)) and f.normal.dot(n)>.999 and abs((f.calc_center_median()-P[0]).dot(n))<.012 and lo-.01<f.calc_center_median()[os1]<hi+.01])
def z_wejscia(f):
    c=f.calc_center_median(); W=plaszcz(f); od=lambda w:sum(max(0,min(p[i] for p in w[2])-c[i],c[i]-max(p[i] for p in w[2]))**2 for i in range(3))
    q,n,P,U,t=min(W,key=od); e1,e2=P[1]-P[0],P[3]-P[0]; a,h=e1.dot(e1),e2.dot(e2)
    maluj(f,q,lambda co:U[0]+(U[1]-U[0])*((co-P[0]).dot(e1)/a)+(U[3]-U[0])*((co-P[0]).dot(e2)/h),1.); t=max(0,min(1,t))
    for l in f.loops: l[kol]=(t,t,t,1)
    return od(min(W,key=od))
# sufit nad podestem w kracie ok. 0,45 m, żeby blask lamp zmieścił się w kolorze wierzchołków
SUF=lambda f:cz(f)=='wej-dach' and f.normal.z<-.99 and abs(f.calc_center_median().z-3.15)<.003
for x in (-2.4,-1.95,-1.5,-1.05,-.6,-.15,.3,.75,1.2,1.65,2.1,2.4): tnij((x,0,0),(1,0,0),[f for f in b.faces if SUF(f)])
for z in (-3.15,-2.7,-2.2,-1.75,-1.3,-.8,-.3): tnij((0,z,0),(0,1,0),[f for f in b.faces if SUF(f) and abs(f.calc_center_median().x)<2.4])
# pola barwy we wnękach: granica dokładnie na poziomie parapetu (okno zajmuje całą szerokość wnęki)
for p in range(1,34):
    tnij((0,0,p*H+.95),(0,0,1),[f for f in b.faces if sciana(f)=='lewy' and any(a-.02<f.calc_center_median().y<c+.02 for a,c in ZEBRA_L['okna'])]); tnij((0,0,p*H+1.),(0,0,1),[f for f in b.faces if sciana(f)=='tyl' and any(a<f.calc_center_median().x+12.5<c for a,c in WNT)])
# boczny wykusz: pośrodku ćwiartki (między fugami i=5 i 10) pas betonu dostaje linię odbicia tekstury, więc nic się nie rozciąga
LU={w['n']:luk(w) for w in WYKUSZE}; DLU={n:[0]+list(np.cumsum([math.dist(p,q) for p,q in zip(L,L[1:])])) for n,L in LU.items()}
def na_luku(L,s,Dl):
    i=min(max(int(np.searchsorted(Dl,s))-1,0),19); t=(s-Dl[i])/(Dl[i+1]-Dl[i]); return [L[i][k]+t*(L[i+1][k]-L[i][k]) for k in (0,1)],i
for w in WYKUSZE:
    L,Dl=LU[w['n']],DLU[w['n']]
    for k in (5,10):
        (px_,pz_),i=na_luku(L,(Dl[k]+Dl[k+5])/2,Dl); d=(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]); y0=Y(w['p0'])-.55
        tnij((px_-12.5,pz_,0),(d[0],d[1],0),[f for f in b.faces if cz(f) in('wykusz','pas') and abs(f.normal.z)<.01 and max(abs((v.co.x+12.5-L[i][0])*d[1]-(v.co.y-L[i][1])*d[0]) for v in f.verts)<.004 and f.calc_center_median().z>(y0 if w['n']=='bok' else 0)])
# fazki 2 cm: tylko tam, gdzie gość podchodzi blisko (narożniki parteru do pierwszej fugi, noski stopni, krawędź rampy)
FAZ=set(); lf=b.faces.layers.int.new('fazka'); FZ=.02
for x0,z0,sx,sz in ((0,0,1,1),(25.2,0,-1,1),(25.2,33.6,-1,-1),(0,33.6,1,-1)):      # narożnik: dwa paski ścian po 2 cm zastępuje jedna skośna ścianka z domknięciem u góry i u dołu
    X0=x0-12.5; war=lambda f:f.calc_center_median().z<3.6 and f.calc_center_median().z>0 and sciana(f)
    tnij((X0+sx*FZ,0,0),(1,0,0),[f for f in b.faces if war(f) and abs(f.normal.y)>.99 and abs(f.calc_center_median().y-z0)<.002]); tnij((0,z0+sz*FZ,0),(0,1,0),[f for f in b.faces if war(f) and abs(f.normal.x)>.99 and abs(f.calc_center_median().x-X0)<.002])
    P=[f for f in b.faces if war(f) and all(abs(v.co.x-X0)<FZ+.001 and abs(v.co.y-z0)<FZ+.001 for v in f.verts)]; A=sorted({v for f in P for v in f.verts if abs(v.co.y-z0)<1e-3 and abs(v.co.x-X0)>.01},key=lambda v:v.co.z); C=sorted({v for f in P for v in f.verts if abs(v.co.x-X0)<1e-3 and abs(v.co.y-z0)>.01},key=lambda v:v.co.z); N=sorted({v for f in P for v in f.verts if abs(v.co.x-X0)<1e-3 and abs(v.co.y-z0)<1e-3},key=lambda v:v.co.z)
    assert abs(sum(f.calc_area() for f in P)-2*FZ*3.6)<1e-3,('fazka',x0,z0,sum(f.calc_area() for f in P)); zr,tg=P[0][lz],P[0][lt]; bmesh.ops.delete(b,geom=P,context='FACES')
    for V,k in ((A+C[::-1],Vector((-sx,-sz,0))),([A[-1],C[-1],N[-1]],Vector((0,0,-1))),([A[0],C[0],N[0]],Vector((0,0,1)))):
        q=b.faces.new(V); q.normal_update(); (q.normal.dot(k)<0) and q.normal_flip(); q[lz],q[lt],q[lf]=zr,tg,1; q.smooth=False
for f in FAZ:
    if f.is_valid: f[lf]=1
for v in b.verts:       # dno szybu leży na poziomie ziemi: 2 cm niżej, żeby się z nią nie przenikało
    if abs(v.co.z+.6)<1e-3 and v.link_faces and all(cz(f)=='fundament' for f in v.link_faces) and v.co.x<-12.4: v.co.z-=.02
LBAS=[]                 # ściany niecki na grubości stropu dachu: w modelu należą do piętra 33, tu dodane 2 mm przed nimi
for (x0,z0),(x1,z1) in zip(BAS,BAS[1:]+BAS[:1]):
    d=Vector((x1-x0,z1-z0,0)).normalized(); n=Vector((-d.y,d.x,0)); y0,y1=D-.45,D+.01; p=[Vector((x-12.5,z,y))+n*.002 for x,z,y in ((x0,z0,y0),(x1,z1,y0),(x1,z1,y1),(x0,z0,y1))]; q=b.faces.new([b.verts.new(c) for c in p]); q.normal_update(); (q.normal.dot(n)<0) and q.normal_flip(); q[lt]=TAG.index('niecka|basen'); q[lz]=1
b.normal_update(); krzywe=[f for f in b.faces if len(f.verts)>3 and max(abs((v.co-f.verts[0].co).dot(f.normal)) for v in f.verts)>.003]; print('niepłaskie ścianki',len(krzywe),[TAG[f[lt]] for f in krzywe][:8])
# ================= 2. OTWORY W ŚCIANACH (do wyboru pola i do kontroli) =================
OT=collections.defaultdict(list); sz_=bpy.data.objects['szyby'].data
for p in sz_.polygons:
    P=[sz_.vertices[i].co for i in p.vertices]; n=p.normal; r=sz_.materials[p.material_index].name.split('|')[0][6:]
    if r in('wewnetrzne','wykusz','pawilon'): continue
    s='wiezaT' if r=='wieza' else 'front' if n.y<-.99 and r.startswith('szcz') or r=='szerokie' and n.y<0 else 'tyl' if r=='szerokie' else 'prawy' if n.x>.99 and P[0].x<13 else 'lewy' if n.x<-.99 else None
    if s: u=[wsp(s,q) for q in P]; v=[q.z for q in P]; OT[s].append((R(min(u)),R(max(u)),R(min(v)),R(max(v))))
OT['front'].append((10.9,14.1,0,3.1)); OT['wiezaP'].append((33.95,35.5,0,2.3)); dr=[d for d in json.load(open(HO+'drzwi.json'))['drzwi'] if d['zewn'] and d['typ'] not in('przejscie','wejscie') and not(14.4<d['x']<20.4 and d['z']>33.4)]
for d in dr:
    y=d['pietro']*H
    if d['os']=='x' and abs(d['z']-33.45)<.3 and d['pietro']<34: OT['tyl'].append((d['x']-d['szer_mur']/2,d['x']+d['szer_mur']/2,y,y+d['wys_mur']))
json.dump(OT,open('rob/otwory.json','w'))
# ================= 3. UV, MATERIAŁ, ODCIEŃ =================
uv=b.loops.layers.uv.verify(); LM=b.faces.layers.int.new('mat'); uv=b.loops.layers.uv.verify(); kol=b.loops.layers.float_color.new('ton'); mt={}
def maluj(f,m,fu,ton,pl=.013):
    mt[f]=m
    for l in f.loops:
        l[uv].uv=fu(l.vert.co); x,z,y=XZ(l.vert.co); t=max(0,min(1,ton*(1+pl*plama(x,z,y))))**2.2; l[kol]=(t,t,t,1)
def osie(n):    # dwie osie w płaszczyźnie ścianki: pozioma i w górę stoku
    if n.z>.98 or n.z<-.999: return Vector((1,0,0)),Vector((0,1,0))
    t=UP.cross(n).normalized(); return t,n.cross(t).normalized()
def plasko(f,m,ton,kaf=3.6,du=0,dv=0,obr=False,pl=.013):
    t,g=osie(f.normal); h=(lambda c:Vector((c.x+12.5,c.y,c.z)))
    maluj(f,m,(lambda c:(h(c).dot(g)/kaf+dv,h(c).dot(t)/kaf+du)) if obr else (lambda c:(h(c).dot(t)/kaf+du,h(c).dot(g)/kaf+dv)),ton,pl)
wyb={}; PLY=[]   # (ściana, piętro, nr) -> (pole, odbicie)
ARG={}; SZUM=[0,0]
def pole_plyty(s,p,i,a,e,na,ne):
    """pole atlasu, odbicie i wycinek [A,E] pola w metrach; na/ne: brzeg bez fugi (narożnik bryły), tam pole wolno przyciąć, więc płyta jest w skali 1:1"""
    k=(s,p,i)
    if k in wyb: return wyb[k]
    ARG[k]=(s,p,i,a,e,na,ne); w=e-a; y=p*H; ot=[o for o in OT[s] if o[1]>a+.02 and o[0]<e-.02 and o[3]>y+.02 and o[2]<y+H-.02]; K=[]
    for n,q in PL.items():
        z=q['szer']-w; r=1
        if (na or ne) and .04*(na+ne)<=z<=.75*(na+ne) and w>1.2: A,E_=(z/2,z/2+w) if na and ne else (z,q['szer']) if na else (0,w)
        elif .945<(w/(q['szer']-WC*(na+ne)))<1.055: A,E_=WC*na,q['szer']-WC*ne; r=w/(E_-A)
        else: continue
        for od in (0,1):
            zle=0
            for hx,hy in q['otw']:
                hx=q['szer']-hx if od else hx
                if not A-.06<hx<E_+.06: continue
                if hx<A+.06 or hx>E_-.06: zle=1
                hx=a+(hx-A)*r
                for o in ot:
                    if o[0]-.09<hx<o[1]+.09 and o[2]-.09<y+hy<o[3]+.09 and not(o[0]+.07<hx<o[1]-.07 and o[2]+.07<y+hy<o[3]-.07): zle=1
            if zle: continue
            ja=lambda z:wyb.get(z,(0,0))[:2]==(n,od); sas=4*sum(map(ja,((s,p,i-1),(s,p-1,i),(s,p,i+1),(s,p+1,i))))+1.5*(ja((s,p-1,i-1))+ja((s,p-1,i+1)))+.7*ja((s,p-2,i))
            K.append((sas+(1.5 if q['typ']=='P' and ot else 0)+(1.2 if q['typ']!='P' and not ot and w>3.5 else 0)+abs(r-1)*4+rh(p,i,len(n)+ord(n[0]),od+len(s))*.4+SZUM[0]*rh(SZUM[1],p+i*7,ord(n[0])+len(n)*3+ord(n[1]),od),n,od,A,E_))
    if not K: ARG.pop(k); return None
    if len({q[1] for q in K})==1 and len(K)==2: K=[(9*(q[2]!=(p+i)%2),)+q[1:] for q in K]      # jedno pasujące pole: odbicie na przemian
    wyb[k]=min(K)[1:]; return wyb[k]
BRZEG={'front':(0,25.2),'prawy':(0,),'lewy':(0,),'tyl':(),'filar':(0,4.3),'wiezaL':(40.5,),'wiezaP':(40.5,),'wiezaT':(16.7,20.0)}; WC=.045      # na narożniku bryły płyta nie ma fugi: brzeg pola zaczyna się 4,5 cm dalej
def plyta(f,s,tylko=False):
    c=f.calc_center_median(); p=math.floor(c.z/H+1e-4); G=siatka_plyt(s,p); u=wsp(s,c); i=max(k for k in range(len(G)-1) if G[k]<=u+1e-4) if u>=G[0] else 0; a,e=G[i],G[i+1]
    if min(wsp(s,v.co) for v in f.verts)<a-.03 or max(wsp(s,v.co) for v in f.verts)>e+.03: print('UWAGA ścianka przez fugę',s,p,a,e,[tuple(round(q,2) for q in XZ(v.co)) for v in f.verts][:5])
    nar=BRZEG[s]+((33.6,) if s in('prawy','lewy') and p<2 else ())+((0,25.2) if s=='tyl' and p<2 else ())+((a,e) if s=='tyl' and 2<=p<34 else ()); q=pole_plyty(s,p,i,a,e,int(a in nar),int(e in nar))
    if not q: return False
    if tylko: return True
    n,od,A,E_=q; P_=PL[n]
    def fu(co):
        X=min(E_,max(A,A+(wsp(s,co)-a)/(e-a)*(E_-A))); X=P_['szer']-X if od else X; return ((P_['x']+X*1024/7.2)/2048,1-(P_['y']+(1-min(1,max(0,(co.z-p*H)/H)))*512)/1024)
    maluj(f,'plyty',fu,.91*(1+.018*(2*rh(p,i,ord(s[0])+len(s))-1)) if s!='filar' else .97,.013); PLY.append((s,p,i)); return True
def rozwin(F,m,ton,obr=False,zeruj=None,losuj=True,pl=.013):
    """rozwija pionowe ścianki po obwodzie: długość ciągła na każdym łagodnym załamaniu; m=beton: fuga na poziomach pięter; obr: fugi pionowe co 3,6 m"""
    F=set(F); wid={}
    for f0 in sorted(F,key=lambda f:(-max(abs(f.normal.x),abs(f.normal.y)),-f.calc_area())):
        if f0 in wid: continue
        t=UP.cross(f0.normal); sk=0 if zeruj else rh(R(f0.normal.x),R(f0.normal.y),round((f0.calc_center_median().dot(f0.normal))*2)/2)*3.6
        if zeruj: sk=zeruj(f0)
        wid[f0]=(t,sk); H_=[(0,0,f0)]; n=0
        while H_:
            _,_,f=heapq.heappop(H_); t,o=wid[f]
            for e in f.edges:
                pion=abs(e.verts[0].co.z-e.verts[1].co.z)>1e-3
                for g in e.link_faces:
                    if g is f or g not in F or g in wid: continue
                    an=g.normal.angle(f.normal)
                    if zeruj and an>.9 or an>1.7 or (an>.01 and not pion): continue
                    tg=UP.cross(g.normal); v=e.verts[0].co; wid[g]=(tg,v.dot(t)+o-v.dot(tg)); n+=1; heapq.heappush(H_,(round(an,2),n,g))
    if obr and m=='deski':      # deski leżą wzdłuż elementu; każdy odcinek 3,6 m to osobny szalunek (inne deski), a odcinki przy narożnikach mają te same poziomy desek z obu stron
        GR=collections.defaultdict(list); kl=lambda f:(R(f.normal.x*10)//1,R(f.normal.y*10)//1,round(f.calc_center_median().dot(f.normal)*20))
        for f,(t,o) in wid.items(): W_=[v.co.dot(t)+o for v in f.verts]; GR[kl(f)].append([min(W_),max(W_)])
        for q in GR.values():       # ciągłe odcinki od narożnika do narożnika
            q.sort(); X=[]
            for a,c in q:
                if X and a<X[-1][1]+.02: X[-1][1]=max(X[-1][1],c)
                else: X.append([a,c])
            q[:]=X
        for f,(t,o) in wid.items():
            W_=[v.co.dot(t)+o for v in f.verts]; ga,gb=next(q for q in GR[kl(f)] if q[0]-.01<=min(W_) and max(W_)<=q[1]+.01); C_=[f]; n0=f.normal.copy()
            for k in range(math.floor(min(W_)/3.6)+1,math.ceil(max(W_)/3.6)):
                X=bmesh.ops.bisect_plane(b,geom=C_+list({v for q in C_ for v in q.verts})+list({e for q in C_ for e in q.edges}),dist=1e-4,plane_co=t*(k*3.6-o),plane_no=t)['geom']; C_=[q for q in X if isinstance(q,bmesh.types.BMFace) and q.normal.angle(n0,9)<.01]
            for q in C_:
                k=math.floor((q.calc_center_median().dot(t)+o)/3.6); dv=0 if k*3.6<ga+.02 or (k+1)*3.6>gb-.02 else round(rh(k,R(abs(n0.x)),R(ga))*30)/30
                maluj(q,m,lambda c:((c.dot(t)+o)/3.6,c.z/3.6+dv),ton*(1+.02*(2*rh(k,4.4)-1)),pl)
        return
    for f,(t,o) in wid.items():
        p=math.floor(f.calc_center_median().z/H+1e-4); d=rh(p,round(rh(R(f.normal.x*0))*9))*3.6 if losuj else 0; d=(round(rh(p,2.7)*30)/30)*3.6 if m=='deski' else d; od=1
        if obr: maluj(f,m,lambda c:(c.z/3.6+.07,(c.dot(t)+o)/3.6),ton,pl)
        elif m=='deski': maluj(f,m,lambda c:(c.z/3.6,(c.dot(t)+o+d)/3.6),ton*(1+.02*(rh(p,8.1)*2-1)),pl)
        else: maluj(f,m,lambda c:((c.dot(t)+o+d)/3.6,c.z/3.6),ton,pl)
G=collections.defaultdict(list); un=Vector((22,0,25)).normalized(); up_=Vector((-25,0,22)).normalized(); q0=Vector((SZ-12.5,0,D-34))
_kol=lambda f:(lambda s,c:(s,math.floor(c.z/H+1e-4),wsp(s,c)) if s else ('~',0,0))(sciana(f),f.calc_center_median())
for F_ in sorted(b.faces,key=_kol): (not F_[lf]) and sciana(F_) and plyta(F_,sciana(F_),True)
for _ in range(4):      # poprawki: żadne dwie sąsiednie płyty nie są takie same
    for k_ in sorted(ARG): a_=ARG[k_]; wyb.pop(k_); pole_plyty(*a_)
def zle_():
    return [k for k in sorted(ARG) if any(wyb.get(z,(0,))[:2]==wyb[k][:2] for z in ((k[0],k[1]+1,k[2]),(k[0],k[1],k[2]+1)))]
for it in range(300):
    Z=zle_()
    if not Z: break
    for s_,p_,i_ in Z:
        SZUM[:]=[9,it+1]
        for k_ in ((s_,p_,i_),(s_,p_+1,i_),(s_,p_,i_+1)): 
            if k_ in ARG: wyb.pop(k_); a_=ARG[k_]; pole_plyty(*a_)
        SZUM[:]=[0,0]
        for k_ in ((s_,p_,i_),(s_,p_+1,i_),(s_,p_-1,i_),(s_,p_,i_-1),(s_,p_,i_+1),(s_,p_+2,i_)):
            if k_ in ARG: wyb.pop(k_); a_=ARG[k_]; pole_plyty(*a_)
print('takie same płyty obok siebie po poprawkach',len(zle_()),[(k,wyb[k][:2],[wyb.get((k[0],k[1]+a,k[2]+c),0) for a,c in ((1,0),(-1,0),(0,1),(0,-1))]) for k in zle_()],'po krokach',it)
for F_ in sorted(b.faces,key=_kol):
    c,n=cz(F_),F_.normal; x,z,y=XZ(F_.calc_center_median()); s=sciana(F_); pion=abs(n.z)<.02
    if F_[lf]: plasko(F_,'taras' if c in('stopnie','dostawy','cokol') else 'gladki',.93); continue
    if s and plyta(F_,s): continue
    if c=='kratka':
        kr=next((k for k in ('kr0','kr1') if n.y>.99 and abs(F_.calc_area()-OKN[k]['szer']*OKN[k]['wys'])<.05),None)
        if kr: q=OKN[kr]; xs=[v.co.x for v in F_.verts]; zs=[v.co.z for v in F_.verts]; maluj(F_,'okna',lambda co:((q['x']+(co.x-min(xs))/(max(xs)-min(xs))*q['w'])/2048,1-(q['y']+(max(zs)-co.z)/(max(zs)-min(zs))*q['h'])/2048),.95,0); continue
    if c=='wej-mur' and KAM(F_) or STO(F_):
        if z_wejscia(F_)>.36 and z<-.1: print('UWAGA wejście bez wzoru',c,x,z,y)
        continue
    if c.startswith('wej-'):
        if c=='wej-schody' and abs(x-12.5)<4.5: plasko(F_,'gladki',.9); continue
        G['wejd' if pion and c=='wej-dach' else 'wejp' if pion else 'wejs'].append(F_)
        if not pion: plasko(F_,'gladki',.98,du=.13,dv=.21,obr=c=='wej-policzek')
        continue
    if c=='cokol' and pion: G['cok'].append(F_); continue
    if c in('kratka','prog'): q=OKN['kol-grafit' if c=='kratka' else 'kol-stal']; maluj(F_,'okna',lambda co:((q['x']+8)/2048,1-(q['y']+8)/2048),.9,0); continue
    if c=='niecka': plasko(F_,'basen',.98,1.8,pl=.02); continue
    if c=='dach' and pion and (x>47.19 or z>33.59 and x>25.2 or z<8.41 and x>25.2 and y>0): G['wys'].append(F_); continue
    if c=='dach' and pion: G['reszta'].append(F_); continue
    if c in('cokol','stopnie','dostawy','dach') or n.z>.99 and abs(y-D)<.002 and F_[lz]: plasko(F_,'taras',.88 if c=='cokol' else 1.,dv=(.25 if c=='cokol' and pion else 0)); continue
    if c=='donica' and n.z>.9 and y<D+1: q=OKN['kol-ziemia']; maluj(F_,'okna',lambda co:((q['x']+8)/2048,1-(q['y']+8)/2048),1,0); continue
    if c=='szyb' and pion: G['szyb'].append(F_); continue
    if c in('wys-belka','wys-listwa'):      # deski wzdłuż skosu; przerwa robocza co 3,6 m liczona wzdłuż skosu, wspólna dla wszystkich belek i ich boków
        
        if abs(n.x)>.99: G['wys'].append(F_); continue
        nr=round(z/3.1)*.31; bok=abs(n.y)>.9; maluj(F_,'deski',(lambda co:((co-q0).dot(un)/3.6,(co-q0).dot(up_)/3.6+nr)) if bok else (lambda co:((co-q0).dot(un)/3.6/max(.93,min(1,abs(osie(n)[1].dot(un)))) if 0 else (co-q0).dot(un)/3.6,co.y/3.6+nr)),.97) if abs(n.x)<.99 else plasko(F_,'deski',.97,obr=True); continue
    if (c=='wykusz' or c=='pas' and 7.79<x<17.21 and z<-1.19 and abs(n.y)<.9999 or c=='pas' and z<-1.3) and pion: 
        w=WYKUSZE[0] if x>5 else WYKUSZE[1]; L,Dl=LU[w['n']],DLU[w['n']]; k=None
        for i in range(20):
            d=(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]); l=math.hypot(*d)
            if all(abs((v.co.x+12.5-L[i][0])*d[1]-(v.co.y-L[i][1])*d[0])/l<.004 and -.01<((v.co.x+12.5-L[i][0])*d[0]+(v.co.y-L[i][1])*d[1])/l<l+.01 for v in F_.verts): k=i
        if k is not None and (y>Y(w['p0'])-.52 or c=='pas'):
            d=(L[k+1][0]-L[k][0],L[k+1][1]-L[k][1]); l=math.hypot(*d); p=w['p0'] if y<Y(w['p0'])+1 else math.floor((y+.9)/H); lp=rh(p,3.3+x*0)
            sm=Dl[k]+((x-L[k][0])*d[0]+(z-L[k][1])*d[1])/l; a,e=(None,Dl[5]) if k<5 else (Dl[5],Dl[10]) if k<10 else (Dl[10],Dl[15]) if k<15 else (Dl[15],None)
            def fv(co):
                s_=Dl[k]+((co.x+12.5-L[k][0])*d[0]+(co.y-L[k][1])*d[1])/l
                if a is None: return e-s_
                if e is None: return s_-a
                return s_-a if sm<(a+e)/2 else e-s_
            maluj(F_,'beton',lambda co:(co.z/3.6+lp,fv(co)/3.6),.97*(1+.012*(2*rh(p,5.5)-1)),.013); continue
        G['pas' if c=='pas' else 'wyk'].append(F_); continue
    if c=='wykusz' and x<0 and y<46.4 and abs(n.y)<.01 and n.z<-.02:      # łuk pod wspornikami bocznego wykusza: tekstura rozwinięta po łuku
        q=WYK['wsp_bok']; LK=[Vector((-12.5-q['x']+(q['x']-.12)*math.cos(pi/2*i/q['N']),Y(13)-q['scian']+(q['scian']-q['koniec'])*math.sin(pi/2*i/q['N']))) for i in range(q['N']+1)]
        def dl(co):
            p_=Vector((co.x,co.z)); i=min(range(q['N']),key=lambda i:(p_-LK[i]).length+(p_-LK[i+1]).length-(LK[i]-LK[i+1]).length); return sum((LK[j+1]-LK[j]).length for j in range(i))+(p_-LK[i]).length
        maluj(F_,'gladki',lambda co:(co.y/3.6,dl(co)/3.6),.96); continue
    if c=='zebro' and not pion: plasko(F_,'deski',.97,obr=True); continue
    if c=='wys-poprzeczka': o_=osie(n)[1]; maluj(F_,'deski',lambda co:(co.y/3.6,co.dot(o_)/3.6),.97); continue
    if c in('pas','belka-gorna') and n.z<-.9:
        wz=(c=='pas' and 0<z<33.6) or (c=='pas' and 34.3<z<40.5 and 14.3<x<20.9) or (c=='belka-gorna' and x<5); z0=0 if z<18 else 33.6 if z<34.3 else 40.5
        maluj(F_,'deski',(lambda co:((co.y-z0)/3.6,co.x/3.6)) if wz else (lambda co:((co.x+(0 if c=='pas' and z<0 else 12.5))/3.6,co.y/3.6)),.97); continue
    if pion and c=='pas': G['pas'].append(F_); continue
    if pion and c=='belka-gorna' and (n.y>.9 or n.x>.9 and x<1): plasko(F_,'gladki',.96,du=.13,dv=.21); continue
    if pion and c=='belka-gorna' and x>47.1 and n.x>.9: G['wys'].append(F_); continue
    if pion and c=='belka-gorna': G['belF' if x<18.1 and z<.1 and x>7 else 'belL' if x<5 else 'belW'].append(F_); continue
    if c=='loggia' and n.x>.99 and x>25.84 and F_.calc_center_median().z%H>.1: maluj(F_,'beton',lambda co:(co.z/3.6+rh(math.floor((y+.2)/H),1.9),(co.y-17.925)/3.6),.97); continue
    if c in('pawilon','pawilon-dach') and n.y>.99 and z>33.59: G['reszta'].append(F_); continue
    if pion and c in('zebro','wys-front','wys-tyl','wys-koniec','filar-tyl','wieza','wieza-dach','sciana-lewa','sciana-prawa','sciana-front','sciana-tyl','attyka') and not(c=='attyka' and not(n.y>.99 and x>25.2 or n.x>.99 and x>47.1)) and y>-.01:
        G['wys' if c.startswith('wys') else 'zeb' if c=='zebro' else 'fil' if c=='filar-tyl' else 'reszta'].append(F_); continue
    plasko(F_,'gladki',{'oscieze':.92,'wys-spod':.93,'wys-poprzeczka':.95,'wykusz':.96,'pas':1.,'loggia':.95,'pawilon':.95,'attyka':.96}.get(c,.95),du=.13,dv=.21)
# ościeże w jednej płaszczyźnie z filarem albo żebrem dostaje jego beton i odcień: bez zmiany materiału pośrodku ściany
for _ in range(4):
    for g in ('fil','zeb','wys','reszta'):
        S_=set(G[g])
        for f0 in list(G[g]):
            for e in f0.edges:
                for q in e.link_faces:
                    if q not in S_ and abs(q.normal.z)<.02 and q.normal.angle(f0.normal,9)<.01 and mt.get(q)=='gladki' and not q[lf]: S_.add(q); G[g].append(q); mt[q]='beton'
rozwin(G['szyb'],'deski',.97); rozwin(G['wejd'],'gladki',.99,True); rozwin(G['wejp'],'gladki',.98,True); rozwin(G['cok'],'gladki',.97,True); rozwin(G['wyk'],'gladki',.96,losuj=False); rozwin(G['zeb'],'deski',1.); rozwin(G['fil'],'beton',.97); rozwin(G['wys'],'beton',.95); rozwin(G['reszta'],'beton',.92)
bok_=lambda sr:(lambda f0:-sr*(UP.cross(f0.normal)).dot(Vector((1,0,0)) if abs(f0.normal.y)>.7 else Vector((0,1,0)))+(12.5*UP.cross(f0.normal).x))
rozwin(G['pas'],'deski',1.,True,lambda f:bok_(12.5 if f.normal.y<-.7 else 0)(f)); rozwin(G['belF'],'deski',1.,True,bok_(12.5)); rozwin(G['belL'],'deski',1.,True,lambda f:bok_(13.35 if abs(f.normal.x)>.7 else 1.2)(f)); rozwin(G['belW'],'deski',1.,True,lambda f:bok_(25.2 if abs(f.normal.y)>.7 else 5.4)(f))
assert len(mt)==len(b.faces),(len(mt),len(b.faces))
def strefa(f):
    c,s,n=cz(f),sciana(f),f.normal; x,z,y=XZ(f.calc_center_median()); m=mt[f]
    if m in('okna','taras','basen','kamien-w','stopnie'): return 0
    if c=='cokol': return 2
    if any(a<=y/H<e for a,e in LOGGIE['p']) and LOGGIE['z'][0]<z<LOGGIE['z'][1] and (s=='prawy' or c=='loggia' and abs(n.y)>.99 and 25.2<x<25.84 and LOGGIE['z'][0]+.01<z<LOGGIE['z'][1]-.01): return 1
    if c in('szyb','pas') or c.startswith('wieza') or s in('wiezaL','wiezaP','wiezaT'): return 3
    if s=='lewy' and y>68.4 and any(a-.02<z<e+.02 for a,e in ZEBRA_L['okna']): return 4 if y%H<.96 else 5
    if s=='tyl' and 7.2<y<D-.65 and any(a<x<e for a,e in WNT): return 4 if y%H<1.01 else 5
    if s=='front' and any(a+.6<x<e and (y>p*H and y<68.4 or y>97.2) for a,e,p in zip(ZEBRA_F['x'],ZEBRA_F['x'][1:],ZEBRA_F['dol'][1:])): return 4
    return 0
# lekkie przybrudzenie pod parapetami: pas 0,7 m pod oknem, u góry o 7% ciemniejszy, na dole zanika (kolor wierzchołków)
ZA=[]
for f in b.faces: f[LM]=MA.index(mt[f])
for s_,os2 in (('front',0),('prawy',1)):
    X_=[w for w in OT[s_] if w[2]%H>.6 and w[1]-w[0]>1.4 and not(s_=='prawy' and LOGGIE['z'][0]-.1<w[0]<LOGGIE['z'][1])]; no2=[(1,0,0),(0,1,0)][os2]; pz=collections.defaultdict(list)
    for w in X_: pz[round(w[2],3)].append(w)
    for y0,L_ in pz.items():
        q0=lambda: [f for f in b.faces if y0-.72<f.calc_center_median().z<y0 and sciana(f)==s_ and MA[f[LM]]=='plyty' or False]
        for y_ in (y0-.7,y0): tnij((0,0,y_),(0,0,1),[f for f in b.faces if min(v.co.z for v in f.verts)<y_<max(v.co.z for v in f.verts) and sciana(f)==s_ and MA[f[LM]]=='plyty'])
        for w in L_:
            for u in w[:2]: co=[0,0,0]; co[os2]=u-12.5*(os2==0); tnij(co,no2,[f for f in q0() if min(v.co[os2] for v in f.verts)<co[os2]<max(v.co[os2] for v in f.verts)])
            for f in q0():
                c_=f.calc_center_median()[os2]+12.5*(os2==0)
                if w[0]<c_<w[1]:
                    for l in f.loops:
                        t_=max(0,min(1,(l.vert.co.z-y0+.7)/.7)); g_=l[kol]; l[kol]=(g_[0]*(1-.15*t_),g_[1]*(1-.15*t_),g_[2]*(1-.17*t_),1); ZA.append(1)
print('przybrudzone narożniki pod parapetami',len(ZA)); mt={f:MA[f[LM]] for f in b.faces}
PS=collections.Counter()
for f in b.faces:
    k=strefa(f); PS[k]+=f.calc_area() if abs(f.normal.z)<.5 else 0
    for l in f.loops: q=l[kol]; l[kol]=(q[0],q[1],q[2],1-.1*k)
_s=sum(PS.values()); print('strefy farby, udział w pionowych powierzchniach',{k:round(v/_s,3) for k,v in sorted(PS.items())}); json.dump({str(k):round(v/_s,4) for k,v in PS.items()},open('rob/strefy.json','w'))
MM={m:bpy.data.materials.new('h_'+m) for m in MA}
for o in list(bpy.data.objects):
    if o.name in('skorupa','fundament','szyb-wind','dach'): bpy.data.objects.remove(o)
KOL=bpy.data.collections.new('elewacja-gotowa'); bpy.context.scene.collection.children.link(KOL)
def obiekt(bm,naz,mt):
    m=bpy.data.meshes.new(naz); U=[q for q in MA if q in set(mt.values())]
    for f in bm.faces: f.material_index=U.index(mt[f])
    bm.to_mesh(m); [m.materials.append(MM[q]) for q in U]; o=bpy.data.objects.new(naz,m); KOL.objects.link(o); return o
for zr,naz in ((0,'elewacja'),(1,'dach-gotowy')):      # rozdział na dwa pliki
    c=b.copy(); c.faces.ensure_lookup_table(); b.faces.ensure_lookup_table(); m2={c.faces[i]:mt[q] for i,q in enumerate(b.faces)}; l2=c.faces.layers.int['zrodlo']; X=[q for q in c.faces if q[l2]!=zr]; [m2.pop(q) for q in X]; bmesh.ops.delete(c,geom=X,context='FACES'); obiekt(c,naz,m2)
# ================= 4. OKNA, RAMY, STAL, ZIELEŃ =================
class Zb:
    def __init__(s): s.V=[];s.F=[];s.U=[];s.C=[];s.M=[]
    def q(s,P,U,m,t=1.): k=len(s.V); s.V+=[tuple(p) for p in P]; s.F.append(tuple(range(k,k+len(P)))); s.U+=U; s.C+=[t**2.2]*len(P); s.M.append(m)
    def ob(s,naz):
        m=bpy.data.meshes.new(naz); m.from_pydata(s.V,[],s.F); l=m.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.array(s.U,float).ravel()); a=m.color_attributes.new('ton','FLOAT_COLOR','CORNER'); C=np.array(s.C); a.data.foreach_set('color',np.stack([C,C,C,C*0+1],-1).ravel()); U=[q for q in MA if q in set(s.M)]; [m.materials.append(MM[q]) for q in U]; m.polygons.foreach_set('material_index',[U.index(q) for q in s.M]); m.update(); o=bpy.data.objects.new(naz,m); KOL.objects.link(o); return o
PIK=lambda n,a,v:((OKN[n]['x']+a*PPM)/2048,1-(OKN[n]['y']+OKN[n]['h']-v*PPM)/2048); PPM=1024/7.2
def przekroj(w,W):   # odcinki [od,do) okna -> położenie na polu: brzegi z ramą w skali 1:1, środek skrócony albo powtórzony
    if abs(w/W-1)<=.035: return [(0,w,0,W)]
    k=min(W/2,w/2)
    if w<W: return [(0,w/2,0,w/2),(w/2,w,W-w/2,W)]
    B=.92; S=[(0,B,0,B)]; r=w-2*B; n=max(1,math.ceil(r/(W-2*B)-1e-6)); d=r/n; S+=[(B+i*d,B+(i+1)*d,B,B+d) for i in range(n)]; return S+[(w-B,w,W-B,W)]
OZ=Zb(); LS=collections.Counter()
def okno(P,n,rodz,z,od):
    """okno prostokątne P (rogi w świecie), pole atlasu z, odbicie od"""
    t=UP.cross(n).normalized(); a0=min(p.dot(t) for p in P); w=max(p.dot(t) for p in P)-a0; y0=min(p.z for p in P); h=max(p.z for p in P)-y0; q=OKN[z]; W,Hh=q['w']/PPM,q['h']/PPM; o=P[0]-t*(P[0].dot(t)-a0); o=Vector((o.x,o.y,y0)); LS[z]+=1
    for a,c,A,C in przekroj(w,W):
        for d,e,D_,E_ in przekroj(h,Hh):
            uu=[PIK(z,W-A if od else A,D_),PIK(z,W-C if od else C,D_),PIK(z,W-C if od else C,E_),PIK(z,W-A if od else A,E_)]; OZ.q([o+t*a+UP*d,o+t*c+UP*d,o+t*c+UP*e,o+t*a+UP*e],uu,'okna')
WAR=dict(n=['n0','n1','n0','n2','n3','n1','n0','n5','n2','n3'],m=['m0','m1','m2','m1','m0'],w=['w0','w1','w2','w1','w0','w3','w2'],s=['s0','s2','s1','s0','s2'],b=['b0','b2','b1','b0'],z=['z0','z1','z0','z2'],k=['k0'],t=['t0'],d=['d0'])
popr={}
for p in sz_.polygons:
    P=[sz_.vertices[i].co.copy() for i in p.vertices]; n=p.normal.copy(); r=sz_.materials[p.material_index].name.split('|')[0][6:]; t=UP.cross(n); x,z,y=XZ(sum(P,Vector())/len(P)); 
    if r in('wielkie','wewnetrzne','wysuniecie-skos'):
        t,g=osie(n); OZ.q(P,[(c.dot(t)/3.6,c.dot(g)/3.6) for c in P],'szklo'); continue
    if r=='wykusz':
        w=WYKUSZE[0] if x>5 else WYKUSZE[1]; L=luk(w,WYK['szyba']); i=min(range(20),key=lambda i:math.dist(((L[i][0]+L[i+1][0])/2,(L[i][1]+L[i+1][1])/2),(x,z))); cw=i//5; Dl=[0]+list(np.cumsum([math.dist(a,c) for a,c in zip(L[cw*5:cw*5+5],L[cw*5+1:cw*5+6])])); pi_=math.floor(y/H); dl=Dl[-1]
        K=[q for q in OKN if q[0]=='q' and abs(OKN[q]['w']/PPM/dl-1)<.03]; kl=(w['n'],pi_,cw)
        if kl not in popr:
            K=sorted(K,key=lambda q:(q==popr.get((w['n'],pi_-1,cw)),bool(OKN[q]['sw']) and rh(pi_,cw,len(w['n']))>.28,rh(pi_,cw,ord(q[2])))); popr[kl]=K[0]; LS[K[0]]+=1
        q=popr[kl]; od=cw in(1,3) if q[2]!='1' else 0; W=OKN[q]['w']/PPM; U=[]
        for c in P:
            s_=Dl[i%5] if math.dist((c.x+12.5,c.y),L[i])<.01 else Dl[i%5+1]; a=s_/dl*W; U.append(PIK(q,W-a if od else a,(c.z-pi_*H-.95)/2.05*OKN[q]['h']/PPM))
        # kierunek tekstury od lewej do prawej patrząc z zewnątrz
        OZ.q(P,U,'okna'); continue
    a=[c.dot(t) for c in P]; w,h=max(a)-min(a),max(c.z for c in P)-min(c.z for c in P); pi_=math.floor((min(c.z for c in P)+.01)/H); l=rh(round(x*7.3+z*3.1,1),pi_,len(r))
    if r=='wysuniecie-szczelina':
        z_=WAR['z'][int(l*4)]; LS[z_]+=1; y0=pi_*H+.2; x0=min(c.x for c in P); W,Hh=OKN[z_]['w']/PPM,OKN[z_]['h']/PPM; OZ.q(P,[PIK(z_,c.x-x0+.03,c.z-y0+.065) for c in P],'okna'); continue
    g='t' if r=='wieza' else 'k' if r=='szczelina-k' else 'z' if r=='szczelina' else 'b' if r=='loggia' else 's' if r=='szerokie' and w>3 else 'w' if r=='szerokie' and w>2.1 else 'n' if r in('zwykle','szerokie') and w<1.55 else 'm' if r=='zwykle' and w<1.65 else 'd'
    if g=='d': z_='d0' if h>1.5 else 'd1' if h>1.15 else 'd2'
    else:
        L=WAR[g]; k=int(l*len(L)); s1=(r,round(x,1),round(z,1))
        while len(set(L))>1 and L[k]==popr.get((s1,pi_-1)): k=(k+1)%len(L)
        z_=L[k]; popr[(s1,pi_)]=z_
    okno(P,n,r,z_,(l*37)%1>.5 and g!='b')
for w in WYKUSZE:      # spód stropu między pasem betonu a szybą: w modelu należy do piętra, z zewnątrz potrzebny też bez wnętrz (6 mm niżej)
    A,I=luk(w),luk(w,WYK['szyba']+.02)
    for p in range(w['p0'],w['p1']):
        y_=Y(p+1)-WYK['plyta']-.006
        for i in range(20):
            P=[Vector((q[0]-12.5,q[1],y_)) for q in (A[i],I[i],I[i+1],A[i+1])]; P=P if (P[1]-P[0]).cross(P[2]-P[0]).z<0 else P[::-1]; OZ.q(P,[(c.x/3.6,c.y/3.6) for c in P],'gladki',.96)
o_=OZ.ob('okna'); q_=bmesh.new(); q_.from_mesh(o_.data); bmesh.ops.remove_doubles(q_,verts=q_.verts[:],dist=1e-4); q_.to_mesh(o_.data); q_.free(); o_.data.shade_smooth(); o_.data.set_sharp_from_angle(angle=math.radians(35)); print('okna z pól',dict(LS),'świeci',sum(v for k,v in LS.items() if OKN[k]['sw']),'z',sum(LS.values()))
KO=Zb(); kr=lambda n:((OKN['kol-'+n]['x']+8)/2048,1-(OKN['kol-'+n]['y']+8)/2048)
def przepisz(naz,fun):
    o=bpy.data.objects[naz]; m=o.data; M_=o.matrix_world
    for p in m.polygons: P=[M_@m.vertices[i].co for i in p.vertices]; KO.q(P,[kr(fun(m.materials[p.material_index].name))]*len(P),'okna',.95)
przepisz('ramy',lambda n:'grafit')
for n in ('stal-prowadnica','stal-kabina'): przepisz(n,lambda q:'stal' if 'kab' in q else 'grafit')
rnd=np.random.default_rng(5); NZ=0
def krzak(x,z,y,a,b_,n,h,gr):   # kępa liści: n trójkątów na odcinku od a do b wzdłuż z
    for i in range(n):
        u=a+(b_-a)*(i+rnd.uniform(.1,.9))/n; hh=h*rnd.uniform(.6,1.1); d=rnd.uniform(-.13,.13); w=rnd.uniform(.05,.10); xx=x+rnd.uniform(-gr,gr); P=[Vector((xx-12.5,u-w,y)),Vector((xx-12.5+rnd.uniform(-.04,.04),u+w,y)),Vector((xx-12.5+rnd.uniform(-.10,.13),u+d,y+hh))]; KO.q(P,[kr(('zielen','ziel3','zielen','zielen2')[int(rnd.integers(0,4))])]*3,'okna',rnd.uniform(.75,1.))
def skrzynka(x0,x1,y0,y1,z0,z1,g,ton=.95):
    V=lambda x,z,y:Vector((x-12.5,z,y))
    for P,k in (([V(x0,z1,y0),V(x0,z0,y0),V(x0,z0,y1),V(x0,z1,y1)],g),([V(x1,z0,y0),V(x1,z1,y0),V(x1,z1,y1),V(x1,z0,y1)],g),([V(x0,z0,y0),V(x1,z0,y0),V(x1,z0,y1),V(x0,z0,y1)],g),([V(x1,z1,y0),V(x0,z1,y0),V(x0,z1,y1),V(x1,z1,y1)],g),([V(x0,z0,y1),V(x1,z0,y1),V(x1,z1,y1),V(x0,z1,y1)],'ziemia'),([V(x0,z1,y0),V(x1,z1,y0),V(x1,z0,y0),V(x0,z0,y0)],g)): KO.q(P,[kr(k)]*4,'okna',ton)
for a,c in LOGGIE['p']:         # skrzynka zawieszona na balustradzie loggii od strony pokoju
    for p in range(a,c):
        for z0,z1 in ((15.62,17.73),(18.12,20.23)):
            if rh(p,z0)<.3: continue
            skrzynka(25.50,25.68,Y(p)+.72,Y(p)+.98,z0,z1,'grafit'); krzak(25.60,0,Y(p)+.96,z0+.05,z1-.05,26,.48,.06); NZ+=1
KO.ob('ramy-stal-zielen'); KD=KO=Zb()
for a,c,d,e,h in DONICE:
    if h<1:
        for k in range(3 if c-a<1.5 or e-d<1.5 else 3):
            if e-d>c-a: krzak(a+(c-a)*(k+1)/4,0,D+h-.02,d+.05,e-.05,int((e-d)*14),.5,.10)
            else:
                for q in range(int((c-a)*8)): u=a+(c-a)*(q+.5)/int((c-a)*8); krzak(u,0,D+h-.02,d+(e-d)*k/3+.02,d+(e-d)*(k+1)/3-.02,2,.45,.06)
przepisz('stal-drabinka',lambda n:'stal'); o=bpy.data.objects['woda'].data
KD.q([v.co for v in (o.vertices[i] for i in o.polygons[0].vertices)],[(v.x/3.6,v.y/3.6) for v in (o.vertices[i].co for i in o.polygons[0].vertices)],'woda'); KD.ob('dach-reszta')
# drzwi zewnętrzne (tył, dostawy, dach): kopie ze stolarki w kolorze elewacji
KO=Zb(); DZ=[]; YD={}
for d in dr:
    if d['typ'].startswith('win'): continue
    for o in bpy.data.objects:
        if not o.name.startswith(('oscieznica-','skrzydlo-')) or 'x35.70' in o.name or o.get('_uz'): continue
        W_=[o.matrix_world@v.co for v in o.data.vertices]; c=sum(W_,Vector())/len(W_)
        if abs(c.x+12.5-d['x'])<1.1 and abs(c.y-d['z'])<1.1 and d['pietro']*H-.1<c.z<d['pietro']*H+2.4:
            pt=o.name.split('-')[1]
            o['_uz']=1; DZ.append(o.name); m=o.data
            for p in m.polygons:
                P=[o.matrix_world@m.vertices[i].co for i in p.vertices]; n=(o.matrix_world.to_3x3()@p.normal).normalized(); g=m.materials[p.material_index].name; a=[q.dot(UP.cross(n)) for q in P]; w_,h_=max(a)-min(a),max(q.z for q in P)-min(q.z for q in P)
                if g.startswith('skrz') and abs(n.z)<.1 and w_>.6 and h_>1.8:
                    z_='dr0'; W,Hh=OKN[z_]['w']/PPM,OKN[z_]['h']/PPM; KO.q(P,[PIK(z_,(q-min(a))/w_*min(W,w_),(c_.z-min(e.z for e in P))/h_*min(Hh,h_)) for q,c_ in zip(a,P)],'okna',1.)
                else: KO.q(P,[kr('drzwi' if g.startswith('skrz') else 'stal' if g.startswith('klam') else 'grafit')]*len(P),'okna',1.)
KO.ob('drzwi-zewnetrzne'); print('drzwi zewnętrzne',DZ); json.dump(DZ,open('rob/drzwi-zewnetrzne.json','w'))
# osobne zostają tylko ramy, szyby i skrzydła drzwi oraz lampy i próg (metal)
WE=['wejscie-drzwi','wejscie-skrzydlo-L','wejscie-skrzydlo-P']
def mater_w(n):
    if n not in MM: MM[n]=bpy.data.materials.new('h_'+n)
    return MM[n]
for n_ in WE:
    o=WO[n_]; KOL.objects.link(o); m=o.data
    for i,q in enumerate(m.materials): m.materials[i]=mater_w(q.name.split('.')[0])
c=bmesh.new()
for n_ in ('wejscie-bryla','wejscie-schody'):
    m=WO[n_].data; t_=bmesh.new(); t_.from_mesh(m); bmesh.ops.delete(t_,geom=[f for f in t_.faces if m.materials[f.material_index].name.split('.')[0]!='wejscie-metal'],context='FACES'); t_.to_mesh(m); t_.free(); c.from_mesh(m)
for f in c.faces: f.material_index=0
m=bpy.data.meshes.new('wejscie-lampy'); c.to_mesh(m); c.free(); m.materials.append(mater_w('wejscie-metal')); KOL.objects.link(bpy.data.objects.new('wejscie-lampy',m)); WE.append('wejscie-lampy')
if m.color_attributes[0].name!='ton': m.color_attributes[0].name='ton'
# drzwi zaplecza: strefa 2 (zieleń) dla skrzydeł
_m=bpy.data.objects['drzwi-zewnetrzne'].data; _U=_m.uv_layers[0].data; _C=_m.color_attributes['ton'].data; _P=json.load(open('pola.json'))['okna']
for p in _m.polygons:
    u,v=[sum(_U[i].uv[k] for i in p.loop_indices)/len(p.loop_indices) for k in (0,1)]; u,v=u*2048,(1-v)*2048
    if any(_P[n]['x']-1<=u<=_P[n]['x']+_P[n]['w']+1 and _P[n]['y']-1<=v<=_P[n]['y']+_P[n]['h']+1 for n in('dr0','dr1','kol-drzwi')):
        for i in p.loop_indices: _C[i].color=(*_C[i].color[:3],.8)
# ================= 4b. ŚWIATŁO WYPALONE W KOLORZE WIERZCHOŁKÓW =================
# pochmurne niebo (jaśniejsze z przodu i z lewej, jak na łące), odbicie od ziemi i zacienienie przez sam budynek; bez ostrego słońca, map i świateł na żywo
from mathutils.bvhtree import BVHTree
import cien
DZIEL=('elewacja','dach-gotowy','dach-reszta','wejscie')
def swiatlo(OB,NR=64,ZAS=22.):
    V=[];F=[]
    for o in OB: k=len(V); V+=[tuple(v.co+o.location) for v in o.data.vertices]; F+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
    k=len(V); V+=[(-400,-400,-.62),(400,-400,-.62),(400,400,-.62),(-400,400,-.62)]; F.append((k,k+1,k+2,k+3)); T=BVHTree.FromPolygons(V,F,epsilon=0)
    ga=pi*(3-math.sqrt(5)); KU=[(lambda q,a:Vector((math.sqrt(q)*cos(a),math.sqrt(q)*sin(a),math.sqrt(1-q))))((i+.5)/NR,i*ga) for i in range(NR)]; JA=Vector((-.55,-.75,.35)).normalized()
    nb=lambda d:(.80+.30*max(0,d.z)+.22*d.dot(JA)) if d.z>0 else (.44+.10*d.z)
    LAM=[Vector((k*.9,-1.75,3.10)) for k in range(-2,3)]; CI=(1.,.87,.70)
    def lampy(c,n):      # pięć lamp w suficie wejścia: miękka plama na posadzce i kamieniu, łuna na suficie dookoła lampy
        if abs(c.x)>9 or c.y>1 or c.y<-11 or c.z>3.7: return 0
        if n.z<-.9: return .12+.22*sum(math.exp(-((c-l).length/.55)**2) for l in LAM) if c.z>3.05 and abs(c.x)<2.45 and c.y>-3.2 else 0
        s=0
        for l in LAM:
            d=l-c; q=d.length; k=max(0,d.dot(n)/q)
            if k>0 and T.ray_cast(c,d/q,q-.12)[0] is None: s+=.42*k/(q*q+.8)
        return s
    def licz(c,n):
        g=Vector((1,0,0)) if abs(n.z)>.9 else UP.cross(n).normalized(); h=n.cross(g); s=0
        for q in KU:
            d=g*q.x+h*q.y+n*q.z; tr=T.ray_cast(c,d,ZAS); s+=nb(d) if tr[0] is None else nb(d)*(.42+.38*min(1,tr[3]/ZAS)) if tr[0].z>-.6 else nb(d)
        return s/NR
    for o in OB:
        if not o.name.startswith(DZIEL): continue
        q=bmesh.new(); q.from_mesh(o.data); print(o.name); MM_=[x.name for x in o.data.materials]; cien.zagesc(q,o.location.copy(),licz,lambda f:'metal' in MM_[f.material_index] or 'okna' in MM_[f.material_index]); q.to_mesh(o.data); q.free()
    for o in OB:
        m=o.data; a=m.color_attributes['ton']; C=np.zeros(len(m.loops)*4); a.data.foreach_get('color',C); C=C.reshape(-1,4); N=np.zeros(len(m.loops)*3); m.corner_normals.foreach_get('vector',N); N=N.reshape(-1,3); E=collections.defaultdict(list)
        for p in m.polygons:
            c=p.center; dwu=m.materials[p.material_index].name[2:].split('.')[0] in('okna','szklo') and 'okna'==o.name
            for li in p.loop_indices:
                v=m.vertices[m.loops[li].vertex_index].co; n=Vector(N[li]); u=c-v; l=u.length; q=v+o.location+n*.04+u*(min(.14,l*.35)/max(l,1e-6)); E[(round(v.x,2),round(v.y,2),round(v.z,2),round(n.x,1),round(n.y,1),round(n.z,1))].append((li,q,n))
        UL=m.uv_layers[0].data; MET=[li for p in m.polygons if m.materials[p.material_index].name=='h_wejscie-metal' for li in p.loop_indices if .5<UL[li].uv.x<.75]; C0=C.copy()
        ZP=[(tuple(q),tuple(n)) for L in E.values() for _,q,n in L[:4]]; WY=iter(cien.rownolegle(licz,ZP)); JAS=np.zeros(len(C),'f4')
        for k,L in E.items():
            w=sum(next(WY) for _ in L[:4])/len(L[:4]); JAS[[li for li,_,_ in L]]=w; la=lampy(L[0][1],L[0][2]); w=max(.36,min(1.05,.27+1.0*w)); w=[(w*(1-ch)+w**.90*ch+la*q)**2.2 for q,ch in zip(CI,(-.10,.15,.45))]      # cień lekko chłodniejszy od światła
            for li,_,_ in L: C[li,:3]*=w
        for li in MET: C[li]=1      # lampa świeci zawsze tak samo
        C=np.clip(C,0,1); a.data.foreach_set('color',C.ravel())
        if o.name.startswith(DZIEL):
            j=m.attributes.new('jas','FLOAT','CORNER'); j.data.foreach_set('value',JAS); q=bmesh.new(); q.from_mesh(m); lj=q.loops.layers.float['jas']; cien.przekatne(q,o.location.copy(),licz,lambda l:l[lj]); q.loops.layers.float.remove(q.loops.layers.float['jas']); q.to_mesh(m); q.free()
        print('światło',o.name,len(E),'średnio',round(float((C[:,0].mean())**(1/2.2)),3))
swiatlo(list(KOL.objects))
eksport.materialy(MM,K_)
for o in list(bpy.data.objects):
    if o.name not in KOL.objects and o.name!='skorupa-daleka': bpy.data.objects.remove(o)
bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=K_+'elewacja.blend',compress=True)
O=lambda *n:[bpy.data.objects[q] for q in n]
eksport.glb(K_+'hotel-elewacja.glb',O('elewacja','okna','ramy-stal-zielen','drzwi-zewnetrzne')); eksport.glb(K_+'hotel-dach.glb',O('dach-gotowy','dach-reszta')); eksport.glb(K_+'hotel-wejscie.glb',O(*WE))
