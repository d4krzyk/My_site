# SIATKA: to, co zostało, co wisi i co leży -> siatka.pkl (bez światła) i przycięte hotel-*.bin
import pickle,json,struct,math,re,os,sys,numpy as np,shapely
import mapbox_earcut as ear
from PIL import Image
from shapely.geometry import Polygon,MultiPolygon,LineString,Point,box
from shapely.ops import unary_union
import shapely.affinity as af
from pekaj_f import pkt,pole,szum,H
S='/tmp/claude-0/s/111232509825/scratchpad/'; D=pickle.load(open('spad.pkl','rb')); PL=D['PL']; DD=pickle.load(open('dane.pkl','rb')); P=DD['P']; LW=D['LW']; rng=np.random.default_rng(5); LOS=rng.random
KAF={}; [KAF.update(json.load(open(S+'pok/'+f))) for f in os.listdir(S+'pok') if f.startswith('kafle-')]; KAF.update(json.load(open(S+'chodh/www/kafle.json')))
SYM={}
for X in 'GRS':
    K=pickle.load(open(f'wy-{X}.pkl','rb')); SYM.update(K[max(K)])
def zl(g,a=1e-3): return [q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>a]
W3=lambda A:np.c_[A[:,0]-12.5,A[:,1],-A[:,2]]
# --- bufory: materiał -> trójkąty ---
B={}
def dodaj(mat,V,N,U,K,gr):   # V nx3 w świecie three, po 3 na trójkąt
    if mat=='mebel' and np.ndim(K)==2 and np.shape(K)[1]==4: U=np.c_[(np.round(K[:,3])+.5)/8,np.full(len(K),np.abs(np.sin(len(K)*12.98+float(V[0][0])*78.2)))*.98]; K=K[:,:3]      # klasa materiału i los rzeczy
    if len(V): B.setdefault(mat,[]).append((np.asarray(V,np.float32),np.asarray(N,np.float32),np.asarray(U,np.float32),np.broadcast_to(np.asarray(K,np.float32),(len(V),3)).copy(),gr))
def sciana(V,T,n,mat,U,K,gr,tr):
    """V: punkty 3D hotelu, T: trójkąty, n: pożądany zwrot normalnej, tr: przekształcenie do świata"""
    if not len(T): return
    A=tr(V)[T].reshape(-1,3); q=A.reshape(-1,3,3); N=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); l=np.linalg.norm(N,axis=1); ok=l>1e-7; N=N[ok]/l[ok][:,None]; q=q[ok]; u=U[T][ok]; z=tr(V.mean(0)[None]+np.asarray(n)[None]*.1)-tr(V.mean(0)[None]); zl_=np.sign(N@z[0]); zl_[zl_==0]=1; N*=zl_[:,None]
    zle=zl_<0; q[zle]=q[zle][:,::-1]; u[zle]=u[zle][:,::-1]; k=np.asarray(K,float); k=k if k.ndim==1 else k[T][ok].reshape(-1,3); dodaj(mat,q.reshape(-1,3),np.repeat(N,3,0),u.reshape(-1,2),k,gr)
def troj(p):
    R=[np.array(p.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in p.interiors]; V=np.concatenate(R); return V,ear.triangulate_float64(V,np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1,3)
# --- powierzchnie z planu ---
BB={p:[(r,min(f[0] for f in r['F'])-.12,max(f[1] for f in r['F'])+.12,min(f[2] for f in r['F'])-.12,max(f[3] for f in r['F'])+.12) for r in P[p]['R']] for p in P}
def pokoj(p,x,z):
    for r,a,b,c,d in BB.get(p,[]):
        if a<x<b and c<z<d: return r
def malow(p,r):
    o=r['o'] if r else {}; w,f=P[p]['og'] if p in P else ('s-tynk','beton'); return o.get('w') or w,(o.get('l'),o.get('lh') or 0),o.get('f') or f
def kafel(n): return KAF.get(n,1.2) if n.startswith('s-') else 1.6
def sadza(x,y,z):   # okopcenie po wybuchu w bufecie
    l=np.sqrt((x-22.9)**2+((y-8.8)*.8)**2+(z-3.6)**2); return 1-.72*np.exp(-(l/5.2)**2)
def lico(q,p2,w,n,tr,gr,strona):
    """płaski kawałek płyty na głębokości w; strona: 'z' zewnętrzna/wierzch, 'w' wewnętrzna/spód"""
    r=q['r']; t=q['t']; kaw=[]
    if r in('fr','le','pr','wyk') and strona=='z':
        bor=box(-9,-9,999,999) if r=='wyk' else unary_union([box(a,30,b,999) for a,b in((7.2,8.8),(10.2,11.8),(14.9,16.5),(17.9,19.5))]) if r=='le' else box(9.8,14.4+.01,15,66) if r=='fr' else Polygon(); kaw=[('zew',g,(.50,.21,.20)) for g in zl(p2.intersection(bor))]+[('zew',g,(.93,.92,.88)) for g in zl(p2.difference(bor))]
    elif r=='szyb': kaw=[('deski' if strona=='z' else 'beton',p2,(.95,.95,.93) if strona=='z' else (.62,.60,.57))]
    elif r=='sz2': kaw=[] if strona=='z' else [('beton',p2,(.6,.58,.55))]      # od strony szybu tę ścianę ma już elewacja
    elif r=='s':
        if strona=='w': kaw=[('s-tynk',p2,(.80,.78,.73))]
        elif q.get('wyk'): kaw=[('s-wykladzina-luki',p2,(.8,.78,.75))]
        elif q['p']>33: kaw=[('beton',p2,(.72,.70,.66))]
        else:
            re_=p2
            for R_,a,b,c,d in BB.get(q['p'],[]):
                F=unary_union([box(f[0]-.06,f[2]-.06,f[1]+.06,f[3]+.06) for f in R_['F']]); g=re_.intersection(F)
                if g.area>.01: kaw+=[(malow(q['p'],R_)[2],k,(.86,.84,.80)) for k in zl(g)]; re_=re_.difference(F)
            kaw+=[(P[q['p']]['og'][1],k,(.80,.78,.74)) for k in zl(re_)]
    else:
        p=q['p']; re_=p2; o='x' if r in('fr','wyk') else 'z' if r in('le','pr') else q['o']; c=(.3+.25 if r=='fr' else -.2 if r=='wyk' else .4+.25 if r=='le' else 25.2-.4-.25 if r=='pr' else (q['c']+(-1 if strona=='z' else 1)*(t/2+.22))); y0=p*H
        for R_,a,b,cc,d in BB.get(p,[]):
            lo,hi,m,n_=(a,b,cc,d) if o=='x' else (cc,d,a,b)
            if not m<c<n_: continue
            g=re_.intersection(box(lo,-9,hi,999))
            if g.area<.005: continue
            re_=re_.difference(box(lo,-9,hi,999)); w_,(l,lh),_=malow(p,R_)
            if l and lh: kaw+=[(l,k,(.9,.88,.84)) for k in zl(g.intersection(box(-9,-9,999,y0+lh)))]; g=g.difference(box(-9,-9,999,y0+lh))
            kaw+=[(w_,k,(.9,.88,.84)) for k in zl(g)]
        kaw+=[(P[p]['og'][0] if p in P else 's-tynk',k,(.84,.82,.77)) for k in zl(re_)]
    for m,g,k in kaw:
        V,T=troj(g); A=np.array([pkt(q['mapa'],u,v,w) for u,v in V]); s=sadza(A[:,0],A[:,1],A[:,2]) if q['s']=='G' and strona=='w' or r in 'sw' and q['s']=='G' else np.ones(len(A)); nn=np.array(pkt(q['mapa'],*V[0],w+n*.1))-np.array(pkt(q['mapa'],*V[0],w)); nn/=np.linalg.norm(nn)+1e-9
        m={'beton':'s-beton'}.get(m,m); m=m if m in('zew','deski') or os.path.exists(S+f'tek/t/{m}.png') else 's-tynk'; sciana(A,T,nn,m,V/(3.2 if m=='zew' else 2.4 if m=='deski' else kafel(m)),np.array(k)[None]*s[:,None],gr,tr)
def gesto(R,m=.55,ub=None):
    R=np.asarray(R); O=[]
    for a,b in zip(R,np.roll(R,-1,0)):
        k=max(1,int(np.hypot(*(b-a))/m+.5)) if ub is None or LineString([a,b]).intersects(ub) else 1; O+=[a+(b-a)*i/k for i in range(k)]
    return np.array(O)
for q_ in PL:
    if q_['r']=='wyk' and not q_['zos'].is_empty:
        z_=q_['zos'].buffer(-.30,join_style=2).buffer(.30,quad_segs=1).intersection(q_['zos']); z_=unary_union([g for g in (z_.geoms if hasattr(z_,'geoms') else [z_]) if g.area>.5]+[Polygon()]); q_['ubyt']=unary_union([q_['ubyt'],q_['zos'].difference(z_)]).buffer(.004); q_['zos']=z_
for q_ in PL:      # ścianki: bez cienkich, ostrych resztek, które stałyby jak noże
    if q_['r']=='w' and not q_['zos'].is_empty and q_['ubyt'].area>.02:
        w_=.24 if q_['p']<30 else .8; z_=q_['zos'].simplify(.0 if q_['p']<30 else .22).buffer(-w_,join_style=2).buffer(w_,join_style=2,mitre_limit=1.6).intersection(q_['zos']); z_=unary_union([g for g in (z_.geoms if hasattr(z_,'geoms') else [z_]) if g.area>1.6 and g.bounds[1]<q_['poly'].bounds[1]+.1]+[Polygon()]); q_['ubyt']=unary_union([q_['ubyt'],q_['zos'].difference(z_)]).buffer(.004); q_['zos']=z_
def plytka(q,pol,ubyt,tr,gr,skora=None,caly=False):
    """bryła płyty: dwa lica i przełom na brzegach wyrwy; skora: głębokość zewnętrznej skóry elewacji (gdy lico rysuje elewacja)"""
    t=q['t']; RZ=[np.array(pol.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in pol.interiors]; nowe=[]; ub=ubyt.buffer(.012) if ubyt is not None and not ubyt.is_empty else None
    for ri,R in enumerate(RZ):
        R=gesto(R,.5 if not caly else .8,None if caly else (ub if ub is not None else Polygon())); n=len(R); nast=np.roll(R,-1,0); sr=(R+nast)/2; zer=np.ones(n,bool) if caly else (shapely.contains_xy(ub,sr[:,0],sr[:,1]) if ub is not None else np.zeros(n,bool))
        d=nast-R; l=np.hypot(*d.T)+1e-9; nz=np.c_[d[:,1],-d[:,0]]/l[:,None]; znak=1 if (Polygon(R).exterior.is_ccw)==(ri==0) else -1; nz*=znak; nv=nz+np.roll(nz,1,0); nv/=np.hypot(*nv.T)[:,None]+1e-9; zv=zer|np.roll(zer,1)
        mx=.10 if t>.2 else .05; mid=R+nv*((LOS(n)*.8-.15)*mx*zv)[:,None]; tyl=R+nv*((LOS(n)*.9-1.05)*mx*zv)[:,None]; nowe.append(tyl)
        okno=~zer
        for i in range(n):
            j=(i+1)%n; a,b=R[i],R[j]
            if zer[i]:
                w0=0. if skora is None else skora(sr[i]-nz[i]*.02); wm=t*(.35+.3*LOS()); V=np.array([pkt(q['mapa'],*a,w0),pkt(q['mapa'],*b,w0),pkt(q['mapa'],*mid[j],wm),pkt(q['mapa'],*mid[i],wm),pkt(q['mapa'],*tyl[j],t),pkt(q['mapa'],*tyl[i],t)]); T=np.array([[0,1,2],[0,2,3],[3,2,4],[3,4,5]]); k=.80+.22*LOS(); U=np.array([[a[0]+a[1],w0],[b[0]+b[1],w0],[b[0]+b[1],wm],[a[0]+a[1],wm],[b[0]+b[1],t],[a[0]+a[1],t]])*.9; mat='przelom'
                s=sadza(*V.T) if q['s']=='G' and not caly else np.ones(6); K_=np.array([.80,.78,.74])[None]*k*s[:,None]
            elif not caly and (ri>0 or q['r'] in('fr','le','pr','w')):
                w0=.0 if skora is None else .12; V=np.array([pkt(q['mapa'],*a,w0),pkt(q['mapa'],*b,w0),pkt(q['mapa'],*b,t),pkt(q['mapa'],*a,t)]); T=np.array([[0,1,2],[0,2,3]]); U=np.array([[a[0]+a[1],w0],[b[0]+b[1],w0],[b[0]+b[1],t],[a[0]+a[1],t]]); mat='s-tynk'; K_=np.array([.80,.78,.72])
            else: continue
            m=np.array(pkt(q['mapa'],*(sr[i]+nz[i]*.1),t/2))-np.array(pkt(q['mapa'],*sr[i],t/2)); sciana(V,T,m,mat,U,K_,gr,tr)
    tyl=Polygon(nowe[0],nowe[1:]); tyl=tyl if tyl.is_valid else tyl.buffer(0)
    if skora is None:
        for g in zl(pol): lico(q,g,0,-1,tr,gr,'z')
    for g in zl(tyl): lico(q,g,t,1,tr,gr,'w')
# --- elewacja: przycinanie gotowego modelu ---
def glb(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+n]),b[28+n:]
TYP={5126:np.float32,5121:np.uint8,5120:np.int8,5123:np.uint16,5125:np.uint32,5122:np.int16}; ILE=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4)
def acc(j,b,i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t=TYP[a['componentType']]; c=ILE[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or c*np.dtype(t).itemsize; r=np.frombuffer(b,np.uint8,count=(a['count']-1)*st+c*np.dtype(t).itemsize,offset=o); ix=(np.arange(a['count'])[:,None]*st+np.arange(c*np.dtype(t).itemsize)[None]); return np.frombuffer(r[ix].tobytes(),t).reshape(-1,c)
def rozsz(U,x0=None,x1=None,y1=None,y0=None):   # wyrwa sięga poza narożnik i ponad krawędź dachu: przedłużenie jest pełne, bez schodków
    def pas(U,os,g,kier,dl):   # odcinki wyrwy na krawędzi przedłużone prosto na zewnątrz
        k=LineString([(g,-99),(g,999)]) if os==0 else LineString([(-99,g),(999,g)]); r=U.intersection(k); O=[]
        for l in getattr(r,'geoms',[r]):
            if l.is_empty or l.length<.02: continue
            a,b=l.bounds[1-os],l.bounds[3-os]; e,f=sorted((g-kier*.08,g+kier*dl)); O.append(box(e,a,f,b) if os==0 else box(a,e,b,f))
        return O
    if x0 is not None: U=unary_union([U]+pas(U,0,x0+.06,-1,1.6)).buffer(.004,join_style=2)
    if x1 is not None: U=unary_union([U]+pas(U,0,x1-.06,1,1.6)).buffer(.004,join_style=2)
    if y0 is not None: U=unary_union([U]+pas(U,1,y0+.06,-1,1.9)).buffer(.004,join_style=2)
    if y1 is not None: U=unary_union([U]+pas(U,1,y1-.06,1,1.9)).buffer(.004,join_style=2)
    return U
LIC=[]   # lica: [nazwa, mapa odwrotna (A->u,v,w), wielokąt, zakres głębokości, filtr]
def dziury(qs,U):
    O=[box(h[0],q['p']*H+h[2],h[1],q['p']*H+h[3]) for q in qs for h in q.get('h',[])]; return unary_union([U]+[o.buffer(.02,join_style=2) for o in O if o.exterior.intersection(U.buffer(.05)).length>.5])
def ubytek(r,sf): qs=[q for q in PL if q['r']==r and q['s'] in sf]; return dziury(qs,unary_union([q['ubyt'] for q in qs if not q['ubyt'].is_empty]))
E_=['P%d'%i for i in range(6)]; UF=rozsz(ubytek('fr',['G','R']+E_),0,25.2,122.4); UL=rozsz(ubytek('le',['R']+E_),0,None,122.4); UP=rozsz(ubytek('pr',['G']+E_),0.3); UP=UP.buffer(.01).buffer(-.01)
strop=lambda p,sf:unary_union([q['ubyt'] for q in PL if q['r']=='s' and q['p']==p and q['s']==sf and not q.get('wyk')]+[Polygon()])
UD=strop(34,'R'); UD=rozsz(UD,x0=UD.bounds[0],y0=UD.bounds[1]).buffer(.02).buffer(-.02)
def poszarp(x0,x1,y0,y1,z):
    G=[]; 
    for (ax,ay),(bx,by) in(((x0,y0-.2),(x1,y0-.2)),((x1,y0),(x1,y1)),((x1,y1+.2),(x0,y1+.2)),((x0,y1),(x0,y0))):
        for i in range(6): u=i/6; x=ax+(bx-ax)*u; y=ay+(by-ay)*u; G.append((x+(.55*szum(x*3,y*3,z) if ax==bx else 0),y))
    return Polygon(G).buffer(0)
PAS=dict(fr=poszarp(20.1,24.1,66,68.4,3),le=poszarp(4.1,9.7,66,68.4,7)); W_=[q for q in PL if q['r']=='wyk']; UW=unary_union([q['ubyt'] for q in W_]).buffer(1.36,join_style=2).buffer(-1.36,join_style=2); _s=shapely.segmentize(UW,.4); UW=unary_union([Polygon([(x+.34*float(szum(x*4.1,y*3.7,1.,5)),y+.30*float(szum(x*3.3,y*4.3,2.,6))) for x,y in g.exterior.coords]).buffer(0) for g in zl(_s)]+[q['ubyt'] for q in W_])   # szyby pękają nierówno, beton po swoich rysach
UW=UW.difference(unary_union([q['zos'] for q in W_])); UW=unary_union([UW,af.translate(UW.intersection(box(-9,66,99,66.3)),0,-.3)]).buffer(.01)
UWS={p:next(q['ubyt'] for q in PL if q.get('wyk') and q['p']==p).buffer(.33,join_style=2) for p in(19,20,21)}
# okruchy skorupy bez oparcia i spód wykusza tam, gdzie nie ma już ściany nad nim
for y0_,y1_ in((65.95,69.3),(71.35,72.6),(74.95,76.2)):
    for g in zl(box(-.1,y0_,LW[-1,0]+.1,y1_).difference(UW),1e-4):
        if g.area<1.3 or g.buffer(-.12).is_empty: UW=unary_union([UW,g.buffer(.02)])
UW=UW.simplify(.015).buffer(0)
for p_,y_ in((19,66.25),(20,72.2),(21,75.8)):
    S_=[UWS[p_]]
    for a_,b_ in zip(LW,LW[1:]):
        for i_ in range(8):
            e_,f_=a_+(b_-a_)*i_/8,a_+(b_-a_)*(i_+1)/8
            if UW.contains(Point((e_[0]+f_[0])/2,y_)): S_.append(Polygon([e_[1:3]+e_[3:5]*1.5,f_[1:3]+f_[3:5]*1.5,f_[1:3]-f_[3:5]*1.5,e_[1:3]-e_[3:5]*1.5]).buffer(.01))
    UWS[p_]=unary_union(S_)
szy=[q for q in PL if q['r']=='szyb']
LIC+=[('fr',lambda A:np.c_[A[:,0],A[:,1],A[:,2]],UF,(-1.65,.55),lambda A:not(A[:,0].min()>7.5 and A[:,0].max()<17.5 and 65<A[:,1].min() and A[:,1].max()<98 and A[:,2].min()<-.05)),('le',lambda A:np.c_[A[:,2],A[:,1],A[:,0]],UL,(-1.45,.55),lambda A:A[:,2].max()<22.7),('pr',lambda A:np.c_[A[:,2],A[:,1],25.2-A[:,0]],UP,(-.05,.55),lambda A:A[:,1].max()<80),
 ('d',lambda A:np.c_[A[:,0],A[:,2],122.4-A[:,1]],UD,(-1.5,.75),lambda A:not(A[:,1].max()>122.45 and (A[:,0].max()<.26 or A[:,2].max()<.26))),('pf',lambda A:np.c_[A[:,0],A[:,1],A[:,2]],PAS['fr'],(-1.4,.02),lambda A:A[:,1].max()>65.7 and A[:,1].min()<68.7 and A[:,2].min()<-.02),('pl',lambda A:np.c_[A[:,2],A[:,1],A[:,0]],PAS['le'],(-1.4,.02),lambda A:A[:,1].max()>65.7 and A[:,1].min()<68.7 and A[:,0].min()<-.02)]
for q in szy:
    _,ox,oz,ux,uz,nx,nz=q['mapa']; l=q['poly'].bounds[2]; UU=q['ubyt']; d=(.25,.5) ; UU=unary_union([UU]+([af.translate(UU.intersection(box(l-.25,-9,l+.01,99)),e,0) for e in(.2,.4)] if q['p']<2 else [])+([af.translate(UU.intersection(box(-.01,-9,.25,99)),-e,0) for e in(.2,.4)] if q['p'] else [])).buffer(.01)
    LIC.append(('sz%d'%q['p'],lambda A,ox=ox,oz=oz,ux=ux,uz=uz,nx=nx,nz=nz:np.c_[(A[:,0]-ox)*ux+(A[:,2]-oz)*uz,A[:,1],(A[:,0]-ox)*nx+(A[:,2]-oz)*nz],UU,(-.02,.02) if q['p']==1 else (-.02,.8),lambda A:A[:,0].max()<.05 and A[:,1].max()<134))
def odwr(A):   # łuk wykusza na płasko
    O=[]
    for x,y,z in A:
        d=np.inf
        for a,b in zip(LW,LW[1:]):
            vx,vz=b[1]-a[1],b[2]-a[2]; t=min(max(((x-a[1])*vx+(z-a[2])*vz)/(vx*vx+vz*vz),0),1); e=math.hypot(x-a[1]-vx*t,z-a[2]-vz*t)
            if e<d: d=e; r=(a[0]+(b[0]-a[0])*t,y,e)
        O.append(r)
    return np.array(O)
LIC.append(('wyk',odwr,UW,(-.5,1.2),lambda A:A[:,0].min()>7.6 and A[:,0].max()<17.4 and A[:,1].min()>65.5 and A[:,1].max()<77.5 and A[:,2].max()<.3 and A[:,2].min()<-.25 and (np.ptp(A[:,1])>.05 or odwr(A)[:,2].max()<.5)))
for p,y0,y1 in((19,65.5,68.9),(20,70.5,72.5),(21,74.5,76.0)): LIC.append(('ws',lambda A:np.c_[A[:,0],A[:,2],A[:,1]],UWS[p],(y0,y1),lambda A:A[:,0].min()>7.6 and A[:,0].max()<17.4 and A[:,2].max()<.35 and A[:,2].min()<-.1 and np.ptp(A[:,1])<=.05))
# kawał korony nad ośmiokątem wyrwał się, zahaczył o dolny brzeg otworu, przebił strop szybu i poleciał w dół
UOK=Polygon([(-1.25,130.5),(-1.52,131.55),(-1.30,132.05),(-1.66,132.6),(-1.42,133.05),(-1.85,133.55),(-1.68,134.0),(-1.95,135.2),(1.2,135.2),(1.2,131.15),(.08,131.3),(-.22,130.92),(-.52,130.98),(-.8,130.3)]).union(Polygon([(-2.45,128.9),(-2.28,128.36),(-2.02,128.22),(-1.86,127.93),(-1.52,128.03),(-1.38,128.30),(-1.12,128.42),(-1.05,128.9)]))
USZ0=Polygon([(-1.9+math.cos(a)*1.62*(1+.20*math.sin(a*2.3+1)+.10*math.sin(a*5.1)),24.95+math.sin(a)*1.22*(1+.16*math.sin(a*3.1+2)+.09*math.sin(a*6.3+1))) for a in np.arange(16)/16*6.2832]).buffer(0)
# dalej: rozerwana ściana skorupy od strony tarasu i złamana płyta tarasu; jedna ciągła wyrwa
USZ=unary_union([USZ0,Polygon([(-2.6,23.95),(-1.75,23.72),(-.95,23.86),(-.45,23.62),(.5,23.66),(.5,26.86),(-.35,26.72),(-.8,26.94),(-1.45,26.48),(-2.3,26.05)])]).buffer(0)
_wl=[(23.62,129.),(23.58,128.2),(23.86,127.5),(23.70,126.9),(24.02,126.1),(23.88,125.2),(23.62,124.5),(23.72,123.6),(23.50,122.9),(23.66,122.2),(23.58,121.4)]; _wp=[(26.88,129.),(26.88,128.4),(26.70,127.9),(26.92,127.1),(26.52,126.3),(26.78,125.5),(26.40,124.6),(26.62,124.0),(26.30,123.3),(26.42,122.5),(26.75,121.7)]
_r=np.random.default_rng(31)
def _zej(L,z0,am,s):      # rozdarcie ściany idzie w dół aż do holu: kanciaste zęby, przy stropach głębsze wyszczerbienia
    y=L[-1][1]
    while y>3.6: y-=.55+_r.random()*1.1; L.append((z0+am*(.62*math.sin(y*.37+s)+.5*math.sin(y*1.13+2*s)+.9*(_r.random()-.5)),max(y,2.9)))
_zej(_wl,23.80,.26,1.3); _zej(_wp,26.60,.30,4.1); UWA=Polygon(_wl+_wp[::-1]).buffer(0)
UTA=Polygon([(-.5,23.5),(.55,23.42),(1.15,23.62),(1.75,23.38),(2.45,23.74),(2.85,24.30),(3.45,24.62),(3.25,25.25),(3.55,25.80),(2.95,26.28),(2.35,26.18),(1.80,26.58),(1.05,26.42),(.5,26.62),(-.5,26.4)])
LIC+=[('dsc',lambda A:np.c_[A[:,2],A[:,1],.1-A[:,0]],UWA,(-.28,.24),lambda A:A[:,0].min()>-.13 and A[:,2].min()>22.5 and A[:,2].max()<30.5),('dta',lambda A:np.c_[A[:,0],A[:,2],122.4-A[:,1]],UTA,(-.06,.8),lambda A:A[:,0].min()>-.06 and A[:,1].min()>121.5 and A[:,2].max()<34.5 and A[:,2].min()>19)]
LIC+=[('okt',lambda A:np.c_[A[:,0],A[:,1],A[:,2]-22.6],UOK,(-.06,.80),lambda A:A[:,1].max()>127.8 and A[:,0].max()<.45),('dsz',lambda A:np.c_[A[:,0],A[:,2],128.6-A[:,1]],USZ,(-.05,.34),lambda A:A[:,1].min()>128.2 and A[:,1].max()<128.7 and (A[:,2].min()>23.3 or A[:,0].min()>-.3))]
for q in PL:
    if q['r']=='sz2': q['ubyt']=q['poly'].intersection(UWA); q['zos']=q['poly'].difference(UWA)
for L in LIC: shapely.prepare(L[2])
SKORA={}
def tnij(V,AT):
    """V: n x 3 x 3 w układzie hotelu; AT: lista atrybutów n x 3 x c -> nowe listy"""
    out=[(V[i],[a[i] for a in AT]) for i in range(len(V))]
    for naz,odw,U,(w0,w1),filtr in LIC:
        if U.is_empty: continue
        ux0,uy0,ux1,uy1=U.bounds; no=[]
        for T,a in out:
            mn,mx=T.min(0),T.max(0)
            if naz!='wyk' and naz!='ws' and naz[0]!='d':
                if mx[1]<uy0 or mn[1]>uy1: no.append((T,a)); continue
            if not filtr(T): no.append((T,a)); continue
            q=odw(T)
            if q[:,2].min()<w0 or q[:,2].max()>w1 or q[:,0].max()<ux0 or q[:,0].min()>ux1 or q[:,1].max()<uy0 or q[:,1].min()>uy1: no.append((T,a)); continue
            uv=q[:,:2]; a1,a2=uv[1]-uv[0],uv[2]-uv[0]; ar=abs(a1[0]*a2[1]-a1[1]*a2[0])/2
            if ar>2e-4:
                if naz in('fr','le','pr') : SKORA.setdefault(naz,[]).append(q)
                p=Polygon(uv)
                if not U.intersects(p): no.append((T,a)); continue
                R=p.difference(U); ba=uv
            else:
                i,j=max(((0,1),(0,2),(1,2)),key=lambda t:np.hypot(*(uv[t[0]]-uv[t[1]]))); k=uv[j]-uv[i]; L_=np.hypot(*k)
                if L_<1e-5: 
                    if U.contains(Point(uv[0])): continue
                    no.append((T,a)); continue
                k/=L_; s=(uv-uv[i])@k; ba=np.c_[s,q[:,2]]; p=Polygon(ba); ls=LineString([uv[i]-k*1e-4,uv[j]+k*1e-4]); z=ls.intersection(U)
                if z.length<1e-3: no.append((T,a)); continue
                if p.area<1e-7: continue
                cz=[g for g in (z.geoms if hasattr(z,'geoms') else [z]) if g.length>1e-4]; R=p
                for g in cz: c=(np.array(g.coords)-uv[i])@k; R=R.difference(box(c.min(),-99,c.max(),99))
            for g in zl(R,2e-5):
                v,t=troj(g); M=np.c_[ba,np.ones(3)]
                try: l=np.linalg.solve(M.T,np.c_[v,np.ones(len(v))].T).T
                except np.linalg.LinAlgError: continue
                P3=l@T; A2=[l@x for x in a]
                n0=np.cross(T[1]-T[0],T[2]-T[0])
                for c in t:
                    if np.cross(P3[c[1]]-P3[c[0]],P3[c[2]]-P3[c[0]])@n0<0: c=c[::-1]
                    no.append((P3[c],[x[c] for x in A2]))
        out=no
    return out
KRATKI=((822,530,979,673),(546,886,704,951))      # kratki wentylacji w teksturze okien zostają w bryle
def bez_szyb(j,b,p):
    U=acc(j,b,p['attributes']['TEXCOORD_0'])*1024; T=acc(j,b,p['indices'])[:,0].astype(int).reshape(-1,3); x,y=U[T].mean(1).T; z=np.zeros(len(T),bool)
    if j['materials'][p['material']]['name']=='okna':
        for a,c,d,e in KRATKI: z|=(x>a)&(x<d)&(y>c)&(y<e)
    p['_t']=z; return z.any()
def przytnij(f,cel):
    j,b=glb(f); bufs=[]; views=[]; 
    def dod(a,cel_=None):
        o=sum(len(x) for x in bufs); d=a.tobytes(); d+=b'\0'*(-len(d)%4); bufs.append(d); views.append(dict(buffer=0,byteOffset=o,byteLength=len(d),**({'target':cel_} if cel_ else {}))); return len(views)-1
    st=j['bufferViews']; na=[]; przed=po=0
    for im in [q for q in j.get('images',[]) if 'bufferView' in q]: v=st[im['bufferView']]; im['bufferView']=dod(np.frombuffer(b,np.uint8,v['byteLength'],v.get('byteOffset',0)))
    for m in j['meshes']:
        for p in m['primitives'][:]:
            if m['name']=='okna' and j['materials'][p['material']]['name'] in('okna','szklo'):
                if not bez_szyb(j,b,p): m['primitives'].remove(p); continue
            A={k:acc(j,b,i) for k,i in p['attributes'].items()}; ix=acc(j,b,p['indices'])[:,0].astype(int); T=ix.reshape(-1,3); V=A['POSITION'].astype(float); V=np.c_[V[:,0]+12.5,V[:,1],-V[:,2]]; T=T[p['_t']] if '_t' in p else T; p.pop('_t',None)
            if j['materials'][p['material']]['name'] in('basen','woda'): q_=V[T].mean(1); T=T[~((q_[:,0]>12.9)&(q_[:,0]<40.1)&(q_[:,2]>4.9)&(q_[:,2]<24.1)&(q_[:,1]<122.72))]      # niecka i woda po 50 latach: basen_r.py
            q_=V[T]; T=T[~((q_[:,:,0].min(1)>-3.0)&(q_[:,:,0].max(1)<0)&(q_[:,:,1].min(1)>53.9)&(q_[:,:,1].max(1)<56.6)&(q_[:,:,2].min(1)>26.55)&(q_[:,:,2].max(1)<29.05)&(m['name']=='ramy-stal-zielen'))]      # druga kabina też spadła: szyb jest pusty
            if os.path.basename(f)=='hotel-dach.bin' and 'TEXCOORD_0' in A and A['TEXCOORD_0'].dtype==np.float32:
                q_=V[T]; DON=lambda x0,x1,z0,z1:(q_[:,:,0].min(1)>x0-.02)&(q_[:,:,0].max(1)<x1+.02)&(q_[:,:,2].min(1)>z0-.02)&(q_[:,:,2].max(1)<z1+.02)&(q_[:,:,1].min(1)>122.39)&(q_[:,:,1].max(1)<123.6)      # donice i ich rośliny po 50 latach: donice_r.py
                T=T[~(DON(4.7,5.6,3,5)|DON(4.7,5.6,9.4,11.4)|DON(4.7,5.6,15.8,17.8)|DON(8.4,16.8,.25,1.1)&(q_[:,:,2].max(1)>.27)|DON(9.9,10.3,21.9,23.4)|DON(9.9,10.67,26.2,27.29)|(DON(4.5,5.9,2.8,18.2)|DON(8.1,17.2,.05,1.4)|DON(9.7,10.9,21.7,27.5))&(m['name']=='dach-reszta'))]
            if m['name'].startswith('ramy'): q_=V[T]; T=T[~((q_[:,:,2].max(1)<-.25)&(q_[:,:,0].min(1)>7.5)&(q_[:,:,0].max(1)<17.5)|(q_[:,:,0].max(1)<-.25)&(q_[:,:,2].min(1)>0)&(q_[:,:,2].max(1)<22)&(q_[:,:,1].max(1)<99))]      # słupki wykuszy rysują nowe okna
            if not len(T): m['primitives'].remove(p); continue
            kl=[k for k in A if k!='POSITION']; przed+=len(T); out=tnij(V[T],[A[k][T].astype(float) for k in kl]); po+=len(out)
            X=np.concatenate([o[0] for o in out]); X=np.c_[X[:,0]-12.5,X[:,1],-X[:,2]].astype(np.float32); R={k:np.concatenate([o[1][i] for o in out]) for i,k in enumerate(kl)}
            R={k:(np.round(v).astype(A[k].dtype) if A[k].dtype!=np.float32 else v.astype(np.float32)) for k,v in R.items()}
            kl2=np.concatenate([X.view(np.uint8).reshape(len(X),-1)]+[np.ascontiguousarray(R[k]).view(np.uint8).reshape(len(X),-1) for k in kl],1); _,pi,inv=np.unique(kl2,axis=0,return_index=True,return_inverse=True); X=X[pi]; inv=inv.ravel()
            p['attributes']={}
            def ak(a,ct,ty,norm=False,**k): na.append(dict(bufferView=dod(a),componentType=ct,count=len(a),type=ty,**({'normalized':True} if norm else {}),**k)); return len(na)-1
            p['attributes']['POSITION']=ak(X,5126,'VEC3',min=X.min(0).tolist(),max=X.max(0).tolist())
            for k in kl:
                v=R[k][pi]; ct={np.dtype(np.float32):5126,np.dtype(np.uint8):5121,np.dtype(np.int8):5120}[v.dtype]; c=v.shape[1]
                if ct==5120: v=np.c_[v,np.zeros(len(v),np.int8)]; na.append(dict(bufferView=dod(v),componentType=ct,count=len(v),type='VEC3',normalized=True)); views[-1]['byteStride']=4; p['attributes'][k]=len(na)-1
                else: p['attributes'][k]=ak(v,ct,'VEC%d'%c,ct==5121)
            p['indices']=ak(inv.astype(np.uint32),5125,'SCALAR')
    pust=[i for i,m in enumerate(j['meshes']) if not m['primitives']]
    for n_ in j['nodes']:
        if n_.get('mesh') in pust: del n_['mesh']
        elif 'mesh' in n_: n_['mesh']-=sum(i<n_['mesh'] for i in pust)
    j['meshes']=[m for m in j['meshes'] if m['primitives']]
    j['accessors']=na; j['bufferViews']=views; d=b''.join(bufs); j['buffers']=[dict(byteLength=len(d))]; js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); open(cel,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(js)+len(d))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(d),b'BIN\0')+d); print(os.path.basename(f),'trójkąty',przed,'->',po)
if __name__=='__main__':
    os.makedirs('wyn',exist_ok=True)
    for n in('elewacja','dach'): przytnij(S+f'ruina/hotel-{n}.bin',f'wyn/hotel-{n}.bin')
    SK={k:np.array(v) for k,v in SKORA.items()}; pickle.dump(SK,open('skora.pkl','wb')); pickle.dump({L[0]:L[2] for L in LIC if L[0]!='ws'},open('lica.pkl','wb'))
