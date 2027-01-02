# Ościeżnice, skrzydła i drzwi.json (uruchamia czesci.py). Siatki są wspólne dla jednakowych drzwi, obiekty to kopie
FU,PR,SK=FUTRYNA,PROG,SKRZYDLO
def osciez(w,h,t):
    """stalowa ościeżnica obejmująca mur o grubości t; w, h: światło; lokalnie: x wzdłuż ściany (0 = środek), y w poprzek, z w górę. Otwarta tylko tam, gdzie styka się z murem."""
    a,n,s,fz=FU['w_otw'],FU['na_mur'],FU['wyst'],FU['faz']; d=t/2; P=[(-n-a,d-.004),(-n-a,d+s-fz),(-n-a+fz,d+s),(-fz,d+s),(0,d+s-fz)]; P=P+[(u,-v) for u,v in P[::-1]]   # przekrój: u=0 lico światła, ujemne w głąb muru
    V,F=[],[]
    for u,v in P: V+=[(-w/2+u,v,-.01),(-w/2+u,v,h-u),(w/2-u,v,h-u),(w/2-u,v,-.01)]
    for i in range(len(P)-1):
        for j in range(3): k=i*4+j; F.append((k,k+1,k+5,k+4))
    m=bpy.data.meshes.new('oscieznica'); m.from_pydata(V,[],F); m.materials.append(mat('futryna|detale')); m.update()
    if m.polygons[(len(P)//2-1)*3].normal.x<0: m.flip_normals()
    return m
def pudlo(V,F,a,b,c,d,e,f,bez=''):
    k=len(V); V+=[(x,y,z) for z in(e,f) for x,y in((a,c),(b,c),(b,d),(a,d))]; S_=dict(d=(0,3,2,1),g=(4,5,6,7),f=(0,1,5,4),p=(1,2,6,5),t=(2,3,7,6),l=(3,0,4,7)); F+=[tuple(k+i for i in q) for n,q in S_.items() if n not in bez]
def klamka(V,F,w,z):
    """szyld, trzpień i uchwyt po obu stronach skrzydła; uchwyt skierowany do zawiasu"""
    x=w-.07
    for y,s in((0,1),(-SK['gr'],-1)):
        for a,b,c,d,e,f,bez in((x-.018,x+.018,0,.006,z-.09,z+.05,'f'),(x-.009,x+.009,.006,.036,z-.009,z+.009,'ft'),(x-.11,x+.012,.036,.05,z-.01,z+.01,'')):
            A,B_=sorted((y+s*c,y+s*d)); pudlo(V,F,a,b,A,B_,e,f,bez if s>0 else bez.translate(str.maketrans('ft','tf')))
def skrzydlo(w,h,kl=True):
    """zawias w (0,0); skrzydło leży wzdłuż +x, grubość w -y..0"""
    gr,e=SK['gr'],.005; q=bmesh.new(); bmesh.ops.create_cube(q,size=1); bmesh.ops.scale(q,vec=(w,gr,h),verts=q.verts); bmesh.ops.translate(q,vec=(w/2,-gr/2,h/2+.015),verts=q.verts); bmesh.ops.bevel(q,geom=[x for x in q.edges if abs(x.verts[0].co.y-x.verts[1].co.y)<1e-6],offset=e,segments=1,affect='EDGES',profile=.5)
    m=bpy.data.meshes.new('skrzydlo'); q.to_mesh(m); q.free(); m.materials.append(mat('skrzydlo|detale'))
    if kl:
        V=[v.co[:] for v in m.vertices]; F=[tuple(f.vertices) for f in m.polygons]; n=len(F); klamka(V,F,w,min(1.035,h/2)); m=bpy.data.meshes.new('skrzydlo'); m.from_pydata(V,[],F); m.materials.append(mat('skrzydlo|detale')); m.materials.append(mat('klamka|detale-stal')); m.polygons.foreach_set('material_index',[0]*n+[1]*(len(F)-n))
    m.update(); return m
SI={}
def wsp(kl,fn,naz):
    if kl not in SI: m=fn(); m.name=naz; uvki(m); m.shade_flat(); SI[kl]=m
    return SI[kl]
def rogi(x,z,w,d,ob): a=math.radians(ob); c,s=math.cos(a),math.sin(a); return [(x+i*w/2*c+j*d/2*s,z-i*w/2*s+j*d/2*c) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
def sat(A,Bq,e=.005):
    for Q in(A,Bq):
        for i in range(4):
            p,q=Q[i],Q[(i+1)%4]; nx,nz=q[1]-p[1],p[0]-q[0]; l=math.hypot(nx,nz) or 1; a=[(x*nx+z*nz)/l for x,z in A]; b_=[(x*nx+z*nz)/l for x,z in Bq]
            if max(a)<=min(b_)+e or max(b_)<=min(a)+e: return False
    return True
def przec(P,o,c,a,b_):
    k=1 if o=='x' else 0
    return any((p[k]-c)*(q[k]-c)<=0 and p[k]!=q[k] and a-.05<p[1-k]+(q[1-k]-p[1-k])*(c-p[k])/(q[k]-p[k])<b_+.05 for p,q in zip(P,P[1:]))
OTWS=collections.defaultdict(list); DRZ=[]; ST=collections.Counter(); BR=[]
for D_ in Q_['OTW']:
    p,o,c,a,b_,h,t,typ=[D_[k] for k in('p','o','c','a','b','h','t','typ')]; y=Y(p); w=R(b_-a); m_=(a+b_)/2; X=(m_,c) if o=='x' else (c,m_); el=h<1.5; gosc=any(gq and przec(P,o,c,a,b_) for P,gq in MB['trasy'].get(str(p),[])); tr_=any(przec(P,o,c,a,b_) for P,gq in MB['trasy'].get(str(p),[]))
    winda=typ=='winda' or (typ=='d' and o=='z' and c==.2); e=dict(pietro=p,typ='winda' if winda else 'wrota' if typ=='w' else 'przejscie' if typ=='p' else 'klapa' if el else 'drzwi',x=R(X[0]),z=R(X[1]),os=o,szer_mur=w,wys_mur=R(h),mur=t,szer=w,wys=R(h),gosc=gosc,zewn=D_['zewn']); 
    if typ!='p':
        cw,ch=R(w-2*FU['w_otw']),R(h-FU['w_otw']); e.update(szer=cw,wys=ch); rot=0 if o=='x' else math.pi/2; M=wsp(('o',cw,ch,t),lambda:osciez(cw,ch,t),'oscieznica-%.2fx%.2f-mur%.2f'%(cw,ch,t)); ob_=obiekt_=bpy.data.objects.new('oscieznica-%s-%s%.2f-%.2f'%(p,o,c,m_),M); ob_.location=(X[0]-12.5,X[1],y); ob_.rotation_euler.z=rot; KO['stolarka'].objects.link(ob_); ob_['pietro']=p; CZ.append(ob_); ST['ościeżnice']+=1
        ile=2 if winda or cw>1.15 else 1; sw=R((cw-SK['luz']*(ile+1))/ile); sh=R(ch-.022); SM=wsp(('s',sw,sh,winda),lambda:skrzydlo(sw,sh,not winda),('skrzydlo-windy' if winda else 'skrzydlo')+'-%.2fx%.2f'%(sw,sh))
        # przeszkody dla otwartego skrzydła: ściany, inne otwory, meble
        SC_=[(q['o'],q['c'],q['a'],q['b'],q['t'],q['h']) for q in PL['pietra'].get(str(p),{'sciany':[]})['sciany']] if p<34 else [(r[0],r[1],r[2],r[3],r[4],r[5]) for r in PAW]; ME=[rogi(*r[:5]) for r in MB['meble'].get(str(p),[])]+[[(k[0],k[4]),(k[1],k[4]),(k[1],k[5]),(k[0],k[5])] for k in KANAL if k[6]==p and k[2]<2.3]
        if p==34: SC_.append(('x',28.4,10.9,14.3,.02,[]))
        def swiat(u,v): return (m_+u,c+v) if o=='x' else (c-v,m_+u)     # u wzdłuż ściany, v w poprzek (obrót 90° jak rotation z)
        def wolne(R_):
            for oo,cc,aa,bb,tt,hh in SC_:
                if oo==o and abs(cc-c)<1e-6: continue
                r=[(aa,cc-tt/2),(bb,cc-tt/2),(bb,cc+tt/2),(aa,cc+tt/2)] if oo=='x' else [(cc-tt/2,aa),(cc+tt/2,aa),(cc+tt/2,bb),(cc-tt/2,bb)]
                if sat(R_,r,.0005): return False
                for k in hh:     # nie stawać w świetle innych drzwi
                    if k[2]<=0 and k[3]>1.9:
                        r=[(k[0],cc-.5),(k[1],cc-.5),(k[1],cc+.5),(k[0],cc+.5)] if oo=='x' else [(cc-.5,k[0]),(cc+.5,k[0]),(cc+.5,k[1]),(cc-.5,k[1])]
                        if sat(R_,r): return False
            for oo,cc,aa,bb,tt,hh in SC_:
                if oo==o and abs(cc-c)<1e-6:
                    if not all(aa-.01<=(q[0] if o=='x' else q[1])<=bb+.01 for q in R_): 
                        if any(aa<=m_<=bb for _ in [0]): return False
                    for k in hh:
                        if k[2]<=0 and k[3]>1.9 and not k[0]-.1<m_<k[1]+.1:
                            r=[(k[0],cc-.3),(k[1],cc-.3),(k[1],cc+.3),(k[0],cc+.3)] if oo=='x' else [(cc-.3,k[0]),(cc+.3,k[0]),(cc+.3,k[1]),(cc-.3,k[1])]
                            if sat(R_,r): return False
            return not any(sat(R_,r) for r in ME) and not any(sat(R_,r,-.02) for r in OTWS[p])     # ani na innym otwartym skrzydle
        d=t/2+FU['wyst']+.006; best=None
        if not winda and not el and typ!='w':
            for kat in(180,90):          # 180: płasko na ścianie; 90: prostopadle, poza światłem przejścia
                for s in((1,-1) if ile==1 else (0,)):
                    for st in(1,-1):
                        L=[]
                        for z_ in((s,) if ile==1 else (-1,1)):
                            u=z_*(cw/2); g_=SK['gr']
                            if kat==180: r=[(u,st*d),(u+z_*sw,st*d),(u+z_*sw,st*(d+g_+.1)),(u,st*(d+g_+.1))]
                            else: r=[(u,st*d),(u+z_*(g_+.052),st*d),(u+z_*(g_+.052),st*(d+sw)),(u,st*(d+sw))]
                            L.append([swiat(*q) for q in r])
                        if all(wolne(r) for r in L): best=(kat,s,st); BL=L; break
                    if best: break
                if best: break
        otw=tr_ and gosc and best is not None and not D_['zewn']; e.update(skrzydla=ile,szer_skrzydla=sw,otwarte=bool(otw),kat=best[0] if best else 0,zawias=best[1] if best else 1,strona=best[2] if best else 1)
        if otw: OTWS[p]+=BL
        if gosc and not best and not winda and not D_['zewn']: BR.append((p,o,c,R(m_)))
        kat,s,st=best or (0,1,1)
        for z_ in((s,) if ile==1 else (-1,1)):
            ob_=bpy.data.objects.new('skrzydlo-%s-%s%.2f-%.2f%s'%(p,o,c,m_,'' if ile==1 else 'LP'[z_>0]),SM); u=z_*(cw/2)
            if not otw: # zamknięte w płaszczyźnie środka muru: od krawędzi z zawiasem ku środkowi otworu
                A,v0,ang=(u-z_*SK['luz'],SK['gr']/2,0) if z_<0 else (u-z_*SK['luz'],-SK['gr']/2,math.pi)
            elif kat==180: A,v0,ang=(u,st*(d+(SK['gr'] if st>0 else 0)),0) if z_>0 else (u,st*(d+(SK['gr'] if st<0 else 0)),math.pi)
            else: A,v0,ang=((u if (z_>0)==(st>0) and 0 else u+(z_*SK['gr'] if (z_>0)!=(st>0) else 0)),st*d,st*math.pi/2)
            if otw and kat==90: A=u if (z_>0)==(st<0) else u; A=(u+SK['gr'] if z_>0 else u) if st<0 else (u if z_>0 else u-SK['gr']); A=(u if st>0 else u+SK['gr']) if z_>0 else (u-SK['gr'] if st>0 else u)
            if otw and kat==180: ang+=st*z_*math.asin(.036/(sw-.07))     # skrzydło opiera się klamką prawie o ścianę
            wx=swiat(A,v0); ob_.location=(wx[0]-12.5,wx[1],y); ob_.rotation_euler.z=rot+ang; KO['stolarka'].objects.link(ob_); ob_['pietro']=p; CZ.append(ob_); ST['skrzydła '+('otwarte %d'%kat if otw else 'zamknięte')]+=1
    DRZ.append(e)
# kabiny toalet (bez stolarki) i główne wejście
for p,d_ in PL['pietra'].items():
    for w in d_['sciany']:
        for q in w['h']:
            if w['v1']<=2.06 and q[2]<=0 and q[4]=='d': DRZ.append(dict(pietro=int(p),typ='kabina',x=R((q[0]+q[1])/2 if w['o']=='x' else w['c']),z=R(w['c'] if w['o']=='x' else (q[0]+q[1])/2),os=w['o'],szer_mur=R(q[1]-q[0]),wys_mur=R(q[3]),mur=w['t'],szer=R(q[1]-q[0]),wys=R(q[3]),gosc=False,zewn=False))
x0,x1,hh=WEJSCIE['otwor']; DRZ+=[dict(pietro=0,typ='wejscie',x=WEJSCIE['os'],z=z,os='x',szer_mur=R(x1-x0),wys_mur=hh,mur=t,szer=R(x1-x0),wys=hh,gosc=True,zewn=z<1) for z,t in((.15,.3),(3.3,.2))]
json.dump(dict(opis='x w prawo, z w głąb, metry; os: kierunek ściany (x = ściana biegnie wzdłuż x); szer, wys: światło po wykończeniu; szer_mur, wys_mur: otwór w murze; skrzydła otwarte tylko na trasach gości',drzwi=DRZ),open(K_+'drzwi.json','w'),ensure_ascii=False,indent=0)
g('stolarka',dict(ST),'siatek',len(SI),'bez miejsca na otwarcie',BR)
