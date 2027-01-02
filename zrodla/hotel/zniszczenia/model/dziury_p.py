# wykonywane w siatka2.py przed stropami: dziura nad windami, na każdym piętrze inny kształt i zasięg według planu
# x: szyb kończy się na 0,42; hol wind 0,42–8,2 × 22,74–27,36; wnęka 0,42–3,06 do 29,69; za ścianą z = 22,5 pokój (18–22,5)
from siatka import UTA,UWA
# piętro stropu: zasięg w prawo, w stronę pokoju (z), w stronę wnęki (z), jak bardzo nierówno; z < 22,5 znaczy, że pękła też ściana pokoju
ZAS={33:(6.9,20.3,27.1,.30),32:(3.4,23.1,29.2,.26),31:(4.8,22.9,26.9,.34),30:(2.7,19.6,26.7,.28),29:(7.5,23.0,27.1,.22),28:(3.1,23.2,26.9,.34),27:(5.6,22.95,27.1,.38),26:(2.8,23.1,28.7,.25),25:(4.0,18.9,26.9,.30),24:(3.0,23.2,26.8,.20),23:(6.2,22.9,27.1,.34),22:(3.6,20.9,27.0,.24),21:(2.7,23.2,26.9,.30),20:(5.1,23.0,29.0,.28),19:(3.4,23.1,26.9,.36),
 18:(7.3,18.6,27.1,.26),17:(4.4,23.0,26.9,.34),16:(2.9,23.2,28.9,.24),15:(3.8,20.1,26.9,.32),14:(5.9,22.9,27.1,.26),13:(2.8,23.2,26.8,.22),12:(4.9,22.95,27.1,.38),11:(3.2,19.2,26.9,.26),10:(2.7,23.1,26.9,.30),9:(6.6,22.9,28.6,.28),8:(3.3,23.1,26.9,.22),7:(4.3,20.4,27.0,.34),6:(2.9,23.2,26.9,.26),5:(5.4,22.95,27.1,.32),4:(3.5,23.1,29.1,.26),3:(6.1,19.5,27.1,.30),2:(4.0,22.9,27.1,.24)}
RDZ=box(-.5,23.55,2.35,26.35)      # tędy wpada światło: wolne na każdym piętrze
LOB=unary_union([box(.42,22.74,8.2,27.36),box(.42,27.3,3.06,29.69)])
def sas(p):      # pokój za ścianą holu: prawdziwy obrys z planu
    z=[f for r in P[p]['R'] for f in r['F'] if f[0]<1<3<f[1] and f[2]<21.4<f[3]]
    return (z[0][0],min(7.25,z[0][1]),max(17.6,z[0][2]),22.5) if z else (.42,7.25,17.6 if p<33 else 18.0,22.5)
def UPI(p):
    if p==34: return UTA
    if p==1: return US
    xm,z0,z1,am=ZAS[p]; R=np.random.default_rng(900+p*7); pok=z0<22.5; cx,cz=.7,25.0; O=[]; n=15+p%4; wsp=sas(p) if pok else None
    a0=R.random()*6.28; A=np.sort((np.arange(n)+.75*R.random(n))/n*6.2832)
    for a in A:
        c,s=math.cos(a),math.sin(a); r=min((xm-cx)/c if c>1e-3 else 99,(z1-cz)/s if s>1e-3 else 99,(cz-z0)/-s if s<-1e-3 else 99,1.6/-c if c<-1e-3 else 99); O.append((cx+c*r*(1-am*R.random()),cz+s*r*(1-am*R.random())))
    g=unary_union([Polygon(O).buffer(0),RDZ]); ob=box(-.5,23.02,7.95,27.14)
    if z1>27.4: ob=unary_union([ob,box(-.5,26,2.86,29.45)])
    if pok: ob=unary_union([ob,box(.62,max(z0,wsp[2]+.25),min(xm,wsp[1]-.3,4.6),23.1)]); g=unary_union([g,Polygon([(.75,23.4),(.9+R.random()*.3,z0+.9),(1.5+R.random()*.5,z0+.1),(2.3+R.random()*.4,z0+.35),(min(xm,4.4)-.2*R.random(),z0+1.1+.5*R.random()),(min(xm,4.4)-.5-.4*R.random(),22.2),(2.9,23.6)]).buffer(0)])
    g=g.intersection(ob).simplify(.10); return max(zl(g),key=lambda q:q.area)
UPY={p:UPI(p) for p in range(1,35)}
SZR={}      # piętra z rozbitą ścianą pokoju: strop pod nogami albo nad głową sięga za ścianę
for p in range(1,34):
    q=[UPY[k].intersection(box(.4,10,9,22.5)) for k in(p,p+1) if k<34 and ZAS.get(k,(0,99))[1]<22.5]
    if q and p>1: SZR[p]=(sas(p),unary_union(q).bounds)
for q in PL:      # te części stropów rysuje szyb_r.py
    if q['r']=='s' and q['p']<34 and not q['zos'].is_empty:
        p=q['p']; W_=[LOB.buffer(.12,join_style=2)]+[box(s_[0]-.02,s_[2]-.02,s_[1]+.02,22.76) for k in(p,p-1) if k in SZR for s_ in[SZR[k][0]]]; q['zos']=q['zos'].difference(unary_union(W_))
print('dziura nad windami: pola',[round(UPY[p].area,1) for p in range(1,35)],'rozbite pokoje',sorted(SZR))
