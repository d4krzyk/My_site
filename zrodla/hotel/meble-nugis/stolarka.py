# STOLARKA: części, które się naprawdę łączą (rama, noga wyrastająca z ramy, szuflada w otworze, tapicerka ze szwem). Uzupełnia baza2.py; pisz: from stolarka import *
from baza2 import *
SZ=K['czern']   # ciemna szczelina
def obrys(wp,d,r=.05,wt=None,luk=(0,0,0)):  # obrys z góry [(x,z)]: wp pół szerokości z przodu, wt z tyłu (trapez), d pół głębokości, r ścięcie naroży, luk=(przód,tył,boki): wygięcie krawędzi na zewnątrz
    wt=wp if wt is None else wt; q=r/(2*d); a=wp+(wt-wp)*q; b=wt+(wp-wt)*q; m=(wp+wt)/2+luk[2]
    return [(a,-d+r),(m,0),(b,d-r),(wt-r,d),(0,d+luk[1]),(-wt+r,d),(-b,d-r),(-m,0),(-a,-d+r),(-wp+r,-d),(0,-d-luk[0]),(wp-r,-d)]
def odsun(P,o):   # obrys zmniejszony o o (ujemne: powiększony), równolegle do krawędzi
    P=np.array(P,float); n=len(P); O=[]; s=1 if sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n))>0 else -1
    for i in range(n):
        a=P[i]-P[i-1]; b=P[(i+1)%n]-P[i]; a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); na=s*np.array([-a[1],a[0]]); nb=s*np.array([-b[1],b[0]]); m=na+nb; O.append(tuple(P[i]+m*o/max(.35,1+np.dot(na,nb))))
    if any(np.dot(np.subtract(O[(i+1)%n],O[i]),P[(i+1)%n]-P[i])<=0 for i in range(n)):   # krótka krawędź by się wywinęła: zmniejsz proporcjonalnie do środka
        c=(P.min(0)+P.max(0))/2; h=(P.max(0)-P.min(0))/2; O=[tuple(c+(p-c)*np.maximum(.05,1-o/h)) for p in P]
    return O
def loft3(R,mat,kolor=None,kat=38,mac=None,dol=True,gora=True): # jak loft, ale pierścienie to pełne punkty (x,y,z)
    m=len(R[0]); V=[tuple(p) for r in R for p in r]; F=[[i*m+k,(i+1)*m+k,(i+1)*m+(k+1)%m,i*m+(k+1)%m] for i in range(len(R)-1) for k in range(m)]
    if dol: F.append(list(range(m)))
    if gora: F.append([(len(R)-1)*m+k for k in range(m)][::-1])
    if mac: V=[mac(v) for v in V]
    if dol and gora:   # sama pilnuje, żeby ścianki patrzyły na zewnątrz
        W=np.array(V); W=W-W.mean(0)
        if sum(np.dot(W[f[0]],np.cross(W[f[i]],W[f[i+1]])) for f in F for i in range(1,len(f)-1))<0: F=[f[::-1] for f in F]
    dodaj(V,F,mat,None,kat,kolor)
def warstwy(obr,Y,mat,kolor=None,kat=38,mac=None,dol=True): loft([(y,odsun(obr,o)) for y,o in Y],mat,kolor,kat,mac,dol)  # Y: [(wysokość, wcięcie)…] profil krawędzi rzeźbiony ręcznie
def blat(obr,y0,y1,mat='drewno',kolor=None,mac=None): h=y1-y0; warstwy(obr,[(y0,h*.62),(y0+h*.42,h*.10),(y1-h*.28,0),(y1,h*.22)],mat,kolor,30,mac)   # podcięty od spodu: wygląda lżej i nie jak klocek
def deska(obr,g,mat='drewno',kolor=None,f=.012,mac=None,kat=38):  # deska o DOWOLNYM obrysie [(x,y)] (także z wycięciami i łukiem), grubość g wokół z=0
    obr=[q for i,q in enumerate(obr) if math.dist(q,obr[i-1])>1e-5]; f=min(f,g*.38); bm=bmesh.new(); A=[bm.verts.new((x,y,-g/2)) for x,y in obr]; B=[bm.verts.new((x,y,g/2)) for x,y in obr]; n=len(obr)
    for i in range(n): bm.faces.new([A[i],A[(i+1)%n],B[(i+1)%n],B[i]])
    p=bm.faces.new(A[::-1]); t=bm.faces.new(B)
    if f>0: bmesh.ops.bevel(bm,geom=[e for q in (p,t) for e in q.edges],offset=f,segments=1,profile=.5,affect='EDGES',clamp_overlap=True)
    bmesh.ops.triangulate(bm,faces=[q for q in bm.faces if len(q.verts)>4]); bmesh.ops.join_triangles(bm,faces=[q for q in bm.faces if len(q.verts)==3],angle_face_threshold=.01,angle_shape_threshold=3.1)
    if mac:
        for v in bm.verts: v.co=mac(tuple(v.co))
    sciany(bm); z_bm(bm,mat,kat,kolor)
def pasek(P,h,g,mat='drewno',kolor=None,f=.012,kat=38,H=None): # gięta listwa: przekrój h (pion) x g (grubość) prowadzony po punktach (x,y,z); H: wysokości w punktach
    P=[np.array(p,float) for p in P]; R=[]; f=min(f,.38*g,.38*min(H or [h]))
    for i,p in enumerate(P):
        d=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; d/=np.linalg.norm(d); b=np.cross(d,[0,1,0]); l=np.linalg.norm(b); b=b/l if l>.02 or not i else b0; b=-b if i and np.dot(b,b0)<0 else b; b=b-d*np.dot(b,d); b/=np.linalg.norm(b); b0=b; u=np.cross(b,d); q=H[i] if H else h
        R.append([p+b*x+u*y for x,y in ((g/2,-q/2+f),(g/2,q/2-f),(g/2-f,q/2),(-g/2+f,q/2),(-g/2,q/2-f),(-g/2,-q/2+f),(-g/2+f,-q/2),(g/2-f,-q/2))])
    loft3(R,mat,kolor,kat)
def noga2(x,z,h,a=.07,kop=.05,mat='drewno',kolor=None,stopka='listwa',y0=0):  # noga wyrastająca z narożnika ramy: u góry prosta kostka, niżej załamanie na zewnątrz i zwężenie, na końcu stopka. (x,z): ZEWNĘTRZNY narożnik ramy
    sx=1 if x>0 else -1; sz=1 if z>0 else -1; kd=min(kop*.75,h*.14)
    def ring(y,g,o): X=[x+sx*o,x+sx*(o-g)]; Z=[z+sz*o,z+sz*(o-g)]; q=[(X[0],y,Z[0]),(X[1],y,Z[0]),(X[1],y,Z[1]),(X[0],y,Z[1])]; return q if sx*sz<0 else q[::-1]
    k=min(.05,h*.22); top=h-min(.10,h*.35)
    R=[ring(y0+k,a*.60,kd*.86),ring(y0+h*.34,a*.76,kd*.60),ring(y0+top,a,0),ring(y0+h,a,0)]; pr=(lambda R:R) 
    R=[r if np.cross(np.subtract(r[1],r[0]),np.subtract(r[2],r[1]))[1]<0 else r[::-1] for r in R]; loft3(R,mat,kolor,30)
    S=[ring(y0,a*.54,kd),ring(y0+k,a*.60+.004,kd*.80+.002)]; S=[r if np.cross(np.subtract(r[1],r[0]),np.subtract(r[2],r[1]))[1]<0 else r[::-1] for r in S]; loft3(S,stopka or mat,None if stopka else kolor,30)
def rama(px,pz,y0,y1,a=.07,g=.03,luk=.025,h=None,kop=.05,mat='drewno',kolor=None,stopka='listwa',boki='ptlr',cof=.008):  # stelaż: cztery nogi + deski między nimi, dolna krawędź desek wygięta w łuk. y0,y1: wysokość desek; nogi sięgają od podłogi do y1
    for sx in (-1,1):
        for sz in (-1,1): noga2(sx*px,sz*pz,h or y1,a,kop,mat,kolor,stopka)
    y1=y1-.004   # deski 4 mm niżej niż nogi: nic nie leży w jednej płaszczyźnie
    def d(L): return [(-L,y1),(-L,y0-.005),(-L*.82,y0),(-L*.45,y0+luk),(L*.45,y0+luk),(L*.82,y0),(L,y0-.005),(L,y1)]
    if 'p' in boki: deska(d(px-a+.01),g,mat,kolor,.006,lambda p:(p[0],p[1],p[2]-pz+cof+g/2))
    if 't' in boki: deska(d(px-a+.01),g,mat,kolor,.006,lambda p:(p[0],p[1],p[2]+pz-cof-g/2))
    for c,s in (('l',-1),('r',1)):
        if c in boki: deska(d(pz-a+.01),g,mat,kolor,.006,lambda p,s=s:(-p[2]+s*(px-cof-g/2),p[1],p[0]))
def skrzynia(x0,x1,y0,y1,z0,z1,otw,mat='drewno',kolor=None,gr=.03,r=.03):  # korpus z PRAWDZIWYMI otworami na szuflady i drzwiczki: otw=[(x0,x1,y0,y1)]; w głębi ciemna szczelina
    c,d=(x0+x1)/2,(z0+gr*.5+z1)/2; loft([(y,[(c+x,d+z) for x,z in odsun(obrys((x1-x0)/2,(z1-z0-gr*.5)/2,r),o)]) for y,o in ((y0,.012),(y0+.014,0),(y1-.014,0),(y1,.012))],mat,kolor,30)
    sciana('x',z0+gr/2,x0,x1,y0,y1,gr,otw,mat,.007)
    if kolor is not None: CZ[-1]=(*CZ[-1][:5],kolor)
    for a,b,e,f in otw: klocek(a-.004,b+.004,e-.004,f+.004,z0+gr*.28,z0+gr*.6,'kolory',SZ)
def szuflada(x0,x1,y0,y1,z,mat='drewno',kolor=None,uch='pol',ku=None,s=.007,wyp=.010): # lico wpuszczone w otwór ze szczeliną s, wystaje o wyp ponad ramę z; uch: 'pol' półokrągła muszla, 'gal' gałka, 'pion' uchwyt pionowy (prawy), 'pionl' (lewy), None
    w,h,cx,cy=(x1-x0)/2-s,(y1-y0)/2-s,(x0+x1)/2,(y0+y1)/2; loft([(q,odsun([(cx+a,cy+b) for a,b in ((w,-h+.012),(w,h-.012),(w-.012,h),(-w+.012,h),(-w,h-.012),(-w,-h+.012),(-w+.012,-h),(w-.012,-h))],o)) for q,o in ((-.02,0),(wyp*.35,0),(wyp,.014))],mat,kolor,30,lambda p:(p[0],p[2],z-p[1]),False)
    zl=z-wyp
    if uch=='pol': muszla(cx,cy+min(.02,h*.25),zl,min(.075,w*.42),ku)
    elif uch=='gal': galka2(cx,cy,zl,.026,ku)
    elif uch in('pion','pionl'): x=(x1-.055) if uch=='pion' else (x0+.055); listewka(x,cy,zl,min(.13,h*.5),ku)
def muszla(x,y,z,w,kolor=None,mat=None):  # chwyt szuflady: ścięta półmuszla, palce wchodzą od dołu
    m=mat or('listwa' if kolor is None else 'kolory'); O=[(-w,.018),(-w*.72,-.022),(w*.72,-.022),(w,.018)]; I=[(-w*.80,.016),(-w*.55,-.010),(w*.55,-.010),(w*.80,.016)]
    loft3([[(x+a,y+b,z+.004) for a,b in O],[(x+a,y+b*.9+.002,z-.026) for a,b in I]],m,kolor,25); 
def galka2(x,y,z,r=.026,kolor=None,mat=None):  # gałka na podkładce
    m=mat or('metal' if kolor is None else 'kolory'); toczone([(r*1.25,-.004),(r*1.25,.004),(r*.5,.006),(r*.5,.018),(r,.028),(r*.86,.044),(0,.048)],m,kolor,8,mac=lambda p:(x+p[0],y+p[2],z-p[1]),kat=45)
def listewka(x,y,z,l,kolor=None,mat=None): # pionowy, rzeźbiony uchwyt na dwóch nóżkach
    m=mat or('listwa' if kolor is None else 'kolory')
    for s in (-1,1): klocek(x-.009,x+.009,y+s*l*.62-.012,y+s*l*.62+.012,z-.022,z+.004,m,kolor)
    deska([(a,b) for a,b in ((-.012,-l),(.012,-l),(.019,-l*.5),(.019,l*.5),(.012,l),(-.012,l),(-.019,l*.5),(-.019,-l*.5))],.016,m,kolor,.005,lambda p:(x+p[0],y+p[1],p[2]+z-.026))
def lamowka(P,r=.010,mat='obicie',kolor=None): rurka([*P,P[0],P[1]] ,r,mat,kolor,4,False)  # szew/lamówka po zamkniętej linii punktów (x,y,z)
def siedzisko(obr,y0,y1,mat='obicie',kolor=None,mac=None,puch=.035,szew=True,ks=None): # poduszka szyta: ścianka boczna, szew u góry i u dołu, wypchany środek opadający ku narożnikom
    h=y1-y0; c=np.mean(np.array(obr),0); M=mac or nic
    sk=lambda k:[tuple(c+(np.array(p)-c)*k) for p in obr]; m_=min(np.ptp(np.array(obr),0))/2; k1=1-.030/m_; k2=1-min(.09,.40*m_)/m_
    loft([(y0,sk(k1)),(y0+h*.18,sk(1)),(y0+h*.5,sk(1+.006/m_)),(y1-h*.18,sk(1)),(y1,sk(k1)),(y1+puch*.72,sk(k2)),(y1+puch,sk(k2*.45))],mat,kolor,75,mac)
    if szew: lamowka([M((x,y1-h*.10,z)) for x,z in odsun(obr,.004)],.011,mat if ks is None else 'kolory',kolor if ks is None else ks)
