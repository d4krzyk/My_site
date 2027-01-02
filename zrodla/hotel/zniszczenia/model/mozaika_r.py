# MOZAIKA W HOLU PO 50 LATACH (w siatka2.py): woda odspoiła zaprawę, płaty odpadły po spękaniach; na ścianie zostały wyspy rysunku, reszta leży pod nią
def _moz_obraz():
    from scipy.ndimage import gaussian_filter as G
    im=np.asarray(Image.open(S+'chodh/www/h/mozaika.png').convert('RGB'),float)/255; h,w,_=im.shape; R=np.random.default_rng(12); yy,xx=np.mgrid[0:h,0:w]
    sz=(im@[.3,.59,.11])[...,None]; I=sz+(im-sz)*.66; d=((xx-268)/17.)**2+((yy-65)/19.)**2      # dłoń: wyblakły fiolet, ledwo widoczny
    m=np.clip(1.25-d,0,1)[...,None]*(np.clip((im[...,0]-im[...,1])*9,0,1))[...,None]; I=I*(1-m)+(sz*np.array([.95,.83,.99])*.90)*m
    n=G(R.random((h,w)),9); n=(n-n.mean())/n.std(); za=np.zeros((h,w))
    for _ in range(26): c=R.random()*w; s=3+9*R.random(); l=h*(.3+.8*R.random()); za=np.maximum(za,np.clip(1.2-((xx-c-4*np.sin(yy*.05+c))/s)**2,0,1)*np.clip(1-yy/l,0,1)*(.2+.35*R.random()))
    I=I*(1-.42*za[...,None])+np.array([.16,.15,.10])*.42*za[...,None]; I=((I-.38)*1.18+.47)*(.98+.06*n[...,None]); gr=np.clip((n-1.3)*1.2,0,1)[...,None]*.4; I=I*(1-gr)+np.array([.27,.29,.15])*gr
    I=I*.80+.20*I.mean((0,1))*np.array([1.02,.99,.90]); q=np.kron(R.random((h//6+1,w//6+1)),np.ones((6,6)))[:h,:w]>.93; I[q]=I[q]*.45+np.array([.40,.38,.33])*.45      # pojedyncze kostki, które wypadły
    Image.fromarray(((I*1.22).clip(0,1)*255).astype(np.uint8)).save('wyn/h-mozaika.png')
_moz_obraz(); HOL_T['h-mozaika']=os.path.abspath('wyn/h-mozaika.png')
MX0,MX1,MY0,MY1=9.,16.,3.95,6.14; RM_=np.random.default_rng(41); MP=lambda a:[(MX0+x/1600*7,MY1-y/520*(MY1-MY0)) for x,y in a]
WYS=[Polygon(MP(a)) for a in (
 [(715,38),(935,38),(930,200),(905,350),(890,452),(700,452)],      # hotel prawie cały
 [(1240,120),(1440,120),(1455,300),(1420,470),(1240,470)],[(960,300),(1120,300),(1130,200),(1250,195),(1250,470),(960,455)],      # chłodnia i czerwona hala z kominem
 [(1475,170),(1600,165),(1600,300),(1500,330)],
 [(40,230),(165,240),(185,520),(30,520)],[(185,70),(280,75),(290,330),(195,300)],[(295,105),(445,72),(455,215),(405,300),(300,330)],[(330,395),(460,400),(450,520),(320,520)],[(470,110),(590,95),(600,300),(500,330)])]
DZI=[Polygon(MP(a)) for a in ([(286,92),(392,112),(384,208),(296,214)],[(715,215),(800,232),(792,325),(705,318)],[(1000,225),(1118,232),(1092,322),(1012,318)],[(1340,205),(1460,190),(1450,345),(1372,310)],[(20,215),(140,215),(150,262),(20,300)],[(820,40),(945,40),(945,150),(868,160)],[(330,470),(380,470),(372,530),(325,530)])]
DLO=Polygon(MP([(385,40),(450,40),(446,96),(424,91),(412,103),(392,99)]))      # górna połowa dłoni odpadła razem z płatem
PM_=np.c_[MX0+7*RM_.random(150),MY0+(MY1-MY0)*RM_.random(150)]; PAN=box(MX0,MY0,MX1,MY1)
KOM=[g.intersection(PAN) for g in shapely.get_parts(shapely.voronoi_polygons(shapely.MultiPoint(PM_),extend_to=PAN.buffer(1)))]; KOM=[g for g in KOM if g.geom_type=='Polygon' and g.area>1e-3]
ma=[any(w.buffer(-.02).intersection(g).area>.45*g.area for w in WYS) and not any(w.intersection(g).area>.38*g.area for w in DZI) for g in KOM]
MZO=unary_union([g.buffer(.002) for g,m in zip(KOM,ma) if m]).buffer(-.002).difference(DLO); MZO=[g for g in zl(MZO) if g.area>.045]
def moz_lico(V2): return np.c_[(V2[:,0]-MX0)/7,(V2[:,1]-MY0)/(MY1-MY0)]
GM=.040; ZS=12.438
# zaprawa: została na większej części ściany, miejscami odpadła razem z kostkami
ZAP=unary_union([g.buffer(.002) for g,m in zip(KOM,ma) if m or RM_.random()<.86]).buffer(-.002).simplify(.01)
for g in zl(ZAP,.03): V,T=troj(g); sciana(np.array([(x,y,ZS) for x,y in V]),T,[0,0,-1],'s-beton',V/1.1,(.92,.87,.75),'z',ID)
def plat_moz(g,pk,nl,tyl=False):      # płat: lico z rysunkiem, wyszczerbiony brzeg z zaprawy
    V,T=troj(g); sciana(np.array([pk(x,y,GM) for x,y in V]),T,nl,'h-mozaika',moz_lico(V),(1.,1.,1.),'n',ID)
    if tyl: sciana(np.array([pk(x,y,0) for x,y in V]),T,-np.array(nl),'s-beton',V/1.1,(.66,.62,.54),'n',ID)
    for r in [g.exterior]+list(g.interiors):
        R=np.array(r.coords)
        for a,b in zip(R,R[1:]):
            if np.hypot(*(b-a))<.004: continue
            m=(a+b)/2; d=np.array([b[1]-a[1],a[0]-b[0]]); d/=np.hypot(*d); d=-d if g.contains(Point(m+d*.004)) else d; s=d*.012; P_=np.array([pk(*a,GM),pk(*b,GM),pk(*(b+s),0),pk(*(a+s),0)]); sciana(P_,np.array([[0,1,2],[0,2,3]]),np.array(pk(*(m+d),0))-np.array(pk(*m,0)),'przelom',np.array([[0,0],[.3,0],[.3,.04],[0,.04]]),(.74,.69,.60),'n',ID)
for g in MZO: plat_moz(g.simplify(.006),lambda x,y,w:(x,y,ZS-.002-w),[0,0,-1])
# na podłodze: płaty, które odpadły, leżą pod ścianą po obu stronach przejścia
lez=[]; BRK=[g for g,m in zip(KOM,ma) if not m and g.area>.03]; RM_.shuffle(BRK); gr_=[]
for g in BRK[:60]:      # po 1–3 sąsiednie komórki w jednym płacie
    s=[g]+[h for h,m in zip(KOM,ma) if not m and h is not g and h.buffer(.01).intersection(g).area>.0012][:int(RM_.integers(0,2))]; u=unary_union([h.buffer(.002) for h in s]).buffer(-.002)
    if u.geom_type=='Polygon' and not any(u.intersects(q) for q in gr_): gr_.append(u.simplify(.006))
for g in gr_:
    if len(lez)>21: break
    c=np.array(g.centroid.coords[0])
    for _ in range(12):
        x=c[0]+RM_.normal()*.5; z=12.05-RM_.exponential(.75); a=RM_.random()*6.283; ca,sa=math.cos(a),math.sin(a); f=lambda X,Y:(x+(X-c[0])*ca-(Y-c[1])*sa,z+(X-c[0])*sa+(Y-c[1])*ca); o=Polygon([f(*q) for q in g.exterior.coords]).buffer(.03); b=o.bounds
        if b[0]<7.6 or b[2]>17.35 or b[3]>12.30 or b[1]<9.2 or b[0]<13.55 and b[2]>11.35 or any(o.intersects(q) for q in lez) or o.intersects(UH.buffer(.15)): continue
        lez.append(o); od=RM_.random()<.68; t1,t2=(RM_.random(2)-.5)*.10
        plat_moz(g,lambda X,Y,w:(f(X,Y)[0],.012+(w if od else GM-w)+.06+(X-c[0])*t1+(Y-c[1])*t2-.045,f(X,Y)[1]),[0,1 if od else -1,0],True); break
for _ in range(70):
    x,z=7.7+9.6*RM_.random(),12.25-RM_.exponential(.55)
    if abs(x-12.5)>1.05 and z>9 and not any(q.contains(Point(x,z)) for q in lez): grz(x,.015,z,.035+.05*RM_.random(),((.36,.44,.46),(.62,.58,.48),(.42,.40,.24),(.50,.30,.24))[RM_.integers(4)])
# rama: dół i lewy bok trzymają się ściany, kawałek górnej listwy spadł i opiera się o ścianę
kosc(MX0-.12,MX0,MY0-.02,MY1-.25,12.36,12.5,'mebel',(.20,.095,.085)); kosc(MX0+2.6,MX1+.10,MY1,MY1+.12,12.36,12.5,'mebel',(.20,.095,.085))
print('mozaika: wyspy',len(MZO),'m2',round(sum(g.area for g in MZO),1),'z 15.3, płatów na podłodze',len(lez))
