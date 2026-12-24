# modele projektanta D (piwnica, technika, personel, zaplecze basenu, dach). Wymiary w katalogu wyp/D.js; sprawdzenie: D-spr.py
from baza import *
import baza, wspolne as W
D,O,M,K,L,B,LI='drewno','obicie','metal','kolory','lastryko','beton','listwa'
JA,SZ,CS,CZR,BO,ZI,NI,PI,BR,KO,GR,SA,KR,ST,JST,BE=0,1,2,3,4,5,6,7,8,10,12,14,19,21,22,20
def p(x0,x1,y0,y1,z0,z1,mat=K,b=0,k=None,bez='',mac=None): W.pud(x0,x1,y0,y1,z0,z1,mat,b,1,k,mac,bez)
def zbm(bm,mat,k=None,uv=None):
    sciany(bm); z_bm(bm,mat,50,k,uv)
def petle(Ls,mat,k=None,c0=True,c1=True,odw=False): # skóra na kolejnych pętlach punktów; odw: wnętrze (patrzymy do środka)
    n=len(Ls[0]); V=[q for l in Ls for q in l]; F=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(len(Ls)-1) for i in range(n)]
    if c0: F.append(list(range(n))[::-1])
    if c1: F.append([(len(Ls)-1)*n+i for i in range(n)])
    P=np.array(V,float); o=P.mean(0); v=0
    for f in F:
        for a in range(1,len(f)-1): v+=np.dot(P[f[0]]-o,np.cross(P[f[a]]-o,P[f[a+1]]-o))
    if (v<0)!=odw: F=[f[::-1] for f in F]
    dodaj(V,F,mat,None,50,k)
def okt(a,b,r,y,x=0,z=0): return [(x+q[0],y,z+q[1]) for q in ((a-r,-b),(a,-b+r),(a,b-r),(a-r,b),(-a+r,b),(-a,b-r),(-a,-b+r),(-a+r,-b))]
def uk(a,b): # układ prawoskrętny z osią y wzdłuż a→b
    a=np.array(a,float); d=np.array(b,float)-a; l=np.linalg.norm(d); d/=l; h=np.array([0,1,0.]) if abs(d[1])<.9 else np.array([0,0,1.]); u=np.cross(h,d); u/=np.linalg.norm(u); return a,d,u,np.cross(u,d),l
def walec(a,b,prof,mat=K,k=None,n=8,f0=None): # bryła obrotowa wzdłuż a→b; prof: promień albo [(r, odległość od a)]
    a,d,u,v,l=uk(a,b); prof=[(0,0),(prof,0),(prof,l),(0,l)] if not hasattr(prof,'__len__') else prof; f0=pi/n if f0 is None else f0; V=[];F=[];W=[]
    for r,h in prof:
        if r<1e-6: W.append([len(V)]*n); V.append(a+d*h)
        else: W.append([len(V)+i for i in range(n)]); V+=[a+d*h+(u*cos(f0+2*pi*i/n)+v*sin(f0+2*pi*i/n))*r for i in range(n)]
    for A,C in zip(W,W[1:]):
        for i in range(n):
            q=[A[i],C[i],C[(i+1)%n],A[(i+1)%n]]; q=[e for j,e in enumerate(q) if e not in q[:j]]
            if len(q)>2: F.append(q)
    dodaj(V,F,mat,None,50,k)
def belka(a,b,w,h,mat=D,f=0,k=None): # prosta listwa od a do b: w poziomo w poprzek, h w górę; słój wzdłuż
    a,d,u,v,l=uk(a,b); v=-v if v[1]<0 or (abs(v[1])<1e-6 and v[2]<0) else v; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); s=SK.get(mat,1); o=(a[0]+a[2]+a[1])*.37
    for q in bm.verts: c=a+d*l*(q.co.y+.5)+u*w*q.co.x+v*h*q.co.z; q.co=c
    fazuj(bm,min(f,.4*min(w,h))); zbm(bm,mat,k,lambda c:((np.dot(np.array(c)-a,u)+np.dot(np.array(c)-a,v)+o)/s,np.dot(np.array(c)-a,d)/s) )
def pryzma(os,P,a,b,mat=K,f=0,k=None): # wielokąt P wyciągnięty wzdłuż osi: 'x' P=(z,y), 'z' P=(x,y), 'y' P=(x,z)
    g={'x':lambda u,v,w:(w,v,u),'z':lambda u,v,w:(u,v,w),'y':lambda u,v,w:(u,w,v)}[os]; bm=bmesh.new(); A=[bm.verts.new(g(*q,a)) for q in P]; C=[bm.verts.new(g(*q,b)) for q in P]; n=len(P)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],C[(i+1)%n],C[i]])
    bm.faces.new(A[::-1]); bm.faces.new(C); 
    if f: fazuj(bm,f)
    uv=None
    if mat==D: q=np.ptp(np.array(P),0); i={'x':(2,1),'z':(0,1)}.get(os,(0,2)); e=(1,0) if os=='y' and b-a>.3 else (i if q[0]>q[1] else i[::-1]); uv=lambda c:((c[e[1]]+c[3-e[0]-e[1]])/1.2,c[e[0]]/1.2)
    zbm(bm,mat,k,uv)
def pier(c,R,r,os='y',mat=M,k=None,n=10,m=4,kol=None): # obręcz; kol: barwy kolejnych segmentów
    c=np.array(c,float); e={'y':((1,0,0),(0,0,1),(0,1,0)),'z':((1,0,0),(0,1,0),(0,0,1)),'x':((0,1,0),(0,0,1),(1,0,0))}[os]; e=[np.array(q,float) for q in e]
    T=lambda i,j: c+(e[0]*cos(2*pi*i/n)+e[1]*sin(2*pi*i/n))*(R+r*cos(2*pi*(j+.5)/m))+e[2]*r*sin(2*pi*(j+.5)/m); z=np.dot(np.cross(e[0],e[1]),e[2])
    for kk in sorted(set(kol)) if kol else [k]:
        V=[T(i,j) for i in range(n+1) for j in range(m)]; F=[[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n) if not kol or kol[i%len(kol)]==kk for j in range(m)]
        dodaj(V,F if z>0 else [f[::-1] for f in F],mat,None,50,kk)
def ryfle(x0,x1,z,y0,y1,g=.03): # żłobkowany orzech jak na ladzie w holu; lico w stronę −z
    n=max(2,round((x1-x0)/.2))*4; P=[(x0+(x1-x0)*i/n,z-(-.012,.022,.022,-.012)[i%4]) for i in range(n+1)]+[(x1,z+g),(x0,z+g)]; pryzma('y',P[::-1],y0,y1,D)
def kol(x,y,z,r,g,mat=K,k=CZR,n=8): walec((x-g/2,y,z),(x+g/2,y,z),r,mat,k,n) # koło toczące się wzdłuż z

# ================= DACH =================
@mebel
def d_lezak(): # orzechowe boki, rozchylone nogi z rurki, materac w odcinkach, oparcie na podpórce
    a=.72; ca,sa=cos(a),sin(a); zb,yb=.28,.265; R=lambda s,q:(zb+s*ca-q*sa,yb+s*sa+q*ca) # układ oparcia: s wzdłuż, q w poprzek
    for s in (-1,1):
        pryzma('x',[(-.95,.27),(-.91,.225),(.62,.225),(.66,.25),(.62,.295),(-.95,.295)],s*.325-.0165,s*.325+.0165,D)
        P=[R(0,-.03),R(.74,-.03),R(.80,.0),R(.80,.04),R(0,.04)]; pryzma('x',P,s*.285-.015,s*.285+.015,D)
        rura([(s*.285,.02+R(.45,0)[1]-.02,R(.45,0)[0]),(s*.285,.25,.60)],.011,4,M)
    for z,dz in ((-.70,-.06),(.45,.06)): rura([(-.335,0,z+dz),(-.29,.235,z),(.29,.235,z),(.335,0,z+dz)],.0135,4,M)
    p(-.31,.31,.255,.275,-.93,.27,D,0) ; pryzma('x',[R(.02,-.005),R(.78,-.005),R(.78,.015),R(.02,.015)],-.27,.27,D)
    m=lambda c:(c[0],)+tuple(R(c[2],c[1]))[::-1]
    for z0,z1 in ((-.94,-.545),(-.54,-.145),(-.14,.255)): poducha(-.30,.30,.275,.352,z0,z1,O,.035)
    for z0,z1 in ((.05,.40),(.405,.755)): poducha(-.265,.265,.015,.09,z0,z1,O,.035,mac=m)
    walec((-.25,*R(.68,.10)[::-1]),(.25,*R(.68,.10)[::-1]),[(0,0),(.042,0),(.055,.03),(.055,.47),(.042,.5),(0,.5)],LI,None,6)
@mebel
def d_stolik_lez(): # lastrykowy blat na stalowej nodze, ciężka stopa, żeby wiatr nie przewrócił
    petle([okt(.17,.17,.07,0),okt(.17,.17,.07,.025),okt(.05,.05,.02,.06)],L); rura([(0,.05,0),(0,.37,0)],.022,7,M); petle([okt(.09,.09,.04,.345),okt(.185,.185,.075,.362),okt(.2,.2,.08,.372),okt(.2,.2,.08,.39),okt(.19,.19,.077,.4)],L)
@mebel
def d_lawka_dach(): # dwa lastrykowe bloki, trzy orzechowe deski
    for s in (-1,1): petle([okt(.075,.13,.02,0,s*.68),okt(.075,.13,.02,.06,s*.68),okt(.095,.175,.02,.405,s*.68)],L); p(s*.68-.05,s*.68+.05,.403,.412,-.185,.185,M,0,ST)
    for z in (-.135,0,.135): belka((-1,.43,z),(1,.43,z),.122,.04,D,.009)
@mebel
def d_natrysk_dach(): # słup z lastryka, deszczownica na wygiętej rurze, taca z rusztem
    petle([okt(.30,.21,.05,0),okt(.30,.21,.05,.05),okt(.285,.195,.045,.065)],L); p(-.24,.24,.063,.07,-.175,.03,M,0,ST)
    for i in range(6): x=-.2+i*.08; p(x-.014,x+.014,.07,.078,-.165,.02,M,0,JST,'d')
    petle([okt(.15,.085,.035,.06,0,.115),okt(.15,.085,.035,.16,0,.115),okt(.115,.065,.03,.22,0,.125),okt(.095,.055,.028,2.14,0,.13),okt(.075,.04,.02,2.18,0,.13)],L)
    rura([(0,2.12,.13),(0,2.34,.13),(0,2.387,.07),(0,2.387,-.06),(0,2.34,-.1),(0,2.28,-.1)],.013,7,M,JST); walec((0,2.19,-.1),(0,2.29,-.1),[(0,0),(.085,0),(.085,.02),(.02,.075),(.02,.1)],M,JST,8)
    walec((0,1.12,.08),(0,1.12,.03),[(.045,0),(.045,.012),(.028,.02),(.028,.04),(0,.045)],M,JST,8); p(-.07,.07,1.3,1.315,-.0,.08,M,0,JST)
@mebel
def d_brodzik(): # płytka niecka do przejścia: skośny rant z lastryka, woda do kostek
    petle([okt(.85,1.3,.12,0),okt(.83,1.28,.12,.03),okt(.72,1.17,.10,.15),okt(.69,1.14,.10,.16),okt(.62,1.07,.09,.16),okt(.60,1.05,.08,.145),okt(.57,1.02,.08,.03)],L,c0=False,c1=False); petle([okt(.6,1.05,.08,.03),okt(.6,1.05,.08,.032)],K,NI,c0=False); petle([okt(.60,1.05,.08,.11),okt(.60,1.05,.08,.112)],'szklo',c0=False)
@mebel
def d_pergola(): # betonowe słupy z głowicą, dwie belki, krata z żeber o ściętych końcach
    for i in range(5):
        for s in (-1,1): x=-8.8+i*4.4; petle([okt(.20,.20,.06,0,x,s*2.95),okt(.20,.20,.06,.12,x,s*2.95),okt(.16,.16,.05,.15,x,s*2.95),okt(.15,.15,.05,2.38,x,s*2.95),okt(.24,.18,.05,2.6,x,s*2.95)],B,c0=False)
    for s in (-1,1): pryzma('z',[(-9.3,2.72),(-9.14,2.6),(9.14,2.6),(9.3,2.72),(9.3,2.95),(-9.3,2.95)],s*2.95-.18,s*2.95+.18,B,.02)
    for i in range(17): x=-8.8+i*1.1; pryzma('x',[(-3.4,3.08),(-3.18,2.92),(3.18,2.92),(3.4,3.08),(3.4,3.2),(-3.4,3.2)],x-.08,x+.08,B)
@mebel
def d_ratownik(): # wysokie krzesło: wchodzi się od przodu po szczeblach
    T=lambda s,y,t:(s*(.40-.09*y/1.9),y,t*(.385-.15*y/1.9)+.0)
    for s in (-1,1):
        rura([T(s,0,-1),T(s,1.2,-1)],.02,4,K,KO); rura([T(s,0,1),T(s,1.2,1),(s*.29,1.88,.33)],.02,4,K,KO); rura([T(s,.55,-1),T(s,.55,1)],.014,4,K,KO); rura([T(s,1.2,-1),(s*.335,1.44,-.27),(s*.335,1.44,.26)],.015,4,K,KO); belka((s*.335,1.463,-.29),(s*.335,1.463,.22),.05,.025,D,.006)
    for y in (.28,.56,.84): a,b=T(-1,y,-1),T(1,y,-1); belka((a[0],y,a[2]),(b[0],y,b[2]),.06,.022,D)
    rura([T(-1,.3,1),T(1,.3,1)],.014,4,K,KO); rura([T(-1,1.17,-1),T(1,1.17,-1)],.014,4,K,KO); rura([T(-1,1.17,1),T(1,1.17,1)],.014,4,K,KO)
    for z in (-.22,-.10,.02,.14): belka((-.35,1.2,z),(.35,1.2,z),.105,.025,D,.006)
    for y in (1.5,1.63,1.76): z=.255+.075*(y-1.2)/.68-.0; belka((-.31,y,z),(.31,y,z),.022,.10,D,.006)
@mebel
def d_bar_dach(): # przód (−z) do gości: żłobkowany orzech, bordowy blat, drążek na stopy; z tyłu półki
    p(-1.1,1.1,0,.12,-.17,.25,K,0,CZR,'d'); ryfle(-1.1,1.1,-.20,.12,1.07,.04); p(-1.1,1.1,1.07,1.12,-.30,.30,LI,.016); p(-1.1,1.1,.12,.16,-.16,.27,D); p(-1.1,1.1,.58,.61,-.16,.25,D)
    for x in (-1.08,-.36,.36,1.08): p(x-.018,x+.018,.16,1.07,-.16,.27,D,0,None,'dg')
    p(-1.1,1.1,.12,1.07,-.165,-.155,D,0,None,'f'); rura([(-1.1,.2,-.285),(1.1,.2,-.285)],.016,7,M); [rura([(x,.2,-.285),(x,.2,-.19)],.012,4,M) for x in (-.8,0,.8)]
def butelka(x,y,z,k,h=.27,r=.036): walec((x,y,z),(x,y+h,z),[(r,0),(r,h*.6),(r*.36,h*.78),(r*.36,h),(0,h)],K,k,5)
@mebel
def d_bar_regal(): # szafka z blatem, nad nią półki z butelkami; plecy zamknięte
    p(-1.08,1.08,0,.08,-.20,.23,K,0,CZR,'d'); p(-1.1,1.1,.08,.87,-.23,.25,D); p(-1.1,1.1,.87,.905,-.25,.25,LI,.01)
    for i in range(4): x=-1.1+i*.55; p(x+.012,x+.538,.10,.85,-.248,-.228,*((K,0,KO) if i<2 else (D,0,None)),'t'); u=x+(.49 if i%2==0 else .06); p(u-.01,u+.01,.60,.74,-.27,-.246,M,0,None,'t')
    p(-1.1,1.1,.905,1.9,.225,.25,D); [p(x-.016,x+.016,.905,1.86,.0,.23,D,0,None,'d') for x in (-1.084,0,1.084)]; [p(-1.07,1.07,y,y+.026,.0,.23,D,0,None,'t') for y in (1.22,1.53)]; p(-1.1,1.1,1.86,1.9,-.02,.25,D,.01)
    for i,(x,k) in enumerate(((-.95,ZI),(-.80,BR),(-.5,KO),(-.36,BO),(.3,BR),(.42,ZI),(.8,BO),(.94,ZI))): butelka(x,1.246 if i%3 else 1.556,.12,k,.24)
    for x in (-.2,-.1,.1,.2): walec((x,1.246,.1),(x,1.36,.1),[(.026,0),(.034,.11),(0,.112)],'szklo',None,6)
    p(.15,.75,.905,.93,-.16,.14,M,0,ST,'d'); [walec((x,.93,-.02),(x,1.03,-.02),[(.05,0),(.055,.1),(0,.1)],K,KO,6) for x in (.28,.42,.56)]
@mebel
def d_hoker_dach(): # stołek na talerzu, podnóżek, grube siedzisko
    walec((0,0,0),(0,1,0),[(.2,0),(.2,.018),(.05,.045),(.024,.07),(.024,.70),(.07,.715),(0,.716)],M,JST,8); pier((0,.27,0),.145,.01,'y',M,JST,8,4); rura([(-.145,.27,0),(.145,.27,0)],.009,4,M,JST); rura([(0,.27,-.145),(0,.27,.145)],.009,4,M,JST)
    walec((0,.71,0),(0,1.71,0),[(0,0),(.165,0),(.175,.02),(.175,.05),(.145,.07),(0,.07)],LI,None,10)
@mebel
def d_stol_dach(): # ten sam ród co stolik przy leżaku
    petle([okt(.29,.29,.12,0),okt(.29,.29,.12,.03),okt(.08,.08,.033,.08)],L); walec((0,.06,0),(0,.68,0),[(.05,0),(.036,.1),(.036,.52),(.06,.62)],M,JST,8); petle([okt(.22,.22,.09,.665),okt(.43,.43,.17,.683),okt(.45,.45,.18,.695),okt(.45,.45,.18,.712),okt(.438,.438,.175,.72)],L)
@mebel
def d_krzeslo_dach(): # rurka i orzechowe listwy; jedna rura na bok: noga, siedzisko, tylna noga i oparcie
    for s in (-1,1):
        rura([(s*.235,0,-.235),(s*.215,.40,-.215),(s*.215,.425,-.19),(s*.215,.405,.17),(s*.235,0,.245)],.0125,4,M); rura([(s*.215,.405,.13),(s*.215,.46,.185),(s*.20,.79,.25)],.0125,4,M)
    rura([(-.215,.40,-.19),(.215,.40,-.19)],.011,4,M); rura([(-.215,.39,.16),(.215,.39,.16)],.011,4,M)
    for i in range(4): z=-.175+i*.105; y=.432-.02*i/3; belka((-.24,y,z),(.24,y,z),.09,.022,D,.006)
    for y in (.58,.735): z=.187+.065*(y-.46)/.33; belka((-.225,y,z-.012),(.225,y,z-.012),.02,.115,D,.006)
@mebel
def d_kolo_rat(): # na desce z hakiem; segmenty kość i bordo, linka
    pier((0,.35,-.015),.275,.055,'z',K,None,12,6,[KO,KO,BO]); p(-.05,.05,.02,.68,.045,.07,D,.006); rura([(0,.60,.05),(0,.555,-.02),(0,.57,-.065)],.009,4,M,ST)
    for i in range(4): a=i*pi/2+pi/4; b=a+pi/2; c=(a+b)/2; rura([(cos(a)*.325,.35+sin(a)*.325,-.02),(cos(c)*.345,.35+sin(c)*.345,-.02),(cos(b)*.325,.35+sin(b)*.325,-.02)],.007,4,K,KR)

# ================= RURY I MASZYNY =================
# rury pod stropem: osie z=±.14, spód na y .025; piony maszyn dochodzą do 2,49 i wchodzą w te rury. Pas bordowy: gorąca albo tłoczna, granatowy: powrót
IZ=KR
def rr(P,r,k=IZ,n=None,mat=K,kon=True): # rura z kolanami ściętymi na dwa zagięcia
    n=n or (8 if r>.065 else 6); P=[np.array(q,float) for q in P]; Q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u=(a-b)/np.linalg.norm(a-b); w=(c-b)/np.linalg.norm(c-b); e=min(r*(2 if r>=.05 else 1.6),.48*np.linalg.norm(a-b),.48*np.linalg.norm(c-b)); Q+=[b+u*e]+([b+(u*(1-t)**2+w*t*t)*e*.93 for t in (.33,.67)] if r>=.05 else [])+[b+w*e]
    Q.append(P[-1]); V=[];F=[]; u=None
    for i,q in enumerate(Q):
        d1=Q[min(i+1,len(Q)-1)]-Q[i] if i<len(Q)-1 else Q[i]-Q[i-1]; d0=Q[i]-Q[i-1] if i else d1; d0=d0/np.linalg.norm(d0); d1=d1/np.linalg.norm(d1); d=d0+d1; d/=np.linalg.norm(d)
        if u is None: u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [0,0,1.]); u/=np.linalg.norm(u); v=np.cross(d,u); u,v=u*cos(pi/n)+v*sin(pi/n),v*cos(pi/n)-u*sin(pi/n)
        u=u-d*np.dot(u,d); u/=np.linalg.norm(u); v=np.cross(d,u); 
        V+=[q+(u*cos(2*pi*j/n)+v*sin(2*pi*j/n))*r for j in range(n)]
    for i in range(len(Q)-1):
        for j in range(n): a,b=i*n+j,i*n+(j+1)%n; F.append([a,b,b+n,a+n])
    if kon: F.append(list(range(n))[::-1]); F.append([(len(Q)-1)*n+j for j in range(n)])
    dodaj(V,F,mat,None,50,k)
OS={'x':np.array([1,0,0.]),'y':np.array([0,1,0.]),'z':np.array([0,0,1.])}
def kf(c,os,r,g=.03,k=ST,n=None,f0=None): d=OS[os]*g/2; c=np.array(c,float); walec(c-d,c+d,r,M,k,n or (8 if r>.12 else 6),f0) # kołnierz
def pas(c,os,r,k,l=.09,n=None): d=OS[os]*l/2; c=np.array(c,float); walec(c-d,c+d,[(r+.006,0),(r+.006,l)],K,k,n or (8 if r>.065 else 6))
def zaw(c,os,r,w='-z',k=SA,kk=BO,R=None): # zasuwa: korpus między kołnierzami, trzpień i kółko w stronę w
    c=np.array(c,float); d=OS[os]; l=r*3.2; walec(c-d*l/2,c+d*l/2,[(r*1.85,0),(r*1.1,l/2),(r*1.85,l)],K,k,6)
    s=OS[w[-1]]*(-1 if w[0]=='-' else 1); a=c+s*r; b=c+s*(r*2.6+.03); walec(a,b,[(r*.35,0),(r*.35,r*1.6+.03)],M,ST,4); R=R or r*1.5; walec(b-s*.01,b+s*.014,[(0,.006),(R,0),(R,.022),(0,.014)],K,kk,8 if R>.1 else 6)
def mano(c,w='-z',r=.05): # manometr: puszka, biała tarcza, wskazówka
    c=np.array(c,float); s=OS[w[-1]]*(-1 if w[0]=='-' else 1); walec(c-s*.03,c,[(r,0),(r,.03),(r*.8,.034)],M,ST,8 if r>.06 else 6); walec(c,c+s*.004,[(r*.82,.003),(0,.003)],K,KO,8 if r>.06 else 6); u=np.array([.6,.7,0]) if w[-1]!='x' else np.array([0,.7,.6]); v=np.cross(s,u)*r*.16; q=c+s*.006; T=[q-u*r*.2-v,q-u*r*.2+v,q+u*r*.68]; dodaj(T,[[0,1,2]] if np.dot(np.cross(T[1]-T[0],T[2]-T[0]),s)>0 else [[0,2,1]],K,None,50,CZR)
def roz(c,os,r): # rozeta przy stropie, ścianie albo posadzce; os z minusem: płaski spód w stronę przeciwną
    c=np.array(c,float); d=OS[os[-1]]*(-1 if os[0]=='-' else 1); walec(c,c+d,[(r*2,0),(r*2,.014),(r*1.25,.045)],M,ST,8)
def gora(x,z,r,y=2.41): kf((x,y,z),'y',r*1.75,.05,ST,8) # kołnierz pod rurą zbiorczą
def ceo(x,z,h,sx=1,k=ST,y=0): # krótka noga z ceownika z płytą przy podłodze
    pryzma('y',[(x-.05,z-.05*sx),(x+.05,z-.05*sx),(x+.05,z+.05*sx),(x+.03,z+.05*sx),(x+.03,z-.028*sx),(x-.03,z-.028*sx),(x-.03,z+.05*sx),(x-.05,z+.05*sx)],y+.015,y+h,M,0,k); p(x-.09,x+.09,y,y+.018,z-.09,z+.09,M,0,k)
def drab(P,u,y1,yl,n=6): # drabinka: P środek przy ścianie, u jednostkowy w stronę od ściany; 15 cm od ściany, 4 uchwyty, poręcze nad krawędź do pokrywy na yl
    P=np.array(P,float); u=np.array(u,float); w=np.array([-u[2],0,u[0]]); up=OS['y']
    for s in (-1,1):
        a=P+u*.15+w*s*.2; rura([a,a+up*(y1-.1),a+up*y1-u*.08,a+up*y1-u*.32,a+up*(y1-.08)-u*.42,a-u*.42+up*yl],.017,4,M,JST); b=a-u*.42+up*yl; p(b[0]-.04,b[0]+.04,yl,yl+.014,b[2]-.04,b[2]+.04,M,0,ST)
        for y in (.45,yl-.22): c=P+w*s*.2+up*y; belka(c-u*.005,c+u*.155,.03,.03,M,0,ST)
    for i in range(n+1): y=.28+i*(yl-.36)/n; rura([P+u*.15-w*.2+up*y,P+u*.15+w*.2+up*y],.013,4,M,JST)
def skrzynia(x0,x1,z0,z1,y0,y1,nx,nz,k=SZ): # zbiornik z blachy na dwóch belkach: rama u dołu i u góry, żebra w równych odstępach
    for z in (z0+.2,z1-.2): p(x0+.04,x1-.04,0,y0,z-.07,z+.07,M,0,ST)
    p(x0+.05,x1-.05,y0,y1,z0+.05,z1-.05,M,0,k,'d')
    for a,b in ((y0,y0+.07),(y1-.07,y1)): p(x0-.01,x1+.01,a,b,z0-.01,z1+.01,M,0,ST,'')
    p(x0+.05,x1-.05,y1-.005,y1+.012,z0+.05,z1-.05,M,0,k,'d')
    for i in range(nx+1): x=x0+.03+(x1-x0-.06)*i/nx; [p(x-.025,x+.025,y0+.07,y1-.07,z,q,M,0,ST,'dg') for z,q in ((z0,z0+.052),(z1-.052,z1))]
    for i in range(1,nz): z=z0+(z1-z0)*i/nz; [p(x,q,y0+.07,y1-.07,z-.025,z+.025,M,0,ST,'dg') for x,q in ((x0,x0+.052),(x1-.052,x1))]
def wodow(x,z,y0,y1): # wodowskaz: dwa króćce z kurkami, między nimi rurka przed białą podziałką
    for y in (y0,y1): walec((x,y,z+.05),(x,y,z-.07),[(.045,.045),(.045,.065),(.022,.065),(.022,.12)],M,ST,6); p(x-.03,x+.03,y-.035,y+.035,z-.10,z-.045,M,0,JST)
    walec((x,y0+.03,z-.072),(x,y1-.03,z-.072),[(.02,0),(.02,y1-y0-.06)],'szklo',None,6); p(x-.045,x+.045,y0+.05,y1-.05,z-.036,z-.028,K,0,KO)
def wlaz(x,z,y): p(x-.33,x+.33,y,y+.035,z-.3,z+.3,M,0,ST,'d'); p(x-.29,x+.29,y+.035,y+.055,z-.26,z+.26,M,.012,JST,'d'); rura([(x-.09,y+.05,z-.15),(x-.09,y+.10,z-.15),(x+.09,y+.10,z-.15),(x+.09,y+.05,z-.15)],.01,4,M,ST)
def obr180(): baza.CZ[:]=[(np.array(c[0])*[-1,1,-1],)+tuple(c[1:]) for c in baza.CZ]
def cokol(a,b,h,x=0,z=0): petle([okt(a,b,.04,0,x,z),okt(a,b,.04,h-.02,x,z),okt(a-.02,b-.02,.035,h,x,z)],B,c0=False)
def drzwi(x0,x1,y0,y1,z,k=KO,uch=1,g=.018,mat=K): # skrzydło blaszane z klamką
    p(x0+.006,x1-.006,y0+.006,y1-.006,z-g,z+.002,mat,.006,k,'t'); u=x1-.05 if uch>0 else x0+.05; p(u-.012,u+.012,(y0+y1)/2-.07,(y0+y1)/2+.07,z-g-.02,z-g+.002,M,0,CS,'t')
def kratka(x0,x1,y0,y1,z,n=4,k=ST): # szczeliny wentylacyjne: żaluzja wystająca od spodu
    for i in range(n): y=y0+(y1-y0)*(i+.5)/n; h=(y1-y0)/n*.5; dodaj([(x0,y-h/2,z),(x1,y-h/2,z),(x1,y+h/2,z),(x0,y+h/2,z),(x0,y-h/2,z-.012),(x1,y-h/2,z-.012)],[[4,3,2,5],[0,4,5,1],[0,3,4],[1,5,2]],M,None,50,k)

def rury_pod(l): # para otulonych rur na trawersach (osie z=±.15, y=.10), pręty do stropu; pas bordowy: tłoczna/gorąca, granatowy: powrót
    for z,k in ((-.15,BO),(.15,GR)):
        rr([(-l/2,.10,z),(l/2,.10,z)],.08); 
        for x in ([-l/4,l/4] if l>2 else [0]): kf((x,.10,z),'x',.115,.05,ST,8); pas((x+.10,.10,z),'x',.08,k)
    for x in (np.linspace(-l/2+.35,l/2-.35,max(2,round(l/1.8))) if l>1.5 else [-.25]):
        p(x-.02,x+.02,0,.022,-.25,.25,M,0,ST)
        for z in (-.24,.24): p(x-.007,x+.007,.02,.88,z-.007,z+.007,M,0,ST,'g')
def rury_nis(l): # para rur na betonowych podporach pod niecką, pośrodku zasuwy
    for z,k in ((-.15,BO),(.15,GR)): rr([(-l/2,.42,z),(l/2,.42,z)],.1); [pas((x,.42,z),'x',.1,k) for x in (-l/4,l/4)]; walec((z-.15,.42,z),(z+.15,.42,z),[(.145,0),(.115,.15),(.145,.3)],K,SA,8); walec((z,.50,z),(z,.585,z),.02,M,ST,4); walec((z,.575,z),(z,.6,z),[(0,.006),(.095,0),(.095,.025),(0,.016)],K,k,8)
    n=round(l/2.2)
    for i in range(n): x=-l/2+l*(i+.5)/n+(.35 if n==3 and i==1 else 0); petle([okt(.10,.25,.03,0,x),okt(.075,.23,.03,.05,x),okt(.075,.23,.03,.325,x)],B,c0=False); p(x-.025,x+.025,.52,.54,-.25,.25,M,0,ST); [p(x-.008,x+.008,.3,.57,z-.008,z+.008,M,0,ST,'d') for z in (-.262,.262)]
def kanal(l): # kanał blaszany 66x60: odcinki na kołnierzach, podwieszony do stropu
    p(-l/2,l/2,.0,.60,-.33,.33,M,0,SZ); n=max(2,round(l/1.15))
    for i in range(n+1): x=min(max(-l/2+i*l/n,-l/2+.02),l/2-.02); p(x-.02,x+.02,-.015,.615,-.35,.35,M,0,ST)
    for i in range(n): x=-l/2+(i+.5)*l/n; p(x-.02,x+.02,-.018,.0,-.35,.35,M,0,ST); [p(x-.007,x+.007,-.01,.8,z-.007,z+.007,M,0,ST,'g') for z in (-.342,.342)]
def koryto(l): # korytko z kablami, podwieszone
    for z in (-.24,.24): p(-l/2,l/2,0,.09,z-.01,z+.01,M,0,SZ)
    for x in np.linspace(-l/2+.15,l/2-.15,round(l/.5)): p(x-.03,x+.03,.0,.02,-.24,.24,M,0,SZ)
    for z,r,k in ((-.15,.03,CZR),(-.05,.024,CS),(.05,.034,GR),(.15,.026,CZR)): rr([(-l/2,.02+r,z),(l/2,.02+r,z)],r,k,5)
    for x in (-l/2+.4,l/2-.4): [p(x-.007,x+.007,.0,.8,z-.007,z+.007,M,0,ST,'g') for z in (-.243,.243)]
def _par(f,pre,ls):
    for l in ls: n=f'{pre}_{l}'; g=(lambda l:lambda:f(l/100))(l); g.__name__=n; mebel(g)
_par(rury_pod,'d_rury',(360,350,300,230,165,313,324,114)); _par(rury_nis,'d_rurynis',(670,660,638)); _par(kanal,'d_kanal',(345,512)); _par(koryto,'d_koryto',(260,400))

@mebel
def d_pompa(): # cokół, rama, korpus ślimakowy, sprzęgło pod osłoną, silnik z żebrami; piony ssawny i tłoczny z zasuwami
    y=.46; cokol(.63,.28,.16,0,0); [p(-.44,.58,.16,.21,z-.03,z+.03,M,0,ST,'d') for z in (-.15,.15)]
    walec((-.31,y,0),(-.10,y,0),[(.0,0),(.185,.05),(.185,.16),(0,.21)],K,SA,10); p(-.27,-.14,.2,.36,-.13,.13,K,0,SA,'dg')
    rr([(-.50,2.49,0),(-.50,y,0),(-.31,y,0)],.055); kf((-.325,y,0),'x',.095); rr([(-.20,y+.1,0),(-.20,2.49,0)],.05); kf((-.20,y+.24,0),'y',.09)
    zaw((-.50,1.25,0),'y',.055); zaw((-.20,1.25,0),'y',.05); pas((-.20,1.75,0),'y',.05,BO); pas((-.50,1.75,0),'y',.055,GR); gora(-.50,0,.055); gora(-.20,0,.05); mano((-.20,.92,-.09)); rura([(-.20,.92,-.07),(-.20,.92,0)],.01,4,M)
    walec((-.10,y,0),(.10,y,0),[(.075,0),(.06,.03),(.06,.2)],K,SA,8); walec((.02,y,0),(.10,y,0),.085,M,ST,8); pryzma('x',[(-.11,.2),(-.11,.5),(-.06,.565),(.06,.565),(.11,.5),(.11,.2)],.03,.17,K,0,BO)
    walec((.19,y,0),(.58,y,0),[(0,0),(.16,.015),(.16,.29),(.14,.375),(0,.39)],K,SA,10)
    for a in (.6,1.57,2.54): c=np.array([0,sin(a),-cos(a)]); belka(np.array([.225,y,0])+c*.165,np.array([.47,y,0])+c*.165,.03 if abs(sin(a))<.7 else .012,.012 if abs(sin(a))<.7 else .03,K,0,SA)
    p(.25,.41,y+.14,y+.24,-.075,.075,K,.01,CS,'d'); [p(.26,.46,.21,.34,z-.03,z+.03,K,0,SA,'dg') for z in (-.12,.12)]
@mebel
def d_wymiennik(): # dwa płaszcze na ramie; woda gorąca pionami z prawej, przewiązka z lewej, obieg budynku dołem w posadzkę
    Y=(1.42,.78)
    for y in Y:
        walec((-.98,y,0),(.40,y,0),[(0,0),(.13,.02),(.2,.10),(.2,1.10)],K,SA,8); kf((.14,y,0),'x',.245,.05,ST,8); walec((.16,y,0),(.40,y,0),[(.2,0),(.2,.09),(.10,.2)],K,SA,8); pas((-.70,y,0),'x',.2,ST,.03,8); pas((-.12,y,0),'x',.2,ST,.03,8)
    for x in (-.70,-.12):
        [p(x-.03,x+.03,.0,1.42,z-.03,z+.03,M,0,ST) for z in (-.24,.24)]; [p(x-.03,x+.03,y-.24,y-.18,-.21,.21,M,0,ST) for y in Y]; p(x-.07,x+.07,0,.02,-.32,.32,M,0,ST)
    rr([(.36,Y[0],0),(.54,Y[0],0),(.54,2.49,0)],.055); rr([(.36,Y[1],0),(.84,Y[1],0),(.84,2.49,0)],.055); zaw((.54,1.75,0),'y',.055,R=.10); zaw((.84,1.15,0),'y',.055,R=.10); pas((.54,2.2,0),'y',.055,BO); pas((.84,2.2,0),'y',.055,GR)
    rr([(-.42,Y[0]-.15,0),(-.42,Y[1]+.15,0)],.055); kf((-.42,1.10,0),'y',.095); rr([(-.95,Y[0],0),(-1.05,Y[0],0),(-1.05,Y[1],0),(-.95,Y[1],0)],.045); kf((-1.05,1.10,0),'y',.08)
    for x,kk in ((-.56,BO),(-.28,GR)): rr([(x,Y[1]-.15,0),(x,0,0)],.055); kf((x,Y[1]-.215,0),'y',.10,.04); pas((x,.25,0),'y',.055,kk); roz((x,0,0),'y',.055)
    for x in (.54,.84): gora(x,0,.055)
    kf((.40,Y[0],0),'x',.10,.04); kf((.40,Y[1],0),'x',.10,.04); mano((-.42,Y[0],-.215),r=.07)
@mebel
def d_przylacze(): # główna rura z elektrowni: wchodzi ze ściany po prawej, zasuwy, odmulacz, licznik ciepła, piony
    for x in (-.98,.20): p(x-.03,x+.03,0,1.5,.14,.20,M,0,ST); p(x-.09,x+.09,0,.02,.06,.28,M,0,ST); [p(x-.025,x+.025,y-.13,y-.09,-.10,.15,M,0,ST) for y in (.55,1.25)]
    p(-1.0,.22,1.44,1.5,.14,.20,M,0,ST,'')
    for y,x,kk in ((1.25,-.54,BO),(.55,-.84,GR)): rr([(1.1,y,0),(x,y,0),(x,2.49,0)],.09); zaw((.74,y,0),'x',.085,R=.16); pas((.98,y,0),'x',.09,kk,.08); kf((-.25,y,0),'x',.15); pas((x,2.2,0),'y',.09,kk)
    walec((.10,1.25,0),(.42,1.25,0),[(.09,0),(.15,.05),(.15,.27),(.09,.32)],K,SA,8); walec((.26,1.2,0),(.26,.86,0),[(.11,0),(.11,.28),(.06,.34),(0,.34)],K,SA,8) # odmulacz
    walec((.10,.55,0),(.42,.55,0),[(.09,0),(.14,.03),(.14,.29),(.09,.32)],K,GR,8); p(.18,.34,.62,.80,-.08,.08,K,.012,KO,'d'); mano((.26,.71,-.085),r=.05) # licznik
    for y in (.55,1.25): roz((1.1,y,0),'-x',.09)
    for x in (-.54,-.84): gora(x,0,.09)
    for y in (1.25,): mano((-.42,y+.2,-.02),r=.055); rura([(-.42,y,0),(-.42,y+.17,0)],.01,4,M)
def rozdz(podl): # dwie belki na jednej osi: z lewej powrót, z prawej zasilanie; piony na piętra do stropu, po jednej głównej rurze z zasuwą; wszystko w jednej płaszczyźnie
    y=.95; q=.055
    for x0,x1,xg,X,kk in ((-1.28,.46,.35,(-1.08,-.72,-.36),GR),(.54,1.28,.65,(.90,1.13),BO)):
        l=x1-x0; walec((x0,y,0),(x1,y,0),[(0,0),(.09,.01),(.13,.05),(.13,l-.05),(.09,l-.01),(0,l)],K,IZ,8); pas((x1-.24 if kk==GR else x0+.24,y,0),'x',.13,kk,.10)
        for x in X: rr([(x,y+.09,0),(x,3.3,0)],q,IZ,8); kf((x,y+.155,0),'y',.095,.04); roz((x,3.32,0),'-y',q); pas((x,2.6,0),'y',q,kk,.09,8)
        if podl: rr([(xg,y-.09,0),(xg,0,0)],.07); kf((xg,y-.155,0),'y',.12,.04); zaw((xg,.45,0),'y',.07,R=.11); roz((xg,0,0),'y',.07)
        else: rr([(xg,y+.09,0),(xg,2.55,0),(xg,2.55,-.25)],.07); kf((xg,y+.155,0),'y',.12,.04); zaw((xg,1.40,0),'y',.07,R=.11); kf((xg,2.55,-.225),'z',.125,.05); pas((xg,2.1,0),'y',.07,kk)
    for x in (-1.15,.05,1.15): p(x-.035,x+.035,0,y-.10,-.06,.06,M,0,ST); p(x-.09,x+.09,0,.02,-.12,.12,M,0,ST); p(x-.035,x+.035,y-.13,y+.0,-.15,.15,M,0,ST)
    mano((-.16,y+.27,-.02),r=.065); rura([(-.16,y+.1,0),(-.16,y+.25,0)],.012,4,M)
@mebel
def d_rozdzielacz(): rozdz(False)
@mebel
def d_rozdzielacz_pion(): rozdz(True)
def nozki(R,h,n,x=0,z=0,k=ST,f=.0):
    for i in range(n): a=f+2*pi*i/n; c,s=cos(a),sin(a); belka((x+c*R,0,z+s*R),(x+c*R*.93,h,z+s*R*.93),.06,.04,M,0,k); p(x+c*R-.06,x+c*R+.06,0,.015,z+s*R-.06,z+s*R+.06,M,0,k)
@mebel
def d_naczynie(): # naczynie wzbiorcze na trzech nogach, rura od spodu pod strop
    walec((0,.40,-.06),(0,1.95,-.06),[(0,0),(.17,.03),(.29,.12),(.33,.24),(.33,1.31),(.29,1.43),(.17,1.52),(0,1.55)],K,BO,12); nozki(.30,.62,3,0,-.06,ST,pi/6); pas((0,1.18,-.06),'y',.33,ST,.03,12)
    rr([(0,.45,-.06),(0,.22,-.06),(.15,.22,.33),(.15,2.49,.33)],.04,IZ); kf((0,.36,-.06),'y',.07); gora(.15,.33,.04); p(.13,.17,1.55,1.60,.25,.33,M,0,ST); zaw((.15,1.1,.33),'y',.04,'x'); pas((.15,1.9,.33),'y',.04,GR); mano((0,1.55,-.41),r=.055); walec((0,1.94,-.06),(0,2.02,-.06),.03,M,ST,6)
@mebel
def d_hydrofor(): # pionowy zbiornik na czterech krótkich nogach; z lewej wlot, z prawej wylot, symetrycznie
    walec((0,.24,0),(0,2.10,0),[(0,0),(.24,.03),(.39,.12),(.45,.25),(.45,1.61),(.39,1.74),(.24,1.83),(0,1.86)],K,SA,12); [kf((0,y,0),'y',.465,.035,ST,12) for y in (.50,1.84)]
    for sx in (-1,1):
        for sz in (-1,1): ceo(sx*.29,sz*.29,.40,sz)
    q=.055
    for s,kk in ((-1,GR),(1,BO)): x,z=s*.535,s*.15; rr([(x,2.48,z),(x,.60,z),(s*.30,.60,z*.9)],q); kf((s*.43,.60,z*.95),'x',.10,.03); zaw((x,1.15,z),'y',q,R=.10); gora(x,z,q); pas((x,2.15,z),'y',q,kk); p(*sorted((s*.42,x)),1.60,1.65,z-.02,z+.02,M,0,ST); pas((x,1.625,z),'y',q,ST,.06)
    walec((0,.95,-.42),(0,.95,-.52),[(.13,0),(.13,.05),(.17,.05),(.17,.10),(0,.10)],M,ST,8); mano((0,1.45,-.48),r=.075); rura([(0,1.45,-.47),(0,1.45,-.40)],.014,4,M); walec((0,2.08,0),(0,2.2,0),[(.05,0),(.05,.05),(.025,.06),(.025,.12),(0,.12)],M,ST,6)
@mebel
def d_wodomierz(): # woda z miasta ze ściany po prawej: zasuwa, filtr, wodomierz, zasuwa, pion; na stelażu tablica z manometrami
    y,z=.75,-.13; rr([(.80,y,z),(-.56,y,z),(-.56,2.49,z)],.07); roz((.80,y,z),'-x',.07); gora(-.56,z,.07); zaw((.58,y,z),'x',.07,R=.12); zaw((-.56,1.35,z),'y',.07,R=.12); pas((-.56,2.1,z),'y',.07,GR)
    walec((.20,y,z),(.44,y,z),[(.07,0),(.13,.02),(.13,.22),(.07,.24)],K,SA,8); walec((.32,y,z),(.32,y-.26,z),[(.08,0),(.08,.2),(.05,.26),(0,.26)],K,SA,8)
    walec((-.24,y,z),(.10,y,z),[(.13,0),(.13,.03),(.09,.05),(.09,.29),(.13,.31),(.13,.34)],K,GR,8); walec((-.07,y,z),(-.07,y+.22,z),[(.12,.0),(.12,.18),(.10,.22)],K,GR,8); walec((-.07,y+.22,z),(-.07,y+.225,z),[(.10,0),(0,.0)],K,KO,8); rura([(-.07,y+.228,z+.06),(-.07,y+.228,z-.05)],.006,4,K,BO)
    for x in (.14,-.33): p(x-.03,x+.03,0,y-.06,z-.03,z+.03,M,0,ST); p(x-.08,x+.08,0,.02,z-.08,z+.08,M,0,ST)
    for x in (-.70,.70): p(x-.025,x+.025,0,1.62,.36,.41,M,0,ST); p(x-.06,x+.06,0,.02,.31,.45,M,0,ST)
    p(-.76,.78,1.12,1.60,.33,.36,K,.0,KO); mano((-.38,1.36,.325),r=.10); mano((0,1.36,.325),r=.10); [walec((x,1.36,.34),(x,1.36,.30),.03,K,k,6) for x,k in ((.30,BO),(.46,ZI))]; rura([(-.38,1.14,.32),(-.38,y,.1),(-.38,y,z)],.009,4,M,ST); rura([(0,1.14,.32),(.14,y+.1,.05),(.14,y,z)],.009,4,M,ST)
@mebel
def d_zbiornik_przerw(): # ten sam ród co zbiornik wyrównawczy; dopływ wysoko, pobór nisko, obok siebie na froncie
    z0,z1,Y=-.34,.73,1.86; skrzynia(-1.29,1.29,z0,z1,.18,Y,6,2); w=z0+.05; q=.06; b=2.52/6; z=-.60
    rr([(-.15,2.48,z),(-.15,1.50,z),(-.15,1.50,w)],q); rr([(.15,2.48,z),(.15,.46,z),(.15,.46,w)],q); zaw((.15,1.10,z),'y',q,R=.11)
    for x,y,kk in ((-.15,1.50,GR),(.15,.46,BO)): kf((x,y,w-.03),'z',.11,.05); gora(x,z,q); pas((x,2.15,z),'y',q,kk)
    p(.13,.17,1.66,1.71,z,w,M,0,ST); pas((.15,1.685,z),'y',q,ST,.06); wodow(b*2.5,w,.45,1.6); drab((-b*2,0,z0),(0,0,-1),2.2,Y,5); wlaz(-b*2,.16,Y)
@mebel
def d_sterownica(): # szafa z ukośnym pulpitem: wskaźniki, lampki, przełączniki
    p(-.43,.43,0,.08,-.15,.19,K,0,CZR,'d'); pryzma('x',[(-.2,.08),(.2,.08),(.2,1.9),(-.10,1.9),(-.10,1.16),(-.2,1.0)],-.45,.45,K,.012,KO); drzwi(-.42,0,.12,.96,-.2,KO); drzwi(0,.42,.12,.96,-.2,KO,-1); kratka(-.33,-.09,.2,.36,-.218,3)
    p(-.40,.40,1.24,1.84,-.112,-.098,K,0,SA,'t'); [mano((x,1.66,-.115),r=.075) for x in (-.27,0,.27)]
    for i in range(6): x=-.30+i*.12; walec((x,1.46,-.11),(x,1.46,-.135),.022,K,(ZI,BO,KR)[i%3],6); p(x-.012,x+.012,1.30,1.37,-.14,-.11,K,0,CZR,'t')
    d=np.array([.1,.16]); d/=np.hypot(*d)
    for x in (-.28,-.14,0,.14,.28): walec((x,1.08,-.15),(x,1.08+.03*d[0]*1.4,-.15-.03*d[1]*1.2),.026,K,CZR,6)
@mebel
def d_szafa_nn(): # pole rozdzielnicy: u góry mierniki, pośrodku dźwignia, dół z żaluzją
    p(-.38,.38,0,.1,-.25,.28,K,0,CZR,'d'); p(-.4,.4,.1,2.44,-.28,.3,K,.01,SZ); p(-.36,.36,2.44,2.52,-.2,.24,M,0,ST,'d')
    drzwi(-.38,.38,.14,.86,-.28,1); drzwi(-.38,.38,.88,1.62,-.28,1); p(-.375,.375,1.65,2.40,-.292,-.278,K,.004,KO,'t'); [mano((x,2.17,-.295),r=.085) for x in (-.23,0,.23)]
    for i in range(5): walec((-.24+i*.12,1.93,-.29),(-.24+i*.12,1.93,-.315),.022,K,(BO,KR,ZI)[i%3],6)
    p(-.2,.2,1.72,1.82,-.30,-.29,K,0,CZR,'t'); p(-.06,.06,1.12,1.4,-.312,-.296,K,0,CS,'t'); belka((0,1.26,-.31),(0,1.34,-.37),.04,.03,K,0,BO); kratka(-.26,.26,.24,.5,-.298,4)
@mebel
def d_agregat(): # rama, silnik z głowicami, chłodnica z wentylatorem, prądnica, tłumik i wydech w ścianę z tyłu, kable w górę
    [p(-1.28,1.28,.0,.14,z-.05,z+.05,M,0,ST) for z in (-.38,.38)]; [p(x-.05,x+.05,.02,.14,-.36,.36,M,0,ST) for x in (-1.15,-.1,.6,1.2)]
    pryzma('x',[(-.24,.2),(.24,.2),(.32,.34),(.32,.74),(.22,.96),(-.22,.96),(-.32,.74),(-.32,.34)],-.62,.42,K,.02,SA)
    for i in range(3): x=-.46+i*.32; p(x-.13,x+.13,.95,1.10,-.19,.19,K,.02,CS,'d')
    rr([(-.5,.82,-.30),(-.5,.86,-.42),(.3,.86,-.42)],.045,BR,6); [rr([(-.46+i*.32,.86,-.42),(-.46+i*.32,.86,-.26)],.03,BR,5) for i in range(1,3)]; rr([(.3,.86,-.42),(.42,.86,-.42),(.42,1.55,-.30),(.42,1.62,0)],.05,BR,6); walec((-.45,1.72,0),(.62,1.72,0),[(.05,0),(.15,.06),(.15,.95),(.05,1.01),(.05,1.07)],K,BR,8); rr([(.55,1.72,0),(.76,1.72,0),(.76,1.95,0),(.76,1.95,-.55)],.05,BR,6); [p(x-.012,x+.012,1.08,1.6,-.02,.02,M,0,ST) for x in (-.3,.2)]
    p(-1.24,-1.06,.14,1.24,-.46,.46,K,.02,SA); p(-1.262,-1.236,.24,1.14,-.38,.38,M,0,CZR,'p'); [p(-1.275,-1.255,y-.01,y+.01,-.38,.38,M,0,JST,'p') for y in (.36,.52,.68,.84,1.0)]; walec((-1.06,.69,0),(-.86,.69,0),[(.40,0),(.40,.1),(.16,.14)],M,ST,10); walec((-.92,.69,0),(-.62,.69,0),.06,M,ST,6); rr([(-1.12,1.2,.2),(-1.12,1.3,.2),(-.55,1.2,.2),(-.5,1.0,.2)],.035,CZR,6)
    walec((.42,.62,0),(1.2,.62,0),[(.3,0),(.34,.03),(.34,.12),(.3,.14),(.3,.62),(.24,.74),(.1,.78),(0,.78)],K,GR,10); [p(x-.05,x+.05,.14,.4,-.26,.26,K,0,GR,'dg') for x in (.6,.98)]; p(.62,1.02,.88,1.24,-.17,.17,K,.015,KO,'d'); mano((.74,1.12,.175),'z'); mano((.90,1.12,.175),'z'); walec((.82,.97,.17),(.82,.97,.19),.02,K,BO,6)
    walec((-.3,.55,.32),(-.3,.55,.44),.09,K,BO,8); walec((.05,.5,-.31),(.05,.5,-.46),[(.075,0),(.075,.13),(.04,.15),(0,.15)],K,BO,8)
    kf((.76,1.95,-.52),'z',.1); p(1.13,1.27,.55,2.52,-.08,.08,M,0,SZ); [p(1.12,1.28,y-.02,y+.02,-.09,.09,M,0,ST) for y in (.9,1.7,2.48)]; obr180()
@mebel
def d_centrala(): # blok wentylacyjny z sekcji: czerpnia z żaluzją, filtr, nagrzewnica z rurami, wentylator; króciec w stropie
    p(-1.47,1.47,0,.14,-.52,.56,M,0,ST,'d'); p(-1.5,1.5,.14,2.2,-.56,.58,K,.02,KO)
    for x in (-1.49,-.75,0,.75,1.49): p(x-.02,x+.02,.17,2.18,-.58,.6,M,0,SZ,'dg')
    for y in (.15,2.2): p(-1.51,1.51,y-.02,y+.02,-.58,.6,M,0,SZ)
    kratka(-1.40,-.84,.35,2.0,-.56,8); drzwi(-.70,-.05,.25,2.1,-.56,KO); drzwi(.80,1.44,.25,2.1,-.56,KO,-1); mano((-.37,1.72,-.585),r=.07); walec((1.12,1.65,-.575),(1.12,1.65,-.59),.13,M,CS,8); walec((1.12,1.65,-.59),(1.12,1.65,-.594),.10,'szklo',None,8)
    for x,kk in ((.22,BO),(.52,GR)): walec((x,1.35,-.555),(x,1.35,-.6),.07,M,ST,8)
    p(-.33,.33,2.2,2.52,-.30,.30,M,0,SZ,'d'); p(-.35,.35,2.46,2.5,-.32,.32,M,0,ST); [p(x-.09,x+.09,.0,.02,-.6,.6,B,0) for x in (-1.2,1.2)]
@mebel
def d_filtr_basen(): # zwarty zbiornik; cały rurociąg w jednej płaszczyźnie przy prawym boku: pokrywa → kolektor → zasilanie, dno → kolektor → powrót
    cx,cz,X,R=-.25,.42,.56,.70; pr=[(0,0),(.45,.05),(R,.24),(R,1.42),(.45,1.61),(0,1.66)]
    walec((cx,.27,cz),(cx,1.93,cz),pr,K,SA,12,0); kf((cx,1.68,cz),'y',R+.035,.07,ST,12,0);
    for sx in (-1,1):
        for sz in (-1,1): ceo(cx+sx*.45,cz+sz*.45,.44,sz)
    walec((cx,1.10,cz-R+.03),(cx,1.10,cz-R-.10),[(.20,0),(.20,.07),(.27,.07),(.27,.13),(0,.13)],M,ST,8) # właz
    for i in range(6): a=2*pi*i/6+pi/6; c=np.array([cx+cos(a)*.22,1.10+sin(a)*.22,cz-R-.10]); walec(c,c-OS['z']*.025,[(.026,0),(0,.025)],M,JST,4)
    rura([(cx-.08,1.10,cz-R-.095),(cx-.08,1.10,cz-R-.14),(cx+.08,1.10,cz-R-.14),(cx+.08,1.10,cz-R-.095)],.012,4,M,JST)
    q=.07; rr([(cx,1.88,cz),(cx,2.15,cz),(X,2.15,cz),(X,.98,cz)],q); kf((cx,1.945,cz),'y',.13,.05); rr([(cx,.33,cz),(cx,.13,cz),(X,.13,cz),(X,.42,cz)],q); kf((cx,.27,cz),'y',.13,.04)
    walec((X,.40,cz),(X,1.02,cz),[(.07,0),(.095,.03),(.095,.59),(.07,.62)],K,IZ,8); kf((X,1.05,cz),'y',.125,.04)
    for y in (1.02+.35,): p(cx+R-.02,X,y-.03,y+.03,cz-.05,cz+.05,M,0,ST); pas((X,y,cz),'y',q,ST,.06)
    p(cx+R-.02,X,.60,.66,cz-.05,cz+.05,M,0,ST)
    for z,y,kk in ((-.83,.88,BO),(-1.13,.56,GR)): rr([(X,y,cz),(X,y,z),(X,2.48,z)],q); kf((X,y,cz-.13),'z',.125,.04); zaw((X,1.20,z),'y',q,'-x',R=.12); pas((X,2.2,z),'y',q,kk); gora(X,z,q)
    p(X-.03,X+.03,.02,.50,-.72,-.66,M,0,ST); p(X-.03,X+.03,.62,.82,-.72,-.66,M,0,ST); p(X-.08,X+.08,0,.02,-.77,-.61,M,0,ST)
    rura([(X,1.62,-.83),(X-.16,1.62,-.83)],.012,4,M); mano((X-.18,1.62,-.85),r=.07)
@mebel
def d_dmuchawa(): # dmuchawa na ramie: korpus, silnik, osłona paska, tłumik wlotu, rura w posadzkę
    cokol(.68,.38,.12); [p(-.6,.6,.12,.18,z-.03,z+.03,M,0,ST,'d') for z in (-.22,.22)]
    pryzma('x',[(-.16,.22),(.16,.22),(.24,.34),(.24,.62),(.16,.74),(-.16,.74),(-.24,.62),(-.24,.34)],-.10,.42,K,.02,SA); [pryzma('x',[(-.18,.20),(.18,.20),(.26,.33),(.26,.63),(.18,.76),(-.18,.76),(-.26,.63),(-.26,.33)],x-.015,x+.015,K,0,SA) for x in (-.10,.42)]
    walec((.16,.74,0),(.16,1.2,0),[(.07,0),(.07,.08),(.19,.12),(.19,.40),(.12,.46),(0,.46)],K,GR,10); pas((.16,.95,0),'y',.19,ST,.03,10)
    rr([(.16,.35,-.2),(.16,.35,-.33),(.16,.0,-.33)],.055); zaw((.16,.2,-.33),'y',.05,'x'); kf((.16,.35,-.27),'z',.1); roz((.16,0,-.33),'y',.055)
    walec((-.62,.38,.0),(-.22,.38,.0),[(0,0),(.12,.02),(.15,.05),(.15,.34),(.1,.4),(0,.4)],K,SA,10); p(-.5,-.36,.5,.6,-.06,.06,K,.01,CS,'d'); p(-.56,-.28,.18,.28,-.13,.13,K,0,SA,'dg')
    pryzma('x',[(-.17,.22),(.17,.22),(.21,.32),(.21,.6),(.14,.74),(-.14,.74),(-.21,.6),(-.21,.32)],-.23,-.12,K,.012,BO) ; mano((.36,.84,-.02)); rura([(.36,.7,.0),(.36,.84,.0)],.01,4,M)
@mebel
def d_zbiornik_wyr(): # skrzynia z żebrami; dopływ wysoko i odpływ nisko w jednym polu z prawej, drabinka na lewym boku
    x0,x1,z0,z1,Y=-1.50,1.76,-.50,1.22,2.12; skrzynia(x0,x1,z0,z1,.16,Y,6,3); b=(x1-x0-.06)/6; X=x1-.03-b/2; w=z0+.05; q=.075
    rr([(X,2.48,-.75),(X,1.78,-.75),(X,1.78,w)],q); kf((X,1.78,w-.03),'z',.135,.05); rr([(X,2.48,-1.05),(X,.46,-1.05),(X,.46,w)],q); kf((X,.46,w-.03),'z',.135,.05); zaw((X,1.10,-1.05),'y',q,R=.13)
    for z,kk in ((-.75,BO),(-1.05,GR)): gora(X,z,q); pas((X,2.15,z),'y',q,kk)
    p(X-.025,X+.025,1.40,1.46,-1.05,w,M,0,ST); pas((X,1.43,-1.05),'y',q,ST,.07); wodow(X-b,w,.45,1.80); drab((x0,0,.36),(-1,0,0),2.47,Y); wlaz(x0+.85,.36,Y)
@mebel
def d_dozownik(): # beczka z mieszadłem w wannie ociekowej, na półce pompka i przewód
    petle([okt(.49,.49,.06,0),okt(.5,.5,.06,.16),okt(.47,.47,.05,.16),okt(.46,.46,.05,.03)],K,GR,c0=False,c1=True); walec((-.1,.03,.05),(-.1,.88,.05),[(.31,0),(.33,.05),(.33,.72),(.30,.80),(.2,.84),(0,.85)],K,KO,12); [pas((-.1,y,.05),'y',.33,SZ,.02,12) for y in (.3,.58)]
    walec((-.1,.87,.05),(-.1,1.22,.05),[(.10,0),(.10,.03),(.05,.05),(.05,.1),(.09,.12),(.09,.32),(0,.35)],K,SA,8); belka((.36,.03,.12),(.36,1.33,.12),.05,.05,M,0,ST); p(.2,.46,.78,.80,-.16,.16,M,0,ST); p(.24,.44,.80,.98,-.1,.1,K,.015,BO,'d'); walec((.34,.88,-.1),(.34,.88,-.2),[(.07,0),(.07,.06),(.04,.1),(0,.1)],K,KO,8)
    rr([(.30,.95,-.02),(.30,1.12,-.02),(.05,1.12,-.05),(.05,.86,-.05)],.014,NI,5); rr([(.40,.95,-.02),(.40,1.28,-.02),(.40,1.33,.2),(.40,1.33,.49)],.014,NI,5); roz((.40,1.33,.49),'-z',.02); p(.31,.47,1.29,1.35,.08,.16,M,0,ST) 
@mebel
def d_beczki(): # cztery beczki na palecie
    for z in (-.5,0,.5): p(-.58,.58,0,.09,z-.05,z+.05,D)
    for i in range(6): belka((-.5+i*.2,.10,-.59),(-.5+i*.2,.10,.59),.15,.022,D)
    for i,(x,z) in enumerate(((-.29,-.29),(.29,-.29),(-.29,.29),(.29,.29))): walec((x,.111,z),(x,1.03,z),[(.28,0),(.28,.31),(.292,.33),(.28,.35),(.28,.90),(.255,.90),(.255,.88),(0,.88)],K,(NI,KO,KO,NI)[i],9); walec((x+.14,.98,z),(x+.14,1.03,z),.035,K,CZR,6)
@mebel
def d_filar(): # betonowy filar pod niecką
    petle([okt(.25,.25,.06,0),okt(.25,.25,.06,.08),okt(.18,.18,.05,.13),okt(.18,.18,.05,1.28),okt(.25,.25,.06,1.42),okt(.25,.25,.06,1.48)],B)
@mebel
def d_pion_rury(): # szacht: piony od posadzki do stropu w obejmach na szynach
    for x,r,kk in ((-.82,.075,BO),(-.56,.075,GR),(-.30,.05,BO),(-.12,.05,GR),(.14,.09,None),(.44,.06,NI),(.64,.045,NI),(.84,.055,None)):
        rr([(x,0,.02),(x,3.3,.02)],r,IZ if kk is not None else CS,8); roz((x,0,.02),'y',min(r,.06)); roz((x,3.32,.02),'-y',min(r,.06))
        if kk is not None: pas((x,2.5,.02),'y',r,kk); (zaw((x,1.15,.02),'y',min(r,.06),R=.10) if kk==BO or r==.06 else None)
        else: [kf((x,y,.02),'y',r+.02,.06,CS) for y in (.9,2.2)]
    for y in (.45,1.9,2.9): p(-1.0,1.0,y-.02,y+.02,.12,.16,M,0,ST); [p(x-.02,x+.02,y-.02,y+.02,.15,.25,M,0,ST) for x in (-.95,0,.95)]
@mebel
def d_pion_went(): # kanał pionowy z kratką
    p(-.66,.66,0,3.3,-.29,.33,M,0,SZ)
    for y in (.03,1.1,2.2,3.24): p(-.7,.7,y-.02,y+.02,-.33,.35,M,0,ST)
    p(-.42,.42,2.32,2.98,-.31,-.28,M,0,ST,'t'); kratka(-.38,.38,2.36,2.94,-.31,5,JST); drzwi(-.25,.25,.4,.9,-.29,SZ,1,.02,M); [p(x-.03,x+.03,1.5,1.56,.33,.35,M,0,ST) for x in (-.5,.5)]

# ================= SCHRON =================
def krata4(P,r,k=ST,mat=M): # rama z rurki przez kolejne punkty, zamknięta
    for a,b in zip(P,P[1:]+P[:1]): rura([a,b],r,4,mat,k)
def koc(x0,x1,y,z0,z1,k,h=.09,mat=K,r=.03): poducha(x0,x1,y,y+h,z0,z1,mat,r,kolor=k)
@mebel
def d_prycza(): # trzy piętra: kątownik, deski, cienki materac, poduszka i zwinięty koc; drabinka z przodu
    for sx in (-1,1):
        for sz in (-1,1): p(sx*.975-.025,sx*.975+.025,0,1.75,sz*.365-.025,sz*.365+.025,M,0,ST)
        p(sx*.975-.012,sx*.975+.012,1.69,1.72,-.36,.36,M,0,ST)
    for i,y in enumerate((.36,.92,1.48)):
        for sz in (-1,1): p(-.96,.96,y-.05,y,sz*.365-.012,sz*.365+.012,M,0,ST)
        for sx in (-1,1): p(sx*.975-.012,sx*.975+.012,y-.05,y,-.35,.35,M,0,ST)
        p(-.95,.95,y-.03,y-.008,-.352,.352,D,0,None,'g'); p(-.94,.94,y-.01,y+.065,-.34,.34,K,0,NI,'d'); koc(.60,.92,y+.055,-.26,.26,KO,.08,r=.04)
        walec((-.80,y+.115,-.29),(-.80,y+.115,.29),.07,K,ZI if i%2 else CS,8)
    for x in (.28,.56): rura([(x,0,-.388),(x,1.52,-.388)],.013,4,M,JST)
    for y in (.25,.52,.80,1.08,1.36): rura([(.28,y,-.388),(.56,y,-.388)],.011,4,M,JST)
@mebel
def d_stol_schron(): # składany: blat z desek na krzyżakach z kątownika
    for i in range(4): belka((-.9,.732,-.2625+i*.175),(.9,.732,-.2625+i*.175),.168,.03,D,.005)
    for x in (-.62,.62):
        for s in (-1,1): rura([(x+s*.016,.715,s*.28),(x+s*.016,0,-s*.31)],.015,4,M)
        belka((x,.708,-.32),(x,.708,.32),.04,.02,M,0,ST)
    rura([(-.62,.36,0),(.62,.36,0)],.012,4,M)
@mebel
def d_lawka_schron():
    belka((-.9,.43,-.077),(.9,.43,-.077),.146,.035,D,.006); belka((-.9,.43,.077),(.9,.43,.077),.146,.035,D,.006)
    for x in (-.66,.66): rura([(x-.03,0,-.14),(x,.41,-.11),(x,.41,.11),(x-.03,0,.14)],.014,4,M)
    rura([(-.66,.39,0),(.66,.39,0)],.012,4,M)
@mebel
def d_zbiornik_wody(): # leżący walec na kozłach, trzy krany z przodu, ociekacz
    walec((-.70,1.10,.03),(.70,1.10,.03),[(0,0),(.22,.02),(.38,.09),(.40,.16),(.40,1.24),(.38,1.31),(.22,1.38),(0,1.40)],K,NI,12); [pas((x,1.10,.03),'x',.40,ST,.04,12) for x in (-.42,.42)]
    for x in (-.42,.42):
        pryzma('x',[(-.33,0),(-.25,0),(-.10,.70),(.16,.70),(.31,0),(.39,0),(.28,.80),(-.22,.80)],x-.03,x+.03,M,0,ST)
        p(x-.05,x+.05,0,.02,-.36,-.22,M,0,ST); p(x-.05,x+.05,0,.02,.28,.42,M,0,ST)
    rura([(0,.72,.03),(0,.60,-.02),(0,.60,-.30)],.025,4,M); rura([(-.28,.60,-.30),(.28,.60,-.30)],.022,4,M)
    for x in (-.24,0,.24): rura([(x,.60,-.30),(x,.60,-.39),(x,.53,-.41)],.014,4,M); p(x-.035,x+.035,.625,.64,-.37,-.355,M,0,CS); p(x-.006,x+.006,.60,.63,-.37,-.355,M,0,CS)
    petle([okt(.32,.09,.02,.30,0,-.36),okt(.34,.10,.02,.38,0,-.36),okt(.32,.085,.02,.38,0,-.36),okt(.30,.07,.02,.32,0,-.36)],M,ST); [rura([(x,.31,-.36),(x*1.2,.70,-.20)],.01,4,M,ST) for x in (-.33,.33)] 
    walec((0,1.48,.03),(0,1.58,.03),[(.13,0),(.13,.07),(.05,.1),(0,.1)],M,ST,8); walec((.5,1.10,-.375),(.5,1.10,-.40),.05,M,ST,6)
@mebel
def d_filtr_schron(): # dwa filtropochłaniacze na ramie; kolektor na y .92 przez całą szerokość, z tyłu czerpnia w ścianę
    for x in (-.30,.30):
        walec((x,1.22,0),(x,1.98,0),[(0,0),(.18,.02),(.245,.07),(.245,.69),(.18,.74),(0,.76)],K,SA,8); [pas((x,y,0),'y',.245,ST,.03,8) for y in (1.40,1.80)]; rr([(x,1.25,0),(x,.92,0)],.06); kf((x,1.17,0),'y',.10)
        rr([(x,1.96,0),(x,2.14,0)],.06); 
    rr([(-.59,.92,0),(.59,.92,0)],.07); [kf((x,.92,0),'x',.115) for x in (-.59,.59)]; zaw((0,.92,0),'x',.065,R=.10); pas((-.45,.92,0),'x',.07,NI)
    rr([(-.30,2.13,0),(-.30,2.27,0),(.30,2.27,0),(.30,2.13,0)],.065); rr([(0,2.27,0),(0,2.27,.30)],.075); kf((0,2.27,.275),'z',.13)
    for x in (-.54,.54): p(x-.025,x+.025,0,2.1,.20,.25,M,0,ST); p(x-.025,x+.025,0,1.12,-.25,-.20,M,0,ST); p(x-.025,x+.025,1.10,1.14,-.25,.25,M,0,ST); p(x-.05,x+.05,0,.02,-.29,.29,M,0,ST)
    for z in (-.225,.225): p(-.57,.57,1.10,1.14,z-.02,z+.02,M,0,ST)
    p(-.57,.57,2.06,2.10,.20,.25,M,0,ST); mano((-.15,1.06,-.25),r=.05)
@mebel
def d_went_korba(): # wentylator schronowy: ślimak na postumencie, przekładnia i korba z przodu
    petle([okt(.20,.26,.05,0),okt(.20,.26,.05,.03),okt(.12,.17,.04,.06),okt(.10,.15,.04,.62)],K,SA); y=.92
    walec((0,y,-.12),(0,y,.12),[(0,0),(.27,.02),(.31,.05),(.31,.19),(.27,.22),(0,.24)],K,SA,12); rr([(-.49,y,0),(.49,y,0)],.07); [kf((x,y,0),'x',.115) for x in (-.485,-.33,.33,.485)]
    pryzma('y',[(-.13,-.18),(.13,-.18),(.13,.12),(-.13,.12)],y+.24,y+.53,K,.02,SA); walec((0,y,-.12),(0,y,-.20),[(.15,0),(.15,.05),(.08,.08),(0,.08)],K,CS,8); p(-.06,.06,y+.02,y+.26,-.21,-.12,K,0,CS)
    Y=y+.37; walec((0,Y,-.17),(0,Y,-.25),.035,M,JST,6); belka((0,Y,-.235),(.20,Y-.17,-.235),.022,.045,M,0,JST); walec((.20,Y-.17,-.225),(.20,Y-.17,-.345),[(0,0),(.02,.0),(.024,.03),(.02,.12),(0,.12)],D,None,6); mano((-.24,y+.30,-.05),r=.055); rura([(-.24,y+.30,-.03),(-.20,y+.2,0)],.01,4,M)
@mebel
def d_apteczka(): # emaliowana szafka z przeszklonymi drzwiami, opatrunki i słoiki, znak bez napisów
    p(-.37,.37,0,.08,-.15,.18,K,0,CZR,'d'); p(-.4,.4,.08,.80,-.17,.2,K,.012,KO); drzwi(-.39,0,.11,.78,-.17,KO); drzwi(0,.39,.11,.78,-.17,KO,-1)
    p(-.4,.4,.80,.83,-.19,.2,K,.006,KO); p(-.4,.4,1.77,1.80,-.19,.2,K,.006,KO); p(-.4,.4,.83,1.77,.18,.2,K,0,KO); [p(x-.012,x+.012,.83,1.77,-.17,.18,K,0,KO,'dg') for x in (-.388,.388)]
    for y in (1.14,1.45): p(-.376,.376,y-.012,y,-.13,.18,K,0,KO)
    r=np.random.default_rng(3)
    for j,y in enumerate((.83,1.14,1.45)):
        for i in range(5):
            x=-.29+i*.145; k=int(r.choice([KO,NI,BO,KR,ZI]))
            if (i+j)%2: walec((x,y,.03),(x,y+.17,.03),[(.045,0),(.045,.12),(.025,.14),(.025,.17),(0,.17)],K,k,6)
            else: p(x-.055,x+.055,y,y+.1+.05*(i%3),-.04,.12,K,0,KO if k==KR else k,'d')
    for s in (-1,1): a,b=sorted((s*.006,s*.39)); [p(u,v,.84,1.76,-.20,-.185,K,0,KO) for u,v in ((a,a+.035),(b-.035,b))]; [p(a,b,u,v,-.20,-.185,K,0,KO) for u,v in ((.84,.875),(1.725,1.76))]
    p(-.09,.09,1.22,1.40,-.212,-.2,K,0,ZI); p(-.02,.02,1.245,1.375,-.217,-.212,K,0,KO,'t'); p(-.065,.065,1.29,1.33,-.217,-.212,K,0,KO,'t')
@mebel
def d_parawan(): # trzy skrzydła z rurki, płótno marszczone
    X=[(-.79,.16),(-.27,-.16),(.27,.16),(.79,-.16)]
    for (a,b),(c,d) in zip(X,X[1:]):
        u=np.array([c-a,d-b]); u/=np.hypot(*u); n=np.array([-u[1],u[0]]); A=np.array([a,b])+u*.02; C=np.array([c,d])-u*.02; [rura([(q[0],0,q[1]),(q[0],1.78,q[1])],.013,4,M) for q in (A,C)]; [rura([(A[0],y,A[1]),(C[0],y,C[1])],.011,4,M) for y in (.32,1.78)]
        m=7; P=[A+(C-A)*(.04+.92*i/m)+n*(.022 if i%2 else -.022) for i in range(m+1)]; Q=[tuple(q+n*.004) for q in P]+[tuple(q-n*.004) for q in P[::-1]]; petle([[(q[0],y,q[1]) for q in Q] for y in (.36,1.75)],K,KR)
    for a,b in X: p(a-.05,a+.05,0,.02,b-.035,b+.035,M,0,ST)
@mebel
def d_toaleta_sucha(): # skrzynia z deską i klapą
    petle([okt(.24,.255,.05,0,0,-.01),okt(.24,.255,.05,.36,0,-.01),okt(.25,.265,.05,.38,0,-.01),okt(.25,.265,.05,.40,0,-.01)],K,GR); petle([okt(.19,.22,.08,.40,0,-.03),okt(.20,.23,.085,.41,0,-.03),okt(.20,.23,.085,.435,0,-.03),okt(.18,.21,.08,.45,0,-.03)],K,BR); p(-.10,.10,.40,.43,.20,.265,M,0,ST); [rura([(s*.24,.25,-.06),(s*.246,.29,-.06),(s*.246,.29,.06),(s*.24,.25,.06)],.009,4,M) for s in (-1,1)]
@mebel
def d_wieszak(): # deska z hakami i ciężkie gumowe płaszcze
    p(-.6,.6,.80,.95,.12,.15,D,.008); 
    for i in range(6): x=-.5+i*.2; rura([(x,.86,.12),(x,.85,.04),(x,.89,.02)],.008,4,M)
    for x,k,h in ((-.40,ZI,.0),(-.10,CS,.06),(.20,ZI,.02)):
        L_=[]
        for y,w,z0,z1 in ((h,.15,-.13,.09),(h+.34,.13,-.12,.10),(.66,.14,-.10,.10),(.76,.10,-.05,.10),(.83,.045,-.02,.09),(.86,.05,-.03,.09)): L_.append([(x-w,y,z1),(x-w*1.02,y,(z0+z1)/2),(x-w*.4,y,z0),(x+w*.4,y,z0*.96),(x+w*1.02,y,(z0+z1)/2),(x+w,y,z1)])
        petle(L_,K,k)
        for s in (-1,1): petle([[(x+s*(.10+a),y,z+b) for a,b in ((-.03,-.04),(.035,-.03),(.035,.05),(-.03,.05))] for y,z,a_ in ((h+.24,-.05,0),(h+.5,-.03,0),(.75,.0,0))],K,k)
@mebel
def d_natrysk(): # brodzik, ścianka z tyłu i z boku, zasłonka na drążku, bateria i sitko
    petle([okt(.45,.45,.05,0),okt(.45,.45,.05,.12),okt(.40,.40,.05,.12),okt(.36,.36,.05,.05)],K,KO,c0=False)
    p(-.45,.45,.12,2.0,.415,.45,K,.006,KO,'d'); p(-.45,-.415,.12,2.0,-.45,.415,K,.006,KO,'d'); p(.42,.45,.12,2.0,-.45,-.42,M,0,ST); 
    [p(-.40,.44,y,y+.012,.408,.416,K,0,NI,'t') for y in (1.25,)]; [p(-.416,-.408,y,y+.012,-.44,.41,K,0,NI,'l') for y in (1.25,)]
    rura([(-.43,1.98,-.43),(.435,1.98,-.43),(.435,1.98,.43)],.011,4,M); rura([(.0,1.05,.40),(.0,2.02,.40),(.0,2.09,.32),(.0,2.06,.16)],.011,4,M); walec((.0,2.08,.15),(.0,2.0,.13),[(0,0),(.02,0),(.065,.05),(.065,.065),(0,.065)],M,JST,8); walec((-.07,1.05,.415),(-.07,1.05,.35),.028,M,JST,6); walec((.07,1.05,.415),(.07,1.05,.35),.028,M,JST,6); rura([(-.07,1.05,.39),(.07,1.05,.39)],.015,4,M)
    m=9; X=[(-.40+.52*i/m,-.43+(.028 if i%2 else -.028)) for i in range(m+1)]; Q=[(x,z-.003) for x,z in X]+[(x,z+.003) for x,z in X[::-1]]; petle([[(x,y,z*1.0) for x,z in Q] for y in (.16,1.96)],K,KR); petle([okt(.04,.04,.015,.05,0,0),okt(.04,.04,.015,.056,0,0)],M,ST,c0=False)
@mebel
def d_kosz_metal(): # pojemnik na skażoną odzież z pokrywą i pedałem
    petle([okt(.25,.21,.05,.03),okt(.28,.235,.05,.72),okt(.30,.25,.055,.725),okt(.30,.25,.055,.76)],M,SZ); petle([okt(.295,.245,.055,.76),okt(.28,.23,.05,.80),okt(.14,.12,.04,.83)],K,BO); rura([(-.08,.83,0),(-.08,.85-.006,0),(.08,.85-.006,0),(.08,.83,0)],.009,4,M); p(-.27,.27,0,.05,-.22,.22,M,0,ST,'d'); p(-.06,.06,.03,.045,-.25,-.18,M,0,ST)
    for y in (.25,.50): e=.25+.03*(y-.03)/.69; petle([okt(e+.006,e-.034,.05,y-.012),okt(e+.007,e-.033,.05,y+.012)],M,ST,c0=False,c1=False)
# ================= WARSZTAT I DROBNE TECHNICZNE =================
@mebel
def d_szafka_bhp(): # wysoka emaliowana szafka, na dole buty, przez szybkę widać kaski
    p(-.38,.38,0,.07,-.13,.16,K,0,CZR,'d'); p(-.4,.4,.07,1.8,-.155,.175,K,.012,KO); drzwi(-.39,0,.10,1.77,-.155,KO); drzwi(0,.39,.10,1.77,-.155,KO,-1); p(-.392,.392,1.0,1.10,-.176,-.17,K,0,BO,'t'); kratka(-.29,-.10,.2,.36,-.173,3); kratka(.10,.29,.2,.36,-.173,3); [p(x-.10,x+.10,1.30,1.62,-.178,-.17,M,0,ST,'t') for x in (-.20,.20)]; [p(x-.085,x+.085,1.315,1.605,-.181,-.177,'szklo',0,None,'t') for x in (-.20,.20)]
@mebel
def d_mata(): p(-2,2,0,.014,-.5,.5,K,0,CZR,'d'); [p(-1.97,1.97,.012,.02,z-.03,z+.03,K,0,CS,'d') for z in np.linspace(-.42,.42,7)]
def imadlo(x,y,z): # szczęki w stronę −z
    petle([okt(.09,.09,.03,y,x,z+.06),okt(.06,.07,.02,y+.05,x,z+.06)],K,GR); p(x-.05,x+.05,y+.04,y+.13,z-.02,z+.12,K,.01,GR); p(x-.075,x+.075,y+.09,y+.16,z-.02,z+.02,M,0,ST); p(x-.075,x+.075,y+.09,y+.16,z-.08,z-.045,M,0,ST); p(x-.035,x+.035,y+.04,y+.10,z-.16,z-.02,K,0,GR); rura([(x,y+.07,z-.10),(x,y+.07,z-.215)],.014,4,M); rura([(x-.09,y+.07,z-.205),(x+.09,y+.07,z-.205)],.008,4,M)
@mebel
def d_stol_warszt(): # gruby blat, stalowe nogi, szafka z szufladami, imadło z przodu
    petle([okt(.8,.35,.03,.83),okt(.8,.35,.03,.89),okt(.79,.34,.03,.90)],D); p(.18,.74,.16,.83,-.29,.30,K,.008,SA)
    for i in range(3): y=.18+i*.215; p(.195,.725,y,y+.205,-.305,-.288,K,.005,SA,'t'); p(.38,.54,y+.13,y+.15,-.33,-.30,M,0,ST)
    for x,z in ((-.74,-.29),(-.74,.29),(.70,-.25),(.70,.27),(.22,-.25),(.22,.27)): p(x-.025,x+.025,0,.83 if x<0 else .17,z-.025,z+.025,M,0,ST)
    p(-.74,.19,.20,.23,-.28,.29,D,0); p(-.74,.2,.77,.83,.27,.30,M,0,ST); p(-.60,-.30,.23,.42,-.15,.12,K,.008,BO); rura([(-.55,.42,-.01),(-.55,.47,-.01),(-.35,.47,-.01),(-.35,.42,-.01)],.009,4,M); imadlo(-.45,.90,-.13); p(.35,.65,.90,.92,.05,.25,M,0,ST)
@mebel
def d_tablica_narz(): # rysunek narzędzi z brył na desce
    p(-.8,.8,0,.9,.01,.04,D,.008); z=-.005; p(-.74,.74,.05,.075,-.04,.01,D,0)
    for i,l in enumerate((.36,.32,.28,.24,.21)): x=-.70+i*.085; belka((x,.80,z),(x,.80-l,z),.022,.014,M,0,JST); [walec((x,y,z+.01),(x,y,z-.012),.026,M,JST,6) for y in (.80,.80-l)]
    for i,k in enumerate((BO,ZI,BO,CZR)): x=-.24+i*.07; walec((x,.82,z),(x,.70,z),[(0,0),(.018,.01),(.016,.12)],K,k,6); rura([(x,.70,z),(x,.52,z)],.006,4,M)
    belka((.12,.84,z),(.12,.48,z),.028,.022,D); p(.05,.19,.76,.82,z-.02,z+.02,M,0,ST); belka((.27,.84,z),(.27,.52,z),.026,.02,D); p(.21,.34,.77,.82,z-.018,z+.018,M,0,ST)
    pryzma('z',[(.40,.80),(.72,.70),(.72,.66),(.40,.60)],-.004,.008,M,0,JST); pryzma('z',[(.38,.82),(.50,.80),(.50,.62),(.38,.60)],-.015,.008,D)
    for s in (-1,1): belka((-.22+s*.028,.18,z),(-.22,.36,z),.02,.018,K,0,BO); belka((-.22,.36,z),(-.22+s*.016,.42,z),.018,.018,M,0,ST)
    pier((.52,.32,.0),.13,.016,'z',K,CZR,8,4); [walec((-.60+i*.12,.075,-.015),(-.60+i*.12,.17,-.015),.028,K,k,6) for i,k in enumerate((KO,BO,NI))]
@mebel
def d_wiertarka(): # kolumnowa: ciężka stopa, stół, głowica z paskiem, silnik z tyłu, korba
    petle([okt(.25,.33,.06,0),okt(.25,.33,.06,.05),okt(.22,.30,.05,.08)],K,SA); walec((0,.07,.16),(0,1.42,.16),.045,M,JST,8); walec((0,.07,.16),(0,.17,.16),[(.09,0),(.06,.10)],K,SA,8)
    p(-.18,.18,.86,.90,-.30,.06,M,.01,ST); p(-.06,.06,.80,.95,.02,.24,K,.01,SA); pryzma('x',[(-.24,1.24),(.24,1.24),(.24,1.48),(.16,1.54),(-.18,1.54),(-.24,1.46)],-.11,.11,K,.015,SA); p(-.12,.12,1.54,1.70,-.25,.33,K,.03,BO)
    walec((0,1.25,-.13),(0,.98,-.13),[(.05,0),(.05,.10),(.03,.12),(.03,.19),(.012,.23),(.006,.27)],M,JST,8); walec((0,1.15,.29),(0,1.52,.29),[(0,0),(.08,.01),(.085,.03),(.085,.37)],K,GR,8); walec((.11,1.36,-.05),(.15,1.36,-.05),.035,M,ST,6)
    for i in range(3): a=2*pi*i/3+.5; rura([(.145,1.36,-.05),(.19,1.36+cos(a)*.17,-.05+sin(a)*.17)],.008,4,M); walec((.186,1.36+cos(a)*.16,-.05+sin(a)*.16),(.2,1.36+cos(a)*.20,-.05+sin(a)*.20),.018,K,CZR,5)
@mebel
def d_stol_rob(): # duży stół roboczy: gruby orzechowy blat, stalowa rama, półka
    petle([okt(1.0,.5,.05,.82),okt(1.0,.5,.05,.868),okt(.988,.488,.048,.88)],D); p(-.92,.92,.765,.82,-.42,.42,M,0,SZ,'g')
    for sx in (-1,1):
        for sz in (-1,1): belka((sx*.94,0,sz*.44),(sx*.89,.80,sz*.39),.05,.05,M,0,SZ)
    p(-.90,.90,.20,.225,-.38,.38,D,0); [rura([(sx*.93,.19,-.43),(sx*.93,.19,.43)],.015,4,M,SZ) for sx in (-1,1)]
@mebel
def d_taboret(): # cztery rozchylone nogi, siedzisko ze ściętymi rogami
    petle([okt(.155,.155,.05,.44),okt(.168,.168,.055,.45),okt(.168,.168,.055,.468),okt(.155,.155,.05,.48)],D); W.nogi(.165,.165,.445,D,(.022,.014),.05)
    [rura([(-.143,.2,z),(.143,.2,z)],.01,4,D) for z in (-.143,.143)]; [rura([(x,.26,-.139),(x,.26,.139)],.01,4,D) for x in (-.139,.139)]
@mebel
def d_stojak_pretow(): # stojak na pręty i rury z zapasem na ramionach
    for x in (-.8,0,.8):
        p(x-.03,x+.03,0,1.8,.14,.20,M,0,ST); p(x-.03,x+.03,0,.06,-.22,.20,M,0,ST)
        for y in (.40,.80,1.20,1.60): belka((x,y,.15),(x,y+.03,-.20),.035,.035,M,0,ST); p(x-.018,x+.018,y+.03,y+.10,-.22,-.19,M,0,ST)
    p(-.8,.8,1.70,1.74,.15,.19,M,0,ST); q=(0,(.062,.10))
    for j,(y,R) in enumerate(((.06,[(.05,SZ,-.13),(.05,SZ,-.02),(.05,ST,.08)]),(.44,[(.035,JST,-.13),(.035,JST,-.05),(.035,JST,.04)]),(.84,[(.022,BR,-.13),(.022,BR,-.07),(.022,BR,-.01),(.022,BR,.06)]),(1.24,[(.03,SZ,-.12),(.03,SZ,0)]),(1.64,[(.015,JST,-.14),(.015,JST,-.06)]))):
        for i,(r,k,z) in enumerate(R): d=.03*((i*7+j*3)%4-1.5); walec((-.94+d,y+r,z),(.94+d,y+r,z),r,M,k,6 if r>.03 else 5)
@mebel
def d_hydrant(): # skrzynka na ścianie, przez okienko widać zwój węża i zawór
    p(-.35,.35,0,.70,-.08,.11,K,.012,BO); p(-.32,.32,.03,.67,-.098,-.078,K,.006,BO,'t'); p(-.22,.22,.14,.58,-.104,-.097,K,0,CZR,'t'); pier((0,.36,-.106),.15,.022,'z',K,KR,10,4); walec((0,.36,-.09),(0,.36,-.118),.06,M,ST,8); [p(-.225,.225,y-.012,y+.012,-.112,-.098,K,0,BO) for y in (.14,.58)]; [p(x-.012,x+.012,.14,.58,-.112,-.098,K,0,BO) for x in (-.225,.225)]; p(.26,.29,.30,.42,-.12,-.097,M,0,JST)
@mebel
def d_oczomyjka(): # misa na słupku, dwie dysze, dźwignia
    petle([okt(.15,.15,.05,0,0,.03),okt(.15,.15,.05,.025,0,.03),okt(.035,.035,.012,.05,0,.05)],M,ST); rura([(0,.04,.05),(0,.88,.05)],.03,7,M,JST); W.misa(.48,.34,1.0,.09,K,KO,0,-.03); rura([(0,.62,.05),(0,.62,.20)],.02,4,M); [rura([(s*.05,.90,-.02),(s*.05,1.05,-.03)],.012,4,M) or walec((s*.05,1.04,-.03),(s*.05,1.10,-.03),[(.015,0),(.035,.05),(.0,.06)],K,ZI,6) for s in (-1,1)]; p(-.05,.05,.92,.95,-.05,.0,M,0,JST); belka((.24,.93,-.05),(.24,1.06,-.12),.06,.012,K,0,ZI)
# ================= SZATNIE, ŁAZIENKI, STOŁÓWKA =================
@mebel
def d_szafki(): # trzy szafki ubraniowe na cokole, zielone drzwi
    p(-.57,.57,0,.12,-.20,.23,K,0,CZR,'d'); p(-.6,.6,.12,1.8,-.23,.25,K,.012,KO)
    for i in range(3): x=-.59+i*.3933; drzwi(x,x+.3933,.14,1.78,-.23,SA); kratka(x+.09,x+.30,1.52,1.68,-.249,3,CS); p(x+.14,x+.25,1.40,1.46,-.254,-.247,K,0,KR,'t')
@mebel
def d_lawka_szatnia(): W.lawka(1.6,.35,.45,W.ORZECH,'metal',3)
@mebel
def d_umywalka(): W.umywalka(.55,.45,1.75,lustro_=True)
@mebel
def d_wc(): W.wc(.4,.68,.8)
@mebel
def d_kabina_wc(): # ścianki na nóżkach, drzwi uchylone do środka, w środku miska
    for s in (-1,1): p(s*.435-.015,s*.435+.015,.15,2.0,-.62,.65,K,0,KO); p(s*.435-.02,s*.435+.02,0,.15,-.60,-.56,M,0,ST); p(s*.435-.02,s*.435+.02,0,.15,.55,.59,M,0,ST)
    for s in (-1,1): p(*sorted((s*.33,s*.45)),.15,2.0,-.65,-.62,K,0,KO)
    p(-.45,.45,1.96,2.0,-.655,-.61,M,0,ST)
    a=.38; T=lambda c:(-.33+(c[0]+.33)*cos(a)-(c[2]+.635)*sin(a),c[1],-.635+(c[0]+.33)*sin(a)+(c[2]+.635)*cos(a)); p(-.325,.325,.17,1.94,-.648,-.622,K,.005,SA,'',T); p(.24,.29,1.02,1.06,-.68,-.59,M,0,ST,'',T)
    W.wc(.38,.64,.78,z=.32); walec((-.42,.75,.1),(-.33,.75,.1),.05,K,KR,6)
def nakrycie(X,y): # talerz i kubek
    for x,z in X: walec((x,y,z),(x,y+.02,z),[(.05,0),(.10,.018),(.0,.014)],K,KO,6)
@mebel
def d_stol_dl(): W.stol(2,.8,.75,W.ORZECH,'metal')
@mebel
def d_stol_kw(): W.stol(.9,.9,.75,W.ORZECH,'metal')
@mebel
def d_krzeslo(): W.krzeslo(.44,.5,.82,W.ZIEL,'metal')
@mebel
def d_blat_kuchenny(): # szafki, lastrykowy blat, zlew z ociekaczem, bateria
    p(-.88,.88,0,.1,-.22,.28,K,0,CZR,'d'); p(-.9,.9,.1,.83,-.27,.29,K,.008,KO,'g')
    for i in range(4): x=-.89+i*.445; drzwi(x,x+.445,.12,.66 if i>1 else .81,-.27,KO,1 if i%2==0 else -1); 
    [p(-.0+i*.445+.006,i*.445+.439,.67,.81,-.288,-.268,K,.006,KO,'t') for i in (0,1)]; [p(i*.445+.15,i*.445+.30,.735,.75,-.31,-.288,M,0,ST,'t') for i in (0,1)]
    R=lambda a,b,y,x=-.45,z=.0:[(x-a,y,z-b),(x+a,y,z-b),(x+a,y,z+b),(x-a,y,z+b)]; rm=lambda y,e:[(-.9+e,y,-.30+e),(.9-e,y,-.30+e),(.9-e,y,.30-e),(-.9+e,y,.30-e)]
    petle([rm(.83,0),rm(.86,0),rm(.87,.01),R(.24,.19,.87,z=-.01),R(.21,.16,.70,z=-.01)],L,c0=False); petle([R(.235,.185,.872,z=-.01),R(.205,.155,.705,z=-.01)],M,JST,c0=False,odw=True); p(-.18,.24,.87,.878,-.18,.17,M,0,JST,'d'); [p(-.14+i*.09,-.12+i*.09,.878,.886,-.16,.15,M,0,ST,'d') for i in range(4)]; rura([(-.45,.87,.23),(-.45,.94,.23),(-.45,.945,.15),(-.45,.93,.03)],.012,4,M); [walec((-.45+s*.09,.87,.23),(-.45+s*.09,.91,.23),.02,M,JST,6) for s in (-1,1)]; p(-.9,.9,.87,.95,.28,.30,K,0,KO)
@mebel
def d_kuchenka(): # emaliowana, cztery palniki, piekarnik z szybką
    p(-.27,.27,0,.08,-.22,.28,K,0,CZR,'d'); p(-.3,.3,.08,.86,-.27,.29,K,.012,KO); p(-.27,.27,.22,.68,-.295,-.268,K,.008,KO,'t'); p(-.17,.17,.32,.56,-.30,-.293,K,0,CZR,'t'); rura([(-.22,.65,-.29),(-.22,.65,-.318),(.22,.65,-.318),(.22,.65,-.29)],.008,4,M); [walec((-.20+i*.1,.78,-.27),(-.20+i*.1,.78,-.297),.022,K,CZR,6) for i in range(5)]; p(-.28,.28,.86,.87,-.25,.27,K,0,CS,'d')
    for x in (-.135,.135):
        for z in (-.12,.14): walec((x,.87,z),(x,.89,z),[(.05,0),(.04,.02),(0,.02)],M,ST,6); [belka((x-.1*c,.89,z-.1*s),(x+.1*c,.89,z+.1*s),.012,.012,K,0,CZR) for c,s in ((1,0),(0,1))]
    p(-.3,.3,.86,.90,.27,.30,K,0,KO)
@mebel
def d_lodowka(): # obła lodówka na nóżkach, dźwigniowa klamka
    [p(x-.02,x+.02,0,.07,z-.02,z+.02,M,0,ST) for x in (-.24,.24) for z in (-.2,.24)]; petle([okt(.30,.29,.04,.06,0,.02),okt(.30,.29,.04,1.44,0,.02),okt(.265,.255,.04,1.5,0,.02)],K,KO); pryzma('z',[(-.285,.12),(-.26,.09),(.26,.09),(.285,.12),(.285,1.40),(.25,1.45),(-.25,1.45),(-.285,1.40)],-.31,-.265,K,.012,KO); belka((.22,.98,-.33),(.22,.80,-.33),.025,.025,M,0,JST); p(.205,.235,.95,1.0,-.33,-.305,M,0,JST); p(-.24,-.12,1.32,1.35,-.317,-.31,M,0,JST,'t')
@mebel
def d_tablica_ogl(): # rama, bordowe sukno, kartki
    p(-.6,.6,0,.8,.0,.03,D,.006); p(-.555,.555,.045,.755,-.008,.0,K,0,BO,'t'); [p(*q,.0-.03,.003,D,0) for q in ((-.6,-.555,0,.8),(.555,.6,0,.8),(-.555,.555,0,.045),(-.555,.555,.755,.8))]
    for x,y,w,h,k in ((-.38,.42,.11,.15,KR),(-.08,.36,.14,.19,KO),(.28,.45,.10,.13,KR),(-.36,.10,.12,.10,NI),(.26,.10,.14,.17,KO),(-.05,.10,.09,.12,KR)): p(x-w,x+w,y,y+h*1.4,-.013,-.007,K,0,k,'t'); walec((x,y+h*1.3,-.012),(x,y+h*1.3,-.024),.012,K,GR,5)
# ================= PRALNIA =================
def okno(x,y,z,R,k=ST): walec((x,y,z+.0),(x,y,z-.06),[(R,0),(R,.04),(R*.82,.06),(R*.74,.045)],M,k,12); walec((x,y,z),(x,y,z-.047),[(R*.76,.04),(R*.5,.03),(0,.02)],'szklo',None,12)
@mebel
def d_pralnica(): # przemysłowa: okrągły właz, pulpit u góry, zasobnik, cokół, rury z tyłu
    petle([okt(.53,.50,.04,0,0,.02),okt(.53,.50,.04,.10,0,.02)],B,c0=False); p(-.55,.55,.10,1.38,-.46,.48,K,.03,KO); p(-.55,.55,1.10,1.13,-.468,-.45,M,0,ST,'t'); okno(0,.66,-.46,.34); belka((.30,.74,-.51),(.30,.58,-.51),.03,.03,M,0,JST); p(-.36,-.30,.58,.74,-.50,-.45,M,0,ST)
    p(-.50,-.10,1.17,1.33,-.475,-.455,M,.005,ST,'t'); p(-.42,-.18,1.24,1.26,-.50,-.47,M,0,JST); mano((.10,1.25,-.47),r=.055); [walec((x,1.25,-.46),(x,1.25,-.49),.03,K,k,6) for x,k in ((.25,BO),(.35,ZI),(.45,CZR))]
    p(-.30,.0,1.38,1.44,-.2,.1,M,.01,ST,'d'); rr([(.35,1.35,.3),(.35,1.46,.3),(.35,1.46,.53)],.035,IZ); rr([(.18,1.35,.3),(.18,1.46,.3),(.18,1.46,.53)],.035,IZ); [roz((x,1.46,.53),'-z',.035) for x in (.18,.35)]
@mebel
def d_suszarka(): # wyższa, wielkie okno, kratka na kłaczki, wyrzut u góry w tył
    p(-.47,.47,0,.08,-.42,.44,K,0,CZR,'d'); p(-.5,.5,.08,1.70,-.44,.46,K,.03,KO); okno(0,.98,-.44,.37); belka((.33,1.06,-.49),(.33,.90,-.49),.03,.03,M,0,JST); p(-.40,-.34,.90,1.06,-.48,-.43,M,0,ST); drzwi(-.42,.42,.14,.44,-.44,KO); kratka(-.30,.24,.20,.38,-.46,3); p(-.46,.46,1.46,1.64,-.452,-.435,M,.004,ST,'t'); mano((-.28,1.55,-.46),r=.06); [walec((x,1.55,-.45),(x,1.55,-.48),.032,K,k,6) for x,k in ((0,CZR),(.14,BO),(.28,ZI))]
    p(-.13,.13,1.69,1.80,-.02,.50,M,.01,SZ)
@mebel
def d_magiel(): # dwie boczne szafy z przekładnią, między nimi dwa wałki obciągnięte płótnem, półka na pościel
    for s in (-1,1): pryzma('x',[(-.30,.0),(.34,.0),(.34,1.08),(.24,1.2),(-.10,1.2),(-.24,1.02)],*sorted((s*.88,s*1.1)),K,.02,SA)
    walec((-.9,.88,-.02),(.9,.88,-.02),.13,K,KO,10); walec((-.9,1.05,.16),(.9,1.05,.16),.10,M,JST,10); p(-.88,.88,.70,.725,-.40,-.10,D,.006); p(-.88,.88,.10,.62,-.12,.30,K,0,SA); p(-.88,.88,.30,.325,-.36,-.10,D,0); [W.zlozone(x,-.23,.34,.24,.325,.43) for x in (-.55,-.1,.35)]
    p(-.88,.88,1.14,1.165,-.04,.08,M,0,ST); mano((.99,.86,-.262),r=.05); pier((-1.0,.80,-.31),.085,.012,'z',K,BO,8,4); walec((-1.0,.80,-.24),(-1.0,.80,-.31),.02,M,ST,4); rura([(-1.085,.80,-.31),(-.915,.80,-.31)],.009,4,K,BO); poducha(-.55,.35,.725,.75,-.42,-.12,K,.01,kolor=KO); p(-.55,.35,.60,.735,-.425,-.40,K,0,KO)
@mebel
def d_zsyp_dol(): # szyb od stropu, u dołu pochylnia nad kosz
    p(-.35,.35,1.45,3.3,-.22,.25,B,.01); [p(-.35,.35,y-.025,y+.025,-.235,.25,M,0,ST) for y in (1.47,)]; P=[(.25,1.47),(-.20,1.47),(-.25,1.15),(-.25,1.13),(-.02,1.13),(.25,1.30)]
    for s in (-1,1): pryzma('x',P,s*.33-.012,s*.33+.012,M,0,SZ)
    pryzma('x',[(.25,1.47),(.25,1.32),(-.24,1.13),(-.24,1.15),(.225,1.345),(.225,1.47)],-.33,.33,M,0,SZ); poducha(-.24,.2,1.21,1.40,-.17,.10,K,.05,kolor=KO)
@mebel
def d_zsyp_klapa(): # murowany szyb z uchylną klapą
    p(-.35,.35,0,3.3,-.20,.25,B,.012); p(-.29,.29,.88,1.52,-.225,-.19,M,.008,ST,'t'); p(-.25,.25,.92,1.48,-.242,-.22,K,.01,SA,'t'); rura([(-.12,1.40,-.235),(-.12,1.40,-.245),(.12,1.40,-.245),(.12,1.40,-.235)],.01,4,M,JST); [p(x-.03,x+.03,.91,.95,-.248,-.22,M,0,ST) for x in (-.17,.17)]
@mebel
def d_kosz_bielizny(): # płócienny worek w stalowej ramie na kółkach, w środku pranie
    for sx in (-1,1):
        for sz in (-1,1): rura([(sx*.42,.09,sz*.25),(sx*.455,.86,sz*.28)],.012,4,M); W.kolko(sx*.42,.045,sz*.25,.045,.03)
    krata4([(-.44,.11,-.26),(.44,.11,-.26),(.44,.11,.26),(-.44,.11,.26)],.012); R=lambda a,b,y:okt(a,b,.05,y); petle([R(.38,.22,.13),R(.42,.26,.20),R(.45,.28,.86),R(.468,.295,.87),R(.468,.295,.89),R(.43,.26,.89),R(.40,.24,.66)],K,KR)
    for x,z,a,k in ((-.16,0,.24,KO),(.18,-.03,.22,NI),(.05,.08,.17,KR)): walec((x,.60,z),(x,.86,z),[(a,0),(a*.85,.12),(a*.35,.24),(0,.25)],K,k,7)
@mebel
def d_regal_bielizna(): W.regal(1.2,.5,2,4,'stal','posciel')
@mebel
def d_regal(): W.regal(1.2,.5,2,4,'stal','kartony')
@mebel
def d_wozek_towar(): # platforma, pałąk z jednej strony, skrzynki
    p(-.58,.58,.17,.21,-.35,.35,D,.01); [p(-.58,.58,.13,.17,z-.02,z+.02,M,0,ST) for z in (-.28,.28)]; rura([(-.57,.2,-.29),(-.60+.012,.93,-.29),(-.588,.988,-.23),(-.588,.988,.23),(-.588,.93,.29),(-.57,.2,.29)],.014,4,M); rura([(-.58,.6,-.29),(-.58,.6,.29)],.011,4,M)
    [W.kolko(x,.07,z,.07,.035) for x in (-.44,.44) for z in (-.26,.26)]; p(-.42,.05,.21,.52,-.24,.24,K,.0,PI,'d'); p(.10,.50,.21,.44,-.26,.16,K,0,BE,'d'); p(-.38,-.02,.52,.74,-.20,.18,K,0,PI,'d'); p(-.44,.07,.36,.385,-.245,.245,K,0,BR,'dg')
@mebel
def d_wozek_pokoj(): # wózek pokojowej: półki z ręcznikami, worek na brudy, taca z drobiazgami; prowadzi się z boku
    for y in (.16,.50): p(-.30,.52,y,y+.022,-.23,.23,D,0)
    p(-.32,.54,.86,.885,-.25,.25,D,.008); [p(-.32,.54,.88,.92,z-.008,z+.008,D,0) for z in (-.242,.242)]
    for x in (-.29,.51):
        for z in (-.21,.21): rura([(x,.10,z),(x,.87,z)],.013,4,M); W.kolko(x,.05,z,.05,.03)
    for i,x in enumerate((-.14,.12,.38)): W.zlozone(x,0,.22,.34,.182,.42 if i!=1 else .34,NI if i==1 else 0); W.zlozone(x,0,.22,.34,.522,.74 if i else .66)
    for i in range(3): walec((.10+i*.13,.885,-.08),(.10+i*.13,1.05,-.08),[(.04,0),(.04,.11),(.018,.13),(.018,.165),(0,.165)],K,(NI,KO,ZI)[i],6)
    W.zlozone(-.12,.0,.24,.30,.885,.98); rura([(-.31,.80,-.22),(-.53,.80,-.21),(-.53,.80,.21),(-.31,.80,.22)],.012,4,M); petle([okt(.08,.17,.04,.22,-.42,0),okt(.115,.205,.04,.40,-.42,0),okt(.10,.20,.04,.80,-.42,0),okt(.115,.21,.04,.83,-.42,0)],K,KR); 
@mebel
def d_wozek_sprzat(): # dwa wiadra z wyżymaczką, mop, szczotka, półka na środki
    p(-.44,.44,.11,.14,-.24,.24,M,.008,ST); [W.kolko(x,.05,z,.05,.03) for x in (-.38,.38) for z in (-.19,.19)]; rura([(.42,.14,-.20),(.42,.90,-.20),(.42,.95,-.15),(.42,.95,.15),(.42,.90,.20),(.42,.14,.20)],.014,4,M); p(.12,.43,.56,.58,-.21,.21,M,0,ST); [rura([(.13,.14,z),(.13,.62,z)],.012,4,M) for z in (-.20,.20)]
    for x,k in ((-.28,BO),(-.02,NI)): walec((x,.14,0),(x,.44,0),[(.10,0),(.125,.28),(.132,.28),(.132,.30),(.115,.30),(.10,.18),(0,.18)],K,k,8)
    p(-.40,-.16,.44,.54,-.09,.09,K,.008,CS); rura([(-.28,.5,.10),(-.28,.78,.17)],.010,4,M); rura([(-.02,.32,.02),(.03,1.02,.12)],.012,4,D); p(-.09,.05,.30,.36,-.05,.06,K,0,KR); rura([(.27,.16,.15),(.30,1.04,.18)],.012,4,D); p(.20,.34,.14,.24,.11,.19,K,0,BR); [walec((.20+i*.11,.58,-.08),(.20+i*.11,.78,-.08),[(.038,0),(.038,.13),(.016,.16),(.016,.2),(0,.2)],K,k,6) for i,k in enumerate((KO,ZI))]; W.zlozone(.27,.08,.2,.16,.58,.68,NI)
# ================= POKOJE PERSONELU =================
@mebel
def d_lozko(): # proste łóżko: orzechowe szczyty, wezgłowie wyższe, granatowy koc; wezgłowie od +z
    for z,h in ((.98,.9),(-.98,.56)): pryzma('z',[(-.46,.16),(.46,.16),(.46,h-.05),(.41,h),(-.41,h),(-.46,h-.05)],z-.018,z+.018,D,.006); [rura([(s*.42,.17,z),(s*.44,0,z)],[.024,.015],4,D) for s in (-1,1)]
    for s in (-1,1): p(s*.44-.012,s*.44+.012,.18,.32,-.96,.96,D,0)
    poducha(-.43,.43,.28,.46,-.955,.955,K,.04,kolor=KO); poducha(-.45,.45,.30,.50,-.96,.42,K,.05,kolor=GR); poducha(-.445,.445,.47,.515,.30,.50,K,.02,kolor=KO); poducha(-.33,.33,.44,.58,.56,.93,K,.06,kolor=KO)
@mebel
def d_nocna(): # szuflada i półka na nogach
    W.blat(.45,.4,.515,.55,D,None,.05); p(-.20,.20,.36,.517,-.17,.185,D,0); W.szuflady(-.195,.195,(.365,.512),-.17); p(-.18,.18,.14,.16,-.15,.17,D,0); W.nogi(.20,.175,.37,D,(.02,.013),.03)
@mebel
def d_szafa(): W.szafa(1,.58,2,2)
@mebel
def d_biurko_male(): W.biurko(.9,.5,.75,'p',n=2)
@mebel
def d_biurko(): W.biurko(1.4,.7,.75,'lp')
@mebel
def d_szafa_akt(): W.szafa(.9,.45,1.9,2,(K,ZI),'stal')
@mebel
def d_sofa(): W.sofa(1.9,.85,.84,W.BORDO)
@mebel
def d_regal_ksiazki(): W.regal(1,.35,1.8,5,'drewno','ksiazki')
@mebel
def d_telewizor(): # telewizor lampowy na niskiej szafce na nogach
    W.nogi(.54,.18,.17,D,(.024,.015),.05); p(-.6,.6,.16,.46,-.20,.22,D,.012); W.drzwiczki(-.585,.0,.175,.445,-.2,1); W.drzwiczki(.0,.585,.175,.445,-.2,1); p(-.6,.6,.46,.485,-.215,.225,D,.006)
    [p(x-.05,x+.05,.485,.51,-.12,.12,K,0,CZR) for x in (-.26,.26)]; petle([[(-.38,.51,-.19),(.38,.51,-.19),(.38,1.07,-.19),(-.38,1.07,-.19)],[(-.38,.51,.02),(.38,.51,.02),(.38,1.07,.02),(-.38,1.07,.02)],[(-.22,.56,.21),(.22,.56,.21),(.22,.98,.21),(-.22,.98,.21)]],D); q=lambda e,z,x0=-.35,x1=.18,y0=.545,y1=1.035:[(x0+e*1.6,y0+e*.6,z),(x0+e*.6,y0+e*1.6,z),(x0+e*.6,y1-e*1.6,z),(x0+e*1.6,y1-e*.6,z),(x1-e*1.6,y1-e*.6,z),(x1-e*.6,y1-e*1.6,z),(x1-e*.6,y0+e*1.6,z),(x1-e*1.6,y0+e*.6,z)]
    petle([q(.0,-.185),q(.0,-.205),q(.025,-.205),q(.035,-.195)],K,KO,c0=False,c1=False); petle([q(.033,-.194),q(.065,-.203),q(.12,-.207)],K,CS,c0=False); p(.205,.36,.545,1.035,-.20,-.188,K,.004,CZR,'t'); [walec((.282,y,-.198),(.282,y,-.222),.032,M,JST,6) for y in (.96,.86)]; [p(.225,.34,y,y+.012,-.206,-.198,M,0,ST,'t') for y in (.58,.62,.66,.70,.74)]
    walec((0,1.07,.0),(0,1.085,.0),[(.06,0),(.05,.015),(0,.015)],K,CZR,6); [rura([(0,1.08,0),(s*.12,1.115,.02)],.005,4,M) for s in (-1,1)]
# ================= SZWALNIA I MAGAZYNY =================
@mebel
def d_maszyna_szycia(): # maszyna na stoliku z żeliwnym stelażem, kołem i pedałem
    W.blat(1.1,.55,.735,.77,D,None,.05); p(-.30,.30,.66,.737,-.20,.20,D,0,None,'g')
    for s in (-1,1): belka((s*.44,0,-.23),(s*.40,.735,-.10),.03,.03,M,0,ST); belka((s*.44,0,.23),(s*.40,.735,.10),.03,.03,M,0,ST); belka((s*.435,.12,-.21),(s*.435,.12,.21),.025,.03,M,0,ST); belka((s*.415,.42,-.14),(s*.415,.42,.14),.02,.03,M,0,ST)
    rura([(-.43,.12,.02),(.43,.12,.02)],.012,4,M,ST); p(-.2,.2,.125,.145,-.14,.14,M,0,ST); pier((.36,.42,.0),.15,.013,'x',M,ST,10,4); [rura([(.36,.42+c*.15,s*.15),(.36,.42-c*.15,-s*.15)],.007,4,M,ST) for c,s in ((1,0),(0,1))]
    p(-.24,.26,.77,.805,-.09,.09,K,.01,CZR); pryzma('z',[(.12,.80),(.24,.80),(.25,1.0),(.19,1.05),(-.22,1.05),(-.24,1.02),(-.24,.90),(-.17,.90),(-.15,.95),(.09,.95),(.12,.92)],-.05,.05,K,.012,CZR); rura([(-.205,.90,0),(-.205,.81,0)],.008,4,M); walec((.245,.975,0),(.285,.975,0),.07,M,JST,8); walec((.02,1.05-.01,0),(.02,1.05,0),.02,M,ST,5); poducha(-.50,-.27,.77,.79,-.25,.12,K,.008,kolor=BO); poducha(-.27,.08,.803,.815,-.13,.07,K,.004,kolor=BO)
@mebel
def d_stol_kroj(): # wielki stół, na półce rulony tkanin, na blacie rozłożona tkanina, nożyce
    d_stol_rob(); 
    for z,r,k in ((-.28,.075,BO),(-.12,.085,GR),(.05,.08,ZI),(.22,.085,KO)): walec((-.80,.225+r,z),(.80,.225+r,z),r,K,k,8)
    CZ_=len(baza.CZ); baza.CZ[:]=[((np.asarray(c[0])*[1,.988,1]),*c[1:]) for c in baza.CZ]; poducha(-.75,.35,.865,.876,-.40,.36,K,.004,kolor=NI); belka((.55,.872,-.2),(.72,.872,.1),.03,.01,M,0,JST); belka((.72,.872,-.2),(.55,.872,.1),.03,.01,M,0,JST)
@mebel
def d_deska_pras(): # deska na krzyżaku, żelazko na podstawce
    petle([[(x,y,z) for x,z in ((-.63,-.06),(-.63,.06),(-.45,.17),(-.1,.195),(.55,.195),(.63,.15),(.63,-.15),(.55,-.195),(-.1,-.195),(-.45,-.17))] for y in (.80,.835)],K,KR)
    for s in (-1,1): rura([(-.45,.80,s*.10),(.42,.02,s*.17)],.013,4,M); rura([(.40,.80,s*.12),(-.42,.02,s*.17)],.013,4,M)
    for x in (.42,-.42): rura([(x,.012,-.195),(x,.012,.195)],.013,4,M)
    rura([(-.02,.41,-.14),(-.02,.41,.14)],.01,4,M); p(.38,.65,.835,.845,-.12,.12,M,0,ST); petle([[(x,y,z) for x,z in ((.40*(1-e)+.52*e,0),(.47,-.055*(1-e)),(.62-.02*e,-.05*(1-e*.5)),(.62-.02*e,.05*(1-e*.5)),(.47,.055*(1-e)))] for y,e in ((.845,0),(.875,.05),(.905,.35))],M,JST); rura([(.50,.90,0),(.51,.94,0),(.60,.94,0),(.60,.89,0)],.012,4,K,CZR)
@mebel
def d_krzesla_stos(): # cztery krzesła jedno na drugim
    for i in range(4):
        y=i*.175; z=-.045+i*.03
        for e in (-1,1): rura([(e*.225,y,-.215+z),(e*.19,y+.42,-.17+z)],.012,4,M); rura([(e*.225,y,.22+z),(e*.19,y+.44,.15+z),(e*.185,y+.79,.205+z)],.012,4,M)
        poducha(-.215,.215,y+.415,y+.465,-.235+z,.155+z,O,.03); p(-.205,.205,y+.58,y+.815,.165+z,.20+z,O,.012)
@mebel
def d_stoly_stos(): # dwa stoły: blat na blacie, górny nogami w górę
    W.stol(1.6,.8,.75,W.ORZECH,'metal'); n=len(baza.CZ); W.stol(1.6,.8,.75,W.ORZECH,'metal'); T=baza.CZ[n:]; del baza.CZ[n:]
    for c in T: P=np.asarray(c[0])*[.96,1,.96]; P[:,1]=P[:,1]*.40; baza.CZ.append((P*[1,-1,-1]+[0,1.052,0],*c[1:]))
@mebel
def d_materace(): # pięć materacy w pasach, przewiązanych
    for i in range(5): dx=(0,.015,-.012,.01,-.005)[i]; poducha(-.985+dx,.985+dx,.02+i*.205,.225+i*.205,-.29,.29,K,.06,kolor=(KO,NI)[i%2]); 
    [p(-.95,.95,0,.03,z-.05,z+.05,D,0) for z in (-.2,.2)]
    for x in (-.55,.55): p(x-.02,x+.02,.03,1.05,-.297,-.288,K,0,BR); p(x-.02,x+.02,.03,1.05,.288,.297,K,0,BR); p(x-.02,x+.02,1.042,1.05,-.297,.297,K,0,BR)
@mebel
def d_mebel_plachta(): # sofa pod płótnem: widać oparcie i podłokietniki, brzeg w fałdach do podłogi
    n=24; Pz=[]
    for i in range(n):
        s=i/n*4; q=int(s); f=s-q; Pz.append([(-1+2*f,-1),(1,-1+2*f),(1-2*f,1),(-1,1-2*f)][q])
    L0=[(x*(.95 if i%2 else .915),0.0,z*(.425 if i%2 else .395)) for i,(x,z) in enumerate(Pz)]
    L1=[(x*.90,(.90 if z>.3 else .56 if abs(x)<.72 and z<-.9 else .62),z*.385) for x,z in Pz]; bm=bmesh.new(); A=[bm.verts.new(v) for v in L0]; C=[bm.verts.new(v) for v in L1]
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],C[(i+1)%n],C[i]])
    X=[-.90,-.62,0,.62,.90]; Z=[-.385,.10,.20,.385]
    G=[[bm.verts.new((x,(.60 if i in (0,4) else .48) if j==1 else (.93 if j>1 else .56 if i not in (0,4) else .62),z)) for j,z in enumerate(Z)] for i,x in enumerate(X)]
    for i in range(4):
        for j in range(3): bm.faces.new([G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]])
    zewn=[G[i][0] for i in range(5)]+[G[4][j] for j in range(1,4)]+[G[i][3] for i in range(3,-1,-1)]+[G[0][j] for j in (2,1)]; lz=len(zewn)
    ka=lambda v:math.atan2(v.co.z/.385,v.co.x/.90); Cs=sorted(C,key=ka); Zs=sorted(zewn,key=ka); i=j=0; ti=[ka(v) for v in Cs]; tj=[ka(v) for v in Zs]
    while i<len(Cs) or j<lz:
        a=ti[i+1] if i+1<len(Cs) else ti[0]+2*pi if i<len(Cs) else 9e9; b=tj[j+1] if j+1<lz else tj[0]+2*pi if j<lz else 9e9
        if a<=b: f=[Cs[i%len(Cs)],Cs[(i+1)%len(Cs)],Zs[j%lz]]; i+=1
        else: f=[Cs[i%len(Cs)],Zs[(j+1)%lz],Zs[j%lz]]; j+=1
        try: bm.faces.new(f)
        except ValueError: pass
    bm.normal_update(); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); g=max(bm.faces,key=lambda f:abs(f.normal.y)*f.calc_area()); g.normal_update()
    if g.normal.y<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    z_bm(bm,K,60,KR)
@mebel
def d_regal_dywany(): # ciężki regał, na trzech poziomach rulony dywanów końcami do przodu
    for x in (-1.17,0,1.17):
        for z in (-.36,.36): p(x-.03,x+.03,0,2.0,z-.03,z+.03,M,0,ST)
    for y in (.12,.76,1.40): p(-1.18,1.18,y,y+.035,-.38,.38,D,0); [p(-1.18,1.18,y-.05,y,z-.015,z+.015,M,0,ST) for z in (-.365,.365)]
    r=np.random.default_rng(8); KL=(BO,GR,ZI,PI,BR,KO,NI)
    for j,y in enumerate((.155,.795,1.435)):
        x=-1.12
        for i in range(8):
            q=float(r.uniform(.095,.135)); x=max(x,.05) if x+q>-.03 and x-.0<.05 else x
            if x+2*q>1.13: break
            k=int(r.choice(KL)); z0=-.36-float(r.uniform(0,.035)); walec((x+q,y+q,z0),(x+q,y+q,.38),[(0,.035),(q,0),(q,.37-z0),(0,.37-z0)],K,k,7); x+=2*q+.012
        walec((-.62,y+.30,-.385),(-.62,y+.30,.36),[(0,.035),(.10,0),(.10,.735),(0,.735)],K,KL[(j*3+1)%7],8)
@mebel
def d_stojak_zaslon(): # długi drążek na kółkach, zasłony w miękkich fałdach
    for s in (-1,1): rura([(s*.86,.07,0),(s*.86,1.86,0)],.018,4,M); belka((s*.86,.08,-.27),(s*.86,.08,.27),.04,.035,M,0,ST); [W.kolko(s*.86,.035,z,.035,.03) for z in (-.255,.255)]
    rura([(-.88,1.875,0),(.88,1.875,0)],.018,4,M); rura([(-.86,.20,0),(.86,.20,0)],.014,4,M)
    for a,b,k,y0 in ((-.78,-.30,BO,.28),(-.24,.20,ZI,.34),(.27,.78,KR,.30)):
        m=8; f=lambda u,A:[(a+(b-a)*(.5+(i/m-.5)*u),(A if i%2 else -A)) for i in range(m+1)]; R=lambda y,u,A:[(x,y,z-.02) for x,z in f(u,A)]+[(x,y,z+.02) for x,z in f(u,A)[::-1]]; petle([R(y0,1,.10),R(1.0,.94,.07),R(1.84,.82,.045),R(1.89,.82,.03)],K,k)
@mebel
def d_przebieralnia(): # kabina: trzy ścianki na nóżkach, ławeczka, haczyk i zasłonka
    for s in (-1,1): p(s*.435-.015,s*.435+.015,.15,2.0,-.45,.45,K,0,KO); [p(s*.435-.018,s*.435+.018,0,.15,z-.02,z+.02,M,0,ST) for z in (-.40,.40)]
    p(-.42,.42,.15,2.0,.42,.45,K,0,KO); rura([(-.43,1.93,-.40),(.43,1.93,-.40)],.012,4,M); [belka((-.42,.43,z),(.42,.43,z),.10,.025,D,.005) for z in (.17,.285,.385)]; [p(x-.015,x+.015,.38,.42,.10,.42,M,0,ST) for x in (-.34,.34)]
    [rura([(x,1.62,.42),(x,1.61,.35),(x,1.65,.33)],.008,4,M) for x in (-.15,.15)]; p(-.25,.25,1.58,1.66,.405,.425,D,0); m=9; X=[(-.40+.50*i/m,-.40+(.03 if i%2 else -.03)) for i in range(m+1)]; Q=[(x,z-.003) for x,z in X]+[(x,z+.003) for x,z in X[::-1]]; petle([[(x,y,z) for x,z in Q] for y in (.20,1.92)],K,SA)
@mebel
def d_lezaki_stos(): # pięć leżaków z opuszczonym oparciem, jeden na drugim, materace leżą złożone na wierzchu
    for i in range(5):
        y=.02+i*.205
        for s in (-1,1): p(-.975,.975,y+.115,y+.185,s*.325-.0165,s*.325+.0165,D,0); [belka((x*.80,y,s*.335),(x*.72,y+.12,s*.32),.03,.022,M,0,ST) for x in (-1,1)]
        p(-.95,.95,y+.14,y+.16,-.31,.31,D,0)
    y=1.025; [koc(-.90+j*.62,-.31+j*.62,y,-.30,.30,None,.10,O,.035) for j in range(3)]; [koc(-.90+j*.62,-.31+j*.62,y+.10,-.29,.29,None,.10,O,.035) for j in range(3)]
@mebel
def d_parasole(): # stojak ze złożonymi parasolami i betonowe podstawy obok
    [p(-.56,.56,y,y+.035,z-.02,z+.02,D,0) for y in (.55,) for z in (-.20,.20)]; [p(x-.02,x+.02,.55,.585,-.20,.20,D,0) for x in (-.54,.54)]; p(-.58,.58,.05,.075,-.26,.26,D,0); [p(x-.025,x+.025,0,.60,z-.025,z+.025,D,0) for x in (-.55,.55) for z in (-.23,.23)]
    for i,(x,z,k) in enumerate(((-.38,-.08,KR),(-.13,.08,BO),(.13,-.08,KR),(.38,.08,BO))):
        rura([(x,.075,z),(x,1.55,z)],.016,4,D); V=[]; 
        for y,R in ((.62,.095),(.80,.10),(1.20,.07),(1.50,.022)): V.append([(x+cos(2*pi*j/12)*(R if j%2 else R*.72),y,z+sin(2*pi*j/12)*(R if j%2 else R*.72)) for j in range(12)])
        petle(V,K,k); pas((x,.92,z),'y',.09,BR,.03)
@mebel
def d_skrzynki(): # skrzynki z butelkami w dwóch słupkach; pełne tylko te na wierzchu
    for x0,m,k,kb in ((-.595,4,BO,BR),(.015,3,GR,ZI)):
        for j in range(m):
            y=j*.31
            if j<m-1: p(x0+.008,x0+.572,y,y+.31,-.38,.38,K,0,k,'d')
            else: [p(x0,x0+.58,y+.02,y+.29,s*.385-.012,s*.385+.012,K,0,k) for s in (-1,1)]; [p(x-.012,x+.012,y+.02,y+.29,-.375,.375,K,0,k) for x in (x0+.012,x0+.568)]; p(x0,x0+.58,y,y+.03,-.39,.39,K,0,k)
            petle([[(x0+a,y+h,b) for a,b in ((-.003,-.397),(.583,-.397),(.583,.397),(-.003,.397))] for h in (.255,.29)],K,k,c0=False,c1=False)
            [p(x0+.20,x0+.38,y+.17,y+.215,s*.395-.004,s*.395+.004,K,0,CZR) for s in (-1,1)]
        y=(m-1)*.31
        for i in range(9): x,z=x0+.12+i%3*.17,-.24+i//3*.24; walec((x,y+.03,z),(x,y+.33,z),[(.04,0),(.04,.18),(.014,.23),(.014,.30),(0,.30)],K,kb,5)
# drobne dopasowanie obrysu do katalogu (tylko rzeczy bez rur): (w,d,h)
DOP={'d_szafa_nn':(.8,.6,2.52),'d_sterownica':(.9,.4,1.9),'d_kuchenka':(.6,.6,.9),'d_lodowka':(.6,.62,1.5),'d_magiel':(2.2,.8,1.2),'d_materace':(2,.6,1.05),'d_stojak_zaslon':(1.8,.6,1.9),'d_parasole':(1.2,.6,1.55),'d_skrzynki':(1.2,.8,1.25),'d_krzesla_stos':(.5,.6,1.35),'d_lezaki_stos':(1.95,.7,1.3),'d_beczki':(1.2,1.2,1.05),'d_dmuchawa':(1.4,.8,1.2),'d_ratownik':(.8,.8,1.9),'d_hoker_dach':(.4,.4,.78),'d_lezak':(.68,1.9,.85),'d_parawan':(1.6,.4,1.8),'d_stojak_pretow':(2,.45,1.8),'d_oczomyjka':(.5,.4,1.1),'d_stol_schron':(1.8,.7,.75)}
def dopasuj(f,w,d,h):
    def g():
        f(); P=np.concatenate([np.asarray(c[0]) for c in baza.CZ]); a,b=P.min(0),P.max(0); s=np.array([w,h,d])/(b-a); o=np.array([(a[0]+b[0])/2,a[1],(a[2]+b[2])/2])
        if abs(s-1).max()>.14: print('DOPASUJ',f.__name__,s.round(3))
        baza.CZ[:]=[((np.asarray(c[0])-o)*s,*c[1:]) for c in baza.CZ]
    g.__name__=f.__name__; return g
for _n,_w in DOP.items(): MEBLE[_n]=dopasuj(MEBLE[_n],*_w)
from wzor import fotel,stolik,lampa_stojaca
if __name__=='__main__': arkusz('D')
