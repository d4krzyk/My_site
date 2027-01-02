# TESTY MODELU. python t_model.py PLIK -> d/m-PLIK.json : {id:[[poziom,test,opis,miejsce]]}; poziom B błąd, U uwaga do obejrzenia
from wsp import *; import time,re; from karty import *; from mathutils.bvhtree import BVHTree; from mathutils import Vector
f=sys.argv[1]; D=wczytaj(f); W={}; BR={}; t0=time.time()
def skrot(p): return [round(float(x),2) for x in p]
for n,o in D.items():
    U=[]; cz=o['cz']; B=[bryla(np.asarray(c['V']),c['F']) for c in cz]; M=[b[0] for b in B]; G=rzeczy(n,cz,f); gr={i:k for k,g in G.items() for i in g.cz}
    if 1: LIN=[linia(c,n) for c in cz]
    bb=[pud(m) if m else (b[1].min(0),b[1].max(0)) for m,b in zip(M,B)]
    ok=lambda i,j,e=.0:np.all(bb[i][0]-e<=bb[j][1]) and np.all(bb[j][0]-e<=bb[i][1])
    # 1 PRZENIKANIE przedmiotów: przedmiot–przedmiot >2 mm, przedmiot–mebel >5 mm
    K=[k for k in G if k]; SK={k:(suma([M[i] for i in G[k].cz if M[i]]) if any(M[i] for i in G[k].cz) else None) for k in K}; sz=[i for i in range(len(cz)) if gr[i] is None and M[i]]
    for a,k in enumerate(K):
        if SK[k] is None: continue
        lo,hi=pud(SK[k])
        for l in K[a+1:]:
            if SK[l] is None: continue
            l2,h2=pud(SK[l])
            if np.any(lo>h2) or np.any(l2>hi): continue
            X=SK[k]^SK[l]
            if X.is_empty(): continue
            d=grubosc(X)
            if d>.002 and X.volume()>2e-7: U.append(['B','przenikanie przedmiotów',f'{k[0]} wchodzi w {l[0]} na {d*1000:.0f} mm',skrot(np.mean(pud(X),0))])
        for i in sz:
            if np.any(lo>bb[i][1]) or np.any(bb[i][0]>hi): continue
            X=SK[k]^M[i]
            if X.is_empty(): continue
            d=grubosc(X)
            if d>(.003 if k[0] in('długopis','okulary','piła','młotek') else .0065) and X.volume()>3e-7: U.append(['B','przedmiot w meblu',f'{k[0]} wchodzi w część {i} ({cz[i]["m"]}) na {d*1000:.0f} mm',skrot(np.mean(pud(X),0))])
    # 2 ATRAPY: przedmioty wbudowane w mebel
    if K and n[0] not in 'g' and n not in PRZEDM and n not in('b_recznik','a_walizka','a_garnek'):
        c=defaultdict(int); [c.__setitem__(k[0],c[k[0]]+1) for k in K]; U.append(['B','przedmioty wbudowane w mebel',', '.join(f'{a}×{b}' for a,b in c.items()),None])
        for k in K:   # pochylony przedmiot: żadna z długich krawędzi nie jest pionowa ani pozioma
            i=max(G[k].cz,key=lambda i:M[i].volume() if M[i] else 0); V=np.asarray(cz[i]['V']); q=V-V.mean(0); w,R=np.linalg.eigh(q.T@q); e=R[:,2]; kat_=np.degrees(np.arccos(min(1,np.abs(e).max())))
            if k[0]!='klucz' and 4<kat_<86 and abs(e[1])>.1 and w[2]>1.8*w[1]: U.append(['B','pochylona atrapa',f'{k[0]} pochylone o {np.degrees(np.arccos(min(1,abs(e[1])))):.0f}° wbudowane w mebel',skrot(V.mean(0))])
    # 2b COŚ TYLKO STOI NA MEBLU: grupa małych części, która dotyka reszty wyłącznie spodem, to osobny przedmiot, choćby nikt go nie nazwał
    if n[0] not in 'gp' or n[0]=='p' and n not in PRZEDM:
        mebl=set(i for i in range(len(cz)) if M[i]); wym_=max(np.max([b[1] for b in bb],0)-np.min([b[0] for b in bb],0)); nz=lambda i:{t[0] for t in cz[i]['tag']}
        duze={i for i in mebl if max(bb[i][1]-bb[i][0])>.42 or cz[i]['m'] in('szyba','p-szyba') or nz(i)&{'nozka','noga','noga2','galka','galka2','uchwyt','mosiadz','listewka','muszla','rama'} or gr[i] is not None}; ml=[i for i in mebl if i not in duze]
        if ml and duze:
            ro={i:i for i in ml}
            def zn(i):
                while ro[i]!=i: i=ro[i]
                return i
            for a_,i in enumerate(ml):
                for j in ml[a_+1:]:
                    if ok(i,j,.002) and (not np.all(bb[i][0]+.002<bb[j][1]) or not np.all(bb[j][0]+.002<bb[i][1]) or not (M[i]^M[j]).is_empty()): ro[zn(i)]=zn(j)
            gg=defaultdict(list); [gg[zn(i)].append(i) for i in ml]; ZN=[]
            for g_ in gg.values():
                lo=np.min([bb[i][0] for i in g_],0); hi=np.max([bb[i][1] for i in g_],0); h_=hi[1]-lo[1]
                if h_<.006 or lo[1]<.05 or max(hi-lo)<.03: continue
                X=suma([M[i] for i in g_]).translate([0,-.004,0]); st=[X^M[j] for j in duze if np.all(lo-.006<=bb[j][1]) and np.all(bb[j][0]-.006<=hi)]; st=[pud(q) for q in st if not q.is_empty() and q.volume()>1e-8]
                if not st: continue
                yl=min(q[0][1] for q in st); yh=max(q[1][1] for q in st)
                if yh<=lo[1]+max(.012,.16*h_): ZN.append((sorted({LIN[i] for i in g_}),[round(float(x)*100) for x in hi-lo],skrot((lo+hi)/2)))
            if ZN: U.append(['U','coś stoi na stałe',f'{len(ZN)}: '+'; '.join(f"{d_[0]}×{d_[1]}×{d_[2]} cm (linia {l_[0]})" for l_,d_,_ in ZN[:8]),ZN[0][2]])
    # 3 PODPARCIE: przedmiot musi stać na czymś
    for k in K:
        if SK[k] is None: continue
        lo,hi=pud(SK[k]); pod=m3.Manifold.cube([float(hi[0]-lo[0]),.012,float(hi[2]-lo[2])]).translate([float(lo[0]),float(lo[1]-.006),float(lo[2])])
        if lo[1]>.006 and not any(not np.any(lo-.007>bb[i][1]) and not np.any(bb[i][0]>hi) and not (pod^M[i]).is_empty() for i in sz) and not any(l!=k and SK[l] and not (pod^SK[l]).is_empty() for l in K) and k[0] not in('plaszcz','recznik','klucz','worek'): U.append(['B','lewituje',f'{k[0]}: nic pod spodem',skrot((lo+hi)/2)])
    # 4 PRZEBICIE: jedna część przechodzi przez drugą na wylot (po obu stronach wystaje)
    for i in sz:
        for j in sz:
            if i==j or not ok(i,j): continue
            vi,vj=M[i].volume(),M[j].volume()
            X=M[i]^M[j]
            if X.is_empty() or X.volume()<2e-7: continue
            R=(M[i]-M[j]).decompose()
            if len(R)<2: continue
            R=sorted((r.volume() for r in R),reverse=True); m=min(vi*.02,2e-5)
            if R[1]>max(m,3e-6) and LIN[i]!=LIN[j]:
                q=(M[j]-M[i]).decompose(); U.append(['B' if 1e-4<R[1]<5e-3 and re.search('wanna|umywalka|zlew|brodzik|_wc|pisuar|bidet',n) and 'kolory' in(cz[i]['m'],cz[j]['m']) else 'U','przebicie na wylot',f'część {i} ({cz[i]["m"]}, linia {LIN[i]}) przechodzi przez {j} ({cz[j]["m"]}, linia {LIN[j]}), wystaje {R[1]*1e6:.0f} cm³',skrot(np.mean(pud(X),0))])
    # 5 GŁĘBIA: ciemna płaska płytka udająca wnętrze, płytsza niż 7 cm i bez malowanej głębi
    V=[];T=[];C=[]
    for i,(m,Q,t) in enumerate(B): o_=len(V); V+=[tuple(map(float,q)) for q in Q]; T+=[tuple(int(a)+o_ for a in q) for q in t]; C+=[i]*len(t)
    BV=BVHTree.FromPolygons(V,T); A_=np.array(V); DN=[Vector((0,0,-1)),Vector((0,1,0)),Vector((0,0,1)),Vector((1,0,0)),Vector((-1,0,0))]
    sz_=defaultdict(float); gl={}
    for q,t in enumerate(T):
        c=cz[C[q]]
        if not(c['m']=='kolory' and c['kol'] in(39,3) or re.search('szczel|ciemn|czern',c['m'])): continue
        a,b_,d=A_[list(t)]; nn=np.cross(b_-a,d-a); s_=np.linalg.norm(nn)/2
        if s_<2e-4: continue
        nn/=2*s_; p=Vector((a+b_+d)/3); N=Vector(nn); h=max(DN,key=N.dot)
        if h.dot(N)<.95: continue
        u=N.cross(Vector((0,1,0)) if abs(N.y)<.9 else Vector((1,0,0))).normalized(); v=N.cross(u); R_=[u*np.cos(x)+v*np.sin(x) for x in np.arange(8)*np.pi/4]
        if BV.ray_cast(p+N*.002,N)[0] is not None: continue
        w=lambda e:sum(BV.ray_cast(p+N*e,r,1.0)[0] is not None for r in R_)
        if w(.0025)<6: continue
        g=next((e for e in (.005,.01,.02,.03,.045,.06,.08,.12,.2,.3) if w(e)<4),.4); sz_[C[q],round(float(p@N if hasattr(p,'__matmul__') else p.dot(N)),2)]+=s_; gl[C[q],round(float(p.dot(N)),2)]=(g,p)
    for k,s_ in sz_.items():
        g,p=gl.get(k,(1,None))
        if s_>.006 and g<.07 and re.search(GLEBIA,n): U.append(['B','brak głębi',f'ciemna płytka {s_*1e4:.0f} cm² tylko {g*100:.1f} cm w głąb (część {k[0]}, linia {LIN[k[0]]})',skrot(p)])
    # 6 WYMIARY POSTACI
    kt=kat(n)
    if kt in WYM and n not in PO_SKOSIE:
        nz,a,b_=WYM[kt]; lo=np.min([b[0] for b in bb],0); hi=np.max([b[1] for b in bb],0); c_=(lo+hi)/2; H=[]
        for fx in ((-.26,0,.26) if kt=='siedzenie' else (0,) if kt=='hoker' else (-.3,0,.3)):
            for fz in ((-.14,-.06) if kt=='siedzenie' else (-.25,0,.2)):
                r=BV.ray_cast(Vector((c_[0]+fx*(hi-lo)[0],3,c_[2]+fz*(hi-lo)[2])),Vector((0,-1,0)))
                if r[0] is not None: H.append(r[0].y)
        if H:
            h=float(np.median(H) if kt!='siedzenie' else np.percentile(H,75))
            if not a-.005<=h<=b_+.005 and n!='b_pietrowe': U.append(['B','wymiar postaci',f'{nz} {h:.2f} m, ma być {a:.2f}–{b_:.2f}',None])
    if kt=='lozko':
        d=float((hi-lo)[2]); 
        if d<1.98: U.append(['B','wymiar postaci',f'łóżko {d:.2f} m, postać ma 1,85',None])
    lo=np.min([b[0] for b in bb],0); hi=np.max([b[1] for b in bb],0); w_=hi-lo
    if re.search('dywanik|chodnik|wycieraczka|dywan',n) and not re.search('stos|regal|recznik',n) and w_[1]>.022: U.append(['B','wymiar postaci',f'dywan gruby na {w_[1]*100:.1f} cm, wygląda na napompowany',None])
    if re.search('stol_mas|lezanka|kozetka|prycza',n) and w_[2 if w_[2]>w_[0] else 0]<1.945: U.append(['B','wymiar postaci',f'leżanka {max(w_[0],w_[2]):.2f} m, postać ma 1,85 m i musi się położyć',None])
    if re.search('butow|na_buty|buty$',n) and n[0]!='g' and min(w_[0],w_[2])<.41: U.append(['B','wymiar postaci',f'półka głęboka na {min(w_[0],w_[2])*100:.0f} cm, but postaci ma 41 cm',None])
    # 7 KRAN: woda z wylewki spada do środka misy, a nie na brzeg ani na podłogę
    for i in sz:
        t=[q[0] for q in cz[i]['tag']]
        if ('bateria' in t or 'kran' in t) and 'rurka' in t:
            Q=np.asarray(cz[i]['V']); e=Q[-6:].mean(0); p=Vector(e)-Vector((0,.012,0)); r=BV.ray_cast(p-Vector((0,.0,0)),Vector((0,-1,0)))
            if np.ptp(Q[:,1])<.05: continue
            d=None if r[0] is None else float(p.y-r[0].y); w=0 if d is None else sum(BV.ray_cast(r[0]+Vector((0,.03,0)),x,1.6)[0] is not None for x in [Vector((np.cos(x),0,np.sin(x))) for x in np.arange(12)*np.pi/6])
            if d is None or w<11: U.append(['B','kran',f'woda z wylewki nie trafia do misy (spada {"obok" if d is None else f"{d*100:.0f} cm na krawędź"})',skrot(e)])
    # 8 RUCH: obracająca się część nie może się o nic zaczepiać i musi siedzieć na osi trzymanej z obu stron
    for nz,ln,os_,k in RUCH.get(n,[]):
        I=[i for i in sz if LIN[i] in ln]; R_=suma([M[i] for i in I]); c=np.array(os_); inne=[i for i in sz if i not in I]; r=max(np.hypot(*(np.asarray(cz[i]['V'])[:,[1,2]]-c[[1,2]]).T).max() for i in I)
        W_=m3.Manifold.revolve(m3.CrossSection([[(0,-.05),(r,-.05),(r,.05),(0,.05)]]),24).rotate([0,90,0]).translate([float(x) for x in c])
        for i in inne:
            X=R_^M[i]
            if not X.is_empty() and grubosc(X)>.002 and X.volume()>1e-6 and np.hypot(*(np.mean(pud(X),0)-c)[[1,2]])>.07: U.append(['B','ruch',f'{nz} zaczepia o część {i} (linia {LIN[i]})',skrot(np.mean(pud(X),0))])
        piasta=m3.Manifold.cylinder(.4,.04,.04,8,True).rotate([0,90,0]).translate([float(x) for x in c]); ST=[pud(piasta^M[i]) for i in inne if not (piasta^M[i]).is_empty()]
        if not(any(a[0]<c[0]-.03 for a,b_ in ST) and any(b_[0]>c[0]+.03 for a,b_ in ST)): U.append(['B','ruch',f'{nz}: oś nie jest trzymana z obu stron',skrot(c)])
        if not any(re.search('lancuch|pas_n|tarcza_h',t[0]) for q in cz for t in q['tag']): U.append(['B','ruch',f'{nz}: pedały nie napędzają koła (brak łańcucha albo paska)',skrot(c)])
    # bryła całej rzeczy dla testów pokoi
    if any(M):
        X=suma([m for m in M if m]); me=X.to_mesh(); BR[n]=(np.array(me.vert_properties)[:,:3].astype(np.float32),np.array(me.tri_verts),bool(o['wisi']),[[k[0],[float(x) for x in pud(SK[k])[0]],[float(x) for x in pud(SK[k])[1]]] for k in K if SK[k] is not None])
    W[n]=U
pickle.dump(BR,open(S+f'test/d/b-{f}.pkl','wb')); json.dump(W,open(S+f'test/d/m-{f}.json','w'),ensure_ascii=False); print(f,len(W),'czas',round(time.time()-t0,1)); from collections import Counter; print(Counter(u[1] for U in W.values() for u in U))
