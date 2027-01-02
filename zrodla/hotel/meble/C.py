# modele projektanta C (piętra 2–6 i 21–26: kino, automaty, kręgielnia, dansing, sala treningowa, kuchnia, sala balowa, restauracja, klub)
from baza import *
import baza, subprocess, wspolne as W_
from wspolne import pud
from mathutils import noise
WY=json.loads(subprocess.run(['node','-e',"const s=require('fs').readFileSync('/tmp/claude-0/s/111232509825/scratchpad/hotel/pl16/wyp/C.js','utf8');console.log(JSON.stringify(new Function(s+';return WYPC')().KATALOG))"],capture_output=True,text=True).stdout)
def rozsun(): # dwie ściany w jednej płaszczyźnie migotałyby, a liczone światło robi z nich czarne plamy: mniejszą wysuwa o 2,5 mm
    L=[]
    for i,c in enumerate(baza.CZ):
        P=np.asarray(c[0],float)
        for f in c[1]:
            q=P[f]; lo,hi=q.min(0),q.max(0); w=hi-lo; ax=int(np.argmin(w))
            if w[ax]>1e-5: continue
            n=sum(np.cross(q[a]-q[0],q[(a+1)%len(f)]-q[0])[ax] for a in range(len(f))); u=[t for t in (0,1,2) if t!=ax]; L.append((i,ax,1 if n>0 else -1,lo[ax],lo[u],hi[u],w[u[0]]*w[u[1]]))
    R={}
    for a in range(len(L)):
        for b in range(a+1,len(L)):
            A,B_=L[a],L[b]
            if A[0]==B_[0] or A[1]!=B_[1] or A[2]!=B_[2] or abs(A[3]-B_[3])>(2e-5 if baza.CZ[A[0]][2::3]==baza.CZ[B_[0]][2::3] else 6e-4): continue
            o=np.minimum(A[5],B_[5])-np.maximum(A[4],B_[4])
            if o.min()>.004: k=A if A[6]<B_[6] else B_; R[(k[0],k[1],k[2],round(k[3],4))]=k[3]
    for (i,ax,z,_),v in R.items():
        c=baza.CZ[i]; P=np.array(c[0],float); P[abs(P[:,ax]-v)<1e-5,ax]+=.0025*z; baza.CZ[i]=(P,*c[1:])
    return len(R)
def m(f,nz=None):
    nz=nz or f.__name__
    def g():
        f(); rozsun(); w=WY.get(nz); P=np.concatenate([c[0] for c in baza.CZ]); a,b=P.min(0),P.max(0); y0=0 if -.03<a[1]<.03 else a[1]
        if not w: print('POZA KATALOGIEM',nz); return
        s=np.array([w['w'],w['h'],w['d']])/np.maximum(b-np.array([a[0],y0,a[2]]),1e-6)
        if abs(s-1).max()>.06: print('WYMIAR',nz,'model',(b-a).round(3),'katalog',w['w'],w['h'],w['d'])
        o=np.array([(a[0]+b[0])/2,y0,(a[2]+b[2])/2]); baza.CZ[:]=[((c[0]-o)*s,*c[1:]) for c in baza.CZ]
    g.__name__=nz; return mebel(g)
D,O,M,K,L,B,S='drewno','obicie','metal','kolory','lastryko','listwa','swiatlo'
KO,SZ,CS,CZ_,BO,ZI,ST,PI,CD,JD,EM,GR,CE,OL,CI,JST=0,1,2,3,4,5,1,7,8,9,10,12,13,14,21,22 # numery barw w kolory.png
def p(x0,x1,y0,y1,z0,z1,mat=D,b=.01,k=None,bez='',mac=None): pud(x0,x1,y0,y1,z0,z1,mat,b,1,k,mac,bez)
def pod(*a,mac=None,k=None,r=.05,pomp=.02,mat=K): poducha(*a,mat,r,pomp,4,mac,k)
def cyl(x,z,r,y0,y1,mat=M,k=None,r2=None): obrot([(0,y0),(r,y0),(r if r2 is None else r2,y1),(0,y1)],x,z,8,mat,k)
def cz(x,y,r,z0,z1,mat=M,k=None,r2=None):
    if r<.045: # drobna gałka: 5 boków, bez tyłu
        V=[(x+cos(2*pi*i/5+.3)*r,y+sin(2*pi*i/5+.3)*r,z) for z in (z0,z1) for i in range(5)]; dodaj(V,[[i,(i+1)%5,(i+1)%5+5,i+5] for i in range(5)]+[[4,3,2,1,0],[5,6,7,8,9]],mat,None,50,k); return
    obrot([(0,z0),(r,z0),(r if r2 is None else r2,z1),(0,z1)],0,0,8,mat,k,mac=lambda v:(x+v[0],y-v[2],v[1]))
def cx(y,z,r,x0,x1,mat=M,k=None,r2=None): obrot([(0,x0),(r,x0),(r if r2 is None else r2,x1),(0,x1)],0,0,8,mat,k,mac=lambda v:(v[1],y+v[0],z-v[2]))
def rot(cy,cz_,a): # obrót wokół osi x w punkcie (y,z)
    return lambda v:(v[0],cy+(v[1]-cy)*cos(a)-(v[2]-cz_)*sin(a),cz_+(v[1]-cy)*sin(a)+(v[2]-cz_)*cos(a))
def roty(x,z,a): return lambda v:(x+v[0]*cos(a)-v[2]*sin(a),v[1],z+v[0]*sin(a)+v[2]*cos(a))
def bok(P,x0,x1,mat=D,b=.01,k=None): # profil [(z,y)] pociągnięty wzdłuż x
    bm=bmesh.new(); A=[bm.verts.new((x0,y,z)) for z,y in P]; Q=[bm.verts.new((x1,y,z)) for z,y in P]; n=len(P)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],Q[(i+1)%n],Q[i]])
    bm.faces.new(Q); bm.faces.new(A[::-1]); sciany(bm); fazuj(bm,b,1,25) if b else None; z_bm(bm,mat,50,k)
def przod(P,z0,z1,mat=D,b=.01,k=None,mac=None): # profil [(x,y)] pociągnięty wzdłuż z
    bm=bmesh.new(); A=[bm.verts.new((x,y,z0)) for x,y in P]; Q=[bm.verts.new((x,y,z1)) for x,y in P]; n=len(P)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],Q[(i+1)%n],Q[i]])
    bm.faces.new(Q); bm.faces.new(A[::-1]); sciany(bm); fazuj(bm,b,1,25) if b else None
    if mac:
        for v in bm.verts: v.co=mac(v.co)
    z_bm(bm,mat,50,k)
def kula(x,y,z,r,k=CZ_,mat=K,bez=None): # kula 80 trójkątów; bez=(kierunek,próg) wyrzuca niewidoczne ściany
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r)
    for v in bm.verts: v.co=(v.co.x+x,v.co.y+y,v.co.z+z)
    sciany(bm)
    if bez: bm.normal_update(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if sum(a*c for a,c in zip(f.normal,bez[0]))>bez[1]],context='FACES')
    z_bm(bm,mat,80,k)
def kulka(x,y,z,r,k,n=6,mat=K): toczka(x,y-r,z,[(r*.5,0),(r,r*.7),(r,r*1.3),(r*.5,r*2)],k,n,mat)
def nogi(X,Z,y,mat=D,r=(.024,.013),sp=.05,k=None):
    for sx in (-1,1):
        for sz in (-1,1): rura([(sx*(X-sp),y,sz*(Z-sp)),(sx*X,0,sz*Z)],list(r),4,mat,k)
def noga4(X,Z,y,g=.036,mat=M,k=None): # proste nogi z kształtownika
    for sx in (-1,1):
        for sz in (-1,1): p(sx*X-g/2,sx*X+g/2,0,y,sz*Z-g/2,sz*Z+g/2,mat,0,k,'g')
def szuf(x0,x1,ys,z,mat=D,k=None,uch=.12):
    for a,b in zip(ys,ys[1:]):
        p(x0+.008,x1-.008,a+.008,b-.008,z-.014,z+.004,mat,.005,k,'t'); c=(x0+x1)/2; y=(a+b)/2; p(c-uch/2,c+uch/2,y-.008,y+.008,z-.034,z-.014,M,0,None,'t')
def drzw(x0,x1,y0,y1,z,n=2,mat=D,k=None):
    w=(x1-x0)/n
    for i in range(n):
        a=x0+i*w; p(a+.007,a+w-.007,y0+.007,y1-.007,z-.014,z+.004,mat,.005,k,'t'); u=a+w-.05 if i%2==0 else a+.05; p(u-.009,u+.009,(y0+y1)/2-.06,(y0+y1)/2+.06,z-.036,z-.014,M,0,None,'t')
def blat8(a,b,y0,y1,mat=D,r=.1,cx_=0,cz_=0,k=None): # blat o ściętych rogach
    P=[(cx_+x,cz_+z) for x,z in ((a-r,-b),(a,-b+r),(a,b-r),(a-r,b),(-a+r,b),(-a,b-r),(-a,-b+r),(-a+r,-b))]; wyciag(P,y0,y1,mat,.01,1,True,True,k)
def regal(w,d,h,n,mat=D,k=None,plecy=True,y0=.08):
    for x in (-w/2+.016,w/2-.016): p(x-.016,x+.016,0,h,-d/2,d/2,mat,.006,k,'d')
    if plecy: p(-w/2+.03,w/2-.03,y0,h-.004,d/2-.02,d/2,mat,0,k)
    Y=[y0+i*(h-.034-y0)/n for i in range(n+1)]
    for y in Y: p(-w/2+.03,w/2-.03,y,y+.028,-d/2+.008,d/2-.018,mat,0,k)
    return [y+.028 for y in Y[:-1]],(Y[1]-Y[0])-.03
def ksiazki(x0,x1,y,z0,z1,h,r,kol=(4,5,12,8,7,20,0,6)):
    x=x0
    while x<x1-.05:
        w=min(r.uniform(.07,.17),x1-x); p(x,x+w-.004,y,y+h*r.uniform(.72,1),z0+r.uniform(0,.02),z1,K,0,int(r.choice(kol)),'dt'); x+=w+(.05 if r.random()<.12 else 0)
def butelka(x,y,z,k=ZI,h=.3,mat=K,n=5): toczka(x,y,z,[(.037,0),(.037,h*.6),(.012,h*.78),(.014,h)],k,n,mat)
def toczka(x,y,z,prof,k,n=5,mat=K,kat=70): # tanie toczenie o n bokach; góra zamknięta
    q=len(prof); V=[(x+cos(2*pi*i/n)*r,y+h,z+sin(2*pi*i/n)*r) for r,h in prof for i in range(n)]
    dodaj(V,[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(q-1) for i in range(n)]+[[(q-1)*n+i for i in range(n)][::-1]],mat,None,kat,k)
def zaslona(x0,x1,y0,y1,z,a=.05,n=8,k=BO,zw=1.0,mat=K): # marszczona tkanina, obie strony, zwężana u góry (zw)
    c=(x0+x1)/2; pt=[(x0+(x1-x0)*i/n,z+(a if i%2 else -a)) for i in range(n+1)]; g=.012; V=[]
    for y,s in ((y0,1),(y1,zw)):
        for dz in (-g,g): V+=[(c+(x-c)*s,y,zz*1+dz) for x,zz in pt]
    q=n+1; F=[[i,i+2*q,i+1+2*q,i+1] for i in range(n)]+[[q+i,q+i+1,q+i+1+2*q,q+i+2*q] for i in range(n)]+[[i,i+1,q+i+1,q+i] for i in range(n)]+[[2*q+i,3*q+i,3*q+i+1,2*q+i+1] for i in range(n)]+[[0,q,3*q,2*q],[n,n+2*q,n+3*q,n+q]]
    dodaj(V,F,mat,None,20,k)
def zlob(w,y0,y1,z0,z1,mat=D,n=None,g=.016): # skrzynia z żłobkowanym frontem jak lada w holu
    n=n or max(4,round(w/.075)); P=[(-w/2+w*i/n,z0+(g if i%2 else 0)) for i in range(n+1)]+[(w/2,z1),(-w/2,z1)]; wyciag(P,y0,y1,mat,0)
def ekranik(x0,x1,y0,y1,z,mac=None): p(x0,x1,y0,y1,z,z+.01,K,0,CZ_,'t',mac)
# ================= KINO =================
@m
def c_fotele_kinowe(): # sześć siedzeń na wspólnych bokach; siedziska podnoszą się same, jedno zostało opuszczone
    n=6; w=.555; X=[(-n/2+i+.5)*w for i in range(n)]; od=lambda x:(lambda v:(x+v[0]*(1-.12*max(0,v[1]-.62)),v[1],v[2]+.30*max(0,v[1]-.34)))
    for i,x in enumerate(X):
        pod(-.235,.235,.36,.90,.055,.135,k=BO,r=.075,mac=od(x)); przod([(-.215,.34),(.215,.34),(.235,.62),(.225,.80),(.15,.905),(-.15,.905),(-.225,.80),(-.235,.62)],.13,.155,D,.0,None,od(x))
        if i==4: pod(x-.23,x+.23,.37,.46,-.34,.09,k=BO,r=.05); p(x-.2,x+.2,.345,.375,-.30,.07,D,0,None,'g')
        else: pod(x-.23,x+.23,.36,.75,-.03,.055,k=BO,r=.05,mac=rot(.38,.04,-.12)); p(x-.2,x+.2,.39,.71,-.055,-.028,D,0,None,'t',rot(.38,.04,-.12))
    for i in range(n+1):
        x=(-n/2+i)*w; bok([(-.10,0),(.17,0),(.13,.12),(.19,.56),(-.27,.56),(-.28,.50),(-.03,.38),(-.04,.12)],x-.018,x+.018,D,0); p(x-.032,x+.032,.56,.595,-.31,.17,D,.012)
def _stopien(h): # stopień widowni: wykładzina, stalowy nosek na krawędzi
    p(-4.17,4.17,0,h,-.56,.575,K,0,GR,'d'); p(-4.17,4.17,h-.045,h,-.575,-.53,M,.012,ST,'t')
for q in (31,26,21,16,11,6): m(lambda q=q:_stopien(q/10),f'c_stopien_{q}')
@m
def c_podest_kina(): p(-4.17,4.17,0,3.6,-.685,.7,K,0,GR,'d'); p(-4.17,4.17,3.555,3.6,-.7,-.655,M,.012,ST,'t')
def _schodki(h):
    for i in (0,1): p(-.5,.5,0,h*(i+1)/2,-.285+.3*i,.015+.3*i if i==0 else .3,K,0,GR,'dt' if i==0 else 'd'); p(-.5,.5,h*(i+1)/2-.03,h*(i+1)/2,-.3+.3*i,-.26+.3*i,M,.008,ST,'t'); p(-.47,.47,h*(i+1)/2-.07,h*(i+1)/2-.045,-.29+.3*i,-.284+.3*i,S,0,None,'t')
@m
def c_schodek(): _schodki(.4)
@m
def c_schodki_widowni(): _schodki(.333)
@m
def c_ekran_kina(): # płótno w czarnej ramie, zsunięta kurtyna po bokach, lambrekin
    p(-3.55,3.55,.12,3.55,.04,.10,K,0,EM); p(-3.62,3.62,.02,.14,-.02,.14,K,.02,CZ_); p(-3.62,3.62,3.45,3.6,-.02,.14,K,.02,CZ_)
    for s in (-1,1): p(s*3.55-.09,s*3.55+.09,.02,3.6,-.02,.14,K,.02,CZ_); a,b=sorted((s*3.9,s*3.15)); zaslona(a,b,0,3.62,-.07,.055,10,BO)
    p(-3.88,3.88,3.58,3.9,-.14,.15,D,.03); p(-3.88,3.88,3.62,3.68,-.15,-.13,B,0)
# ================= AUTOMATY =================
@m
def c_fliper():
    al=math.atan2(.14,1.2); t=lambda z:.93+(z+.72)*.14/1.2+0 # tafla pochylona do gracza
    bok([(-.73,.60),(-.73,.95),(.50,1.09),(.72,1.09),(.72,.52),(.3,.52)],-.34,-.30,D,.0); bok([(-.73,.60),(-.73,.95),(.50,1.09),(.72,1.09),(.72,.52),(.3,.52)],.30,.34,D,.0)
    bok([(-.72,.60),(-.72,.87),(.52,1.01),(.71,1.01),(.71,.52),(.3,.52)],-.30,.30,D,0)
    p(-.34,.34,.60,.955,-.75,-.70,D,.012); bok([(-.76,.945),(-.70,.965),(.50,1.10),(.50,1.085),(-.70,.94)],-.36,-.29,M,0,JST); bok([(-.76,.945),(-.70,.965),(.50,1.10),(.50,1.085),(-.70,.94)],.29,.36,M,0,JST); p(-.36,.36,.93,.965,-.765,-.70,M,.01,JST)
    y=lambda z:.873+(z+.72)*.14/1.24; ma=lambda v:(v[0],v[1]+y(v[2]),v[2])
    p(-.29,.29,0,.004,-.68,.50,K,0,ZI,'d',ma); p(-.2,.2,.004,.007,-.02,.42,K,0,EM,'d',ma); p(.245,.29,0,.03,-.68,.36,D,0,None,'d',ma)
    for x,z,k in ((-.1,.3,BO),(.1,.3,BO),(0,.12,GR)): toczka(x,y(z),z,[(.03,0),(.03,.035),(.062,.04),(.05,.06)],k,6)
    for s in (-1,1): p(-.05,.05,0,.03,-.012,.012,K,0,CE,'d',lambda v,s=s:ma(roty(s*.075,-.5,-s*.45)(v))); p(-.09,.09,0,.028,-.014,.014,M,0,None,'d',lambda v,s=s:ma(roty(s*.19,-.40,-s*.6)(v)))
    p(-.24,-.21,0,.03,-.2,.1,M,0,None,'d',ma); p(.19,.22,0,.03,-.2,.1,M,0,None,'d',ma)
    # głowica z podświetlonym szkłem: słońce z promieni, bez napisów
    p(-.36,.36,1.09,1.72,.50,.74,D,.018); p(-.31,.31,1.17,1.67,.488,.502,K,0,GR,'t')
    for i in range(7): a=pi*(i+.5)/7; przod([(0,1.29),(cos(a-.11)*.29,1.29+sin(a-.11)*.29),(cos(a+.11)*.29,1.29+sin(a+.11)*.29)],.482,.49,K,0,(EM,CE)[i%2])
    p(-.31,.31,1.17,1.29,.478,.49,K,0,BO,'t'); 
    for x in (-.2,0,.2): p(x-.075,x+.075,1.20,1.26,.472,.48,S,0,None,'t')
    p(-.11,.11,.64,.84,-.762,-.748,M,.004,CI,'t'); p(-.05,-.04,.74,.79,-.766,-.76,K,0,EM,'t'); p(.04,.05,.74,.79,-.766,-.76,K,0,EM,'t')
    cz(.24,.88,.012,-.83,-.74); cz(.24,.88,.024,-.85,-.82,K,CZ_); 
    for s in (-1,1): cx(.84,-.62,.018,s*.34-.012,s*.34+.012,K,CE)
    for sx in (-1,1):
        for z0,z1,h in ((-.70,-.73,.72),(.66,.70,.62)): rura([(sx*.325,h,z0),(sx*.35,.03,z1)],[.026,.018],4,M,JST); p(sx*.35-.03,sx*.35+.03,0,.03,z1-.03,z1+.03,M,0,CI,'d')
@m
def c_automat(): # szafa gry telewizyjnej: boki z orzecha, daszek ze światłem, pochylony ekran, pulpit z drążkiem
    P=[(-.30,.06),(-.33,.80),(-.40,.93),(-.13,1.04),(-.03,1.42),(-.30,1.52),(-.30,1.75),(.30,1.75),(.38,1.5),(.38,.06)]
    for s in (-1,1): bok(P,s*.32-.02,s*.32+.02,D,.008)
    p(-.3,.3,.0,.09,-.28,.36,K,0,CZ_,'d'); p(-.3,.3,.07,.82,-.30,-.26,K,0,ZI); bok([(-.30,.80),(-.375,.92),(-.13,1.02),(-.1,.98),(-.26,.8)],-.3,.3,K,0,CS)
    bok([(-.115,1.01),(-.015,1.42),(.02,1.42),(-.08,1.0)],-.3,.3,K,0,CS); ma=rot(1.02,-.105,.24); p(-.235,.235,1.05,1.40,-.117,-.1,K,.012,CZ_,'t',ma)
    for i,(x,y,k) in enumerate([(a*.09,1.32-b*.05,(CE,EM)[b]) for b in (0,1) for a in (-2,-1,0,1,2)]+[(-.05,1.1,ST)]): p(x-.02,x+.02,y-.013,y+.013,-.121,-.115,K,0,k,'t',ma)
    bok([(-.02,1.42),(-.29,1.52),(-.27,1.54),(.0,1.45)],-.3,.3,K,0,CS); p(-.3,.3,1.53,1.735,-.29,-.26,S,0); przod([(-.3,1.53),(-.1,1.53),(-.2,1.735),(-.3,1.735)],-.296,-.288,K,0,BO); przod([(.3,1.53),(.3,1.735),(.1,1.735),(.2,1.53)],-.296,-.288,K,0,BO)
    p(-.3,.3,1.715,1.75,-.27,.30,D,0); bok([(.29,1.73),(.365,1.49),(.365,.07),(.34,.07),(.34,1.48),(.27,1.71)],-.3,.3,D,0); 
    for i in range(3): p(-.15,.15,1.25+i*.05,1.27+i*.05,.362,.372,K,0,CZ_,'f')
    y=lambda z:.925+(z+.385)*.1/.245
    cyl(-.12,-.27,.028,y(-.27)-.005,y(-.27)+.012,K,CZ_); rura([(-.12,y(-.27),-.27),(-.115,y(-.27)+.09,-.28)],.008,4,M); kulka(-.115,y(-.27)+.1,-.281,.024,CE)
    for x,k in ((.06,CE),(.14,EM)): toczka(x,y(-.27)-.005,-.27,[(.022,0),(.018,.025)],k,6)
    p(-.12,.12,.28,.60,-.312,-.298,M,.004,CI,'t'); p(-.05,-.038,.47,.53,-.316,-.31,M,0,JST,'t'); p(.038,.05,.47,.53,-.316,-.31,M,0,JST,'t'); p(-.05,.05,.33,.40,-.316,-.31,K,0,CZ_,'t')
@m
def c_pilkarzyki():
    p(-.70,.70,.62,.90,-.38,-.345,D,.01); p(-.70,.70,.62,.90,.345,.38,D,.01)
    for s in (-1,1): p(s*.683-.017,s*.683+.017,.62,.90,-.345,.345,D,.0); p(s*.664-.003,s*.664+.003,.74,.82,-.1,.1,K,0,CZ_)
    p(-.665,.665,.62,.735,-.345,.345,K,0,ZI); p(-.006,.006,.735,.738,-.345,.345,K,0,EM,'d'); cyl(0,0,.07,.73,.7375,K,EM); cyl(0,0,.058,.73,.739,K,ZI); nogi(.62,.34,.63,D,(.045,.03),.03); p(-.55,.55,.2,.235,-.02,.02,D,0); [p(s*.58-.02,s*.58+.02,.2,.235,-.32,.32,D,0) for s in (-1,1)]
    for i in range(6):
        x=-.55+i*.22; s=-1 if i in(0,1,3) else 1; k=BO if s<0 else EM; rura([(x,.855,-.55+.1*(s>0)),(x,.855,.55-.1*(s<0))],.008,4,M); rura([(x,.855,s*.43),(x,.855,s*.55)],.017,4,K,CZ_)
        for z in ((0,) if i in(0,5) else (-.13,.13) if i in(1,4) else (-.22,0,.22)): p(x-.013,x+.013,.765,.90,z-.022,z+.022,K,0,k,'d'); 
    for i in range(4): p(-.635,-.615,.90,.92,-.3+i*.05,-.27+i*.05,K,0,BO); p(.615,.635,.90,.92,.27-i*.05,.3-i*.05,K,0,EM)
@m
def c_szafa_grajaca(): # meblowa szafa grająca: żłobkowany dół z głośnikiem, okno na płyty, pochylony rząd klawiszy
    bok([(-.27,.10),(-.27,.80),(-.10,.98),(-.05,1.38),(.02,1.45),(.29,1.45),(.29,.10)],-.445,-.415,D,.008); bok([(-.27,.10),(-.27,.80),(-.10,.98),(-.05,1.38),(.02,1.45),(.29,1.45),(.29,.10)],.415,.445,D,.008)
    p(-.42,.42,.10,1.44,.26,.285,D,0); p(-.42,.42,1.42,1.45,.0,.28,D,0); p(-.42,.42,.10,.13,-.25,.27,D,0)
    zz=[(-.42+.84*(i+q)/9,-.25+g) for i in range(9) for q,g in ((.02,.0),(.62,.0),(.72,.028),(.92,.028))]; wyciag(zz+[(.42,-.2),(-.42,-.2)],.12,.66,D,0); p(-.42,.42,.66,.80,-.262,-.22,B,.006); bok([(-.262,.80),(-.095,.975),(-.05,.95),(-.24,.76)],-.42,.42,K,0,EM)
    ma=lambda v:(v[0],.80+(v[2])*.175+v[1]*.69,-.262+v[2]*.167-v[1]*.72)
    for j in range(2):
        for i in range(9): x=-.32+i*.08; p(x-.028,x+.028,0,.022,.2+j*.35,.42+j*.35,K,0,(BO if i%3==1 else GR),'d',ma)
    p(-.42,.42,.96,1.0,-.1,.26,K,0,CZ_); 
    for i in range(8): x=-.30+i*.085; cx(1.17,.1,.16,x-.005,x+.005,K,(CZ_,CS)[i%2])
    p(-.36,.36,1.0,1.03,.05,.15,M,0); p(-.42,.42,1.03,1.38,.2,.22,K,0,BO); bok([(-.09,.985),(-.045,1.38),(-.035,1.38),(-.08,.985)],-.418,-.36,M,0,ST); bok([(-.09,.985),(-.045,1.38),(-.035,1.38),(-.08,.985)],.36,.418,M,0,ST); bok([(-.055,1.36),(.02,1.44),(.03,1.42),(-.04,1.35)],-.42,.42,S,0)
    p(.24,.34,.69,.75,-.268,-.258,M,0,CI,'t'); nogi(.40,.24,.12,D,(.03,.018),.04)
# ================= LADY I BAR =================
def _lada(w,h,d,prog=.02): # żłobkowany orzech, bordowy blat i listwa, cokół; od środka półki
    zz=-d/2+.05; n=round(w/.1); P=[(-w/2+w*(i+q)/n,zz+g) for i in range(n) for q,g in ((.02,.0),(.62,.0),(.72,.028),(.92,.028))]+[(w/2,zz+.07),(-w/2,zz+.07)]; wyciag(P,.09,h-.055,D,0); p(-w/2,w/2,0,.09,zz+.04,d/2-.05,K,0,CZ_,'d')
    for x in (-w/2+.012,w/2-.012): p(x-.012,x+.012,.08,h-.05,zz+.04,d/2-.03,D,0,None,'d')
    for y in (.09,.09+(h-.2)*.5): p(-w/2+.02,w/2-.02,y,y+.025,zz+.05,d/2-.04,D,0)
    p(-w/2+.02,w/2-.02,h-.17,h-.05,zz+.05,d/2-.05,D,0); szuf(0,0,[],0); p(-w/2,w/2,h-.05,h,-d/2,d/2,B,.014)
@m
def c_lada(): 
    _lada(1.3,1.08,.6)
    for i,k in ((-.45,BO),(-.2,KO),(.1,GR),(.38,PI)): p(i-.09,i+.09,.115,.115+.16,-.05,.2,K,.0,k,'d')
    for s in (-1,1): p(s*.32-.28,s*.32+.28,.925,1.02,.25,.262,D,.004,None,'f'); p(s*.32-.06,s*.32+.06,.965,.98,.262,.28,M,0,None,'f')
@m
def c_bar():
    _lada(1.8,1.12,.62); rura([(-.9,.2,-.31),(.9,.2,-.31)],.018,5,M)
    for x in (-.6,.6): rura([(x,.2,-.31),(x,.2,-.2)],.012,4,M)
    for i in range(7): toczka(-.72+i*.12,.115,.1,[(.03,0),(.036,.1)],KO,6)
    for i in range(4): butelka(.25+i*.12,.115,.08,(ZI,BO,CD,OL)[i],.29)
    for i in range(5): toczka(-.7+i*.13,.615,.1,[(.03,0),(.036,.1)],KO,6)
    p(.2,.75,1.119,1.123,-.02,.2,M,0,ST,'d')
@m
def c_zaplecze_baru():
    p(-.9,.9,0,.86,-.17,.21,D,0,None,'d'); drzw(-.9,.9,.08,.84,-.174,4); p(-.9,.9,.86,.90,-.21,.21,B,.01); p(-.9,.9,.9,2.05,.17,.21,D,0,None,''); p(-.62,.62,1.0,1.98,.16,.172,'szklo',0,None,'t')
    for x in (-.88,-.62,.62,.88): p(x-.014,x+.014,.9,2.05,-.02,.17,D,0)
    p(-.9,.9,2.04,2.10,-.08,.21,D,.012); p(-.6,.6,2.02,2.04,-.03,.0,S,0)
    for y in (1.27,1.65): p(-.88,.88,y,y+.025,-.02,.165,D,0)
    r=np.random.default_rng(3)
    for y in (.9,1.295,1.675):
        for x in np.arange(-.77,.85,.218):
            if abs(abs(x)-.62)<.05: continue
            if r.random()<.65: butelka(x,y,.07,int(r.choice([ZI,BO,CD,OL,EM,18,9])),r.uniform(.25,.31))
            else: toczka(x,y,.07,[(.025,0),(.034,.1)],KO,5)
# ================= KRĘGIELNIA =================
@m
def c_tor(): # rozbieg od strony gracza (+z), dalej tor między rynnami, strzałki i linia faulu z ciemnego drewna
    p(-.55,.55,0,.12,4.9,9.3,D,.006,None,'d'); V=[(x,y,z) for z in (-9.3,4.9) for x,y in ((-.55,0),(-.55,.12),(-.53,.12),(-.5,.05),(-.44,.05),(-.41,.12),(.41,.12),(.44,.05),(.5,.05),(.53,.12),(.55,.12),(.55,0))]
    s=lambda i:[i,i+12,i+13,i+1]; dodaj(V,[s(5)],D); dodaj(V,[s(i) for i in (2,3,4,6,7,8)],K,None,20,CS); dodaj(V,[s(i) for i in (0,1,9,10)]+[list(range(12))],D,None,20)
    p(-.41,.41,.117,.1225,4.80,4.90,K,0,CZ_,'d')
    for i in range(-3,4): x=i*.115; z=.6+abs(i)*.22; dodaj([(x-.028,.1225,z+.16),(x+.028,.1225,z+.16),(x,.1225,z-.04)],[[0,1,2]],K,None,20,PI)
    for i in range(-3,4): dodaj([(i*.115+cos(a)*.018,.1225,3.0+sin(a)*.018) for a in np.arange(6)*pi/3],[list(range(6))[::-1]],K,None,20,PI)
    for i in range(-2,3): dodaj([(i*.18+cos(a)*.02,.1225,8.6+sin(a)*.02) for a in np.arange(6)*pi/3],[list(range(6))[::-1]],K,None,20,PI)
def kregiel(x,y,z,s=1): 
    P=[(.028,0),(.056,.11),(.046,.19),(.022,.265),(.031,.335),(.016,.38)]; q=5; n=5; V=[(x+cos(2*pi*i/n)*r*s,y+h*s,z+sin(2*pi*i/n)*r*s) for r,h in P for i in range(n)]
    F=lambda J:[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in J for i in range(n)]
    dodaj(V,F((0,1,3,4))+[[25+i for i in range(n)][::-1]],K,None,80,EM); dodaj(V,F((2,)),K,None,80,CE)
@m
def c_maszyna_kregli(): # przodem (−z) do gracza: maska, ramię zgarniające, dziesięć kręgli, zasłona; z tyłu obudowa z klapami
    for s in (-1,1): p(s*.535-.025,s*.535+.025,0,1.70,-.65,.65,D,.01)
    p(-.51,.51,.62,1.70,-.60,-.56,K,0,GR); p(-.56,.56,1.69,1.75,-.65,.65,D,.012); p(-.51,.51,.60,.66,-.63,-.55,B,.01)
    ob=lambda a:min(.49/max(abs(cos(a)),1e-6),.94/max(sin(a),1e-6)) # promienie obcięte do ramy maski
    for i in range(9): a=pi*(i+.5)/9; przod([(0,.71)]+[(cos(q)*ob(q),.71+sin(q)*ob(q)) for q in (a-.09,a+.09)],-.608,-.6,K,0,(BO,PI)[i%2])
    kregiel(0,.78,-.61,2.0)
    p(-.50,.50,.02,.62,.38,.40,K,0,CZ_); p(-.5,.5,.42,.50,-.44,-.41,M,.006,ST); [rura([(s*.47,.46,-.42),(s*.47,.68,-.2)],.018,4,M) for s in (-1,1)]
    for r in range(4):
        for i in range(r+1): kregiel((i-r/2)*.26,0,-.32+r*.19,.9)
    p(-.51,.51,.08,1.69,.42,.63,K,0,ST); drzw(-.5,.5,.12,1.05,.64,2,K,ST) if 0 else None
    for s in (-1,1): p(s*.25-.23,s*.25+.23,.15,1.0,.63,.642,K,.004,SZ,'f'); p(s*.05-.01,s*.05+.01,.5,.64,.642,.665,M,0,None,'f')
    for i in range(5): p(-.38,.38,1.2+i*.07,1.23+i*.07,.63,.64,K,0,CZ_,'f')
@m
def c_podajnik_kul(): # kule wracają spod osłony (od strony toru) na dwie szyny
    bok([(-.62,0),(-.62,.52),(-.55,.62),(.55,.50),(.60,.42),(.60,0)],-.17,.17,D,.012); p(-.18,.18,0,.07,-.63,.61,K,0,CZ_,'d'); p(-.175,.175,.30,.345,-.625,.605,B,.006)
    bok([(-.65,.42),(-.65,.60),(-.52,.72),(-.30,.72),(-.22,.66),(-.22,.50)],-.28,-.24,M,.0,JST); bok([(-.65,.42),(-.65,.60),(-.52,.72),(-.30,.72),(-.22,.66),(-.22,.50)],.24,.28,M,.0,JST); bok([(-.65,.42),(-.65,.60),(-.52,.72),(-.30,.72),(-.22,.66),(-.25,.65),(-.31,.69),(-.5,.69),(-.62,.58),(-.62,.42)],-.24,.24,K,0,BO)
    for s in (-1,1): rura([(s*.075,.585,-.60),(s*.075,.52,.56),(s*.075,.60,.64)],.013,4,M); rura([(s*.25,.60,-.3),(s*.25,.56,.58)],.016,4,M); [p(s*.21-.05,s*.21+.05,.5,.54,z-.02,z+.02,M,0) for z in (.0,.5)]
    p(-.26,.26,.545,.60,.60,.65,M,.01)
    for i,k in enumerate((CZ_,BO,GR,ZI)): kula(0,.645-.012*i,-.12+i*.215,.106,k,K,((0,-1,0),.5))
@m
def c_regal_kul(): # trzy skośne szyny z kulami
    for s in (-1,1): bok([(-.25,0),(-.25,.42),(.12,1.0),(.25,1.0),(.25,0),(.19,0),(.14,.08),(-.14,.08),(-.19,0)],s*.735-.015,s*.735+.015,D,.0)
    r=[CZ_,BO,GR,ZI,CS,CD]
    for j,(y,z) in enumerate(((.14,-.05),(.42,.02),(.70,.10))):
        for q in (-.07,.07): p(-.72,.72,y,y+.03,z+q-.012,z+q+.012,M,0)
        p(-.72,.72,y-.02,y+.07,z+.12,z+.14,D,0)
        for i in ((0,1,2,4),(0,1,3),(1,2,3,4))[j]: kula(-.56+i*.28,y+.112,z,.105,r[(i*2+j*3)%6],K,((0,-.5,.87),.35))
    p(-.72,.72,.08,.96,.235,.25,D,0)
@m
def c_regal_butow(): # przegródki jak w regale na klucze, w nich pary butów
    p(-.65,.65,0,.08,-.15,.19,K,0,CZ_,'d'); p(-.65,.65,1.64,1.70,-.19,.19,D,.012); p(-.63,.63,.08,1.64,.17,.19,D,0)
    X=[-.635+i*.2117*1.5 for i in range(5)]; [p(x-.013,x+.013,.08,1.64,-.18,.17,D,0) for x in X]; Y=[.08+i*.257 for i in range(7)]
    for y in Y[:-1]: p(-.63,.63,y,y+.024,-.175,.17,D,0)
    for j in range(6):
        for i in range(4):
            if (i*7+j*5)%6==0: continue
            k=(BO,GR,PI)[(i+j)%3]; c=(X[i]+X[i+1])/2; y=Y[j]+.024
            for s in (-1,1): x=c+s*.056; V=[(x-.036,y,-.14),(x+.036,y,-.14),(x+.036,y,.12),(x-.036,y,.12),(x-.03,y+.04,-.13),(x+.03,y+.04,-.13),(x+.03,y+.095,.02),(x-.03,y+.095,.02),(x+.03,y+.095,.12),(x-.03,y+.095,.12)]; dodaj(V,[[0,4,5,1],[4,7,6,5],[7,9,8,6],[0,3,9,7,4],[1,5,6,8,2]],K,None,40,k)
@m
def c_stol_punktow(): # pulpit zapisu wyników: skośny blat z arkuszem, lampka, dwa ołówki
    p(-.40,.40,.62,.72,-.18,.20,D,.01); ma=lambda v:(v[0],v[1]+.22*v[2],v[2]); p(-.45,.45,.76,.795,-.25,.25,D,.012,None,'',ma); p(-.43,.43,.795,.82,-.245,-.225,D,0,None,'d',ma); p(-.35,.05,.795,.80,-.16,.18,K,0,EM,'d',ma)
    for i in range(3): p(-.32,.02,.8,.802,-.1+i*.09,-.09+i*.09,K,0,GR,'d',ma)
    p(.12,.30,.795,.81,-.12,-.105,K,0,BO,'d',ma); nogi(.40,.21,.64,D,(.028,.016),.04)
    cyl(.36,.16,.05,.83,.85,M,CI); rura([(.36,.84,.16),(.36,.92,.17)],.008,4,M); obrot([(.07,.895),(.085,.90),(.07,.945),(0,.955)],.36,.13,8,K,ZI); obrot([(0,.90),(.075,.90)],.36,.13,8,S)
# ================= KUCHNIA: stal, emalia w kolorze kości słoniowej, zieleń =================
def garnek(x,y,z,r=.15,h=.2,k=JST,pokr=True):
    obrot([(r,0),(r,h),(r*1.05,h+.01),(r*.4,h+.035),(0,h+.035)] if pokr else [(r,0),(r,h),(r*.93,h),(r*.9,.03),(0,.03)],x,z,8,M,k,y=y)
    if pokr: p(x-.03,x+.03,y+h+.03,y+h+.055,z-.012,z+.012,K,0,CZ_,'d')
    for s in (-1,1): p(x+s*(r+.02)-.022,x+s*(r+.02)+.022,y+h*.72,y+h*.8,z-.045,z+.045,M,0,CI)
def kran(x,y,z,h=.28,l=.2): rura([(x,y,z),(x,y+h,z),(x,y+h+.05,z-l*.4),(x,y+h,z-l)],.014,5,M); p(x-.06,x+.06,y,y+.035,z-.02,z+.02,M,0)
def misa(x0,x1,z0,z1,y,g,mat=M,k=ST,b=.05): # wnętrze komory zlewu pod otworem blatu
    V=[(x,y,z) for x,z in ((x0,z0),(x1,z0),(x1,z1),(x0,z1))]+[(x,y-g,z) for x,z in ((x0+b,z0+b),(x1-b,z0+b),(x1-b,z1-b),(x0+b,z1-b))]; dodaj(V,[[i,i+4,(i+1)%4+4,(i+1)%4] for i in range(4)]+[[7,6,5,4]],mat,None,30,k)
    c=((x0+x1)/2,(z0+z1)/2); p(c[0]-.025,c[0]+.025,y-g,y-g+.006,c[1]-.025,c[1]+.025,K,0,CZ_,'d')
def ramka(x0,x1,z0,z1,otw,y0,y1,mat=M,k=None): # blat z prostokątnymi otworami
    X=sorted({x0,x1,*[u for o in otw for u in o[:2]]})
    za,zb=min(o[2] for o in otw),max(o[3] for o in otw); p(x0,x1,y0,y1,z0,za,mat,.0,k); p(x0,x1,y0,y1,zb,z1,mat,0,k)
    for a,b in zip(X,X[1:]):
        if not any(o[0]<=(a+b)/2<=o[1] for o in otw): p(a,b,y0,y1,za,zb,mat,0,k,'ft')
@m
def c_trzon(): # trzon kuchenny: płyta z czterema polami, piekarnik, reling; stoi w wyspie plecami do drugiego
    p(-.44,.44,.10,.86,-.40,.44,K,.012,EM); p(-.40,.40,0,.10,-.36,.40,K,0,CZ_,'d'); p(-.45,.45,.86,.90,-.42,.45,M,.01,ST)
    for x in (-.22,.22):
        for z in (-.19,.21): cyl(x,z,.165,.90,.915,M,CI); cyl(x,z,.10,.915,.92,K,CZ_)
    p(-.33,.33,.20,.66,-.425,-.40,K,.012,ZI,'t'); p(-.2,.2,.32,.5,-.43,-.424,K,0,CZ_,'t'); rura([(-.28,.61,-.46),(.28,.61,-.46)],.011,4,M); [p(s*.26-.012,s*.26+.012,.60,.62,-.46,-.42,M,0) for s in (-1,1)]
    p(-.43,.43,.70,.82,-.412,-.40,M,0,CI,'t')
    for i in range(5): toc=-.32+i*.16; cz(toc,.76,.026,-.44,-.41,K,CZ_ if i!=2 else CE)
    rura([(-.42,.875,-.45),(.42,.875,-.45)],.012,4,M); garnek(-.22,.92,.21,.15,.0+.03,CI,False) if 0 else None
@m
def c_okap(): # okap nad wyspą trzonów: ścięty kaptur, rynna, lampy, kanał do stropu
    P=lambda a,b,y:[(-a,y,-b),(a,y,-b),(a,y,b),(-a,y,b)]; V=P(2,1.1,0)+P(2,1.1,.16)+P(1.1,.45,.78)+P(1.1,.45,.80)+P(1.93,1.03,0)+P(1.05,.40,.70)
    q=lambda a,b:[[a+i,b+i,b+(i+1)%4,a+(i+1)%4] for i in range(4)]; dodaj(V,q(0,4)+q(4,8)+q(8,12)+[[15,14,13,12]],M,None,20,JST); dodaj(V,[[f[0],f[3],f[2],f[1]] for f in q(16,20)]+[[20,21,22,23]]+[[f[0],f[3],f[2],f[1]] for f in q(0,16)],M,None,20,ST)
    p(-.45,.45,.78,1.3,-.32,.32,M,.015,JST,'d'); p(-.48,.48,.80,.84,-.35,.35,M,0,ST); p(-2,2,.14,.17,-1.11,-1.09,M,0,ST); p(-2,2,.14,.17,1.09,1.11,M,0,ST)
    for x in (-1.1,0,1.1): p(x-.4,x+.4,.10,.13,-.08,.08,S,0); [p(x+s*.3-.01,x+s*.3+.01,.13,.5,-.01,.01,M,0,CI) for s in (-1,1)]
@m
def c_kociol(): # kocioł warzelny: walec w płaszczu na trzech nogach, uchylna pokrywa z przeciwwagą, zawór spustowy
    for a in (0,2.1,4.2): p(cos(a-pi/2)*.3-.03,cos(a-pi/2)*.3+.03,0,.3,sin(a-pi/2)*.3+.03-.03,sin(a-pi/2)*.3+.06,M,0,CI,'g')
    obrot([(0,.18),(.30,.20),(.40,.30),(.40,.84),(.42,.85),(.42,.90),(.36,.90)],0,.02,8,K,EM); obrot([(.41,.55),(.41,.60)],0,.02,8,K,ZI)
    ma=rot(.905,.42,.0); obrot([(.41,.90),(.39,.94),(.12,1.0),(0,1.005)],0,.02,8,M,JST); p(-.05,.05,1.0,1.03,-.015,.015,K,0,CZ_,'d'); rura([(-.16,.955,-.27),(-.16,1.0,-.33),(.16,1.0,-.33),(.16,.955,-.27)],.012,4,M)
    p(-.14,.14,.80,1.0,.40,.45,M,.01,CI); rura([(0,.93,.42),(0,1.13,.38),(0,1.10,.2)],.016,4,M); kulka(0,1.08,.36,.06,CI,8,M)
    rura([(0,.34,-.34),(0,.34,-.45)],.03,5,M); rura([(0,.35,-.43),(0,.24,-.44)],.022,5,M); p(-.05,.05,.375,.39,-.43,-.40,K,0,CE)
    rura([(.36,.45,.1),(.44,.45,.1),(.44,.02,.1)],.018,4,M,ST); cz(.26,.72,.035,-.38,-.29,K,EM); p(-.45,-.40,.66,.80,-.06,.10,M,.006,CI)
@m
def c_stol_metal():
    p(-.8,.8,.86,.90,-.35,.35,M,.01,JST); p(-.74,.74,.80,.86,-.29,.29,M,0,ST,'g'); noga4(.74,.29,.82,.04,M,JST); p(-.74,.74,.22,.245,-.29,.29,M,0,ST)
    garnek(-.45,.245,.02,.14,.17); garnek(-.08,.245,-.02,.12,.13); p(.25,.65,.245,.34,-.2,.2,K,.01,EM); p(.28,.62,.3,.345,-.17,.17,K,0,CS,'d') ; p(.15,.6,.90,.925,-.15,.12,D,.006)
@m
def c_stol_roboczy(): # prosty stół warsztatowy, dębowy blat na stalowych nogach
    p(-.8,.8,.84,.88,-.35,.35,D,.01); noga4(.74,.30,.85,.045,M,CI); p(-.76,.76,.76,.84,-.32,-.29,M,0,CI); p(-.76,.76,.76,.84,.29,.32,M,0,CI); p(-.74,.74,.18,.205,-.29,.29,D,0); szuf(-.35,.35,(.72,.84),-.325,D)
@m
def c_zlew_kuchenny(): # dwie komory, fartuch przyścienny, bateria
    ramka(-.8,.8,-.35,.31,((-.70,-.05,-.27,.21),(.05,.70,-.27,.21)),.84,.88,M,JST); misa(-.70,-.05,-.27,.21,.88,.32); misa(.05,.70,-.27,.21,.88,.32); p(-.8,.8,.84,1.25,.31,.35,M,.008,JST)
    for a in (-.72,.03): p(a,a+.69,.54,.85,-.29,.24,M,0,ST,'g')
    noga4(.75,.29,.85,.04,M,JST); p(-.74,.74,.2,.22,-.27,.29,M,0,ST); rura([(0,1.02,.31),(0,1.02,.26),(0,1.12,.24),(0,1.16,.12),(0,1.10,.0)],.014,5,M); [cz(s*.09,1.02,.028,.27,.31,K,k) for s,k in ((-1,CE),(1,GR))]; rura([(-.38,.54,.02),(-.38,.36,.02),(.38,.36,.02),(.38,.54,.02)],.022,4,K,CS); rura([(0,.36,.02),(0,.32,.3)],.022,4,K,CS)
    toczka(.45,.245-.025,-.0,[(.11,0),(.14,.25)],ZI,8)
@m
def c_regal_metal(): # ażurowy regał ze stali, garnki i skrzynki
    for sx in (-1,1):
        for sz in (-1,1): p(sx*.58-.018,sx*.58+.018,0,1.9,sz*.21-.018,sz*.21+.018,M,0,JST)
    for y in (.15,.70,1.25,1.78): p(-.6,.6,y,y+.03,-.22,.22,M,0,ST)
    for s in (-1,1): rura([(s*.58,.2,.215),(-s*.58,1.75,.215)],.007,4,M,ST)
    garnek(-.38,.18,0,.17,.24); garnek(.02,.18,0,.14,.19); p(.24,.55,.18,.42,-.17,.17,D,0); garnek(-.40,.73,0,.13,.15); garnek(-.08,.73,0,.15,.22); 
    for i in range(4): toczka(.33,.73+i*.05,0,[(.10,0),(.16,.06)],EM,8)
    p(-.54,-.16,1.28,1.52,-.18,.18,D,0); p(-.10,.20,1.28,1.46,-.16,.16,K,0,EM); garnek(.38,1.28,0,.13,.26)
@m
def c_wydawka(): # lada wydawcza: szafka grzewcza, blat i półka z lampami grzejnymi, talerze
    p(-.88,.88,.08,.86,-.30,.32,K,.01,EM); p(-.84,.84,0,.09,-.26,.28,K,0,CZ_,'d'); p(-.9,.9,.86,.90,-.35,.35,M,.01,JST); drzw(-.88,.88,.12,.82,-.304,4,M,ST); p(-.88,.88,.12,.82,.32,.325,M,0,ST,'f')
    for s in (-1,1): p(s*.85-.02,s*.85+.02,.90,1.46,.10,.14,M,0,JST)
    p(-.9,.9,1.46,1.50,-.18,.28,M,.01,JST); p(-.86,.86,1.41,1.46,-.12,.24,M,0,ST,'g')
    for x in (-.5,0,.5): p(x-.16,x+.16,1.395,1.41,-.03,.12,S,0)
    for x,n in ((-.62,5),(-.3,3)):
        toczka(x,.90,.06,[(.08,0),(.13,.03+n*.012),(.125,.035+n*.012)],EM,8)
    toczka(.3,.90,-.02,[(.09,0),(.15,.02),(.13,.02)],EM,8); toczka(.3,.92,-.02,[(.14,0),(.12,.07),(.05,.12)],JST,8,M); kulka(.3,1.05,-.02,.02,CZ_)
@m
def c_zmywarka(): # kapturowa: podnoszony kaptur na dwóch prętach, pałąk z przodu
    noga4(.32,.32,.34,.05,M,CI); p(-.36,.36,.30,.82,-.36,.36,M,.012,JST); p(-.375,.375,.82,.86,-.375,.375,M,0,ST); p(-.335,.335,.88,1.36,-.335,.335,M,.03,JST); p(-.30,.30,1.36,1.42,-.30,.30,M,.02,ST)
    rura([(-.36,1.38,.34),(-.36,1.0,-.30),(-.36,.96,-.37),(.36,.96,-.37),(.36,1.0,-.30),(.36,1.38,.34)],.014,5,M); [p(s*.30-.015,s*.30+.015,.86,1.58,.335,.375,M,0,CI) for s in (-1,1)]; p(-.32,.32,1.52,1.6,.32,.375,M,0,CI)
    p(-.30,.30,.62,.76,-.372,-.358,K,0,CI,'t'); [cz(x,.69,.022,-.385,-.37,K,k) for x,k in ((-.2,ZI),(-.1,CE),(.18,EM))]
@m
def c_wozek_kelnerski():
    for y in (.22,.56,.86): p(-.40,.40,y,y+.03,-.235,.235,D,.008)
    for sx in (-1,1):
        rura([(sx*.41,.08,-.22),(sx*.41,.89,-.22),(sx*.43,.94,-.18),(sx*.43,.94,.18),(sx*.41,.89,.22),(sx*.41,.08,.22)],.013,4,M)
        for z in (-.22,.22): cx(.045,z,.045,sx*.41-.014,sx*.41+.014,K,CZ_)
    toczka(-.2,.89,.02,[(.11,0),(.17,.018),(.15,.018)],EM,8); toczka(-.2,.905,.02,[(.14,0),(.12,.03)],JST,8,M); butelka(.2,.59,.08,ZI,.25); butelka(.1,.59,-.02,BO,.25); [toczka(-.25+i*.1,.59,-.05,[(.026,0),(.034,.1)],KO,5) for i in range(3)]; toczka(-.1,.25,0,[(.09,0),(.13,.07)],EM,8)
@m
def c_regal_win(): # skośna krata na butelki, orzech
    p(-.6,.6,0,.07,-.17,.21,K,0,CZ_,'d'); 
    for s in (-1,1): p(s*.585-.015,s*.585+.015,.07,1.86,-.20,.21,D,0)
    p(-.6,.6,1.85,1.90,-.21,.21,D,.01); p(-.57,.57,.07,1.85,.19,.21,D,0); p(-.57,.57,.07,.10,-.2,.19,D,0); r=np.random.default_rng(5)
    H=[.10+i*.2917 for i in range(7)]
    for y in H[1:-1]: p(-.57,.57,y-.01,y+.012,-.19,.19,D,0)
    for i in range(1,5): x=-.57+i*.228; p(x-.009,x+.009,.10,1.85,-.185,.19,D,0,None,'dgt')
    for y in H[:-1]:
        for i in range(5):
            x=-.57+(i+.5)*.228; k=[ZI,ZI,BO,18,CZ_]
            for dx in ((-.055,.055) if r.random()<.25 else (0,) if r.random()<.75 else ()): # dno/szyjka ku przodowi
                q=int(r.choice(k)); n=5; pr=[(.014,-.17),(.014,-.10),(.044,-.02)]; V=[(x+dx+cos(2*pi*a/n)*R,y+.056+sin(2*pi*a/n)*R,z) for R,z in pr for a in range(n)]
                dodaj(V,[[j*n+a,j*n+(a+1)%n,(j+1)*n+(a+1)%n,(j+1)*n+a] for j in range(2) for a in range(n)]+[[a for a in range(n)][::-1]],K,None,60,q)
@m
def c_beczka(): # stojąca beczka dębowa ze stalowymi obręczami
    obrot([(0,.03),(.235,.03),(.235,0),(.255,0),(.295,.24),(.31,.475),(.295,.71),(.255,.95),(.235,.95),(.235,.92),(0,.92)],0,0,8,D)
    for y,a,b in ((.05,.265,.274),(.27,.303,.308),(.63,.308,.303),(.85,.274,.265)): obrot([(a,y),(b,y+.05)],0,0,8,M,CI)
    cyl(.1,0,.03,.92,.935,K,CD)
def _naczynia(Y,z,w=.5):
    for i in range(3): toczka(-w+.1+i*.27,Y[0],z,[(.09,0),(.125,.10+.05*(i%2)),(.12,.10+.05*(i%2))],EM,8)
    for i in range(5): toczka(-w+.03+i*.13,Y[1],z-.05,[(.026,0),(.044,.08)],EM,5)
    for i in range(7): toczka(-w+.02+i*.155,Y[2],z,[(.028,0),(.034,.13)],KO,5)
@m
def c_regal_naczyn(): # kredens na zastawę: otwarte półki, na dole drzwiczki
    Y,h=regal(1.2,.45,1.9,4); drzw(-.57,.57,.1,.52,-.215,2); _naczynia(Y[1:],0); p(.2,.5,Y[2],Y[2]+.2,-.13,.13,K,.01,GR); 
@m
def c_piec_cukierniczy(): # trzy komory jedna nad drugą, zielone drzwi z uchwytami, termometry
    p(-.475,.475,.22,1.62,-.38,.425,K,.015,EM); noga4(.42,.36,.24,.06,M,CI); p(-.46,.46,1.62,1.66,-.36,.41,M,0,ST); cyl(.2,.2,.08,1.66,1.70,M,ST)
    for i in range(3):
        y=.28+i*.44; p(-.40,.24,y,y+.36,-.405,-.38,K,.01,ZI,'t'); p(-.24,.08,y+.1,y+.22,-.411,-.404,K,0,CZ_,'t'); rura([(-.33,y+.31,-.445),(.17,y+.31,-.445)],.012,4,M); [p(x-.01,x+.01,y+.3,y+.32,-.445,-.4,M,0) for x in (-.3,.14)]
        cz(.355,y+.26,.05,-.40,-.37,K,JST); cz(.355,y+.1,.026,-.415,-.37,K,CZ_); p(.351,.359,y+.255,y+.3,-.404,-.4,K,0,CE)
@m
def c_mikser(): # planetarny: stopa, kolumna, głowica, dzieża na wsporniku
    p(-.23,.23,0,.07,-.30,.30,M,.015,CI); bok([(.02,.05),(.10,.72),(-.28,.80),(-.28,1.02),(-.18,1.12),(.18,1.12),(.30,1.0),(.30,.05)],-.12,.12,K,.02,EM); obrot([(0,.20),(.12,.22),(.20,.36),(.21,.58),(.225,.59),(.19,.59),(.17,.4),(0,.36)],0,-.13,8,M,JST); 
    p(-.24,.24,.50,.54,-.12,.10,M,.0,CI); cyl(0,-.13,.045,.66,.80,M); rura([(0,.70,-.13),(.09,.55,-.13),(.05,.42,-.13),(-.05,.42,-.13),(-.09,.55,-.13),(0,.70,-.13)],.012,4,M); cx(.92,-.04,.045,.12,.15,K,CZ_); p(-.13,.13,.9,.94,-.285,.0,K,0,ZI); rura([(-.12,.6,.12),(-.2,.6,.12),(-.2,.72,.10)],.012,4,M); kulka(-.2,.73,.10,.024,CZ_)
@m
def c_worki(): # dwa pełne worki i jeden położony na nich
    J=[PI,OL-0,PI]; T=lambda x,z,y,a,s,k:(poducha(-.20*s,.20*s,0,.5*s if a==0 else .22,-.17,.17,K,.09,0,4,lambda v:(x+v[0]*(1+.12*sin(v[1]*6)),y+v[1],z+v[2]*(1+.15*sin(v[1]*6))),k))
    pod(-.42,-.02,0,.46,-.12,.24,k=PI,r=.10); pod(.03,.42,0,.42,-.06,.28,k=KO,r=.10); toczka(-.22,.44,.06,[(.10,0),(.03,.05),(.055,.14)],PI,6); toczka(.23,.40,.11,[(.10,0),(.03,.05),(.055,.12)],KO,6)
    pod(-.28,.36,0,.21,-.35,-.08,k=PI,r=.09); p(-.225,-.215,.26,.36,-.125,-.115,K,0,CD) if 0 else None
    toczka(0,0,0,[(.03,0),(.028,.02)],CD,5) if 0 else None
@m
def c_kuchenka():
    p(-.29,.29,.08,.86,-.27,.29,K,.012,EM); p(-.27,.27,0,.09,-.24,.27,K,0,CZ_,'d'); p(-.30,.30,.86,.89,-.29,.30,M,.006,ST); p(-.22,.22,.18,.62,-.29,-.27,K,.01,EM,'t'); p(-.15,.15,.28,.48,-.296,-.289,K,0,CZ_,'t'); rura([(-.19,.58,-.32),(.19,.58,-.32)],.009,4,M); [p(s*.17-.008,s*.17+.008,.57,.59,-.32,-.29,M,0) for s in (-1,1)]
    p(-.285,.285,.70,.82,-.279,-.27,K,0,ZI,'t'); [cz(-.2+i*.1,.76,.02,-.30,-.275,K,EM) for i in range(5)]
    for x in (-.14,.14):
        for z in (-.13,.14): cyl(x,z,.085,.89,.90,M,CI)
@m
def c_waga(): # waga magazynowa z platformą i tarczą na kolumnie
    p(-.30,.30,.05,.13,-.375,.22,M,.012,CI); p(-.27,.27,.13,.145,-.35,.19,M,0,ST); [p(sx*.24-.04,sx*.24+.04,0,.06,z-.04,z+.04,K,0,CZ_) for sx in (-1,1) for z in (-.31,.16)]
    p(-.06,.06,.05,.80,.24,.34,K,.012,ZI); p(-.12,.12,.0,.08,.18,.375,M,.01,CI); cz(0,.95,.20,.23,.36,K,ZI); cz(0,.95,.17,.222,.235,K,EM); p(-.006,.006,.95,1.09,.214,.222,K,0,CE); [p(cos(a)*.14-.01,cos(a)*.14+.01,.95+sin(a)*.14-.01,.95+sin(a)*.14+.01,.217,.222,K,0,CZ_) for a in np.arange(-.5,3.8,.6)]
@m
def c_chlodnia(): # komora chłodnicza: grube ściany z płyt, drzwi z zawiasami pasowymi i dźwignią, agregat na dachu
    p(-1.15,1.15,.0,2.05,-1.06,1.15,K,.02,EM,'d'); p(-1.15,1.15,0,.1,-1.075,-1.05,K,0,CS); [p(x-.008,x+.008,.1,2.03,-1.066,-1.058,K,0,SZ) for x in (-.62,.62)]; [p(s*1.15-.006,s*1.15+.006,.1,2.03,z-.008,z+.008,K,0,SZ) for s in (-1,1) for z in (-.35,.4)]
    p(-.52,.52,.08,1.94,-1.09,-1.05,M,.01,ST); p(-.45,.45,.12,1.87,-1.135,-1.08,K,.02,EM,'t'); [p(-.56,-.05,y-.03,y+.03,-1.15,-1.125,M,0,CI) for y in (.45,1.0,1.55)]; p(.30,.40,.94,1.16,-1.145,-1.13,M,0,CI); rura([(.35,1.05,-1.14),(.35,1.05,-1.19),(.18,1.05,-1.2)],.016,4,M)
    cz(.84,1.5,.09,-1.08,-1.05,K,JST); p(.836,.844,1.5,1.57,-1.087,-1.08,K,0,CE); p(-.6,.6,2.05,2.34,.0,.8,M,.015,ST); p(-.5,.5,2.09,2.30,-.012,.0,K,0,CZ_,'t'); [p(-.5,.5,2.10+i*.05,2.12+i*.05,-.02,-.01,M,0,JST) for i in range(4)]
@m
def c_winda_kuchenna(): # szyb małej windy: gilotynowe drzwiczki na wysokości blatu, przyciski, kratka u góry
    p(-.75,.75,0,3.3,-.46,.525,K,.0,KO,'d'); p(-.55,.55,.72,1.95,-.51,-.45,M,.012,ST); p(-.45,.45,.84,1.33,-.525,-.505,M,.006,JST,'t'); p(-.45,.45,1.35,1.84,-.525,-.505,M,.006,JST,'t'); p(-.45,.45,1.325,1.355,-.52,-.5,K,0,CZ_)
    for y in (1.25,1.43): rura([(-.15,y,-.53),(-.15,y,-.555),(.15,y,-.555),(.15,y,-.53)],.01,4,M)
    p(-.62,.62,.68,.72,-.525,-.45,M,.006,JST); p(.60,.71,1.2,1.5,-.475,-.455,M,0,CI,'t'); [cz(.655,1.27+i*.08,.02,-.488,-.47,K,(EM,EM,CE)[i]) for i in range(3)]; p(-.55,.55,2.45,2.85,-.475,-.455,M,0,CI,'t'); [p(-.52,.52,2.49+i*.065,2.52+i*.065,-.485,-.47,M,0,ST) for i in range(5)]; p(-.75,.75,0,.1,-.475,-.45,K,0,CS,'t')
# ================= STOŁY: restauracja, sala balowa, narady, gry =================
def talerz(x,y,z,r=.125,k=EM): toczka(x,y,z,[(r*.6,0),(r,.016)],k,8)
def kielich(x,y,z,k=KO): toczka(x,y,z,[(.03,0),(.006,.015),(.031,.09),(.028,.16)],k,5)
def nakrycie(x,z,a,y): # talerz, sztućce, złożona serwetka, kieliszek
    f=roty(x,z,a); q=f((0,0,0)); talerz(q[0],y,q[2]); q=f((.13,0,.17)); kielich(q[0],y,q[2])
    for s,l in ((-1,.09),(1,.1)): p(s*.155-.007,s*.155+.007,y,y+.004,-l,l,M,0,JST,'d',f)
    V=[f(v) for v in ((-.05,y+.013,-.035),(.05,y+.013,-.035),(.05,y+.013,.035),(-.05,y+.013,.035),(0,y+.10,0))]; dodaj(V,[[0,4,1],[1,4,2],[2,4,3],[3,4,0]],K,None,20,BO)
def obrus(a,b,y,dl=.24,k=EM,r=.0,n=None): # obrus z rogami opadającymi w fałdach
    if n: # okrągły
        P=[(cos(2*pi*i/n)*a,sin(2*pi*i/n)*a) for i in range(n)]; R=[1.0+(.10 if i%2 else .0) for i in range(n)]
        V=[(x,y,z) for x,z in P]+[(x*q,y-dl,z*q) for (x,z),q in zip(P,R)]; m_=n
    else:
        P=[(-a,-b),(0,-b),(a,-b),(a,0),(a,b),(0,b),(-a,b),(-a,0)]; m_=8; V=[(x,y,z) for x,z in P]+[(x+(np.sign(x)*(.055 if i%2==0 else .012)),y-dl-(.07 if i%2==0 else 0),z+(np.sign(z)*(.055 if i%2==0 else .012))) for i,(x,z) in enumerate(P)]
    F=[list(range(m_))[::-1]]+[t for i in range(m_) for j in ((i+1)%m_,) for t in ([i,j,m_+j],[i,m_+j,m_+i])]; dodaj(V,F,K,None,30,k); dodaj([(v[0]*.975,v[1]-.004,v[2]*.975) for v in V],[f[::-1] for f in F],K,None,30,k)
def noga_srodek(h,r=.24,mat=D): # jedna kolumna na czterech łapach
    for i in range(4): a=pi/4+i*pi/2; bok([(.03,.06),(.03,.17),(r,.04),(r,0),(r-.06,0)],-.022,.022,mat,0); _obr(a)
    obrot([(.05,.05),(.032,.3),(.032,h-.12),(.07,h)],0,0,8,mat)
def _obr(a): P,*q=baza.CZ[-1]; f=roty(0,0,a); baza.CZ[-1]=(np.array([f(v) for v in P]),*q)
def lampka_stol(x,y,z,h=.12): toczka(x,y,z,[(.045,0),(.045,.012),(.012,.02),(.012,h*.5)],JST,6,M); toczka(x,y+h*.4,z,[(.05,0),(.03,h*.6)],None,6,S)
def wazon(x,y,z): toczka(x,y,z,[(.022,0),(.032,.03),(.014,.075)],GR,6); [rura([(x,y+.06,z),(x+dx,y+.12,z+dz)],.004,4,'lisc',15) for dx,dz in ((.015,.01),(-.02,.0))]; kulka(x+.018,y+.125,z+.012,.016,BO,5); kulka(x-.022,y+.125,z,.015,CE,5)
@m
def c_stol4(): blat8(.45,.45,.715,.75,D,.09); noga_srodek(.72,.30); blat8(.40,.40,.685,.715,B,.09)
@m
def c_stol_nakryty():
    p(-.37,.37,.69,.712,-.37,.37,D,0); noga_srodek(.69,.30); obrus(.40,.40,.72,.20)
    for i in range(4): a=i*pi/2; nakrycie(sin(a)*.27,-cos(a)*.27,a,.721)
    lampka_stol(.0,.721,.0,.13)
@m
def c_stol2():
    p(-.275,.275,.69,.712,-.275,.275,D,0); noga_srodek(.69,.25); obrus(.30,.30,.72,.18); nakrycie(0,-.18,0,.721); nakrycie(0,.18,pi,.721); wazon(.22,.721,0)
@m
def c_stol_okragly():
    obrot([(.68,.70),(.68,.718),(0,.718)],0,0,8,D) if 0 else None; noga_srodek(.70,.42); obrus(.72,.72,.72,.27,EM,0,16)
    for i in range(6): a=i*pi/3; nakrycie(sin(a)*.50,-cos(a)*.50,a,.721)
    toczka(0,.721,0,[(.10,0),(.10,.012)],JST,8,M); lampka_stol(0,.733,0,.13)
@m
def c_stol_jadalny(): # długi stół z półmiskami i zastawą
    blat8(1.1,.5,.69,.725,D,.10); p(-.92,.92,.62,.69,-.36,.36,D,0,None,'g')
    for s in (-1,1): bok([(-.34,0),(-.26,0),(-.16,.62),(.16,.62),(.26,0),(.34,0),(.22,.64),(-.22,.64)],s*.78-.025,s*.78+.025,D,0)
    p(-.76,.76,.24,.29,-.02,.02,D,0); p(-1.1,1.1,.726,.729,-.15,.15,K,0,BO,'d')
    for x in (-.7,0,.7): nakrycie(x,-.32,0,.726); nakrycie(x,.32,pi,.726)
    toczka(-.35,.729,0,[(.09,0),(.15,.05),(.14,.05)],EM,8); toczka(.35,.729,0,[(.06,0),(.10,.10),(.05,.15)],GR,8); lampka_stol(0,.729,0,.12)
@m
def c_stol_karciany(): # zielone sukno w ramie, mała popielniczka na blacie, rozdane karty
    blat8(.45,.45,.70,.745,D,.09); blat8(.37,.37,.745,.748,O,.075); p(-.34,.34,.63,.70,-.34,.34,D,0,None,'g'); nogi(.40,.40,.70,D,(.034,.018),.05)
    for i in range(4):
        f=roty(0,0,i*pi/2)
        for q in range(3): p(-.045+q*.03,.0+q*.03,.748+q*.001,.7505+q*.001,-.31,-.24,K,0,EM,'d',lambda v,f=f,q=q:f(roty(0,0,(q-1)*.12)(v)))
    p(-.10,-.05,.748,.765,-.03,.04,K,0,BO,'d'); p(.0,.05,.748,.758,-.03,.04,K,0,EM,'d'); toczka(.17,.748,.10,[(.045,0),(.05,.02),(.035,.01)],CS,6)
def pion_sz(x,y,z,h,k): toczka(x,y,z,[(.017,0),(.007,h*.5),(.013,h*.85)],k,5)
@m
def c_stol_szachowy():
    blat8(.35,.35,.70,.735,D,.06); noga_srodek(.70,.25); s=.055; p(-.235,.235,.735,.739,-.235,.235,K,0,CD,'d')
    V=[];F=[]
    for i in range(8):
        for j in range(8):
            if (i+j)%2==0: a=len(V); x,z=(i-4)*s,(j-4)*s; V+=[(x,.7405,z),(x+s,.7405,z),(x+s,.7405,z+s),(x,.7405,z+s)]; F.append([a+3,a+2,a+1,a])
    dodaj(V,F,K,None,20,EM)
    for j,k,q in ((0,CZ_,0),(7,EM,0)):
        for i in (0,2,3,4,6,7): pion_sz((i-3.5)*s,.74,(j-3.5)*s,(.06,0,.075,.085,.095,0,.075,.06)[i],k)
    for i,j,k in ((0,1,CZ_),(1,1,CZ_),(3,3,CZ_),(5,1,CZ_),(6,2,CZ_),(1,6,EM),(2,5,EM),(4,4,EM),(6,6,EM),(7,6,EM)): pion_sz((i-3.5)*s,.74,(j-3.5)*s,.045,k)
@m
def c_stol_narad(): # łódkowaty blat, trzy cokoły, bordowa listwa pośrodku, mapniki i karafka
    P=[(-1.8,-.42),(-1.62,-.5),(-.6,-.6),(.6,-.6),(1.62,-.5),(1.8,-.42)]; P=P+[(-x,-z) for x,z in P]; wyciag(P,.705,.745,D,.012,1,True,True); p(-1.35,1.35,.745,.7475,-.09,.09,B,0,None,'d')
    for x in (-1.15,0,1.15): bok([(-.32,0),(.32,0),(.32,.05),(.20,.09),(.24,.71),(-.24,.71),(-.20,.09),(-.32,.05)],x-.05,x+.05,D,0)
    p(-1.12,1.12,.20,.27,-.03,.03,D,0)
    for x in (-1.3,-.43,.43,1.3):
        for s in (-1,1): p(x-.11,x+.11,.745,.752,s*.36-.15,s*.36+.15,K,0,(EM,ZI)[int(x*10+s)%2],'d')
@m
def c_stol_wysoki():
    obrot([(0,1.06),(.29,1.06),(.32,1.075),(.32,1.10),(0,1.10)],0,0,8,D); obrot([(.24,0),(.24,.02),(.05,.05),(.028,.10),(.028,1.0),(.10,1.06)],0,0,8,M); obrot([(.15,.30),(.17,.30),(.17,.32),(.15,.32)],0,0,8,M,ST); [rura([(cos(a)*.02,.31,sin(a)*.02),(cos(a)*.16,.31,sin(a)*.16)],.009,4,M,ST) for a in (.4,2.5,4.6)]
@m
def c_stoliczek(): blat8(.25,.25,.465,.50,D,.07); p(-.16,.16,.20,.215,-.16,.16,D,0); nogi(.23,.23,.47,D,(.022,.012),.07)
@m
def c_stolik_dz(): blat8(.45,.45,.47,.50,K,.10,0,0,EM); nogi(.40,.40,.48,D,(.032,.02),.05); [p(x-.02,x+.02,.50,.54,z-.02,z+.02,K,0,k,'d') for x,z,k in ((.1,.05,BO),(.16,.05,GR),(-.2,-.1,ZI))]; p(.11,.15,.5,.535,.12,.16,K,0,CD,'d'); p(-.3,-.08,.5,.503,.1,.27,K,0,KO,'d')
@m
def c_krzeselko():
    nogi(.14,.15,.30,D,(.019,.012),.02); poducha(-.15,.15,.285,.325,-.15,.15,D,.03,0); [rura([(s*.11,.31,.12),(s*.12,.55,.16)],[.014,.011],4,D) for s in (-1,1)]; p(-.15,.15,.44,.58,.135,.158,K,.02,BO,'',lambda v:(v[0],v[1],v[2]+.1*(v[1]-.45)))
@m
def c_stol_plast(): # blat z ceratą, farby, słoje z pędzlami, kartki
    p(-1,1,.70,.735,-.5,.5,K,.01,PI); nogi(.93,.43,.71,D,(.036,.022),.03); p(-.88,.88,.63,.70,-.39,.39,D,0,None,'g')
    for x,z,a,k in ((-.62,-.24,.1,EM),(-.55,.25,-.15,KO),(.1,-.27,-.05,EM),(.65,.22,.12,EM),(.05,.26,.2,KO)): f=roty(x,z,a); p(-.15,.15,.735,.739,-.105,.105,K,0,k,'d',f); p(-.07,.06,.739,.741,-.05,.04,K,0,(BO,ZI,GR,OL,BO)[int((x+1)*7)%5],'d',f)
    for x,z in ((-.2,0),(.42,.02)):
        toczka(x,.735,z,[(.035,0),(.04,.10)],KO,6)
        for i in range(3): a=i*2.1+x; rura([(x,.76,z),(x+cos(a)*.05,.90,z+sin(a)*.05)],.005,4,D)
    p(.55,.80,.735,.755,-.33,-.17,M,0,CI,'d'); [p(.575+i*.055,.61+i*.055,.755,.76,-.31,-.19,K,0,k,'d') for i,k in enumerate((BO,GR,ZI,EM))]
@m
def c_ping_pong():
    for s in (-1,1): p(min(s*.005,s*1.37),max(s*.005,s*1.37),.735,.76,-.7625,.7625,K,0,ZI); p(s*.69-.62,s*.69+.62,.68,.735,-.68,.68,M,0,CI,'g'); [p(s*x-.02,s*x+.02,0,.70,z-.02,z+.02,M,0,CI) for x in (.35,1.15) for z in (-.6,.6)]; p(min(s*.35,s*1.15),max(s*.35,s*1.15),.2,.23,-.61,-.58,M,0,CI); p(s*.35-.015,s*.35+.015,.2,.23,-.6,.6,M,0,CI)
    for z in (-.752,.752,0): p(-1.37,1.37,.76,.762,z-.009,z+.009,K,0,EM,'d')
    for s in (-1,1): p(s*1.36-.009,s*1.36+.009,.76,.762,-.76,.76,K,0,EM,'d'); p(-.012,.012,.70,.92,s*.74-.012,s*.74+.012,M,0,CI)
    p(-.004,.004,.77,.90,-.73,.73,K,0,CS); p(-.007,.007,.895,.92,-.73,.73,K,0,EM)
    for x,z,a,k in ((.95,.3,.5,BO),(-.8,-.25,2.2,BO)): f=roty(x,z,a); P=[f((cos(q*pi/4)*.08,0,sin(q*pi/4)*.08)) for q in range(8)]; wyciag([(v[0],v[2]) for v in P],.762,.775,K,0,1,True,False,k); p(-.015,.015,.762,.78,.07,.17,D,0,None,'d',f)
    kulka(.7,.78,.1,.02,EM)
# ================= BUFET, POMOCNIK, KOMODA, SZAFKI SALI =================
@m
def c_bufet(): # szwedzki stół: żłobkowany bok dookoła, obrus z blatu, osłona ze szkła, podgrzewacze i patera
    n=9
    for s in (-1,1): f=(lambda v:v) if s<0 else roty(0,0,pi); wyciag([f((-.86+1.72*(i+q)/12,0,-.38+g))[::2] for i in range(12) for q,g in ((.02,.0),(.62,.0),(.72,.026),(.92,.026))]+[f((.86,0,0))[::2],f((-.86,0,0))[::2]],.08,.83,D,0)
    p(-.84,.84,0,.08,-.33,.33,K,0,CZ_,'d'); p(-.95,.95,.83,.88,-.45,.45,B,.014)
    for x in (-.60,-.10): p(x-.21,x+.21,.88,.95,-.15,.15,M,0,ST,'d'); bok([(-.15,.95),(-.13,1.02),(-.06,1.06),(.06,1.06),(.13,1.02),(.15,.95)],x-.2,x+.2,M,0,JST); p(x-.05,x+.05,1.075,1.09,-.012,.012,K,0,CZ_); [p(x+q*.04-.006,x+q*.04+.006,1.05,1.08,-.01,.01,K,0,CZ_) for q in (-1,1)]
    toczka(.52,.88,0,[(.09,0),(.02,.02),(.02,.10),(.21,.115),(.21,.13)],JST,8,M); toczka(.52,1.01,0,[(.02,0),(.02,.11),(.13,.12),(.13,.135)],JST,8,M)
    for i in range(6): a=i*pi/3; kulka(.52+cos(a)*.15,1.05,sin(a)*.15,.036,(BO,OL,CE)[i%3],5)
    for i in range(3): a=i*2.1; kulka(.52+cos(a)*.07,1.18,sin(a)*.07,.034,(OL,BO,BO)[i],5)
    for s in (-1,1): 
        for x in (-.92,.92): rura([(x,.88,s*.40),(x,1.34,s*.24)],.011,4,M)
        p(-.93,.93,1.20,1.206,s*.29-.09,s*.29+.09,'szklo',0,None,'',lambda v,s=s:(v[0],v[1]+.05-(v[2]*s-.29)*1.6,v[2]))
    p(-.93,.93,1.335,1.35,-.25,.25,D,0) if 0 else None; [rura([(-.92,1.34,s*.24),(.92,1.34,s*.24)],.011,4,M) for s in (-1,1)]
    [toczka(.84,.88,z,[(.07,0),(.11,.05),(.10,.05)],EM,8) for z in (-.28,.28)]
@m
def c_pomocnik(): # szafka kelnerska: sztućce, talerze, serwety
    p(-.58,.58,.14,.82,-.20,.235,D,.008); blat8(.6,.25,.82,.855,D,.05); p(-.58,.58,.79,.82,-.225,-.2,B,0,None,'t'); szuf(-.58,-.0,(.60,.78),-.204,D); szuf(.0,.58,(.60,.78),-.204,D); drzw(-.58,.58,.16,.59,-.204,2); nogi(.52,.20,.15,D,(.026,.015),.03)
    for i in range(3): talerz(-.38,.855+i*.02,.0,.12)
    p(-.12,.16,.855,.90,-.13,.13,D,0,None,'d'); [p(-.10+i*.085,-.03+i*.085,.90,.906,-.11,.11,M,0,JST,'d') for i in range(3)]; p(.30,.48,.855,.92,-.10,.10,K,0,BO,'d'); toczka(.23,.855,.12,[(.04,0),(.05,.05),(.025,.095)],JST,6,M)
@m
def c_komoda(): 
    p(-.63,.63,.16,.765,-.19,.215,D,.008); blat8(.65,.225,.765,.80,D,.05); szuf(-.63,-.21,(.17,.36,.555,.75),-.194,D); drzw(-.21,.63,.17,.75,-.194,2); p(-.63,.63,.15,.17,-.21,-.19,B,0); nogi(.57,.18,.17,D,(.028,.015),.04)
# ================= SCENA, INSTRUMENTY =================
def parkiet(w,n): # deski w szachownicę, naprzemiennie wzdłuż i w poprzek, obrzeże z bordowej listwy
    h=.02; g=.12; a=w/2-g; s=2*a/n; V=[];F=[];U=[]
    for i in range(n):
        for j in range(n):
            x,z=-a+i*s,-a+j*s; q=[(x,h,z),(x,h,z+s),(x+s,h,z+s),(x+s,h,z)]; F.append([len(V)+c for c in range(4)]); V+=q; U.append([((v[0]/1.2,v[2]/1.2) if (i+j)%2 else (v[2]/1.2,v[0]/1.2)) for v in q])
    dodaj(V,F,D,U,20)
    for s_ in (-1,1): p(-w/2,w/2,0,h,min(s_*a,s_*w/2),max(s_*a,s_*w/2),B,0,None,'d'); p(min(s_*a,s_*w/2),max(s_*a,s_*w/2),0,h,-a,a,B,0,None,'dft')
@m
def c_parkiet(): parkiet(5,8)
@m
def c_parkiet_duzy(): parkiet(7.6,12)
def _podium(w,d,h,st): # podest z żłobkowanym czołem, bordowy nosek, stopień
    n=round(w/.2); P=[(-w/2+w*(i+q)/n,-d/2+.03+g) for i in range(n) for q,g in ((.02,.0),(.62,.0),(.74,.03),(.90,.03))]+[(w/2,d/2),(-w/2,d/2)]; wyciag(P,.05,h-.035,D,0,1,False); p(-w/2+.05,w/2-.05,0,.05,-d/2+.09,d/2-.03,K,0,CZ_,'dg'); p(-w/2,w/2,h-.035,h,-d/2+.10,d/2,D,0,None,'df'); p(-w/2,w/2,h-.045,h,-d/2,-d/2+.10,B,.012,None,'t')
@m
def c_estrada(): _podium(4.4,2.4,.35,1)
@m
def c_scena(): _podium(7.8,3.2,.4,1)
def klawiatura(x0,x1,y,z0,z1): # biała płyta, ciemne klawisze grupami 2+3
    p(x0,x1,y,y+.018,z0,z1,K,0,EM,'dt'); w=(x1-x0)/28
    for i in range(28):
        if i%7 in (0,1,3,4,5): x=x0+(i+1)*w; p(x-w*.28,x+w*.28,y+.018,y+.03,z0+(z1-z0)*.36,z1,K,0,CZ_,'dt')
@m
def c_pianino():
    p(-.74,.74,.05,1.18,-.03,.31,D,.012); blat8(.74,.2,1.18,1.22,D,.03,0,.12); p(-.72,.72,.60,.66,-.29,-.02,D,.01); 
    for s in (-1,1): bok([(-.30,.58),(-.30,.76),(-.20,.82),(-.02,.84),(-.02,.58)],s*.71-.03,s*.71+.03,D,.006); bok([(-.27,0),(-.21,0),(-.20,.59),(-.29,.59)],s*.66-.03,s*.66+.03,D,.0); p(s*.66-.04,s*.66+.04,0,.05,-.31,.31,D,0)
    klawiatura(-.67,.67,.66,-.27,-.10); p(-.68,.68,.66,.80,-.10,-.03,D,0); p(-.68,.68,.68,.69,-.105,-.098,K,0,BO); p(-.45,.45,.84,.86,-.09,-.03,D,0); p(-.62,.62,.90,1.12,-.036,-.028,D,.006,None,'t'); p(-.22,.02,.86,1.08,-.05,-.04,K,0,EM,'',lambda v:(v[0],v[1],v[2]+.0)); [p(x-.02,x+.02,.05,.07,-.10,-.02,M,0) for x in (-.09,.0,.09)]
@m
def c_fortepian(): # skrzydło: klawiatura od −z, prosta krawędź basowa z lewej (−x), pokrywa podniesiona
    P=[(-.73,-.62),(-.73,.80),(-.62,.93),(-.42,.95),(-.22,.86),(-.02,.55),(.25,.28),(.58,.12),(.73,-.05),(.73,-.62)]; wyciag(P,.62,.92,D,.0,1,True,True); wyciag([(x*.94,z*.95+(.0)) for x,z in P],.921,.925,K,0,1,True,False,CZ_); 
    p(-.73,.73,.62,.70,-.95,-.60,D,.01); [bok([(-.95,.62),(-.95,.80),(-.86,.92),(-.60,.92),(-.60,.62)],s*.70-.035,s*.70+.035,D,.008) for s in (-1,1)]; klawiatura(-.66,.66,.70,-.92,-.75); p(-.67,.67,.70,.84,-.75,-.68,D,0); p(-.67,.67,.72,.73,-.756,-.749,K,0,BO)
    for i in range(12): x=-.58+i*.09; z1=(.74,.76,.76,.74,.68,.55,.42,.30,.2,.13,.09,.04)[i]; p(x-.003,x+.003,.927,.93,-.5,z1,M,0,None,'d')
    # nuty na pulpicie
    p(-.36,.36,.92,1.08,-.60,-.585,D,.0,None,'',lambda v:(v[0],v[1],v[2]+.25*(v[1]-.92))); p(-.2,.2,.94,1.09,-.612,-.603,K,0,EM,'',lambda v:(v[0],v[1],v[2]+.25*(v[1]-.92)))
    ma=lambda v:(-.73+(v[0]+.73)*cos(.10)-(v[1]-.92)*sin(.10),.92+(v[0]+.73)*sin(.10)+(v[1]-.92)*cos(.10),v[2])
    n0=len(baza.CZ); wyciag([(x,max(z,-.50)) for x,z in P],.93,.952,D,0,1,True,True); q=baza.CZ[n0]; baza.CZ[n0]=(np.array([ma(v) for v in q[0]]),*q[1:])
    for x,z in ((-.6,-.72),(.6,-.72),(-.42,.74)): obrot([(.045,.06),(.035,.10),(.05,.5),(.055,.62)],x,z,8,D); cyl(x,z,.035,0,.06,M)
    for s in (-1,1): rura([(s*.06,.62,-.55),(s*.05,.12,-.62)],.014,4,D)
    p(-.11,.11,.08,.13,-.66,-.58,D,0); [p(x-.015,x+.015,.07,.09,-.74,-.64,M,0) for x in (-.06,0,.06)]
@m
def c_taboret(): poducha(-.25,.25,.42,.50,-.18,.18,K,.04,0,4,None,BO); p(-.23,.23,.37,.425,-.16,.16,D,0); nogi(.23,.16,.38,D,(.026,.015),.03)
@m
def c_pulpit(): # nutowy: trójnóg, pochylona płyta z nutami
    for i in range(3): a=i*2.094+pi/2; rura([(0,.28,0),(cos(a)*.23,.012,sin(a)*.20)],[.012,.010],4,M,CI)
    rura([(0,.15,0),(0,.95,0)],.012,4,M); ma=rot(.92,0,.35); p(-.25,.25,.92,1.21,-.012,.0,K,.0,CI,'',ma); p(-.25,.25,.92,.935,-.06,.0,K,0,CI,'',ma); p(-.21,-.005,.937,1.19,-.022,-.013,K,0,EM,'t',ma); p(.005,.21,.937,1.17,-.022,-.013,K,0,EM,'t',ma); [p(x-.08,x+.08,y,y+.006,-.024,-.021,K,0,CS,'t',ma) for x in (-.107,.107) for y in (.99,1.05,1.11)]
@m
def c_mikrofon():
    obrot([(.21,0),(.21,.015),(.05,.04),(.014,.06),(.014,1.42),(0,1.42)],0,0,8,M); f=rot(1.45,0,.9); p(-.022,.022,1.40,1.46,-.022,.022,M,0,CI); cyl_=[(.0,1.40),(.014,1.40),(.02,1.52),(.036,1.55),(.036,1.60),(.02,1.63),(0,1.63)]; obrot(cyl_[:4],0,0,8,M,CI,mac=f); obrot(cyl_[3:],0,0,8,M,JST,mac=f)
def beben(x,y,z,r,h,k=BO,mac=None): obrot([(0,0),(r*.96,0),(r,.02),(r,h-.02),(r*.96,h),(0,h)],x,z,8,K,k,y=y,mac=mac)
def talerz_p(x,y,z,r,a): f=lambda v:(v[0],v[1]+(v[2]-z)*a,v[2]); obrot([(0,y-.012),(r,y-.012),(r*.3,y+.004),(.03,y+.02),(0,y+.022)],x,z,8,M,PI,mac=f); rura([(x,.45,z),(x,y,z)],.009,4,M); [rura([(x,.45,z),(x+cos(b)*.17,.01,z+sin(b)*.17)],.009,4,M) for b in (.5,2.6,4.7)]
@m
def c_perkusja(): # przodem do widowni; bęben basowy, dwa tomy, werbel, kocioł, dwa talerze, stołek
    R=.29; g=lambda v:(v[0],.30+v[2],-.12-v[1]); obrot([(0,-.16),(R*.95,-.16),(R,-.13),(R,.20)],0,0,8,K,BO,mac=g); obrot([(R,.20),(R*.95,.23)],0,0,8,M,JST,mac=g); obrot([(R*.95,.23),(0,.235)],0,0,8,K,EM,mac=g); [rura([(s*.24,.2,-.2),(s*.33,.0,-.28)],.012,4,M) for s in (-1,1)]
    for s in (-1,1): f=rot(.70,-.12,.30); beben(s*.19,.62,-.10,.155,.17,BO,f); obrot([(.15,.79),(0,.795)],s*.19,-.10,8,K,EM,mac=f); rura([(s*.05,.56,-.1),(s*.09,.68,-.1)],.014,4,M)
    beben(.46,.24,.16,.21,.34); obrot([(.2,.58),(0,.586)],.46,.16,8,K,EM); [rura([(.46+cos(b)*.215,.45,.16+sin(b)*.215),(.46+cos(b)*.22,0,.16+sin(b)*.22)],.01,4,M) for b in (.4,2.5,4.6)]
    beben(-.36,.50,.16,.17,.12,JST); obrot([(.16,.62),(0,.625)],-.36,.16,8,K,EM); rura([(-.36,.12,.16),(-.36,.5,.16)],.012,4,M); [rura([(-.36,.2,.16),(-.36+cos(b)*.17,.01,.16+sin(b)*.17)],.009,4,M) for b in (.4,2.5,4.6)]
    talerz_p(-.52,1.02,-.28,.22,-.2); talerz_p(.50,1.10,-.25,.24,-.2); obrot([(0,.40),(.15,.40),(.16,.46),(.13,.49),(0,.49)],0,.47,8,K,CZ_); rura([(0,.4,.47),(0,.05,.47)],.016,4,M); [rura([(0,.18,.47),(cos(b)*.17,.01,.47+sin(b)*.17)],.01,4,M) for b in (.5,2.6,4.7)]
# ================= KABINA PROJEKCYJNA, RADIOWĘZEŁ, STUDIO =================
def szpula(x,y,z,r,g,os='z',k=JST): # szpula z trzema otworami udawanymi ciemnymi klinami
    (cz if os=='z' else cx)(*((x,y,r,z,z+g) if os=='z' else (y,z,r,x,x+g)),M,k)
def szpula_przod(x,y,z,r,k=CD): # tarcza widoczna od −z: taśma, piasta, trzy ramiona
    cz(x,y,r,z,z+.02,K,k); cz(x,y,r*.34,z-.012,z,M,JST)
    for i in range(3): a=i*2.094+.5; przod([(x+cos(a-.22)*r*.3,y+sin(a-.22)*r*.3),(x+cos(a-.14)*r,y+sin(a-.14)*r),(x+cos(a+.14)*r,y+sin(a+.14)*r),(x+cos(a+.22)*r*.3,y+sin(a+.22)*r*.3)],z-.009,z,M,0,JST)
@m
def c_projektor(): # kinowy 35 mm: stopa, kolumna, lampownia z kominkiem, głowica z obiektywem (−z), dwie kasety na szpule
    p(-.26,.26,0,.07,-.40,.45,M,.012,CI); bok([(-.12,.06),(.22,.06),(.16,.70),(-.10,.70)],-.13,.13,K,.012,ZI); p(-.20,.16,.68,.76,-.36,.52,M,.01,CI)
    p(-.20,.18,.76,1.20,.02,.58,K,.03,ZI); cyl(0,.32,.07,1.20,1.42,M,CI); obrot([(.09,1.42),(.10,1.44),(0,1.47)],0,.32,8,M,CI); [p(-.21,-.2,.86+i*.06,.89+i*.06,.12,.48,K,0,CZ_) for i in range(4)]; p(.18,.19,.86,1.1,.14,.46,M,.0,JST); p(-.36,-.2,.95,1.0,.2,.25,K,0,CZ_)
    p(-.10,.14,.76,1.20,-.30,-.02,M,.02,ST); cz(.02,.99,.05,-.52,-.30,M,JST); cz(.02,.99,.062,-.58,-.50,K,CZ_); p(.14,.16,.82,1.14,-.26,-.06,'szklo',0)
    for y,z,r in ((1.42,-.16,.27),(.46,-.24,.27)): cx(y,z,r,.0,.10,M,ST); cx(y,z,r*.85,.10,.112,K,ZI); cx(y,z,.04,.11,.135,M,JST)
    p(.02,.08,1.12,1.22,-.2,-.1,M,0,CI); p(.02,.08,.70,.78,-.24,-.14,M,0,CI); p(.19,.36,.86,1.08,.2,.44,K,.012,CI); cx(1.0,.32,.035,.355,.37,K,EM)
@m
def c_stol_przewijania(): # stół montażowy: dwie szpule na ramionach, przeglądarka, sklejarka, kosz na puszki
    p(-.75,.75,.72,.76,-.30,.30,D,.01); noga4(.68,.24,.73,.045,M,CI); p(-.68,.68,.2,.225,-.24,.24,D,0)
    for s in (-1,1): p(s*.52-.05,s*.52+.05,.76,1.08,.02,.10,M,.008,CI); szpula_przod(s*.52,1.08,-.02,.21,CD); rura([(s*.52,1.08,-.04),(s*.52,1.08,-.09),(s*.45,1.14,-.09)],.01,4,M)
    p(-.13,.13,.76,1.02,-.06,.16,K,.02,ZI); p(-.09,.09,.86,.98,-.068,-.058,S,0,None,'t'); p(-.16,.16,.76,.79,-.24,-.12,M,.0,ST); 
    for i in range(3): cyl(-.4+i*.35,0,.15,.225,.26,M,JST); cyl(-.4+i*.35,.0,.15,.265,.30,M,ST) if i<2 else None
def szafa_ap(w,d,h): p(-w/2,w/2,.04,h,-d/2+.02,d/2,K,.012,CI); p(-w/2+.03,w/2-.03,0,.05,-d/2+.05,d/2-.03,K,0,CZ_,'d')
def panel(x0,x1,y0,y1,z,k,g=.012): p(x0,x1,y0,y1,z-g,z,K,.0,k,'t')
def galki(X,y,z,r=.018,k=CZ_): [cz(x,y,r,z-.03,z,K,k) for x in X]
def miernik(x,y,z,w=.06): p(x-w,x+w,y-w*.6,y+w*.6,z-.008,z,K,0,EM,'t'); p(x-.003,x+.02,y-w*.45,y+w*.4,z-.011,z-.007,K,0,CE,'t')
@m
def c_wzmacniacz(): # szafa wzmacniaczy: moduły z miernikami, kratka
    szafa_ap(.6,.46,1.7); z=-.21
    for i,k in enumerate((ST,ZI,ST,ZI,ST)): y=.10+i*.315; panel(-.27,.27,y,y+.29,z,(SZ,ZI)[i%2])
    for y in (.42,1.05): galki((-.17,-.06,.05,.16),y+.07,z-.012,.022); miernik(-.12,y+.19,z-.012); miernik(.12,y+.19,z-.012)
    for y in (.13,.76): [p(-.23,.23,y+j*.055,y+.025+j*.055,z-.018,z-.01,K,0,CZ_,'t') for j in range(4)]
    galki((-.18,.18),1.44,z-.012,.03); p(-.06,.06,1.42,1.54,z-.02,z-.012,K,0,CZ_,'t'); p(-.05,-.02,1.50,1.52,z-.024,z-.019,S,0,None,'t'); [rura([(x,y,z-.01),(x,y,z-.05),(x,y+.1,z-.05),(x,y+.1,z-.01)],.007,4,M) for x in (-.25,.25) for y in (.2,.83,1.40)]; p(-.24,.24,.15,1.5,.23,.24,K,0,CS,'f')
def _konsola(d=.85): # pulpit; operator siedzi od +z
    bok([(-.40,.0),(-.36,.86),(-.36,1.02),(-.30,1.06),(-.06,.86),(.40,.76),(.42,.70),(.16,.62),(.10,0)],-.90,-.85,D,.008); bok([(-.40,.0),(-.36,.86),(-.36,1.02),(-.30,1.06),(-.06,.86),(.40,.76),(.42,.70),(.16,.62),(.10,0)],.85,.90,D,.008)
    bok([(-.35,.08),(-.33,1.0),(-.29,1.035),(-.075,.835),(.385,.735),(.385,.70),(.15,.645),(.05,.08)],-.86,.86,K,0,CI); p(-.85,.85,.70,.755,.36,.415,B,.01)
    return (lambda v:(v[0],.755+(.38-v[2])*.217+v[1],v[2])),(lambda v:(v[0],.86+(.26-v[2])*.94*.84+v[1]*.75,-.085-(.26-v[2])*.98*.84+v[1]*.66))
@m
def c_konsola():
    f,g=_konsola()
    for i in range(12): x=-.55+i*.075; p(x-.004,x+.004,0,.004,.02,.30,K,0,CZ_,'d',f); q=.08+.05*((i*5)%4); p(x-.017,x+.017,0,.022,q-.014,q+.014,K,0,EM if i%4 else CE,'d',f)
    for i in range(12): x=-.55+i*.075; p(x-.014,x+.014,0,.015,.05,.08,K,0,JST,'d',g)
    for x in (-.35,-.1,.15): p(x-.09,x+.09,0,.008,.12,.21,K,0,EM,'d',g); p(x-.004,x+.02,.008,.011,.13,.2,K,0,CE,'d',g)
    for x in (-.71,.60): # gramofony po bokach
        obrot([(0,0),(.12,0),(.12,.02),(0,.02)],x,.17,8,K,CZ_,mac=f); obrot([(0,.02),(.04,.02),(.04,.024),(0,.024)],x,.17,8,K,BO,mac=f); p(x+.115,x+.125,.02,.03,.08,.22,M,0,None,'',f)
    rura([(.77,.80,.1),(.77,1.05,.05),(.70,1.08,.18)],.008,4,M); cz(.70,1.07,.022,.17,.25,K,CZ_)
@m
def c_konsola_swiatel(): # nastawnia świateł: trzy rzędy suwaków i podświetlone przyciski
    f,g=_konsola()
    for r in range(2):
        for i in range(16): x=-.72+i*.082; p(x-.004,x+.004,0,.004,.0+r*.19,.15+r*.19,K,0,CZ_,'d',f); q=.03+r*.19+.03*((i*7+r*3)%4); p(x-.02,x+.02,0,.022,q-.012,q+.012,K,0,(EM,JST)[r],'d',f)
    p(.60,.82,0,.03,.05,.30,K,0,BO,'d',f); p(.66,.76,.03,.06,.12,.24,K,0,CZ_,'d',f)
    for r in range(2):
        for i in range(12): x=-.72+i*.11; p(x-.03,x+.03,0,.012,.05+r*.09,.10+r*.09,(K,S)[(i*3+r)%5==0],0,(BO,GR,OL)[i%3],'d',g)
    p(.62,.80,0,.01,.05,.20,K,0,EM,'d',g)
@m
def c_magnetofony(): # dwa magnetofony szpulowe w stojaku
    szafa_ap(1.2,.46,1.75); z=-.21
    for i in (0,1):
        x=-.29+i*.58; panel(x-.27,x+.27,.88,1.68,z,SZ); [szpula_przod(x+s*.125,1.48,z-.035,.115,CD) for s in (-1,1)]; p(x-.09,x+.09,1.19,1.29,z-.05,z-.01,K,.008,CZ_); [cz(x+s*.18,1.24,.02,z-.05,z-.01,M,JST) for s in (-1,1)]
        miernik(x-.12,1.10,z-.012,.05); miernik(x+.02,1.10,z-.012,.05); galki((x+.14,x+.21),1.10,z-.012,.02); [p(x-.2+j*.085,x-.135+j*.085,.94,.99,z-.03,z-.01,K,0,EM if j!=4 else CE,'t') for j in range(5)]
        panel(x-.27,x+.27,.12,.84,z,ZI); [p(x-.22,x+.22,.2+j*.07,.235+j*.07,z-.018,z-.01,K,0,CZ_,'t') for j in range(7)]
@m
def c_stanowisko_odsluchu(): # pulpit z gramofonem, słuchawki na haku, przegroda z boków i tyłu
    p(-.48,.48,.70,.74,-.29,.27,D,.01); p(-.5,.5,.55,1.2,.26,.29,D,.01); [bok([(.27,0),(.27,1.2),(.08,1.2),(-.20,.90),(-.27,.72),(-.2,.62),(.0,.55),(.05,0)],s*.485-.014,s*.485+.014,D,0) for s in (-1,1)]
    p(-.46,.46,.80,1.15,.245,.262,O,0,None,'t'); p(-.28,.16,.74,.80,-.20,.16,K,.012,EM); cyl(-.08,-.02,.14,.80,.82,K,CZ_); cyl(-.08,-.02,.05,.82,.824,K,BO); rura([(.11,.84,.10),(.11,.84,-.05),(.04,.835,-.10)],.008,4,M); cyl(.11,.10,.025,.8,.85,M)
    rura([(.24,1.0,.18),(.24,1.10,.18),(.30,1.13,.18),(.36,1.10,.18),(.36,1.0,.18)],.012,4,K,CZ_); [cx(.98,.18,.045,x-.018,x+.018,K,CS) for x in (.245,.355)]; p(.29,.31,1.10,1.13,.17,.26,M,0); cz(.30,.87,.025,.22,.25,K,EM)
@m
def c_kabina_tlumacza(): # budka z szybą od sali (−z): pulpit, dwa mikrofony, siedzenia, drzwi z tyłu
    w=.89; p(-.9,.9,0,.05,-.85,.85,D,0); p(-.9,.9,2.09,2.15,-.85,.85,D,.01); [p(s*.875-.025,s*.875+.025,.05,2.09,-.82,.82,D,.0) for s in (-1,1)]; p(-.85,.85,.05,1.0,-.82,-.78,D,0); p(-.85,.85,1.93,2.09,-.82,-.78,D,0); p(-.85,.85,.98,1.02,-.84,-.76,B,.008); p(-.02,.02,1.02,1.93,-.815,-.785,D,0); [p(s*.435-.415,s*.435+.415,1.02,1.93,-.803,-.797,'szklo',0) for s in (-1,1)]
    p(-.85,.10,.05,2.09,.78,.82,D,0); p(.84,.85,.05,2.09,.78,.82,D,0); p(.10,.84,2.0,2.09,.78,.82,D,0); p(.11,.83,.05,1.99,.785,.835,D,.006); p(.17,.21,.95,1.1,.835,.86,M,0)
    p(-.85,.85,.70,.74,-.78,-.34,D,0); p(-.84,.84,.05,2.08,.77,.782,K,0,PI,'t') if 0 else None
    for x in (-.42,.42):
        p(x-.13,x+.13,.74,.79,-.66,-.48,K,.0,CS); rura([(x-.1,.79,-.6),(x-.1,.98,-.6),(x-.06,1.03,-.5)],.007,4,M); p(x-.08,x-.04,1.01,1.05,-.52,-.45,K,0,CZ_); p(x+.05,x+.07,.79,.80,-.6,-.58,K,0,CE)
        obrot([(0,.44),(.17,.44),(.19,.47),(.17,.50),(0,.50)],x,.02,8,O); rura([(x,.44,.02),(x,.08,.02)],.02,4,M); obrot([(.17,.05),(.17,.07),(0,.10)],x,.02,8,M,CI)
    p(-.4,.4,2.06,2.09,-.2,.0,S,0)
@m
def c_reflektor(): # na statywie: obudowa z soczewką, klapki
    for i in range(3): a=i*2.094-pi/2; rura([(0,.55,0),(cos(a)*.30,.012,sin(a)*.30)],.013,4,M,CI)
    rura([(0,.35,0),(0,1.30,0)],.018,4,M,CI); rura([(-.17,1.52,0),(-.17,1.32,0),(.17,1.32,0),(.17,1.52,0)],.013,4,M,CI); f=rot(1.5,0,.18)
    n0=len(baza.CZ); cz(0,1.5,.14,-.14,.17,K,CI,.11); cz(0,1.5,.125,-.15,-.14,S); p(-.15,.15,1.64,1.75,-.19,-.14,K,0,CZ_) if 0 else None
    for s in (-1,1): p(s*.15-.004,s*.15+.004,1.38,1.62,-.27,-.13,K,0,CZ_,'',lambda v,s=s:(v[0]-s*(v[2]+.13)*.4,v[1],v[2])); p(-.12,.12,1.5+s*.15-.004,1.5+s*.15+.004,-.27,-.13,K,0,CZ_,'',lambda v,s=s:(v[0],v[1]-s*(v[2]+.13)*.4,v[2]))
    for i in range(n0,len(baza.CZ)): q=baza.CZ[i]; baza.CZ[i]=(np.array([f(v) for v in q[0]]),*q[1:])
@m
def c_regal_tasm(): # puszki z filmami i pudełka z taśmami
    Y,h=regal(1.6,.42,2.1,6,M,CI); r=np.random.default_rng(2)
    for j,y in enumerate(Y):
        if j in (1,3,5): # puszki leżące w stosach
            for i in range(4): x=-.60+i*.40; q=int(r.integers(1,4)); [toczka(x,y+a*.06,-.0,[(.165,0),(.165,.05)],(SZ,JST)[a%2],8,M) for a in range(q)]
        else:
            x=-.75
            while x<.62: q=r.uniform(.16,.34); p(x,x+q-.01,y,y+.24,-.15,.12,K,0,int(r.choice([PI,ZI,BO,KO,GR])),'dt'); p(x+.02,x+q-.03,y+.13,y+.19,-.154,-.149,K,0,EM,'t'); x+=q+(.06 if r.random()<.25 else 0)
@m
def c_regal_plyt(): # płyty stoją grzbietami, na górze jedna okładką do przodu
    Y,h=regal(1.2,.40,1.6,4); r=np.random.default_rng(8)
    for j,y in enumerate(Y):
        x=-.56
        while x<.50: q=min(r.uniform(.05,.12),.56-x); p(x,x+q-.004,y,y+.30,-.15+r.uniform(0,.02),.15,K,0,int(r.choice([BO,ZI,GR,PI,KO,CD,CZ_,OL])),'dt',(lambda v:v)); x+=q+(.10 if r.random()<.10 else 0)
# ================= SALA TRENINGOWA =================
@m
def c_drabinki():
    for s in (-1,1): p(s*.455-.02,s*.455+.02,0,2.6,-.06,.10,D,.008)
    for i in range(13): y=.18+i*.19; z=-.045 if i<12 else -.075; p(-.44,.44,y-.014,y+.014,z-.018,z+.018,D,.006,None,'lp')
    p(-.44,.44,2.50,2.58,.06,.10,D,0); p(-.44,.44,.06,.12,.06,.10,D,0); p(-.0-.018,.018,.05,2.55,.02,.05,D,0)
@m
def c_mata(): p(-.95,.95,0,.05,-.6,.6,K,.012,ZI,'d'); [p(x-.004,x+.004,.048,.0505,-.58,.58,K,0,18,'d') for x in (-.32,.32)]
@m
def c_stos_mat():
    for i,(dx,k) in enumerate(((0,ZI),(.03,BO),(-.02,ZI),(.01,GR),(-.03,ZI))): p(-.93+dx,.93+dx,i*.12,.12+i*.12-.006,-.59+.01*(i%2),.59-.01*((i+1)%2),K,.02,k); p(dx-.6,dx-.5,i*.12+.045,i*.12+.07,-.6,.6,K,0,CD) if i%2==0 else None
@m
def c_lawka_gimn(): 
    p(-1.2,1.2,.30,.34,-.15,.15,D,.012); p(-1.05,1.05,.12,.17,-.03,.03,D,0)
    for x in (-.95,0,.95): bok([(-.15,0),(-.12,.05),(-.09,.30),(.09,.30),(.12,.05),(.15,0),(.05,0),(.04,.04),(-.04,.04),(-.05,0)],x-.025,x+.025,D,0)
@m
def c_koziol(): # kozioł gimnastyczny: skórzany korpus na czterech rozchylonych nogach
    obrot([(0,-.40),(.12,-.40),(.185,-.33),(.19,0),(.185,.33),(.12,.40),(0,.40)],0,0,8,K,CD,mac=lambda v:(v[0],.955-v[2],v[1])); p(-.13,.13,.76,.82,-.34,.34,D,.01)
    for z in (-.2,.2): cz(0,.955,.196,z-.012,z+.012,K,BO)
    for sx in (-1,1):
        for sz in (-1,1): rura([(sx*.10,.78,sz*.27),(sx*.31,.03,sz*.50)],[.032,.026],4,D); rura([(sx*.29,.10,sz*.482),(sx*.32,0,sz*.52)],.03,4,K,CZ_)
@m
def c_worek(): # worek na stojaku: trójkątna podstawa z obciążnikami, wysięgnik, łańcuch
    rura([(-.5,.03,-.50),(-.42,.03,.42),(.42,.03,.42),(.5,.03,-.50)],.028,4,M,CI); rura([(0,.03,.42),(0,2.0,.42),(0,2.17,.30),(0,2.17,-.12)],.032,4,M,CI); rura([(0,.75,.42),(.40,.03,.42)],.02,4,M,CI); rura([(0,.75,.42),(-.40,.03,.42)],.02,4,M,CI); rura([(0,1.72,.42),(0,2.15,.06)],.018,4,M,CI)
    [cyl(s*.30,.42,.13,.05,.10,K,CZ_) for s in (-1,1)]; [p(s*.5-.05,s*.5+.05,0,.03,-.55,-.45,K,0,CZ_,'d') for s in (-1,1)]
    for a in range(4): rura([(cos(a*pi/2+.8)*.12,1.72,-.12+sin(a*pi/2+.8)*.12),(0,1.98,-.12)],.007,4,M); 
    rura([(0,1.96,-.12),(0,2.16,-.12)],.012,4,M); obrot([(0,.60),(.15,.60),(.18,.65),(.18,1.55),(.16,1.72),(0,1.73)],0,-.12,8,K,BO); [obrot([(.178,a),(.184,a+.004),(.184,a+.08),(.178,a+.084)],0,-.12,8,K,CD) for a in (.67,1.46)]
def kolo_o(x,y,z,r,gr=.02,k=CZ_,n=10): # obręcz roweru w płaszczyźnie yz
    P=lambda R,dx:[(x+dx,y+cos(2*pi*i/n)*R,z+sin(2*pi*i/n)*R) for i in range(n)]; W_.loft([P(r,-gr),P(r,gr),P(r*.86,gr),P(r*.86,-gr)],K,k,40,True)
@m
def c_rower(): # treningowy: ciężkie koło zamachowe z przodu, pas hamulca, siodełko, licznik
    p(-.22,.22,0,.05,-.50,-.42,M,.012,CI); p(-.22,.22,0,.05,.42,.50,M,.012,CI); p(-.03,.03,.04,.10,-.46,.46,M,0,CI)
    cx(.38,-.27,.25,-.018,.018,K,ZI); kolo_o(0,.38,-.27,.27,.024,CI); cx(.38,-.27,.05,-.06,.06,M,JST); [bok([(-.30,.08),(-.24,.08),(-.25,.40),(-.29,.40)],s*.05-.01,s*.05+.01,M,0,CI) for s in (-1,1)]
    rura([(0,.08,.14),(0,.55,.24),(0,.78,.28)],.028,4,M,CI); rura([(0,.12,.12),(0,.72,-.28),(0,.98,-.34)],.026,4,M,CI); rura([(0,.75,.27),(0,.86,.295)],.016,4,M)
    bok([(.12,.90),(.14,.94),(.30,.96),(.42,.98),(.44,.93),(.36,.87),(.24,.88)],-.10,.10,K,.03,CZ_)
    rura([(-.23,1.02,-.22),(-.23,1.05,-.36),(0,.97,-.36),(.23,1.05,-.36),(.23,1.02,-.22)],.014,4,M); [rura([(s*.23,1.045,-.32),(s*.23,1.015,-.18)],.021,4,K,CZ_) for s in (-1,1)]; p(-.07,.07,1.02,1.15,-.42,-.36,K,.012,CI,'',rot(1.05,-.38,-.3)); p(-.05,.05,1.05,1.12,-.358,-.352,K,0,EM,'',rot(1.05,-.38,-.3))
    cx(.32,.08,.10,.035,.05,M,ST); 
    for s in (-1,1): rura([(s*.05,.32,.08),(s*.09,.32-s*.12,.08+s*.10)],.013,4,M); p(min(s*.09,s*.21),max(s*.09,s*.21),.305-s*.12,.335-s*.12,.05+s*.10,.12+s*.10,K,0,CZ_)
def talerz_s(x,y,z,r,g,k=CI): cx(y,z,r,x-g/2,x+g/2,K,k)
@m
def c_lawka_sztanga(): # ława płaska ze stojakami i sztangą; głowa przy stojakach (+z)
    pod(-.15,.15,.42,.50,-.62,.50,k=BO,r=.04); p(-.04,.04,.34,.42,-.55,.45,M,0,CI); p(-.24,.24,0,.05,-.58,-.52,M,.0,CI); rura([(0,.05,-.55),(0,.36,-.55)],.026,4,M,CI)
    for s in (-1,1): p(s*.46-.025,s*.46+.025,.0,1.12,.42,.47,M,0,CI); p(s*.46-.028,s*.46+.028,0,.05,.10,.63,M,0,CI); bok([(.33,.98),(.33,1.09),(.36,1.09),(.37,1.03),(.42,1.01),(.42,.95)],s*.46-.02,s*.46+.02,M,0,JST)
    p(-.46,.46,.18,.23,.42,.47,M,0,CI); p(-.05,.05,.23,.40,.43,.47,M,0,CI)
    cx(1.045,.385,.014,-.88,.88,M,JST,.0141) if 0 else rura([(-.90,1.045,.385),(.90,1.045,.385)],.014,4,M)
    for s in (-1,1): talerz_s(s*.66,1.045,.385,.20,.04,CI); talerz_s(s*.705,1.045,.385,.15,.035,BO); talerz_s(s*.75,1.045,.385,.035,.04,JST)
@m
def c_stojak_hantli():
    for s in (-1,1): bok([(-.24,0),(.24,0),(.24,.05),(.20,.06),(.18,.90),(.12,.90),(-.14,.42),(-.20,.06),(-.24,.05)],s*.72-.02,s*.72+.02,M,0,CI)
    for y,z in ((.36,-.07),(.72,.09)):
        for q in (-.075,.075): p(-.71,.71,y,y+.035,z+q-.015,z+q+.015,M,0,ST)
        for i in range(6):
            x=-.58+i*.232; r=.045+.007*i+(.012 if y<.5 else 0); rura([(x,y+.035+r,z-.07),(x,y+.035+r,z+.07)],.013,4,M)
            for s in (-1,1): n=6; V=[(x+cos(pi/6+a*pi/3)*r*1.12,y+.035+r+sin(pi/6+a*pi/3)*r*1.12,z+s*.10+t) for t in (-.035,.035) for a in range(n)]; dodaj(V,[list(range(n))[::-1],list(range(n,2*n))]+[[a,(a+1)%n,(a+1)%n+n,a+n] for a in range(n)],K,None,40,CI)
@m
def c_atlas(): # wyciąg: rama, stos obciążników z tyłu, siedzisko przodem do −z, drążek górny i ramiona
    for s in (-1,1): p(s*.52-.03,s*.52+.03,0,.06,-.55,.85,M,.0,ZI); p(s*.52-.03,s*.52+.03,.06,2.04,.50,.56,M,0,ZI)
    p(-.55,.55,2.04,2.10,.48,.58,M,0,ZI); p(-.49,.49,0,.06,.50,.56,M,0,ZI); p(-.49,.49,0,.06,.78,.84,M,0,ZI); p(-.035,.035,2.03,2.095,-.25,.80,M,0,ZI); p(-.035,.035,.06,2.04,.24,.30,M,0,ZI); p(-.035,.035,.0,.055,-.70,.50,M,0,ZI)
    for i in range(9): p(-.19,.19,.12+i*.075,.19+i*.075,.60,.74,K,0,CI if i!=4 else BO)
    for s in (-1,1): rura([(s*.13,.05,.67),(s*.13,2.05,.67)],.011,4,M)
    rura([(0,.8,.67),(0,2.0,.67)],.006,4,M,CI); cx(2.0,.6,.05,-.015,.015,K,CZ_); cx(2.0,-.2,.05,-.015,.015,K,CZ_); rura([(0,2.0,-.25),(0,1.74,-.25)],.006,4,M,CI)
    rura([(-.52,1.66,-.25),(-.40,1.74,-.25),(.40,1.74,-.25),(.52,1.66,-.25)],.014,4,M); pod(-.19,.19,.46,.54,-.36,.12,k=BO,r=.04); pod(-.16,.16,.62,1.25,.16,.24,k=BO,r=.04); rura([(0,.05,-.2),(0,.47,-.2)],.028,4,M,ZI)
    for s in (-1,1): rura([(s*.52,1.35,.5),(s*.50,1.30,.2),(s*.44,1.02,-.12),(s*.30,1.02,-.16)],.02,4,M); p(s*.33-.07,s*.33+.07,.99,1.05,-.19,-.13,K,.0,CZ_)
    rura([(-.24,.30,-.44),(.24,.30,-.44)],.045,5,K,CZ_); rura([(0,.44,-.3),(0,.30,-.44)],.018,4,M)
    p(-.6,.6,.06,.075,.3,.5,M,0,CI) if 0 else None
@m
def c_szafki(): W_.szafa(1.2,.45,1.9,3,(K,ZI),'stal')
@m
def c_lawka(): W_.lawka(1.8,.38,.45,listwy=3)
@m
def c_natrysk(): # brodzik, ścianki z orzechem? nie: emaliowane, zasłona odsunięta, deszczownica
    p(-.47,.47,0,.10,-.47,.47,K,.012,EM); p(-.40,.40,.10,.102,-.40,.36,K,0,KO,'d'); p(-.05,.05,.102,.106,-.05,.05,M,0,ST,'d')
    p(-.475,.475,.10,2.0,.445,.475,K,0,ZI); p(-.475,-.445,.10,2.0,-.45,.445,K,0,ZI); p(.445,.475,.10,2.0,-.45,.445,K,0,ZI); [p(s*.46-.018,s*.46+.018,.10,2.05,-.475,-.44,M,0) for s in (-1,1)]; p(-.475,.475,1.99,2.02,.44,.475,M,0); [p(s*.46-.018,s*.46+.018,1.99,2.02,-.44,.44,M,0) for s in (-1,1)]
    rura([(-.46,2.04,-.45),(.46,2.04,-.45)],.012,4,M); zaslona(.10,.44,.22,2.03,-.42,.025,8,EM)
    rura([(0,1.0,.42),(0,2.0,.42),(0,2.09,.33),(0,2.07,.20)],.012,4,M); obrot([(.085,2.0),(.09,2.02),(.03,2.06),(0,2.07)],0,.18,8,M); obrot([(0,2.0),(.085,2.0)],0,.18,8,M,CI); p(-.10,.10,.97,1.03,.40,.445,M,0); [cz(s*.08,1.0,.03,.36,.40,K,k) for s,k in ((-1,CE),(1,GR))]; p(.22,.40,1.1,1.12,.34,.445,M,0); p(.26,.35,1.12,1.15,.37,.42,K,0,PI)
@m
def c_drazek(): # drążek baletowy na trzech stojakach
    for x in (-1.0,0,1.0): rura([(x,.0,.10),(x,.98,.10),(x,1.0,-.09)],.018,4,M); p(x-.05,x+.05,0,.03,-.13,.14,M,.006,CI)
    rura([(-1.2,1.02,-.09),(1.2,1.02,-.09)],.024,5,D); rura([(-1.2,.72,-.02),(1.2,.72,-.02)],.024,5,D); [rura([(x,.72,.10),(x,.72,-.02)],.012,4,M) for x in (-1.0,0,1.0)]
@m
def c_stojak_nart(): # narty oparte w przegródkach, kije, buty na dole
    for s in (-1,1): bok([(-.29,0),(.29,0),(.29,.06),(.16,.08),(.14,1.55),(.06,1.55),(-.26,.08)],s*.88-.02,s*.88+.02,D,0)
    p(-.86,.86,.16,.19,-.24,.12,D,0); p(-.86,.86,1.40,1.46,.04,.12,D,0); p(-.86,.86,1.05,1.11,.03,.06,D,0) if 0 else None
    for i in range(11): p(-.80+i*.16-.012,-.80+i*.16+.012,1.40,1.45,-.04,.04,D,0,None,'t')
    C=(BO,EM,GR,ZI,BO,PI)
    for i in range(5):
        x=-.72+i*.32
        for dx in (-.035,.035): bok([(-.02,.19),(.01,.19),(.045,1.80),(-.03,1.98),(-.045,1.97),(.018,1.78)],x+dx-.03,x+dx+.03,K,0,C[i]); p(x+dx-.026,x+dx+.026,.92,1.05,-.04,-.0,M,0,CI)
        if i<4: [rura([(x+.16+d,.19,.02),(x+.16+d,1.35,.045)],.007,4,M) for d in (-.02,.03)]; [p(x+.16+d-.012,x+.16+d+.012,1.3,1.42,.03,.06,K,0,CZ_) for d in (-.02,.03)]
    for i in range(5): x=-.70+i*.33; [bok([(-.22,.19),(-.22,.25),(-.12,.28),(-.10,.42),(.0,.43),(.0,.19)],x+s*.055-.04,x+s*.055+.04,K,0,(CD,CZ_)[i%2]) for s in (-1,1)] if i in (1,3) else None
# ================= PRACOWNIE, CIEMNIA, DZIECI =================
@m
def c_powiekszalnik(): # podstawa, kolumna, głowica z mieszkiem i obiektywem
    p(-.225,.225,0,.03,-.25,.25,D,.006); p(-.17,.17,.03,.045,-.22,.10,K,0,EM,'d'); p(-.025,.025,.03,.86,.17,.21,M,0); p(-.05,.05,.52,.68,.12,.23,M,.006,CI); p(-.03,.03,.58,.62,-.02,.14,M,0,CI)
    obrot([(.05,.50),(.085,.56),(.09,.62)],0,-.06,8,K,CZ_); obrot([(0,.44),(.03,.44),(.035,.50),(.05,.50)],0,-.06,8,M,JST); obrot([(.105,.62),(.105,.70),(.09,.82),(.05,.88),(0,.90)],0,-.06,8,K,ZI); obrot([(0,.619),(.105,.62)],0,-.06,8,M,CI); cx(.60,.17,.03,.05,.09,K,CZ_)
@m
def c_koryto(): # długi zlew ciemni z trzema kuwetami, czerwona lampa
    ramka(-1,1,-.35,.30,((-.93,.93,-.28,.22),),.82,.86,M,JST); misa(-.93,.93,-.28,.22,.86,.20,b=.03); p(-.96,.96,.62,.83,-.31,.25,M,0,ST,'g'); noga4(.93,.27,.84,.04,M,CI); p(-1,1,.82,1.2,.30,.35,M,.006,JST); p(-.92,.92,.2,.225,-.26,.26,M,0,ST)
    for i,k in enumerate((EM,BO,ZI)): x=-.55+i*.42; V=[(x+a,y,-.03+b) for y,w,d in ((.69,.15,.18),(.77,.18,.21)) for a,b in ((-w,-d),(w,-d),(w,d),(-w,d))]; q=[[j,j+4,(j+1)%4+4,(j+1)%4] for j in range(4)]; dodaj(V,[f[::-1] for f in q],K,None,30,k); dodaj([(x+(v[0]-x)*1.05,v[1],(v[2]+.03)*1.05-.03) for v in V]+V[4:],q+[[4+j,8+j,8+(j+1)%4,4+(j+1)%4] for j in range(4)],K,None,30,k); p(x-.13,x+.13,.69,.71,-.18,.12,K,0,EM) if i!=0 else None
    rura([(.72,1.0,.30),(.72,1.0,.22),(.72,1.06,.14),(.72,1.0,.04)],.013,4,M); [cz(.72+s*.08,1.0,.022,.26,.3,K,k) for s,k in ((-1,CE),(1,GR))]; p(-.62,-.38,1.02,1.14,.22,.30,K,.01,CI); p(-.58,-.42,1.04,1.12,.21,.222,K,0,CE,'t'); [toczka(-.75+i*.15,.225,0,[(.05,0),(.05,.18),(.018,.23),(.018,.27)],(CD,CD,ZI,EM)[i],6) for i in range(4)]
@m
def c_suszarka_zdjec(): # listwa ze sznurkami i odbitkami na klamerkach (wisi)
    p(-.7,.7,.46,.50,.02,.06,D,0); [p(s*.68-.015,s*.68+.015,.40,.50,-.06,.06,D,0) for s in (-1,1)]; rura([(-.68,.42,-.05),(.68,.42,-.05)],.005,4,M)
    for i in range(7): x=-.57+i*.19; h=(.24,.17,.24,.24,.17,.24,.17)[i]; p(x-.075,x+.075,.40-h,.41,-.056,-.05,K,0,EM); p(x-.06,x+.06,.415-h,.395,-.060,-.055,K,0,(SZ,CS,CI,SZ,CI,CS,SZ)[i],'t'); p(x-.008,x+.008,.38,.44,-.066,-.044,D,0)
    p(-.66,.66,0,.02,-.05,.05,M,0,ST); [p(s*.66-.01,s*.66+.01,0,.42,.03,.05,M,0,ST) for s in (-1,1)]
@m
def c_kotara(): zaslona(-.74,.74,.0,2.23,0,.045,16,CZ_); rura([(-.75,2.26,0),(.75,2.26,0)],.018,5,M); [p(x-.012,x+.012,2.2,2.3,-.022,.022,M,0,CI) for x in (-.6,-.2,.2,.6)]
@m
def c_teatrzyk(): # teatrzyk kukiełkowy: parawan z oknem sceny, kurtynki, ladą, dwie kukiełki
    przod([(-.75,0),(-.75,1.45),(-.45,1.62),(0,1.70),(.45,1.62),(.75,1.45),(.75,0),(.55,0),(.55,.86),(.55,1.38),(-.55,1.38),(-.55,.80),(.55,.80),(.55,0)],-.02,.02,K,0,BO) if 0 else None
    p(-.75,.75,0,.80,-.16,-.12,K,.008,BO); [p(s*.65-.10,s*.65+.10,.80,1.36,-.16,-.12,K,0,BO) for s in (-1,1)]; przod([(-.75,1.36),(.75,1.36),(.75,1.46),(.45,1.62),(0,1.70),(-.45,1.62),(-.75,1.46)],-.16,-.12,K,0,BO)
    [p(min(s*.75,s*.71),max(s*.75,s*.71),0,1.30,-.12,.25,K,.0,ZI) for s in (-1,1)]; p(-.60,.60,.79,.83,-.25,-.02,D,.01); zaslona(-.55,-.32,.83,1.36,-.09,.02,6,EM); zaslona(.32,.55,.83,1.36,-.09,.02,6,EM)
    for i in range(5): a=pi*(i+.5)/5; przod([(cos(a)*.03,1.45+sin(a)*.03),(cos(a-.2)*.2,1.42+sin(a-.2)*.2),(cos(a+.2)*.2,1.42+sin(a+.2)*.2)],-.168,-.16,K,0,EM)
    for x,k,h in ((-.13,GR,CD),(.14,OL,PI)): toczka(x,.83,-.13,[(.06,0),(.035,.15)],k,6); kulka(x,1.04,-.13,.055,EM,6); toczka(x,1.06,-.13,[(.06,0),(.0,.09)],h,6)
    for i in range(3): zz=(-.5,0,.5)[i]; przod([(zz,.28),(zz+.10,.40),(zz,.52),(zz-.10,.40)],-.166,-.16,K,0,(EM,ZI,EM)[i])
@m
def c_skrzynia(): # skrzynia na zabawki i rekwizyty z wiekiem, okucia, uchwyty
    p(-.44,.44,.02,.40,-.24,.24,D,.008); p(-.45,.45,.40,.50,-.25,.25,D,.02); [p(x-.02,x+.02,.0,.505,-.256,.256,M,0,CI,'d') for x in (-.30,.30)]; p(-.04,.04,.34,.46,-.265,-.24,M,0,ST); [rura([(s*.44,.28,-.07),(s*.475,.24,-.07),(s*.475,.24,.07),(s*.44,.28,.07)],.009,4,M,CI) for s in (-1,1)]
@m
def c_regal_dz(): # niski regalik: skrzynki, klocki, książeczki, miś z brył
    Y,h=regal(1.2,.38,.95-.0,2); p(-.012,.012,.1,.9,-.17,.17,D,0); r=np.random.default_rng(1)
    for x,k in ((-.44,BO),(-.17,GR)): p(x-.12,x+.12,Y[0],Y[0]+.22,-.17,.12,K,.01,k); p(x-.05,x+.05,Y[0]+.12,Y[0]+.16,-.175,-.169,K,0,CZ_,'t')
    ksiazki(.03,.55,Y[1],-.12,.12,.28,r); [p(.10+i*.13,.19+i*.13,Y[0],Y[0]+.09,-.08,.02,K,.006,k) for i,k in enumerate((BO,EM,ZI))]; p(.16,.25,Y[0]+.09,Y[0]+.18,-.08,.02,K,.006,GR)
    x=-.32; y=Y[1]; kulka(x,y+.10,0,.10,CD,8); kulka(x,y+.24,-.01,.07,CD,8); [kulka(x+s*.05,y+.29,0,.022,CD,5) for s in (-1,1)]; [kulka(x+s*.07,y+.04,-.09,.035,PI,5) for s in (-1,1)]
@m
def c_sztaluga(): # trójnóg z półeczką i zaczętym obrazem
    f=lambda x,y:(x,y,-.30+.36*y/1.6)
    for s in (-1,1): rura([f(s*.31,0),f(s*.05,1.62)],.018,4,D)
    rura([(0,1.5,.02),(0,0,.40)],.018,4,D); rura([f(-.24,.42),f(.24,.42)],.014,4,D); rura([f(0,.42),f(0,1.65)],.014,4,D); ma=rot(.62,-.16,-.225) ; ma=lambda v:(v[0],v[1],v[2]-.30+.36*v[1]/1.6)
    p(-.33,.33,.60,.63,-.075,.0,D,.004,None,'',ma); p(-.30,.30,.63,1.15,-.05,-.022,K,.0,EM,'',ma); p(-.27,.27,.66,.84,-.053,-.049,K,0,OL,'t',ma); p(-.27,.27,.84,1.12,-.053,-.049,K,0,KO,'t',ma); p(-.05,.06,.80,1.05,-.056,-.052,K,0,SZ,'t',ma); p(.06,.10,.80,.96,-.056,-.052,K,0,CS,'t',ma); p(-.05,.05,1.15,1.19,-.06,-.0,D,0,None,'',ma)
@m
def c_stojak_gazet(): # trzy skośne półki, czasopisma okładkami, na dole gazety
    for s in (-1,1): bok([(-.20,0),(.20,0),(.20,.05),(.18,.05),(.14,1.45),(.08,1.45),(-.18,.40),(-.18,.05),(-.20,.05)],s*.43-.015,s*.43+.015,D,0)
    p(-.42,.42,.06,.09,-.17,.17,D,0); bok([(.17,.09),(.13,1.43),(.115,1.43),(.155,.09)],-.42,.42,D,0)
    for j in range(3):
        y=.42+j*.33; z=-.13+j*.075; p(-.42,.42,y-.02,y,z-.01,z+.16,D,0); p(-.42,.42,y,y+.05,z-.022,z-.008,D,0); ma=lambda v,y=y,z=z:(v[0],v[1],v[2]+.22*(v[1]-y))
        for i in range(3): x=-.27+i*.27; k=((BO,EM,GR),(PI,ZI,KO),(GR,BO,OL))[j][i]; p(x-.105,x+.105,y,y+.25,z+.01,z+.024,K,0,k,'d',ma); p(x-.075,x+.075,y+.09,y+.19,z+.006,z+.011,K,0,((EM,ZI,PI),(CS,EM,BO),(PI,EM,CZ_))[j][i],'t',ma)
    for i in range(2): [p(-.36+i*.4,-.04+i*.4,.09+a*.03,.118+a*.03,-.15,.10,K,0,(EM,KO)[a%2]) for a in range(3-i)]
# ================= WSPÓLNE Z wspolne.py =================
for n_,f_ in dict(
    c_krzeslo=lambda:W_.krzeslo(.46,.52,.84), c_hoker=lambda:W_.hoker(.4,.4,.86), c_sofa=lambda:W_.sofa(1.9,.86,.8), c_fotel_biurowy=lambda:W_.fotel_biurowy(.6,.6,.98,podlok=True),
    c_biurko=lambda:W_.biurko(1.4,.7,.75,obr=180), c_lampka=lambda:W_.lampka_biurkowa(.24,.3,.42), c_telefon=lambda:W_.telefon(.24,.22,.14), c_donica=lambda:W_.donica(.6,.6,1.45), c_wieszak=lambda:W_.wieszak(.5,.5,1.75),
    c_regal=lambda:W_.regal(1.2,.42,1.9,4,'stal',zaw='kartony'), c_regal_ksiazki=lambda:W_.regal(1.2,.36,2,6,zaw='ksiazki'), c_regal_posciel=lambda:W_.regal(1.2,.45,1.9,3,zaw='posciel'), c_szafa=lambda:W_.szafa(1.2,.6,2),
    c_dywan=lambda:W_.dywan(3,2.2,.012), c_dywan_okr=lambda:W_.dywan(2.6,2.6,.012,okragly=True), c_wc=lambda:W_.wc(.38,.68,.8), c_umywalka=lambda:W_.umywalka(.56,.46,1.95,lustro_=True), c_pisuar=lambda:W_.pisuar(.36,.34,.75), c_wieszak_szatnia=lambda:W_.wieszak_szatnia(1.8,.55,1.75)).items(): m(f_,n_)
import wzor as _wz
for n_ in ('fotel','stolik','lampa_stojaca'): MEBLE[n_]=getattr(_wz,n_)
@m
def c_umywalki2(): # dwie misy we wspólnym blacie, długie lustro z półką i lampą
    ramka(-.70,.70,-.24,.25,((-.49,-.19,-.13,.09),(.19,.49,-.13,.09)),.78,.83,B); p(-.68,.68,.68,.78,-.20,.25,D,0,None,'gt'); [p(s*.62-.03,s*.62+.03,0,.70,.14,.22,M,0,CI) for s in (-1,1)]; p(-.70,.70,.83,.93,.225,.25,B,0,None,'t')
    for s in (-1,1): W_.misa(.46,.36,.845,.12,x=s*.34,z=-.02,owalna=True); rura([(s*.34,.83,.19),(s*.34,.98,.19),(s*.34,1.0,.13),(s*.34,.95,.07)],.012,4,M); [p(s*.34+q*.08-.015,s*.34+q*.08+.015,.83,.88,.175,.205,M,0) for q in (-1,1)]
    p(-.68,.68,1.06,1.80,.228,.25,M,.006,JST); p(-.665,.665,1.075,1.785,.222,.23,'szklo',0,None,'t'); p(-.45,.45,1.86,1.93,.15,.24,S,0); p(-.5,.5,1.93,1.95,.14,.25,M,0,JST); p(-.5,.5,1.84,1.93,.235,.25,M,0,JST)
@m
def c_lustro(): # lustro sali tanecznej: trzy tafle w ramie z orzecha
    p(-1,1,0,1.9,.0,.03,D,.008); [p(x-.32,x+.32,.05,1.85,-.012,.002,'szklo',0,None,'t') for x in (-.655,0,.655)]; p(-1,1,0,.05,-.03,.0,D,0); p(-1,1,1.85,1.9,-.03,.0,D,0)
@m
def c_kabina_wc(): # ścianki z płyty na stalowych nóżkach, uchylone drzwi, miska w środku
    for s in (-1,1): p(s*.455-.02,s*.455+.02,.12,2.02,-.70,.725,K,0,ZI); [p(s*.455-.015,s*.455+.015,0,.13,z-.02,z+.02,M,0) for z in (-.6,.6)]
    p(-.475,.475,2.02,2.05,-.725,-.68,M,0,JST); [p(s*.40-.055,s*.40+.055,.12,2.02,-.72,-.69,K,0,ZI) for s in (-1,1)]; f=lambda v:(lambda q:(q[0],q[1],q[2]))(roty(-.345,-.705,.30)((v[0]+.345,v[1],v[2]+.705)))
    p(-.345,.345,.15,2.0,-.72,-.69,K,.006,EM,'',f); p(.26,.30,1.0,1.05,-.75,-.68,M,0,None,'',f)
    W_.wc(.38,.66,.80,z=.38); p(.30,.435,.72,.84,.05,.17,M,0,JST); rura([(.36,.72,.02),(.36,.72,.20)],.045,5,K,EM) if 0 else None
# ================= OBSŁUGA PIĘTRA I TECHNIKA =================
@m
def c_wozek_pokojowy(): # wózek pokojowej: półki z pościelą i ręcznikami, na wierzchu butelki, z boku worek na pranie
    p(-.38,.38,.13,.17,-.25,.25,D,.006); p(-.38,.38,.53,.555,-.24,.24,D,0); p(-.38,.38,.90,.935,-.25,.25,D,.006); p(-.02,.0,.17,.90,-.23,.23,D,0) if 0 else None; [p(s*.375-.015,s*.375+.015,.13,.92,-.24,.24,D,0) for s in (-1,1)]
    for x,y,n,k in ((-.19,.17,4,EM),(.18,.17,3,EM),(-.19,.555,3,EM),(.18,.555,4,ST)): [W_.zlozone(x,0,.33,.38,y+i*.075,y+.072+i*.075,k if i%3 else (EM if k==ST else KO)) for i in range(n)]
    p(-.38,-.36,.935,1.02,-.24,.24,D,0); p(.36,.38,.935,1.02,-.24,.24,D,0); p(-.38,.38,.935,1.02,.225,.245,D,0); butelka(-.28,.935,.1,OL,.18); butelka(-.18,.935,.1,EM,.2); p(-.08,.16,.935,1.0,-.12,.10,K,.01,BO); toczka(.27,.935,0,[(.05,0),(.05,.09)],EM,6)
    rura([(-.38,.80,-.2),(-.55,.92,-.2),(-.55,.92,.2),(-.38,.80,.2)],.012,4,M); rura([(.38,.88,-.2),(.52,1.02,-.2),(.52,1.02,.2),(.38,.88,.2)],.013,4,M); [p(-.55,-.385,.25,.90,-.18,.18,K,.05,PI,'',lambda v:(v[0],v[1],v[2]*(1+.12*sin(v[1]*5))))]
    [W_.kolko(sx*.33,.065,sz*.19,.065,.03) for sx in (-1,1) for sz in (-1,1)]
@m
def c_zsyp(): # obudowa zsypu na bieliznę z uchylaną klapą
    p(-.35,.35,0,1.3,-.14,.20,K,.012,EM); p(-.36,.36,0,.08,-.155,.2,K,0,CS,'dt'); p(-.27,.27,.62,1.18,-.155,-.135,M,.006,ST); ma=rot(.68,-.155,.28); p(-.22,.22,.68,1.12,-.178,-.155,M,.008,JST,'',ma); [bok([(-.15,.70),(-.155,1.08),(-.27,1.07)],s*.215-.006,s*.215+.006,M,0,CI) for s in (-1,1)]; rura([(-.09,1.04,-.178),(-.09,1.04,-.205),(.09,1.04,-.205),(.09,1.04,-.178)],.011,4,M,None) if 0 else p(-.10,.10,1.03,1.055,-.205,-.178,M,0,CI,'',ma)
    p(-.12,.12,.30,.42,-.146,-.139,K,0,ZI,'t')
@m
def c_zlew_gosp(): # niski zlew porządkowy z kratą, wiadro, mop
    p(-.28,.28,0,.14,-.17,.24,K,0,CS,'d'); W_.misa(.6,.46,.50,.22,K,KO,0,.0,False); p(-.27,.27,.12,.475,-.19,.22,K,0,KO,'dg'); [rura([(x,.505,-.20),(x,.505,.17)],.007,4,M) for x in (-.15,-.05,.05,.15)]
    p(-.30,.30,.5,1.1,.225,.25,K,0,EM); rura([(0,.92,.23),(0,.92,.14),(0,.90,-.02),(0,.84,-.04)],.014,4,M); [cz(s*.09,.92,.026,.17,.225,K,k) for s,k in ((-1,CE),(1,GR))]; toczka(.0,.512,-.03,[(.09,0),(.12,.20)],ZI,8); rura([(-.12,.71,-.03),(-.08,.80,-.03),(.08,.80,-.03),(.12,.71,-.03)],.006,4,M)
    rura([(.24,.02,-.22),(.24,1.22,.20)],.013,4,D); toczka(.24,0,-.22,[(.07,0),(.05,.10),(.02,.16)],EM,6)
@m
def c_rury(): # pion instalacyjny przy ścianie: cztery rury od podłogi do stropu, obejmy, zawory, jedna w otulinie
    for x,r,k in ((-1.0,.07,EM),(-.55,.11,KO),(-.05,.05,ZI),(.30,.05,BO),(.85,.14,ST)):
        obrot([(r,0),(r,3.2),(0,3.2)],x,.02,8,K,k)
        for y in (.75,2.65): obrot([(r,y-.03),(r+.014,y-.025),(r+.014,y+.025),(r,y+.03)],x,.02,8,M,CI); p(x-.02,x+.02,y-.02,y+.02,.02+r*.9,.2,M,0,CI)
    for x,y,k in ((-.05,1.25,CE),(.30,1.05,CE),(-1.0,1.35,ZI)): cz(x,y,.03,-.13,-.03,M,CI); obrot([(.07,-.014),(.092,0),(.07,.014),(.07,-.014)],0,0,8,K,k,mac=lambda v,x=x,y=y:(x+v[0],y-v[2],-.13+v[1])); p(x-.07,x+.07,y-.01,y+.01,-.137,-.123,K,0,k); p(x-.01,x+.01,y-.07,y+.07,-.137,-.123,K,0,k)
    rura([(-.55,2.35,.02),(-.02,2.35,.02)],.045,5,K,KO); rura([(.30,.40,.02),(.85,.40,.02)],.045,5,K,BO); cz(.85,1.35,.07,-.16,-.11,K,JST); p(.846,.854,1.35,1.41,-.166,-.16,K,0,CE)
@m
def c_rozdzielnica(): # szafa rozdzielcza: dwoje drzwi, mierniki, lampki, dźwignia główna
    p(-.6,.6,.10,2.0,-.17,.20,K,.012,ZI); p(-.57,.57,0,.10,-.14,.18,K,0,CZ_,'d')
    for s in (-1,1): p(s*.295-.28,s*.295+.28,.14,1.96,-.19,-.168,K,.008,ZI,'t'); p(s*.03-.01,s*.03+.01,.95,1.12,-.215,-.19,M,0); [miernik(s*.295+q*.11,1.68,-.19,.07) for q in (-1,1)]; [cz(s*.295+q*.09,1.46,.022,-.21,-.19,K,k) for q,k in ((-1,CE),(0,OL),(1,EM))]; [p(s*.295-.16,s*.295+.16,.28+i*.06,.305+i*.06,-.195,-.189,K,0,CZ_,'t') for i in range(4)]
    p(-.36,-.23,1.05,1.32,-.20,-.19,M,0,CI,'t'); p(-.31,-.28,1.12,1.30,-.235,-.20,K,0,BO); [p(x-.03,x+.03,2.0-.001,2.0,-.05,.05,M,0,CI) for x in ()]
    przod([(.295,1.30),(.225,1.18),(.365,1.18)],-.197,-.19,K,0,PI); przod([(.30,1.28),(.275,1.235),(.295,1.235),(.285,1.195),(.315,1.245),(.295,1.245)],-.2,-.196,K,0,CZ_)
@m
def c_klimatyzator(): # centrala nawiewna: korpus na ramie, kratki, drzwiczki rewizyjne, króciec u góry
    p(-.95,.95,0,.10,-.36,.36,M,0,CI); p(-.94,.94,.10,1.82,-.38,.40,K,.015,EM); p(-.95,.95,.92,.96,-.39,.40,M,0,ST,'t'); p(-.24,.24,1.80,1.90,-.24,.24,M,0,ST)
    p(-.86,-.02,1.05,1.72,-.392,-.375,K,0,CS,'t'); [p(-.84,-.04,1.09+i*.10,1.14+i*.10,-.405,-.388,K,0,EM,'t',lambda v:(v[0],v[1],v[2])) for i in range(6)]
    p(.06,.86,1.05,1.72,-.395,-.378,K,.006,ZI,'t'); [p(x-.012,x+.012,1.3,1.48,-.42,-.395,M,0) for x in (.76,)]; [p(s*.46-.42,s*.46+.42,.18,.84,-.395,-.378,K,.006,EM,'t') for s in (-1,1)]; [p(s*.08-.012,s*.08+.012,.44,.60,-.42,-.395,M,0) for s in (-1,1)]
    miernik(.30,1.58,-.395,.07); cz(.52,1.58,.03,-.42,-.395,K,CZ_); [p(s*.94,s*.955,.3,.7,-.2,.2,K,0,CS) if s>0 else p(-.955,-.94,.3,.7,-.2,.2,K,0,CS) for s in (-1,1)]
@m
def c_pion_went(): p(-.185,.185,0,3.5,-.185,.185,M,0,JST,'gd'); [p(-.2,.2,y,y+.05,-.2,.2,M,0,ST) for y in (0,1.15,2.3,3.45)]
@m
def c_kanal_went(): # kanał pod stropem na cięgnach, kołnierze co 1,2 m, kratki nawiewne z obu boków
    p(-4.8,4.8,.02,.48,-.23,.23,M,.0,JST); [p(x-.02,x+.02,0,.5,-.25,.25,M,0,ST) for x in [-4.78+i*1.195 for i in range(9)]]
    for x in (-3.0,-.6,1.8,4.2): [p(x-.34,x+.34,.12,.38,s*.236-.008,s*.236+.008,K,0,CZ_) for s in (-1,1)]; [p(x-.33,x+.33,.15+i*.055,.175+i*.055,s*.243-.006,s*.243+.006,M,0,KO) for s in (-1,1) for i in range(4)]
    for x in (-4.2,-1.8,.6,3.0): [rura([(x,.5,s*.2),(x,1.8,s*.2)],.009,4,M,CI) for s in (-1,1)]; p(x-.02,x+.02,.49,.52,-.24,.24,M,0,CI)
# ================= RÓŻNE =================
@m
def c_tablica(): p(-.9,.9,.03,1.1,-.02,.04,D,.008); p(-.85,.85,.08,1.05,-.026,-.018,K,0,18,'t'); p(-.88,.88,0,.03,-.04,.04,D,0); [p(x,x+.08,.03,.045,-.03,-.015,K,0,k,'d') for x,k in ((-.5,EM),(-.35,EM),(-.2,CE))]; p(.3,.48,.03,.07,-.035,.0-.005,K,0,CS,'d'); [p(-.7,-.7+w,y,y+.012,-.028,-.024,K,0,KO,'t') for y,w in ((.85,.7),(.70,.95),(.55,.5))]; przod([(.45,.35),(.75,.35),(.60,.62)],-.028,-.024,K,0,KO); przod([(.48,.366),(.72,.366),(.60,.59)],-.030,-.026,K,0,18)
@m
def c_gablota(): # gablota z afiszami bez napisów: słońce, wieża, maska teatralna z brył
    p(-.5,.5,0,1.4,-.02,.04,D,.01); p(-.45,.45,.05,1.35,-.026,-.018,O,0,None,'t')
    p(-.40,.0,.55,1.28,-.031,-.025,K,0,EM,'t'); [przod([(-.2,.72),(-.2+cos(a-.12)*r,.72+sin(a-.12)*r),(-.2+cos(a+.12)*r,.72+sin(a+.12)*r)],-.034,-.03,K,0,BO) for a,r in ((.35,.19),(.96,.32),(1.57,.42),(2.18,.32),(2.79,.19))]; p(-.36,-.04,.60,.70,-.034,-.03,K,0,GR,'t')
    p(.06,.40,.80,1.28,-.031,-.025,K,0,GR,'t'); przod([(.14,1.18),(.32,1.18),(.33,1.03),(.23,.90),(.13,1.03)],-.034,-.03,K,0,EM); [przod([(.23+s*.055-.025,1.10),(.23+s*.055+.025,1.10),(.23+s*.055,1.075)],-.036,-.033,K,0,CZ_) for s in (-1,1)]
    p(.06,.40,.14,.72,-.031,-.025,K,0,PI,'t'); p(.19,.27,.22,.62,-.034,-.03,K,0,BO,'t'); p(.12,.34,.2,.24,-.034,-.03,K,0,CD,'t'); p(-.40,.0,.14,.48,-.031,-.025,K,0,KO,'t'); [p(-.35,-.06,.2+i*.06,.215+i*.06,-.033,-.03,K,0,CS,'t') for i in range(4)]
    [p(s*.475-.025,s*.475+.025,0,1.4,-.04,-.018,D,0,None,'t') for s in (-1,1)]; p(-.45,.45,1.35,1.4,-.04,-.018,D,0,None,'t'); p(-.45,.45,0,.05,-.04,-.018,D,0,None,'t')
@m
def c_witryna(): # chłodzona witryna: żłobkowany dół, pochylona szyba od gościa, dwie półki ciast
    zz=[(-.65+1.3*(i+q)/13,-.30+g) for i in range(13) for q,g in ((.02,.0),(.62,.0),(.72,.026),(.92,.026))]; wyciag(zz+[(.65,.30),(-.65,.30)],.08,.70,D,0); p(-.63,.63,0,.08,-.25,.28,K,0,CZ_,'d'); p(-.65,.65,.70,.76,-.34,.34,B,.012); p(-.65,.65,1.26,1.32,-.10,.34,D,.01)
    P=[(-.32,.76),(-.09,1.27),(.32,1.27),(.32,.76)]; [bok(P,s*.638-.006,s*.638+.006,'szklo',0) for s in (-1,1)]; bok([(-.325,.76),(-.10,1.27),(-.094,1.27),(-.319,.76)],-.63,.63,'szklo',0) if 0 else rura([(-.63,.765,-.32),(.63,.765,-.32)],.009,4,M)
    [rura([(s*.64,.765,-.32),(s*.64,1.27,-.09)],.009,4,M) for s in (-1,1)]; p(-.62,.62,1.03,1.045,-.08,.30,'szklo',0); p(-.6,.6,1.245,1.26,.0,.04,S,0); p(-.63,.63,.76,1.26,.315,.33,D,0)
    for i in range(4): x=-.45+i*.30; toczka(x,.76,-.05,[(.11,0),(.125,.012)],EM,8); toczka(x,.772,-.05,[(.09,0),(.09,.07)],(CD,EM,BO,PI)[i],8); kulka(x,.86,-.05,.016,CE,5)
    for i in range(5): x=-.48+i*.24; p(x-.07,x+.07,1.045,1.05,.02,.24,M,0,JST,'d'); p(x-.05,x+.05,1.05,1.10,.05,.21,K,.01,(PI,CD,EM,CD,BO)[i],'d')
@m
def c_lodowka(): # zaokrąglona, dwudrzwiowa, stalowe uchwyty
    p(-.34,.34,.06,1.69,-.26,.33,K,.045,EM); p(-.30,.30,0,.08,-.22,.30,K,0,CZ_,'d'); p(-.345,.345,1.20,1.68,-.315,-.25,K,.035,EM); p(-.345,.345,.10,1.18,-.315,-.25,K,.035,EM); [p(-.29,-.26,a,b,-.35,-.31,M,.006,JST) for a,b in ((1.26,1.46),(.86,1.12))]; [p(-.25,.25,.3+i*.25,.31+i*.25,.33,.345,K,0,CS) for i in range(5)]
@m
def c_warsztat(): # stół z imadłem, tablica narzędzi, szuflady i skrzynka
    p(-.8,.8,.80,.86,-.35,.35,D,.01); noga4(.74,.29,.81,.06,D); p(-.74,.74,.18,.205,-.29,.29,D,0); p(.18,.74,.45,.80,-.30,.28,D,0); szuf(.18,.74,(.46,.63,.79),-.304,D); p(-.8,.8,.86,1.45,.31,.35,D,.006); p(-.76,.76,.92,1.41,.302,.312,K,0,ZI,'t')
    p(-.66,-.46,.86,.93,-.26,-.06,M,.01,CI); p(-.64,-.48,.93,1.03,-.16,-.10,M,.006,CI); p(-.64,-.48,.93,1.03,-.27,-.21,M,.006,CI); rura([(-.56,.96,-.10),(-.56,.96,-.40)],.012,4,M); rura([(-.64,.96,-.39),(-.48,.96,-.39)],.008,4,M)
    p(-.55,-.53,1.05,1.32,.28,.30,D,0); p(-.60,-.48,1.30,1.35,.275,.30,M,0,CI); [p(x-.012,x+.012,1.1,1.3,.285,.302,M,0,JST) for x in (-.36,-.28,-.20)]; [p(x-.018,x+.018,1.28,1.36,.28,.302,K,0,CE) for x in (-.36,-.28)]; przod([(.0,1.10),(.34,1.20),(.34,1.28),(.0,1.14)],.292,.302,M,0,JST); p(.34,.45,1.16,1.30,.285,.302,D,0); p(.56,.70,1.05,1.3,.29,.302,M,0,CI)
    p(.05,.45,.86,1.0,-.08,.14,K,.01,BO); rura([(.12,1.0,.03),(.12,1.06,.03),(.38,1.06,.03),(.38,1.0,.03)],.009,4,M); p(-.6,-.1,.205,.42,-.2,.2,D,0); toczka(.0,.205,.05,[(.09,0),(.11,.18)],ST,8,M)
@m
def c_balustrada(): # moduł 1,44: dwa stalowe słupki, orzechowa poręcz do końca, trzy pręty i bordowa płycina
    p(-.72,.72,.985,1.05,-.04,.04,D,.014); [p(s*.60-.02,s*.60+.02,.02,.99,-.02,.02,M,0,CI) for s in (-1,1)]; [p(s*.60-.05,s*.60+.05,0,.025,-.05,.05,M,.0,CI,'d') for s in (-1,1)]; p(-.72,.72,.86,.885,-.012,.012,M,0,CI); p(-.72,.72,.10,.125,-.012,.012,M,0,CI); [p(x-.008,x+.008,.12,.865,-.008,.008,M,0,CI) for x in [-.66+i*.12 for i in range(12) if i not in ()]]
@m
def c_stos_krzesel(): # pięć krzeseł bankietowych wsuniętych jedno w drugie
    n0=0; W_.krzeslo(.46,.52,.84,W_.BORDO,'metal',z=.09); A=list(baza.CZ); n=5; baza.CZ.clear()
    for i in range(n):
        for c in A: 
            if i>0 and c[2]=='metal' and np.asarray(c[0])[:,1].min()>.1 and 0: continue
            baza.CZ.append((np.asarray(c[0])+np.array([0,i*.152,-i*.045]),*c[1:]))
@m
def c_stoly_zlozone(): # stoły ze złożonymi nogami na wózku
    p(-.80,.80,.10,.14,-.31,.31,M,0,CI); [p(s*.72-.02,s*.72+.02,.12,1.12,-.31,-.27,M,0,CI) for s in (-1,1)]; [W_.kolko(sx*.66,.05,sz*.24,.05,.03) for sx in (-1,1) for sz in (-1,1)]; rura([(-.72,1.1,-.29),(.72,1.1,-.29)],.016,4,M,CI)
    for i in range(4): z=-.22+i*.135; ma=lambda v,z=z:(v[0],v[1],v[2]+.06*(v[1]-.14)-.03); p(-.9,.9,.14,1.25-.0*i,z-.014,z+.014,D,.008,None,'',ma); rura([ma((-.70,1.10,z+.045)),ma((-.70,.40,z+.045)),ma((.05,.40,z+.045)),ma((.05,1.10,z+.045))],.014,4,M); p(-.86,.86,1.10,1.14,z+.014,z+.045,M,0,CI,'',ma)
@m
def c_toaletka(): # garderobiana: lustro w ramie z żarówkami, dwie szufladki
    blat8(.55,.225,.71,.745,D,.05); p(-.50,.50,.58,.71,-.185,.20,D,0); szuf(-.50,0,(.59,.70),-.19,D); szuf(0,.50,(.59,.70),-.19,D); nogi(.48,.18,.59,D,(.026,.015),.04)
    p(-.42,.42,.78,1.60,.17,.21,D,.012); p(-.33,.33,.86,1.52,.162,.172,'szklo',0,None,'t'); [p(s*.30-.03,s*.30+.03,.74,.80,.17,.21,D,0) for s in (-1,1)]
    for x,y in [(s*.375,.90+i*.19) for s in (-1,1) for i in range(4)]+[(-.19,1.56),(0,1.56),(.19,1.56)]: cz(x,y,.024,.135,.17,S)
    toczka(-.32,.745,-.02,[(.03,0),(.03,.06),(.012,.09)],BO,6); toczka(-.24,.745,.03,[(.025,0),(.02,.12)],EM,6); p(.15,.33,.745,.79,-.08,.05,K,.006,GR); toczka(.02,.745,-.06,[(.05,0),(.05,.03)],EM,8)
@m
def c_kominek(): # wolnostojący: lastrykowa misa paleniska, polana, stalowy okap na czterech prętach, przewód do sufitu
    obrot([(.58,0),(.60,.06),(.70,.10),(.70,.36),(.67,.39),(.50,.39),(.44,.27),(0,.27)],0,0,8,L); obrot([(.505,.391),(.44,.275),(0,.275)],0,0,8,K,CZ_)
    for a,y,l in ((.3,.33,.30),(1.5,.34,.28),(.9,.42,.27),(2.3,.44,.25)): rura([(cos(a)*l,y,sin(a)*l),(-cos(a)*l,y+.02,-sin(a)*l)],.055,5,D)
    for a in range(5): p(cos(a*1.3)*.16-.04,cos(a*1.3)*.16+.04,.27,.32,sin(a*1.3)*.16-.04,sin(a*1.3)*.16+.04,K,0,CE)
    obrot([(.60,1.22),(.66,1.22),(.66,1.30),(.20,1.98),(.17,2.05),(.17,3.22),(.23,3.24),(.23,3.30),(0,3.30)],0,0,8,M,CI); obrot([(0,2.0),(.16,1.94),(.60,1.27),(.60,1.22)],0,0,8,K,CZ_); obrot([(.665,1.225),(.672,1.23),(.672,1.29),(.665,1.295)],0,0,8,M,JST)
    for i in range(4): a=i*pi/2+pi/4; rura([(cos(a)*.60,.38,sin(a)*.60),(cos(a)*.60,1.26,sin(a)*.60)],.016,4,M,CI)
@m
def c_telewizor(): # odbiornik w orzechowej obudowie na szafce z nogami
    p(-.55,.55,.16,.52,-.23,.23,D,.01); drzw(-.55,.0,.18,.50,-.234,1); p(.02,.53,.19,.49,-.236,-.228,K,0,CZ_,'t'); p(.02,.53,.33,.35,-.236,-.22,D,0); ksiazki(.06,.48,.19,-.236,-.23,.12,np.random.default_rng(2)) if 0 else None; nogi(.50,.20,.17,D,(.028,.016),.05)
    p(-.42,.42,.54,1.18,-.20,.06,D,.02); p(-.37,.37,.52,.55,-.16,.04,D,0); bok([(.06,.60),(.06,1.12),(.22,1.0),(.22,.70)],-.32,.32,K,.01,CI); p(-.38,.20,.60,1.13,-.215,-.195,K,.012,EM,'t'); p(-.345,.165,.64,1.09,-.235,-.21,K,.03,CS,'t'); p(.23,.39,.60,1.13,-.208,-.198,K,0,CZ_,'t'); [cz(.31,1.05-i*.10,.032,-.235,-.205,M,JST) for i in range(2)]; [p(.25,.37,.63+i*.035,.645+i*.035,-.213,-.206,M,0,ST,'t') for i in range(7)]
    rura([(0,1.18,.0),(-.16,1.20+.0,.0)],.004,4,M)
if __name__=='__main__': arkusz('C')
