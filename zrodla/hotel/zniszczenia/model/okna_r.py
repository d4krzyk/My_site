# OKNA PO 50 LATACH: ramy, tafle pęknięte od miejsca uderzenia i pokoje z planu za nimi -> dokłada się do buforów
from siatka import *
import collections
from shapely.prepared import prep
R9=np.random.default_rng(77); L9=R9.random
LICA_=pickle.load(open('lica.pkl','rb'))
def tafle():
    """wszystkie okna nowego hotelu jako prostokąty (albo wielokąty skośne): punkty 3D w układzie hotelu i zwrot na zewnątrz"""
    j,b=glb(S+'ruina/hotel-elewacja.bin'); O=[]
    for m in j['meshes']:
        if m['name']!='okna': continue
        for p in m['primitives']:
            n=j['materials'][p['material']]['name']
            if n=='gladki': continue
            V=acc(j,b,p['attributes']['POSITION']).astype(float); U=acc(j,b,p['attributes']['TEXCOORD_0'])*1024; T=acc(j,b,p['indices'])[:,0].astype(int).reshape(-1,3); q=V[T]; N=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]); l=np.linalg.norm(N,axis=1); ok=l>1e-6
            x,y=U[T].mean(1).T
            if n=='okna':
                for a,c,d,e in KRATKI: ok&=~((x>a)&(x<d)&(y>c)&(y<e))
            T=T[ok]; q=q[ok]; N=N[ok]/l[ok][:,None]; N=np.c_[N[:,0],N[:,1],-N[:,2]]; V=np.c_[V[:,0]+12.5,V[:,1],-V[:,2]]; q=V[T]; _,w=np.unique(np.round(V,2),axis=0,return_inverse=True); w=w.ravel(); par=list(range(len(T)))
            def f(a):
                while par[a]!=a: a=par[a]
                return a
            E={}
            for i,t in enumerate(w[T]):
                for a,c in((0,1),(1,2),(2,0)):
                    k=(min(t[a],t[c]),max(t[a],t[c]))
                    for o in E.get(k,[]):
                        if N[o]@N[i]>.9995: par[f(o)]=f(i)
                    E.setdefault(k,[]).append(i)
            C=collections.defaultdict(list)
            for i in range(len(T)): C[f(i)].append(i)
            for c in C.values():
                n_=N[c[0]]; eu=np.array([-n_[2],0,n_[0]]); eu/=np.linalg.norm(eu); ev=np.cross(eu,n_); ev=ev if ev[1]>0 else -ev; o=q[c[0]][0]; P=unary_union([Polygon([((v-o)@eu,(v-o)@ev) for v in q[i]]).buffer(.002) for i in c]).buffer(-.002).simplify(.01)
                if P.geom_type!='Polygon' or P.area<.06: continue
                O.append(dict(o=o,eu=eu,ev=ev,n=n_,P=P,c=q[c].reshape(-1,3).mean(0),sk=n=='szklo'))
    return O
def pkt3(t,A,w=0.):
    A=np.asarray(A,float)
    if 'seg' not in t: return t['o']+A[:,:1]*t['eu']+A[:,1:2]*t['ev']-w*t['n']
    return np.array([(lambda s:s['o']+(u-s['u'])*s['eu']+v*s['ev']-w*s['n'])(next((s for s in t['seg'] if u<=s['u']+s['l']+1e-6),t['seg'][-1])) for u,v in A])
def wyrwane(c,n):
    """odległość środka okna od wyrwy w jego ścianie (ujemna: okna już nie ma)"""
    d=99.; x,y,z=c
    def o(g,u,v):
        if g.is_empty: return 99.
        p=Point(u,v); return -1. if g.contains(p) else g.distance(p)
    if z<.6 and z>-.5: d=min(d,o(LICA_['fr'],x,y))
    if x<.6 and z<22.7: d=min(d,o(LICA_['le'],z,y))
    if x>24.6: d=min(d,o(LICA_['pr'],z,y))
    if z<-.25 and 7.6<x<17.4 and 65.5<y<77.5: u=odwr(np.array([c]))[0]; d=min(d,o(LICA_['wyk'].buffer(.35),u[0],u[1]))
    return d
RAMA=(.27,.20,.155); kol9=lambda k,v=.12:tuple(np.array(k)*(1-v+2*v*L9()))
def skrz(t,x0,x1,y0,y1,w0,w1,k,boki='',gr='z',mat='mebel'):   # belka ramy w płaszczyźnie okna; boki: które ścianki widać
    for s in t.get('seg',[t]):
        if 'u' in s:
            a_,b__=max(x0,s['u']),min(x1,s['u']+s['l'])
            if b__-a_<.004: continue
        else: a_,b__=x0,x1
        V=np.array([(a_,y0),(b__,y0),(b__,y1),(a_,y1)]); f=(lambda w:s['o']+(V[:,:1]-s.get('u',0))*s['eu']+V[:,1:]*s['ev']-w*s['n']); F=f(w0); B_=f(w1); K=[(F[[0,1,2,3]],s['n'])]
        if 'd' in boki: K.append((np.array([F[0],F[1],B_[1],B_[0]]),-s['ev']))
        if 'g' in boki: K.append((np.array([F[3],F[2],B_[2],B_[3]]),s['ev']))
        if 'l' in boki and a_==x0: K.append((np.array([F[0],F[3],B_[3],B_[0]]),-s['eu']))
        if 'p' in boki and b__==x1: K.append((np.array([F[1],F[2],B_[2],B_[1]]),s['eu']))
        for q,nn in K: sciana(q,np.array([[0,1,2],[0,2,3]]),nn,mat,np.zeros((4,2)),k,gr,W3)
def szklo(t,g,w,dol,gora,brud):   # odłamek: tafla i jasna krawędź grubości
    for s in t.get('seg',[t]):
      for g_ in (zl(g.intersection(box(s['u'],-99,s['u']+s['l'],99)),.001) if 'u' in s else [g]):
        V,T=troj(g_)
        if not len(T): continue
        u=np.c_[V[:,0],(V[:,1]-dol)/max(gora-dol,.1)]; P3=s['o']+(V[:,:1]-s.get('u',0))*s['eu']+V[:,1:]*s['ev']-w*s['n']; sciana(P3,T,s['n'],'szyba',np.c_[u[:,0]*.5,u[:,1].clip(0,1)*.98+.01],(brud,brud,brud),'o',W3)
GRK=[.012]
def krawedz(t,a,b_,w,gr=None):
    gr=(gr or GRK[0])*(.35+.9*L9())
    a=np.array(a);b_=np.array(b_); d=b_-a; l=np.hypot(*d)
    if l<.05: return
    n=np.array([-d[1],d[0]])/l*gr; V=pkt3(t,np.array([a-n,b_-n,b_+n,a+n]),w-.006); sciana(V,np.array([[0,1,2],[0,2,3]]),(t['seg'][len(t['seg'])//2] if 'seg' in t else t)['n'],'mebel',np.zeros((4,2)),(.66,.72,.68),'o',W3)
PROS=[0]
def rysa(a,b_,n,ug,K_=None):
    """pęknięcie szkła: łagodny łuk z drobnym, nieregularnym zębem"""
    if PROS[0]: return [np.array(a,float),np.array(b_,float)]
    a=np.array(a,float); b_=np.array(b_,float); d=b_-a; l=np.hypot(*d)+1e-9; e=np.array([-d[1],d[0]])/l; s=np.sort(np.r_[0,(np.arange(1,n)+(L9(n-1)-.5)*.7)/n,1]); luk=(L9()-.5)*ug*2; return [a+d*u+e*l*(luk*u*(1-u)*2+(0 if u in(0,1) else (L9()-.5)*ug*.45)) for u in s]
def pekniecie(P,stan):
    """szyba pękła od uderzenia: rysy biegną łukami do ramy, rozdwajają się, a przy samej ramie zostają zęby, długie ostrza i narożniki. Zwraca kawałki, które się trzymają"""
    resz=stan=='resztki'; GRK[0]=.0045 if stan=='pekla' else .010; x0,y0,x1,y1=P.bounds; w,h=x1-x0,y1-y0; ro=P.exterior; G=lambda s:np.array(ro.interpolate(s%ro.length).coords[0]); Lr=ro.length
    m=np.array([x0+w*(.14+.72*L9()),y0+h*(.22+.56*L9())]); n=int(R9.integers(6,10)) if stan=='pekla' or PROS[0] else int(R9.integers(9,15)); d=L9(n)**1.7+.12; s=np.cumsum(d)/d.sum()*Lr+L9()*Lr      # bardzo nierówne odstępy: obok siebie ostrza i duże płaty
    E=[G(q) for q in s]; pr=min(w,h)*(.05+.09*L9()); K=[]; RY=[]
    for e in E: k=e-m; k/=np.hypot(*k)+1e-9; RY.append([np.array(m+k*pr*(.5+1.1*L9()))]+rysa(m+k*pr*1.6,e,4,.10)[0:])
    for i in range(n):
        j_=(i+1)%n; a,b_=RY[i],RY[j_]; sa,sb=s[i],s[j_]+(Lr if j_==0 else 0); nar=[np.array(c) for c in ro.coords[:-1] if 1e-4<(ro.project(Point(c))-sa)%Lr<(sb-sa)-1e-4]; nar.sort(key=lambda c:(ro.project(Point(c))-sa)%Lr)
        q=Polygon(a+nar+b_[::-1]).buffer(0).intersection(P)
        for g in zl(q,.002):
            c=np.array(g.centroid.coords[0]); wys=(c[1]-y0)/h
            if stan=='pekla':
                if L9()<(.86 if g.area<.25 else .96): K.append(g)
                continue
            r=L9(); szer=(sb-sa)/Lr
            if r<(.10 if wys<.45 else .30): continue      # wypadł razem z kitem
            gl=(.06+.10*L9()) if r<.45 else (.14+.26*L9()) if wys>.45 else (.22+.50*L9()**1.3)      # ile zostało od ramy w głąb
            if szer<.07 and r>.6: gl=min(gl*1.9,.8)      # wąskie ostrze sięga daleko
            if resz:
                if r<.58: continue
                gl=min(gl*.55,.22)
            A=a[-1]+(m-a[-1])*gl*(.35+1.1*L9()); B_=b_[-1]+(m-b_[-1])*gl*(.35+1.1*L9()); md=(a[-1]+b_[-1])/2; Cz=md+(m-md)*gl*(.5+1.0*L9()) if L9()<.6 else None
            kr=rysa(A,Cz,3,.12)[:-1]+rysa(Cz,B_,3,.12) if Cz is not None else rysa(A,B_,4,.16)
            ost=Polygon([a[-1]]+kr+[b_[-1]]+nar[::-1]).buffer(0).intersection(g)
            for o in zl(ost,.0012):
                if o.buffer(.008).intersection(ro).length>.05: K.append(o)
    return K
def okno(t,stan,brud,dal):
    PROS[0]=dal==2; P=t['P']; x0,y0,x1,y1=P.bounds; w,h=x1-x0,y1-y0; pros=P.area>.93*w*h; fr=.055; gl=.10
    if pros:
        k=kol9(RAMA,.08); skrz(t,x0,x1,y0,y0+fr,-.02,gl,k,'g'); skrz(t,x0,x1,y1-fr,y1,-.02,gl,k,'d'); skrz(t,x0,x0+fr,y0+fr,y1-fr,-.02,gl,k,'p'); skrz(t,x1-fr,x1,y0+fr,y1-fr,-.02,gl,k,'l')
        nk=1 if w<1.72 or 'seg' in t else max(2,int(round(w/1.35))); X=np.linspace(x0,x1,nk+1)
        for x in X[1:-1]: skrz(t,x-.035,x+.035,y0+fr,y1-fr,-.03,gl,k,'lp')
        Pn=[box(a+(fr if i==0 else .035),y0+fr,b_-(fr if i==nk-1 else .035),y1-fr) for i,(a,b_) in enumerate(zip(X,X[1:]))]
    else:      # skośne okno wysunięcia: rama z listew wzdłuż boków i podział co ok. 2 m
        k=kol9(RAMA,.08); S_=np.array(P.exterior.coords)[:-1]; c0=np.array(P.centroid.coords[0])
        for a,b_ in zip(S_,np.roll(S_,-1,0)):
            d=b_-a; l=np.hypot(*d)
            if l<.1: continue
            n=np.array([-d[1],d[0]])/l; n=n if (c0-a)@n>0 else -n; V=np.array([a,b_,b_+n*fr*1.3,a+n*fr*1.3]); sciana(pkt3(t,V,-.02),np.array([[0,1,2],[0,2,3]]),t['n'],'mebel',np.zeros((4,2)),k,'z',W3); q=np.r_[pkt3(t,V[2:],-.02),pkt3(t,V[2:],gl)][[0,1,3,2]]; sciana(q,np.array([[0,1,2],[0,2,3]]),t['eu']*n[0]+t['ev']*n[1],'mebel',np.zeros((4,2)),k,'z',W3)
        I=P.buffer(-fr,join_style=2); nk=max(1,int(round(w/2.1))) if w>1.9 else 1; X=np.linspace(x0,x1,nk+1); Pn=[]
        mh=2 if h>4 else 1; Y=np.linspace(y0,y1,mh+1)
        for x in X[1:-1]:
            for g in zl(I.intersection(box(x-.035,y0,x+.035,y1)),1e-4): V,T=troj(g); sciana(pkt3(t,V,-.03),T,t['n'],'mebel',np.zeros((len(V),2)),k,'z',W3)
        for y in Y[1:-1]:
            for g in zl(I.intersection(box(x0,y-.035,x1,y+.035)),1e-4): V,T=troj(g); sciana(pkt3(t,V,-.03),T,t['n'],'mebel',np.zeros((len(V),2)),k,'z',W3)
        Pn=[g for a,b_ in zip(X,X[1:]) for e,f in zip(Y,Y[1:]) for g in zl(I.intersection(box(a+.03,e+(.03 if e>y0 else 0),b_-.03,f-(.03 if f<y1 else 0))),.05)]
    ile=0
    for p in Pn:
        if p.is_empty or p.area<.02: continue
        r=L9(); st=stan if stan in('puste',) else ('cala' if r<stan[0] else 'pekla' if r<stan[1] else 'zbita' if r<stan[2] else 'puste'); b_=brud*(.8+.4*L9()); y0_,y1_=p.bounds[1],p.bounds[3]
        if st=='cala': szklo(t,p,.03,y0_,y1_,b_); ile+=1
        elif st in('pekla','zbita'):
            if p.area<.35 and st=='zbita': st='pekla'
            obr=p.exterior.buffer(.012)
            for g in pekniecie(p,st):
                szklo(t,g,.03,y0_,y1_,b_)
                if dal<2:
                    q=np.array(g.exterior.coords)
                    for a,c in zip(q,q[1:]):
                        if not obr.contains(Point((a+c)/2)): krawedz(t,a,c,.03)
            ile+=1
    return ile
# --- pokój za oknem: obrys z rzutu, ucięty 6 m od okna; ściany, podłoga i sufit w barwach z planu ---
ZROB={}
def barwy(p,r): w,(l,lh),f=malow(p,r); return w,l,lh,f
ok_=lambda m:m if os.path.exists(S+f'tek/t/{m}.png') else 's-tynk'
def sufit(g,p,Y):
    """sufit po 50 latach: rozmokłe płyty na listwach, część spadła (widać ciemny strop), część zwisa na jednym boku; bliżej okna ubyło więcej"""
    bx=g.bounds; k=.62; V,T=troj(g); sciana(np.c_[V[:,0],np.full(len(V),Y),V[:,1]],T,[0,-1,0],'s-beton',V/2.4,(.34,.32,.29),'n',W3); mok=[(bx[0]+(bx[2]-bx[0])*L9(),bx[1]+(bx[3]-bx[1])*L9()**1.6,.6+1.1*L9()) for _ in range(3)]; yl=Y-.13
    for i in range(int((bx[2]-bx[0])/k)+1):
        for j in range(int((bx[3]-bx[1])/k)+1):
            x,z=bx[0]+i*k,bx[1]+j*k; q=box(x+.012,z+.012,x+k-.012,z+k-.012).intersection(g)
            if q.area<.02: continue
            cx,cz=x+k/2,z+k/2; br=max(max(0,1-math.hypot(cx-a,cz-b)/r) for a,b,r in mok); st=L9()-br*1.15; kol=np.array([.80,.765,.69])*(.86+.16*L9())*(1-.30*br*np.array([.5,1.,1.7]))
            if st<-.28: continue
            V,T=troj(q)
            if st<-.06 and q.area>.25:      # płyta wisi na jednym boku
                f=.5+.75*L9(); s_=1 if L9()<.5 else -1; u=(V[:,0]-x if s_>0 else x+k-V[:,0]); X=np.c_[(x if s_>0 else x+k)+s_*u*math.cos(f),yl-u*math.sin(f),V[:,1]]; sciana(X,T,[s_*-math.sin(f),-math.cos(f),0],'s-tynk',V/2.4,kol,'n',W3); sciana(X,T,[s_*math.sin(f),math.cos(f),0],'s-tynk',V/2.4,kol*.7,'n',W3)
            else:
                if L9()<.22 or br>.25:      # wykruszony róg
                    c_=[(x,z),(x+k,z),(x+k,z+k),(x,z+k)][int(L9()*4)]; r_=.12+.28*L9(); q=q.difference(Polygon([(c_[0]+r_*(.6+.8*L9())*math.cos(t),c_[1]+r_*(.6+.8*L9())*math.sin(t)) for t in np.arange(0,6.2,.8)]).buffer(0)); q=max(zl(q,.01) or [q],key=lambda o:o.area); V,T=troj(q)
                if len(T): sciana(np.c_[V[:,0],yl-.05*br*np.sin((V[:,0]-x)/k*3.1),V[:,1]],T,[0,-1,0],'s-tynk',V/2.4,kol,'n',W3)
    for i in range(int((bx[2]-bx[0])/k)+1):
        for l in zl(box(bx[0]+i*k-.016,bx[1],bx[0]+i*k+.016,bx[3]).intersection(g),.005): V,T=troj(l); sciana(np.c_[V[:,0],np.full(len(V),yl-.008),V[:,1]],T,[0,-1,0],'mebel',np.zeros((len(V),2)),(.36,.27,.20),'n',W3)
    for j in range(int((bx[3]-bx[1])/k)+1):
        for l in zl(box(bx[0],bx[1]+j*k-.016,bx[2],bx[1]+j*k+.016).intersection(g),.005): V,T=troj(l); sciana(np.c_[V[:,0],np.full(len(V),yl-.008),V[:,1]],T,[0,-1,0],'mebel',np.zeros((len(V),2)),(.40,.30,.22),'n',W3)
BEZ=None
def pudlo(p,poly,r,fas,gl=6.,y1=None,zap=0.):
    """fas: (oś, wartość, zwrot do środka)"""
    os_,w0,zw=fas; pas=box(-99,min(w0-zw*zap,w0+zw*gl),199,max(w0-zw*zap,w0+zw*gl)) if os_=='z' else box(min(w0-zw*zap,w0+zw*gl),-99,max(w0-zw*zap,w0+zw*gl),199); Y0=p*H+.03; Y1=y1 or p*H+3.32; w,l,lh,f=barwy(p,r); n0=0
    if BEZ: poly=poly.difference(BEZ(p))      # tu przeszła dziura nad windami: te pomieszczenia rysuje szyb_r.py
    for g in zl(poly.intersection(pas).buffer(-.03,join_style=2),.3):
        g=shapely.geometry.polygon.orient(g,1); V,T=troj(g); A=lambda y:np.c_[V[:,0],np.full(len(V),y),V[:,1]]; m=ok_({'beton':'s-beton'}.get(f,f)); sciana(A(Y0),T,[0,1,0],m,V/kafel(m),(.80,.78,.74),'n',W3); (sufit(g,p,Y1) if 0<p<8 and g.bounds[1]<1. else sciana(A(Y1),T,[0,-1,0],'s-tynk',V/kafel('s-tynk'),(.78,.76,.71),'n',W3)); q=np.array(g.exterior.coords)
        for a,b_ in zip(q,q[1:]):
            d=b_-a; L=np.hypot(*d)
            if L<.05: continue
            nn=np.array([-d[1],0,d[0]])/L; c=(a+b_)/2; k_=0 if os_=='x' else 1
            if (c[k_]-w0)*zw<.30 and (abs(d[k_])<.1 or (c[k_]-w0)*zw<-.1): continue     # ściana z oknem: rysuje ją elewacja
            for m,e,h_,kk in(((ok_(l),Y0,p*H+lh,(.86,.84,.80)),(ok_(w),p*H+lh,Y1,(.88,.86,.82))) if l and lh else ((ok_(w),Y0,Y1,(.88,.86,.82)),)): Q=np.array([[a[0],e,a[1]],[b_[0],e,b_[1]],[b_[0],h_,b_[1]],[a[0],h_,a[1]]]); sciana(Q,np.array([[0,1,2],[0,2,3]]),nn,m,np.array([[0,e],[L,e],[L,h_],[0,h_]])/kafel(m),kk,'n',W3)
    return n0
