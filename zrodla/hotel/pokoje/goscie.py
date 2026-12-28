# POKOJE GOŚCI: przyjęte rzuty (rzuty/dane.json) umeblowane kompletami PRL -> grupa „Pokoje gości” w pokoje.json
import json,math,sys,re
from gdump import *
K=D['K']; import pickle,numpy as np; SI={n:(np.array(v[0]),np.array(v[1])) for n,v in pickle.load(open('../test/d/b-P1.pkl','rb')).items()}
# drzwi za blisko narożnika: opaska musi mieć kawałek muru z obu stron (do przeniesienia do głównego planu razem z zmiany.json)
DRZ=[('x',17.8,10.615,10.64,11.60),('x',17.8,11.925,11.95,12.91),('x',17.8,30.375,30.40,31.36),('*',None,19.05,18.99,19.94),('*',None,5.95,5.915,6.925),('*',None,7.72,7.82,8.77),('*',None,15.6,15.675,16.625),('*',None,1.45,1.40,2.35),('*',None,11.4,11.46,12.41),('*',None,9.15,9.17,10.12),('*',None,5.4,5.45,6.40)]; zm_=set()
for f_ in 'ABCV':
    for w_ in D['O'][f_]['W']:
        for h_ in w_['h']:
            for _,c_,a_,n0,n1 in DRZ:
                if h_[4] in 'dq' and abs(h_[0]-a_)<.004 and (c_ is None or abs(w_['c']-c_)<.01) and h_[1]-h_[0]<1.2 and a_ not in(h_[-1],): h_[0],h_[1]=n0,n1; zm_.add((f_,w_['o'],w_['c'],a_)); break
print('przesunięte drzwi:',sorted(zm_))
for f_ in 'ABCV':   # ścianki łazienek przy tylnej ścianie domknięte (w rzucie została szpara 10 cm)
    for w_ in D['O'][f_]['W']:
        if 33.15<w_['b']<33.25: w_['b']=33.35
WY=json.load(open('wym.json')); q_=lambda x:round(float(x),3)
tyl=lambda r:(round(math.sin(math.radians(r)),6),round(math.cos(math.radians(r)),6))   # kierunek pleców mebla
# komplety: stary znacznik z rzutu -> nowy model
WSP=dict(b_wanna='p_wanna',b_wc='p_wc',b_umywalka='p_umywalka',b_recznik='p_recznik',b_prysznic='p_prysznic',b_wannaV='p_wanna_v',b_fortepian='p_fortepian',b_taboret_f='p_taboret_f',b_biurkoD='p_vip_biurko',b_fotel_biur='p_fotel_b',b_telefon='p_telefon')
MAH={**WSP,**dict(b_wieszak='p_wieszak_h',b_puf='p_lawka_h',b_szafa='p_szafa_h',b_lustro_d='p_lustro_d',b_lozko1='p_lozko1',b_lozko2='p_lozko2',b_nocny='p_nocna',b_lampka='p_lampka_h',b_biurko='p_biurko_h',b_krzeslo='p_krzeslo',b_komoda='p_komoda_h',tv='p_tv_s',tvn='p_tv',b_stol4='p_stol4',b_stol_ok='p_stol_ok_m',w_fotel='p_fotel',b_fotel_ob='p_fotel2',b_stolik_m='p_stolik_m',w_stolik='p_lawa',stolik='p_lawa',b_sofa2='p_sofa2',b_sofa3='p_sofa3_k',w_lampa='p_lampa_p',b_kwiat='p_kwiat',b_regal='p_regal_m',lb='p_lustro_h',b_konsola='p_komoda_h')}
JES={**MAH,**dict(b_wieszak='p_wieszak_h',b_szafa='p_szafa_j',b_lozko1='p_lozko1_j',b_lozko2='p_lozko2_j',b_nocny='p_nocna_j',b_biurko='p_biurko_j',b_komoda='p_komoda_j',w_fotel='p_fotel_o',w_stolik='p_stolik_n',b_krzeslo='p_krzeslo_g',b_sofa2='p_sofa3',b_stol4='p_stol4_j',b_stol_ok='p_stol_ok',b_regal='p_regal_j',b_stolik_m='p_stolik_m_j')}
LAK={**MAH,**dict(b_stolik_m='p_stolik_m_j',b_wieszak='p_wieszak_l',b_puf='p_puf_l',b_szafa='p_szafa_l',b_lustro_d='p_lustro_dl',b_lozko1='p_lozko1_l',b_lozko2='p_lozko2_l',b_nocny='p_nocna_l',b_biurko='p_biurko_l',b_krzeslo='p_krzeslo_l',b_komoda='p_komoda_l',tv='p_tv_l',b_stol4='p_stol4_l',b_stol_ok='p_stol_ok_l',w_fotel='p_fotel_l',b_fotel_ob='p_fotel_l',w_stolik='p_stolik_l',b_sofa2='p_sofa2_l',b_sofa3='p_sofa3_l',w_lampa='p_lampa_l',b_kwiat='p_kwietnik',b_regal='p_regal_l')}
VIP={**MAH,**dict(b_lozkoV='p_vip_lozko',b_nocny='p_vip_nocna',b_komoda='p_vip_rtv',b_stol4='p_stol_m',b_krzeslo='p_krzeslo_m',w_stolik='p_vip_lawa',stolik='p_vip_lawa',b_barek='p_kredens_m',w_fotel='p_fotel2_a',b_fotel_ob='p_fotel2',b_kwiat='p_kwiat')}
def scian(r,x,z,b,zas):   # ściana, do której mebel stoi plecami
    N={'n':(0,-1),'s':(0,1),'w':(-1,0),'e':(1,0)}; O=[]
    for s in r['S']:
        n=N[s['s']]
        if n[0]*b[0]+n[1]*b[1]<.9: continue
        t,o=((x,z) if s['s'] in 'ns' else (z,x))
        if s['a']-.05<=t<=s['b']+.05: O.append((abs(s['c']-o),s))
    O=[v for v in O if v[0]<zas]; return min(O,key=lambda v:v[0])[1] if O else None
class R_:
    def __init__(s,id,n,f,x,z,kpl,o,kadr=None):
        pr=dict(kadr=kadr) if kadr else {}; r=pokoj('n'+f,x,z,pr); s.r=r; s.f=f; s.k=kpl; r['S']=[w for w in r['S'] if w['b']-w['a']>.06]
        s.st=r['m']; r['m']=[]; r['id']=id; r['n']=n; s.licz={}; s.st_laz=bool(re.search('łazienka|natrysk',n))
        r['o']={**dict(f='s-pcv-plecionka',w='s-tapeta-prl-bez',c='p-orzech',cw=.07,h=3.34,zp=0,ob=-35,pw=.030,oram='p-orzech',dr='d-skaj'),**o}
    def d(s,id,x,y,z,rot,t=0): s.r['m'].append([id,q_(x),round(float(y),4),q_(z),int(rot)%360]+([t] if t else [])); return s
    def mur(s,id,x,z,rot,d_old,y=0,wisi=False,luz=.026):   # plecami do ściany: tył nowego mebla tam, gdzie tył starego, a przy ścianie dokładnie przy niej
        if s.r['o'].get('lt') and luz==.026: luz=.074   # listwa nad boazerią wystaje ze ściany
        b=tyl(rot); e=WY[id]; w=scian(s.r,x,z,b,.75 if not wisi else .4)
        if w is not None:
            c=w['c']-(e[5] if not wisi else 0)*(b[0]+b[1])-(luz if not wisi else 0)*(b[0]+b[1])
            if w['s'] in 'ns': z=c
            else: x=c
        else: k=d_old/2-e[5]; x+=b[0]*k; z+=b[1]*k
        s.d(id,x,y,z,rot)
    def zaslonka(s,a):   # wanna zawsze jednym końcem przy ścianie i tam ma kran; zasłonka od ściany do ściany, a gdy drugiej ściany nie ma, narożna
        if a[0].endswith('_v'): return
        h=math.radians(a[4]); u=(math.cos(h),-math.sin(h)); Q=[]
        for z in (-1,1):
            dx,dz=u[0]*z,u[1]*z; Q.append(min([d for w in s.r['S'] for d in [(w['c']-a[1])*dx if w['s'] in 'ew' and abs(dx)>.9 and w['a']-.02<a[3]<w['b']+.02 else (w['c']-a[3])*dz if w['s'] in 'ns' and abs(dz)>.9 and w['a']-.02<a[1]<w['b']+.02 else 0] if d>0]))
        L,P=Q; W=.8195; dwie=L+P<1.80; lewa=not dwie and L<P and L<1.0; d=(W-L) if lewa else (P-W); a[1]=q_(a[1]+u[0]*d); a[3]=q_(a[3]+u[1]*d); id=a[0]
        if lewa: a[0]=id.replace('wanna','wannal')
        s.d(id.replace('wanna','zaslonka'+('l' if lewa else 'n' if not dwie else 'd' if L+P>1.66 else '')),a[1],0,a[3],a[4])
    def przenies(s,pomin=(),zam={},M=None):
        M=M or s.st; bx=s.r['bb']; k={**s.k,**zam}; tv=[]
        dw=s.r.get('dyw') or []
        for m in M:
            n,x,y,z,rot=m[0],m[1],m[2],m[3],m[4]; rot=int(rot)%360
            if n in pomin or n in('b_zaslona','n_dywan','b_tv','b_lampka','b_telefon','b_szafka_tv') : continue
            if not s.w(x,z): continue
            do=(K.get(n) or {}).get('d',.8 if n=='w_fotel' else .5)
            if n=='b_lustro':
                if y<1.18 and s.st_laz: s.mur('p_lustro',x,z,rot,.1,1.30,True); s.mur('p_kinkiet_b',x,z,rot,.1,2.06,True)
                else: s.mur(k['lb'],x,z,rot,.1,.98,True)
            elif n=='b_wieszak': s.mur(k[n],x,z,rot,.1,1.55,True)
            elif n=='b_lustro_d': s.mur(k[n],x,z,rot,.1,.24,True)
            elif n=='b_recznik': s.mur(k[n],x,z,rot,.1,1.25,True)
            elif n=='b_umywalka': s.mur(k[n],x,z,rot,do,0,True)
            elif n=='b_wanna': s.mur(k[n],x,z,rot,do,0,False,0); s.zaslonka(s.r['m'][-1])
            elif n in('b_wc','b_prysznic'): s.mur(k[n],x,z,rot,do,0,False,.004)
            elif n=='b_dywanik': s.d(k.get(n,'p_dywanik_a'),x,0,z,rot)
            elif n in('b_krzeslo','b_taboret_f','b_fotel_biur','b_stol4','b_stol_ok','w_stolik','stolik','w_lampa','b_fotel_ob','b_kwiat','b_stolik_m') : s.d(k[n],x,0,z,rot)
            elif n in k: s.mur(k[n],x,z,rot,do)
            else: print('?',s.r['id'],n)
        for m in M:   # rzeczy na meblach i telewizory
            n,x,y,z,rot=m[0],m[1],m[2],m[3],int(m[4])%360
            if not s.w(x,z) or n in pomin: continue
            if n=='b_tv':
                a=s.pod(x,z); T=k['tv']; 
                if a is None: s.mur(k['tvn'],x,z,rot,.44); continue
                b=tyl(rot); e=WY[T]; w=scian(s.r,x,z,b,.75); X,Z=a[1],a[3]
                if w is not None: c=w['c']-(e[5]+(.08 if s.r['o'].get('lt') else .03))*(b[0]+b[1]); X,Z=(X,c) if w['s'] in 'ns' else (c,Z)
                s.d(T,X,WY[a[0]][4]+.0005,Z,rot)
            if n in('b_lampka','b_telefon') and n in k:
                a=s.pod(x,z)
                if a is None: continue
                X,Z=x,z
                if re.search('nocna|stolik_m',a[0]) and n=='b_lampka': X,Z=a[1],a[3]
                s.d(k[n],X,WY[a[0]][4]+.0005,Z,(a[4] if n=='b_telefon' else rot))
        return s
    def prz(s,x,z,dx,dz,r=.12):   # przesunięcie rzeczy z rzutu (nowy mebel ma trochę inny wymiar); r: promień grupy
        n=0
        for m in s.st:
            if math.hypot(m[1]-x,m[3]-z)<=r and m[0]!='b_zaslona': m[1]+=dx; m[3]+=dz; n+=1
        assert n,(s.r['id'],x,z); return s
    def spad(s,id,x,z,rot):   # kładzie rzecz na tym, co pod nią (łóżko, fotel)
        e=WY[id]; y=0
        for m in s.r['m']:
            if 'okno' in m[0] or m[2]>.3 or m[0] not in SI: continue
            h=math.radians(m[4]); c_,q=math.cos(h),math.sin(h); V,F=SI[m[0]]
            for ax,az in ((0,0),(.05,0),(-.05,0),(0,.05),(0,-.05)):
                dx,dz=x+ax-m[1],z+az-m[3]; u,v=dx*c_-dz*q,dx*q+dz*c_; A,B,C=V[F[:,0]],V[F[:,1]],V[F[:,2]]
                d=(B[:,2]-C[:,2])*(A[:,0]-C[:,0])+(C[:,0]-B[:,0])*(A[:,2]-C[:,2]); d=np.where(abs(d)<1e-9,1e9,d); l1=((B[:,2]-C[:,2])*(u-C[:,0])+(C[:,0]-B[:,0])*(v-C[:,2]))/d; l2=((C[:,2]-A[:,2])*(u-C[:,0])+(A[:,0]-C[:,0])*(v-C[:,2]))/d; l3=1-l1-l2
                k=(l1>=0)&(l2>=0)&(l3>=0)&(abs(d)<1e8)
                if k.any(): y=max(y,float((l1*A[:,1]+l2*B[:,1]+l3*C[:,1])[k].max()))
        s.d(id,x,y-e[1]+.0005,z,rot); return s
    def w(s,x,z): return any(a-.05<=x<=b+.05 and c-.05<=z<=d+.05 for a,b,c,d in s.r['F'])
    def pod(s,x,z):
        for a in s.r['m']:
            if a[2]>.02 or not re.search('nocna|komoda|biurko|stol|rtv|kredens|lawa|blat|barek',a[0]): continue
            e=WY[a[0]]; h=math.radians(a[4]); dx,dz=x-a[1],z-a[3]; u=dx*math.cos(h)-dz*math.sin(h); v=dx*math.sin(h)+dz*math.cos(h)
            if e[0]-.06<u<e[3]+.06 and e[2]-.08<v<e[5]+.08: return a
    def na(s,co,id,u=0,v=0,rot=0,nr=0,t=0,dy=0):   # drobiazg na meblu, w jego układzie (u w prawo, v w stronę pleców)
        a=[m for m in s.r['m'] if m[0] in(co,co+'_j',co+'_m')][nr]; h=math.radians(a[4]); X=a[1]+u*math.cos(h)+v*math.sin(h); Z=a[3]-u*math.sin(h)+v*math.cos(h)
        s.d(id,X,a[2]+WY[a[0]][4]+.0005+dy,Z,a[4]+rot,t); return s
    def okna(s,zas=None,grzej=True):
        for w in s.r['S']:
            rt={'n':180,'s':0,'w':270,'e':90}[w['s']]; sg={'n':1,'s':-1,'w':1,'e':-1}[w['s']]
            for h in w['h']:
                if h[4] not in 'ob': continue
                b=h[1]-h[0]; id='p_okno_waskie' if b<1 else 'p_okno_zaslony' if b<1.55 else 'p_okno_boczne' if b<1.7 else 'p_okno_loggia' if h[4]=='b' else 'p_okno_tylne' if b<2.5 else 'p_okno_szerokie'
                if zas and b<1.7: id=zas
                e=(WY[id][3]-WY[id][0])/2+.004; c=min(max((h[0]+h[1])/2,w['a']+e),w['b']-e); k=lambda t,o:(t,w['c']+sg*o) if w['s'] in 'ns' else (w['c']+sg*o,t)
                X,Z=k(c,0); s.d(id,X,0,Z,rt)
                if grzej and h[2]>.6 and b>1.2:
                    for q in (0,-.2,.2,-.35,.35):
                        X,Z=k(c+q,.115); 
                        if not s.zajete(X,Z,.36,.09,rt,.7): s.d('p_kaloryfer',X-.04*math.cos(math.radians(rt)),0,Z+.04*math.sin(math.radians(rt)),rt); break
        return s
    def zajete(s,x,z,hu,hv,rot,ymax):
        A=lambda x,z,e,r:(lambda c,q:[(x+u*c+v*q,z-u*q+v*c) for u in e[:2] for v in e[2:]])(math.cos(math.radians(r)),math.sin(math.radians(r)))
        P=A(x,z,(-hu,hu,-hv,hv),rot); a=[min(p[i] for p in P) for i in(0,1)]; b=[max(p[i] for p in P) for i in(0,1)]
        for m in s.r['m']:
            e=WY[m[0]]
            if m[2]>ymax or e[4]<.03 or 'okno' in m[0]: continue
            Q=A(m[1],m[3],(e[0],e[3],e[2],e[5]),m[4]); c=[min(p[i] for p in Q) for i in(0,1)]; d=[max(p[i] for p in Q) for i in(0,1)]
            if a[0]<d[0] and c[0]<b[0] and a[1]<d[1] and c[1]<b[1]: return m[0]
    def scz(s,id,st,t,y,i=0):   # na ścianie: strona, miejsce wzdłuż, wysokość
        W=[w for w in s.r['S'] if w['s']==st and w['a']<=t<=w['b']]; w=W[i]; rt={'n':180,'s':0,'w':270,'e':90}[st]
        s.d(id,*((t,y,w['c']) if st in 'ns' else (w['c'],y,t)),rt); return s
    def ksiazki(s,ile=.7,nr=None):   # książki w regałach p_regal: w każdym inny rozkład, przerwy, czasem ostatnia oparta o sąsiadkę
        import random; KS={1:(.150,.215,.030),2:(.140,.200,.022),3:(.165,.240,.038),4:(.135,.195,.018),5:(.155,.225,.045),6:(.140,.205,.026),7:(.160,.230,.020)}
        L=[m for m in s.r['m'] if re.fullmatch('p_regal(_[jm])?',m[0])]
        for g,a in enumerate(L):
            if nr is not None and g not in nr: continue
            q=random.Random(s.r['id']+str(g)); h=math.radians(a[4]); c,k_=math.cos(h),math.sin(h)
            def d(u,y,k,t=0):
                v=-(.150-KS[k][0]/2-.030-q.uniform(0,.012)); s.d(f'p_ks{k}',a[1]+u*c+v*k_,y+(KS[k][2]/2*math.sin(math.radians(abs(t))) if t else .0005),a[3]-u*k_+v*c,a[4],t)
            for y in (.101,.431,.761,1.091,1.401,1.711):
                if q.random()>ile: continue
                u=-.470+q.choice([0,0,.08,.3]); kon=.470 if q.random()<.3 else q.uniform(-.15,.35); hp=0
                while u<kon:
                    k=q.choice([1,2,3,4,5,6,7]); W=KS[k][2]
                    for _ in range(q.choice([1,1,2,3])):
                        if u+W>kon: break
                        d(u+W/2,y,k); u+=W+.0012; hp=KS[k][1]
                    if u+.05>kon: break
                if kon<.33 and hp and q.random()<.7:
                    k=q.choice([1,2,4,6]); w,H_,W=KS[k]; t=q.uniform(8,14); r=math.radians(t)
                    if H_*math.cos(r)<=hp+.02: d(u+H_*math.sin(r)+W/2*math.cos(r)+.0005,y,k,t)
        return s
    def plafony(s,P):
        for x,z in P: s.d('p_plafon',x,3.34,z,0)
        return s
    def tap(s,f,tex,l=None,lh=None):
        for w in s.r['S']:
            if f(w):
                if tex: w['w']=tex
                if l: w['l']=l; w['lh']=lh
        return s
    def drzwi(ja,**k): ja.r['o']['drs']=k; return ja
    def dodaj_dzielona(s,st,c,t):   # ta sama ściana w dwóch odcinkach (inna okładzina)
        for w in list(s.r['S']):
            if w['s']==st and abs(w['c']-c)<.06 and w['a']<t<w['b']: v=json.loads(json.dumps(w)); v['a']=t; w['b']=t; v['h']=[h for h in v['h'] if h[0]>=t-.01]; w['h']=[h for h in w['h'] if h[1]<=t+.01]; s.r['S'].insert(s.r['S'].index(w)+1,v)
        return s
def wykusz(s,st):   # łuk wykusza: podłoga, przejście w ścianie widoczne z obu stron, szyba po wewnętrznym łuku
    P=[p for p in WY_[st]]; r=s.r
    if st=='bok': pts=[(x*.90,(z-13.4)*.955+13.4) for x,z in P]; w=next(w for w in r['S'] if w['s']=='w' and any(h[4]=='p' for h in w['h'])); lo,hi=8.6,18.2
    else: pts=[((x-12.5)*.955+12.5,z*.90) for x,z in P]; w=next(w for w in r['S'] if w['s']=='n' and any(h[4]=='p' for h in w['h'])); lo,hi=8.3,16.7
    H=[[h[0],h[1],0,3,'k',0] for h in w['h'] if h[4]=='p']; w['h']=H
    a,b=(pts[0][1],pts[-1][1]) if st=='bok' else (pts[0][0],pts[-1][0]); r['S'].append(dict(s='e' if st=='bok' else 's',c=0.,a=round(a,3),b=round(b,3),h=[list(h) for h in H],ot=0))
    i=1 if st=='bok' else 0; t=a+.15
    def gl(t):
        for p,q in zip(pts,pts[1:]):
            if p[i]<=t<=q[i]: return p[1-i]+(q[1-i]-p[1-i])*(t-p[i])/(q[i]-p[i])
        return 0
    n=30; f0=len(r['F'])
    for k in range(n):
        t0,t1=a+(b-a)*k/n,a+(b-a)*(k+1)/n; g=round(max(gl(t0),gl(t1)),3)
        if g<-.03: r['F'].append([g,0.,round(t0,3),round(t1,3)] if st=='bok' else [round(t0,3),round(t1,3),g,0.])
    f1=len(r['F'])
    for h in H: r['F'].append([0.,.4,h[0],h[1]] if st=='bok' else [h[0],h[1],0.,.3])
    r['lk']=dict(f=[f0,f1],p=[[round(x,3),round(z,3)] for x,z in pts]); bb=r['bb']; m=min(p[1-i] for p in pts)
    r['bb']=[round(m,2),bb[1],min(bb[2],round(a,2)),max(bb[3],round(b,2))] if st=='bok' else [min(bb[0],round(a,2)),max(bb[1],round(b,2)),round(m,2),bb[3]]
    M=[[m_['id'],m_['x'],m_.get('y',0),m_['z'],m_.get('obr',0)] for m_ in D['O'][s.f]['M']]; M=[m_ for m_ in M if (m_[1]<.1 and 8<m_[3]<18.6 if st=='bok' else m_[3]<.1)]
    s.przenies(M=M); return s
WY_=D['WYK']; G=[]
POP=dict(go_jeden_lazienka=lambda s:s.prz(19.88,9.12,-.05,0),go_jeden2_lazienka=lambda s:s.prz(19.88,32.97,-.05,0),go_vip_lazienka=lambda s:s.prz(11.1,10.51,-.05,0),go_lewy3_lazienka=lambda s:s.prz(9.54,21.68,0,-.025))
def rozsun(s):   # kącik w wykuszu od frontu: 60 cm przejścia dookoła ławy
    for m in s.r['m']:
        if m[0]=='p_sofa_luk': m[3]=-.25
        if m[0]=='p_sofa3_k' and m[3]<0: m[3]=-.40
        if m[0]=='p_fotel2': m[1]+=-.24 if m[1]<12.5 else .24
        if m[0] in('p_vip_lawa','p_lawa'): m[3]=-1.93
WAR={'b':('s-plytki-prl','s-tynk','s-lastryko-prl','','p_dywanik_b'),'s':('s-plytki-szalwia','s-farba-szalwia','s-lastryko-szalwia','_s','p_dywanik_c'),'n':('s-plytki-blekit','s-farba-blekit','s-lastryko-blekit','_n','p_dywanik_a'),'p':('s-plytki-piasek','s-farba-piasek','s-lastryko-piasek','_p','p_dywanik_p')}
def lazienka(id,n,f,x,z,war='b',**o):   # cała łazienka w jednym wariancie: płytki, farba, posadzka, ceramika, zasłonka, ręcznik i dywanik
    pl,ol,fl,v,dyw=WAR[war]; s=R_(id,n,f,x,z,{**WSP,**{k:WSP[k]+v for k in('b_wanna','b_wc','b_umywalka','b_recznik','b_prysznic')},'b_wieszak':'p_wieszak_h','b_lustro_d':'p_lustro_d'},dict(f=fl,l=pl,lh=1.20,w=ol,c=fl,cw=.08,dr='d-lazienka',oram='s-olejna-biala',**o)); POP.get(id,lambda s:0)(s); s.przenies(zam=dict(b_dywanik=dyw)); s.okna(); b=s.r['bb']; s.plafony([((b[0]+b[1])/2,(b[2]+b[3])/2)]); G.append(s); return s
def pok(*a,**k): s=R_(*a,**k); G.append(s); return s
BOJ='s-boazeria-sosna'; CB='s-boazeria-ciemna'
# 1. jednoosobowy, jesion: ktoś w delegacji
s=pok('go_jeden','Jednoosobowy','A',22.75,10.5,JES,dict(f='s-wykladzina-granat',w='s-tapeta-galazki-n',c='p-jesion',oram='p-jesion')).drzwi(w='d-skaj',n='d-lazienka')
s.prz(18.85,11.57,.42,0); s.prz(19.75,11.64,.31,0); s.przenies(); s.okna(); s.d('p_dywan_kilim_m',22.75,0,10.44,0); s.plafony([(22.6,10.2),(19,11.1)])
s.tap(lambda w:w['a']<20.2 and w['b']<20.2 or w['s']=='w' and w['c']<18,BOJ)
s.scz('p_obraz','n',21.35,1.45); s.d('p_plaszcz',19.05,1.61,11.685,0)
s.na('p_biurko_j','p_ks4',.02,-.10,25,t=90,dy=.012); s.na('p_biurko_j','p_okulary',.20,-.12,-20); s.na('p_nocna_j','g_budzik',.13,-.05); s.d('p_walizka',18.95,0,11.50,0) if 0 else None
lazienka('go_jeden_lazienka','Jednoosobowy: łazienka','A',18.95,9.6,war='s')
# 2. jednoosobowy od tyłu, rurka i lakier: gra na gitarze
s=pok('go_jeden2','Jednoosobowy z dwoma oknami','A',22.75,31.0,LAK,dict(f='s-linoleum',w='s-tapeta-pasy',c='s-olejna-biala',oram='s-olejna-biala')).drzwi(w='d-pasy',s='d-lazienka')
s.prz(18.85,30.43,.42,0); s.prz(19.75,30.36,.31,0); s.prz(21.25,32.77,0,-.11); s.prz(20.4,32.06,0,-.16); s.prz(24.53,32.88,0,-.14); s.przenies(); s.okna(); s.d('p_dywan_krem_m',22.75,0,31.8,0); s.plafony([(22.6,31.8),(19,30.9)]); s.na('p_biurko_l','p_pocztowki',.0,-.1,20); s.na('p_nocna_l','p_kubek',.12,-.08,60); s.scz('p_obraz','w',32.62,1.45,-1)
lazienka('go_jeden2_lazienka','Jednoosobowy z dwoma oknami: łazienka','A',18.95,32.4,war='p')
# 3. trzyosobowy z loggiami, mahoń
s=pok('go_trzy','Trzyosobowy z loggiami','A',22.5,18.25,MAH,dict(f='s-pcv-plecionka',w='s-tapeta-paski-w')).drzwi(w='d-skaj',n='d-lazienka')
s.przenies(); s.okna(); s.d('p_dywan_wino',23.3,0,19.0,90); s.plafony([(22.5,18),(19,19)]); s.tap(lambda w:w['s']=='n' and w['c']<16,None,BOJ,1.15)
s.tap(lambda w:w['s']=='w' and w['c']<18 or w['s']=='n' and w['c']>17,BOJ); s.scz('p_ceramika','n',22.6,1.40); s.scz('p_zegar_h','s',23.6,1.90)
s.na('p_stol_ok','p_patera',.02,.03); s.na('p_stol_ok','p_filizanka',-.25,-.18,30); s.na('p_komoda_h','p_radio',-.0,.0) if 0 else None
s.d('p_plaszcz',18.045,1.61,18.72,270); s.d('g_torba',18.23,0,19.85,270)
lazienka('go_trzy_lazienka','Trzyosobowy: łazienka','A',19,16,war='b')
# 4. czteroosobowy, jesion: rodzina z dwójką dzieci
s=pok('go_cztery','Czteroosobowy','A',22.5,24.4,JES,dict(f='s-wykladzina-sliwka',w='s-tapeta-galazki-w',c='p-jesion',oram='p-jesion')).drzwi(w='d-jesion',n='d-lazienka')
s.prz(23.86,22.1,-.14,.30,.75); s.przenies(); a=[m for m in s.r['m'] if m[0]=='p_tv'][0]; a[1]=24.39; a[3]=24.42; s.okna(); s.d('p_dywan_krem',22.3,0,24.15,0); s.plafony([(22.5,24),(19,24.5)])
s.tap(lambda w:w['s']=='w' and w['c']<18 or w['s']=='n' and w['c']>23,BOJ); s.scz('p_obraz','n',21.55,1.45); s.scz('p_ryby','s',22.2,1.40)
s.na('p_stol4','p_termos',.12,.10); s.na('p_stol4','p_kubek',-.20,.12,40); s.na('p_stol4','p_pocztowki',-.12,-.18,15); s.spad('p_mis',21.42,25.55,180); s.d('g_pilka',19.2,0,25.6,0) if 0 else None
lazienka('go_cztery_lazienka','Czteroosobowy: łazienka','A',19,22.15,war='s')
# 5. rodzinny A: rodzice i dziecko z przodu, drugie małżeństwo obok
s=pok('go_rodz_a','Rodzinny z frontu: pokój','A',3.2,3.6,LAK,dict(f='s-wykladzina-granat',w='s-tynk-szalwia',c='s-olejna-biala',oram='s-olejna-biala',dr='d-pasy')).drzwi(s='d-pasy',w='d-lazienka')
s.przenies(); s.okna(); s.d('p_dywan_kola',5.4,0,1.5,0); s.plafony([(2.5,2.5),(6.2,2.8),(6.2,8.5)]); s.scz('p_obraz','w',2.6,1.45)
s.na('p_stol_ok_l','p_pocztowki',.1,-.2,25); s.na('p_stol_ok_l','p_szkl',-.25,.1); s.na('p_stol_ok_l','p_szkl',.18,.22)
s.scz('p_ceramika','s',2.6,1.40)
s=pok('go_rodz_a2','Rodzinny z frontu: druga sypialnia','A',2.75,9.8,LAK,dict(f='s-wykladzina-granat',w='s-tynk-szalwia',c='s-olejna-biala',oram='s-olejna-biala')).drzwi(n='d-lazienka',s='d-pasy')
s.przenies(); s.okna(); s.d('p_dywan_krem',1.35,0,9.55,90); s.plafony([(2.7,9.8)]); s.na('p_stol4_l','p_wazon',.05,.05); s.d('g_parasol',.52,0,12.36,0); s.scz('p_obraz','n',3.77,1.45)
lazienka('go_rodz_al','Rodzinny z frontu: łazienka','A',3.95,6,war='n')
lazienka('go_rodz_al2','Rodzinny z frontu: druga łazienka','A',1.55,6,war='n')
# 6. rodzinny B (piętra z wykuszem z boku)
s=pok('go_rodz_b','Trzyosobowy z frontu','B',4.75,3.85,JES,dict(f='s-wykladzina-granat',w='s-tapeta-paski-n',c='p-jesion',oram='p-jesion')).drzwi(s='d-jesion',w='d-lazienka')
s.prz(3.11,.55,-.18,0); s.przenies(zam=dict(b_lozko1='p_lozko1_j')); s.okna(); s.d('p_dywan_schodki',5.4,0,1.5,0); s.plafony([(2.7,2.7),(6.2,2.8),(6.2,8.5)]); s.scz('p_ryby','w',3.3,1.50); s.ksiazki(.6)
s.na('p_stol_ok','p_dzbanek',.05,.05); s.na('p_stol_ok','p_szkl',-.22,-.1); s.d('g_aparat',6.80,.7525,3.95,60); s.d('p_gitara',5.60,0,10.75,0) if 0 else None
lazienka('go_rodz_bl','Trzyosobowy z frontu: łazienka','B',3.35,6.15,war='s')
# 7. frontowy długi A: czworo znajomych
s=pok('go_front_a','Czteroosobowy z frontu, wąski','A',7.9,5.4,LAK,dict(f='s-klepka',w='s-tynk-niebieski',c='s-olejna-biala',oram='s-olejna-biala')).drzwi(s='d-pasy',w='d-lazienka')
s.prz(10.8,8.1,0,-.76,.25); s.prz(10.8,9.2,0,-.75,.25); s.prz(8.43,4.36,0,-.06); s.prz(8.43,5.74,0,.06); s.przenies(zam=dict(b_stolik_m='p_stolik_l')); s.okna(); s.d('p_dywan_kola',8.55,0,2.7,90); s.plafony([(9.2,2),(9.2,6),(10.4,11)]); s.scz('p_ryby','w',2.75,1.50); s.scz('p_obraz','e',3.2,1.45)
s.d('p_gitara',7.52,0,1.35,0) if 0 else None; s.na('p_stol4_l','p_kubek',.2,.15,100); s.na('p_stol4_l','p_termos',-.1,-.05); s.na('p_stolik_l','p_ks7',.1,.05,50,t=90,dy=.012)
lazienka('go_front_al','Czteroosobowy z frontu: łazienka','A',8.35,10.85,war='p')
# 8. frontowy B, mahoń
s=pok('go_front_b','Czteroosobowy z frontu, dwa okna','A',15.5,5.55,MAH,dict(f='s-pcv-plecionka',w='s-tapeta-galazki-w')).drzwi(s='d-skaj',e='d-lazienka')
s.prz(14.6,4.9,0,-.03); s.prz(14.6,6.3,0,.03); s.przenies(); s.okna(); s.d('p_dywan_bordo',14.2,0,3.2,90); s.plafony([(13.5,2),(13.5,6),(12.2,11)]); s.tap(lambda w:w['s']=='e' and w['c']>15,None,BOJ,1.15); s.scz('p_gobelin','w',3.3,1.45)
s.na('p_stol4','p_filizanka',.15,-.2,20); s.na('p_stol4','p_filizanka',-.2,.15,140); s.na('p_stol4','p_patera',.02,.02); s.na('p_lawa','p_pocztowki',.3,.05,20)
lazienka('go_front_bl','Czteroosobowy z frontu: druga łazienka','A',14.35,11.25,war='b')
# 9. lewa strona, dwuosobowy
s=pok('go_lewy','Dwuosobowy z kącikiem','A',7.4,16.2,MAH,dict(f='s-wykladzina-piasek',w='s-tapeta-paski-z')).drzwi(e='d-skaj',n='d-lazienka')
s.prz(1.03,15.7,0,.12,.7); s.przenies(zam=dict(b_lozko2='p_lozko2_o')); s.okna(); s.d('p_dywan_wino',2.8,0,15.95,0); s.plafony([(3,16),(6.5,16.5),(8.8,16.9)]); s.tap(lambda w:w['s']=='n' and w['c']<15,None,BOJ,1.15); s.scz('p_ceramika','s',5.55,1.45)
s.na('p_stol4','p_ks3',.1,.05,20,t=90,dy=.018); s.na('p_stol4','p_szkl',-.2,-.15); s.na('p_lawa','p_patera',-.2,0); s.d('p_walizka',5.2,0,17.60,0)
lazienka('go_lewy_lazienka','Dwuosobowy z kącikiem: natrysk','A',8.6,15.1,war='b')
# 10. lewa strona, trzyosobowy
s=pok('go_lewy3','Trzyosobowy od ściany bocznej','A',.45,19.9,JES,dict(f='s-linoleum',w='s-tapeta-galazki-z',c='p-jesion',oram='p-jesion')).drzwi(e='d-jesion',s='d-lazienka')
s.przenies(); s.okna(); s.d('p_dywan_schodki',1.65,0,19.8,0); s.plafony([(2,20),(5.2,20.2),(8.6,19)]); s.na('p_stol_ok','g_radio',.0,.05,10); s.na('p_stol_ok','p_okulary',-.25,-.15,40); s.scz('p_obraz','n',4.3,1.45); s.scz('p_ceramika','s',2.7,1.45)
lazienka('go_lewy3_lazienka','Trzyosobowy od ściany bocznej: łazienka','A',8.6,21.45,war='s')
# 11. narożny
s=pok('go_narozny','Narożny','A',18.55,4,LAK,dict(f='s-klepka',w='s-tynk-piasek',c='s-olejna-biala',oram='s-olejna-biala')).drzwi(w='d-pasy',e='d-lazienka')
s.przenies(zam=dict(b_sofa2='p_sofa3_l')); s.okna(); s.d('p_dywan_kola',23.05,0,2.0,90); s.d('p_dywan_krem',19.45,0,2.0,0); s.plafony([(19.6,2.4),(23.2,2),(22.8,6),(19.5,7.6)]); s.scz('p_obraz','s',19.45,1.45)
s.na('p_stol4_l','p_dzbanek',.05,.08); s.na('p_stol4_l','p_szkl',-.2,-.12); s.na('p_biurko_l','p_ks5',-.03,-.08,12,t=90,dy=.023); s.d('p_plaszcz',18.36,1.60,8.598,0)
lazienka('go_narozny_lazienka','Narożny: łazienka','A',19.3,5.55,war='n')
# 12. apartament z wykuszem od boku
s=pok('go_wykusz','Apartament z wykuszem: salon','B',2.75,12.8,MAH,dict(f='s-jodelka',w='s-tapeta-paski-w',dr='d-fornir')); wykusz(s,'bok')
s.przenies(zam=dict(b_stolik_m='p_stolik_m')); s.okna(); s.d('p_dywan_wino',3.65,0,12.55,0); s.d('p_dywan_krem',-1.3,0,11.95,90); s.d('p_dywan_kilim',-1.32,0,15.8,90); s.plafony([(2.7,9),(2.7,12.5),(2.7,16.5),(-1.3,12),(-1.3,15.8)]); s.scz('p_gobelin','e',12.6,1.55); s.ksiazki(.8); s.na('p_stol_ok','p_dzbanek',0,.05); s.na('p_stol_ok','p_filizanka',-.25,-.1,30); s.na('p_stol_ok','p_filizanka',.2,.2,200); s.na('p_stolik_m','p_szkl',.05,.05); s.na('p_lawa','p_pocztowki',-.3,.05,12)
s=pok('go_wykusz_p','Apartament z wykuszem: przedpokój','B',9.4,17.1,MAH,dict(f='s-jodelka',w=BOJ,dr='d-plycina')).drzwi(e='d-lazienka'); s.przenies(); s.plafony([(6.2,16),(8,17.6)])
lazienka('go_wykusz_lazienka','Apartament z wykuszem: łazienka','B',8.4,15.45,war='p')
s=pok('go_wykusz_d','Apartament z wykuszem: pokój dzieci','B',.45,20.6,JES,dict(f='s-wykladzina-granat',w='s-tapeta-galazki-n',c='p-jesion',oram='p-jesion',dr='d-plycina-j')); s.prz(4.77,19.75,0,.30); s.przenies(); s.d('p_dywan_kola',3.0,0,20.6,90); s.plafony([(2.7,20.6)]); s.spad('p_mis',1.95,19.75,270); s.d('g_pilka',3.6,0,21.9,0)
# 13. apartament VIP od frontu: cały mahoń z mosiężną listewką
VIP['b_sofa3']='p_sofa3_k'
VO=dict(f='s-jodelka',w='s-tapeta-paski-w',l=CB,lh=.90,lt='p-orzech-c',c='p-orzech-c',cw=.09,oram='p-orzech-c',dr='d-skaj')   # boazeria do metra na wszystkich ścianach, nad nią jedna tapeta
s=pok('go_vip','Apartament VIP: salon','V',10.1,3.8,VIP,dict(VO)); wykusz_vip=s
s=pok('go_vip_tv','Apartament VIP: pokój telewizyjny','V',.45,2.55,VIP,dict(VO,f='s-wykladzina-granat')); s.st=[[*m[:1],3.70,m[2],4.25,90,*m[5:]] if m[0]=='w_fotel' else m for m in s.st]; s.przenies(zam=dict(b_nocny='p_vip_nocna')); s.d('p_dywan_krem',2.3,0,2.55,90); s.scz('p_gobelin','s',3.6,1.45); s.ksiazki(.5); s.na('p_vip_lawa','p_dzbanek',.2,.05); s.na('p_vip_lawa','p_szkl',-.1,-.1)
s=pok('go_vip_s','Apartament VIP: sypialnia','V',.45,6.9,VIP,dict(VO,w='s-tapeta-paski-w',l=None,f='s-wykladzina-granat')); s.prz(4.2,5.14,.07,0); s.prz(1.8,5.14,-.07,0); s.prz(.7,6.85,.12,0); s.przenies(); s.d('p_dywan_wino',3.0,0,7.35,0); s.scz('p_obraz','n',3.0,1.60)
s=pok('go_vip_h','Apartament VIP: przedpokój','V',10.55,9.3,VIP,dict(VO,w=CB,l=None,dr='d-plycina')).drzwi(s='d-lazienka'); s.prz(8.7,10.04,1.5,0,.3); s.przenies()
s=pok('go_vip_g','Apartament VIP: gabinet','V',.45,10.75,VIP,dict(VO)); s.przenies(); s.d('p_dywan_bordo',2.6,0,10.55,0); s.ksiazki(.9); s.na('p_vip_biurko','p_ks3',.0,.05,15,t=90,dy=.018)
s=lazienka('go_vip_lazienka','Apartament VIP: łazienka','V',11.45,11.45,war='b')
s=wykusz_vip; s.k={**s.k,'b_sofa3':'p_sofa_luk'}; wykusz(s,'front'); rozsun(s); s.k={**s.k,'b_sofa3':'p_sofa3_k'}; s.przenies(); s.scz('p_obraz','e',3.3,1.58); s.ksiazki(.8); s.d('p_dywan_bordo',12.5,0,-1.85,0); s.d('p_dywan_wino',15.2,0,3.3,90); s.d('p_dywan_krem',9.0,0,5.55,0); s.d('p_luneta',15.62,0,-1.25,320); s.na('p_stol_m','p_patera'); s.na('p_kredens_m','p_szkl',-.5,0); s.na('p_kredens_m','p_szkl',-.4,.04); s.na('p_kredens_m','p_but2',-.28,.02); s.na('p_vip_lawa','p_filizanka',.3,.1); s.na('p_vip_lawa','p_filizanka',-.3,-.08,60)
# 14. apartament rodzinny na tym samym piętrze co VIP
s=pok('go_rw','Apartament rodzinny: salon','C',10.1,3.8,MAH,dict(f='s-jodelka',w='s-tapeta-paski-z',dr='d-fornir')); wykusz(s,'front'); rozsun(s); s.przenies(); s.d('p_dywan_bordo',12.5,0,-1.85,0); s.d('p_dywan_krem',15.2,0,3.3,90); s.d('p_dywan_kola',9.0,0,5.7,0); s.ksiazki(.6); s.d('g_pilka',10.6,0,5.2,0); s.spad('p_mis',8.45,5.3,200); s.na('p_stol4','p_patera'); s.na('p_lawa','p_termos',.2,.05); s.na('p_lawa','p_kubek',-.1,-.1,30)
s=pok('go_rw_tv','Apartament rodzinny: pokój telewizyjny','C',.45,2.55,MAH,dict(f='s-wykladzina-sliwka',w='s-tapeta-paski-z',dr='d-skaj')); s.st=[[*m[:1],3.70,m[2],4.25,90,*m[5:]] if m[0]=='w_fotel' else m for m in s.st]; s.przenies(); s.d('p_dywan_wino',2.3,0,2.55,90); s.ksiazki(.5); s.scz('p_ryby','s',3.8,1.55); s.na('p_lawa','p_szkl',.1,.1)
s=pok('go_rw_s','Apartament rodzinny: sypialnia rodziców','C',.45,6.9,MAH,dict(f='s-wykladzina-piasek',w='s-tapeta-galazki-w',dr='d-skaj')); s.prz(.7,6.85,.12,0); s.przenies(); s.d('p_dywan_krem',3.0,0,7.35,0); s.scz('p_obraz','n',3.0,1.45)
s=pok('go_rw_d','Apartament rodzinny: pokój dzieci','C',.45,10.75,JES,dict(f='s-wykladzina-sliwka',w='s-tapeta-galazki-n',c='p-jesion',oram='p-jesion',dr='d-plycina-j')); s.prz(3,11.4,.22,0); s.prz(4.4,11.4,.22,0); s.prz(3.7,12.26,.22,0); s.przenies(); s.d('p_dywan_kola_m',1.55,0,11.45,90); s.scz('p_obraz','n',4.2,1.45); s.d('g_pilka',1.35,0,11.9,0); s.na('p_biurko_j','p_ks2',.05,-.05,20,t=90,dy=.012)
s=pok('go_rw_h','Apartament rodzinny: przedpokój','C',10.55,9.3,MAH,dict(f='s-jodelka',w=BOJ,dr='d-plycina')).drzwi(s='d-lazienka'); s.prz(8.7,10.04,.30,0,.3); s.prz(9.85,10.04,.30,0,.3); s.przenies()
lazienka('go_rw_lazienka','Apartament rodzinny: łazienka','C',12,11.45,war='s')
for s in G:
    if any(x in s.r['id'] for x in('vip','rw')): s.okna(zas='p_okno_vip' if 'vip' in s.r['id'] else None)
for s in G:
    if not any(m[0]=='p_plafon' for m in s.r['m']):
        a,b,c,d_=s.r['bb']; s.plafony([(a+(b-a)*(i+.5)/n,(max(c,.3)+d_)/2) for n in [2 if b-a>4 else 1] for i in range(n) if s.w(a+(b-a)*(i+.5)/n,(max(c,.3)+d_)/2)])
for s in G:   # drzwi przesuwane i podwójne: „q” z rzutu to szerokie skrzydła
    for w in s.r['S']:
        for h in w['h']:
            if h[4]=='q': h[4]='d'
for s in G:   # zasłona stoi przed listwą boazerii
    if s.r['id']=='go_vip_g':
        for m in s.r['m']:
            if m[0]=='p_okno_vip': m[1]=q_(m[1]+.03)
A=json.load(open('pokoje.json')); A=[g for g in A if g[0]!='Pokoje gości']; A.insert(0,['Pokoje gości',[s.r for s in G]]); [r['o'].update(w='s-tynk') for g in A for r in g[1] if r['id']=='prl_lazienka']; json.dump(A,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(G),'pomieszczeń',sum(len(s.r['m']) for s in G),'rzeczy')
