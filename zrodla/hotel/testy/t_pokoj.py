# TESTY POKOJU: python t_pokoj.py i/n -> d/p-i.json ; geometria mebli z t_model (d/b-*.pkl), układ z pok/pokoje.json
from wsp import *; from karty import *; import glob,time,os; from scipy.ndimage import binary_dilation,label
I_,N_=map(int,sys.argv[1].split('/')); t0=time.time(); BR={}
for f in glob.glob(S+'test/d/b-*.pkl'): BR.update(pickle.load(open(f,'rb')))
BL={}; [BL.update(json.load(open(f))) for f in glob.glob(S+'test/d/m-*.json')]
P=[r for g in json.load(open(S+'pok/pokoje.json')) for r in g[1] if len(sys.argv)<3 or re.search(sys.argv[2],r['id'])][I_::N_]; W={}; MM={}
if 'PROBA' in os.environ:   # przy tysiącu książek: tylko te z jednego regału, stojące prosto
    for r in P: r['m']=[m for m in r['m'] if m[0][:4]!='p_ks' or m[4] not in(0,180) or (len(m)<6 or not m[5]) and (float(os.environ['PROBA'])-.5<m[1]<float(os.environ['PROBA'])+.5)]
def model(n):
    if n not in MM: v,t,w,k=BR[n]; MM[n]=(m3.Manifold(m3.Mesh(vert_properties=v,tri_verts=t)),v.min(0),v.max(0),w,k)
    return MM[n]
def obr(a): c,s=np.cos(np.radians(a)),np.sin(np.radians(a)); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def box(x0,x1,y0,y1,z0,z1): return m3.Manifold.cube([float(x1-x0),float(y1-y0),float(z1-z0)]).translate([float(x0),float(y0),float(z0)])
PLASKIE=r'dywan|chodnik|wycieraczka|parkiet|mata$|podest|podium|woda_n|tor$|estrada|scena|brodzik'; TKAN=r'zaslon[ay]|kotara'
NASCIENNE=r'instrukcja|panel_[ab]|gasnica|lustro$|plafonik|stojak$|obraz|bateria|lustro_[ol]$|wieszak(_[ol])?$|recznik|kinkiet|tablica|gablota|ekran|hydrant|szafka_w|zegar|pisuar|stojak_kije|suszarka_zdjec|okap|kolo_rat|apteczka|zaslona|lampa_bilard|kanal|wydawka'
BEZPRZODU=r'^._(donice_d|woda_|lina_b|drabinka|zielen|pilka_p|kolo_p|stojak_p$|palto|segr|rzad|okl|stol|stolik|dywan|chodnik|kwiat|donica|lamp|puf|hoker|taboret|krzes|zegar|wieszak$|parkiet|podium|woda_n|estrada|scena|plafon|kinkiet|zaslona|kotara|mata|kosz|popiel|bilard|pilkarz|ping|perkusja|fortepian|luneta|mikrofon|pulpit|reflektor|worek|zyrandol|walizka|dzwonek|ksiega|rury|kanal|pion|filar|podest|tor|okap|parawan|beczk|skrzynk|garnek|wozek|kanka|kufer|gasnica|zsyp|materace|lozko|prycza|wanna|basen|kabina|umywalk|recznik|lustro|tablica|wycier|n_|lezanka|kozetka|balia|wiadro|barierka|lawa|lawka|piony|rozdz|telefon|projektor|trzon|stojak_nart|drabinki|koziol|atlas|skrzynia|mebel|stos)'
for r in P:
    U=[]; O=[]; rn=r['id']; H=r['o']['h']
    for i,m in enumerate(r['m']):
        if re.match('p_(boaz_sch|skos_|filar_k)',m[0]): continue   # części ściany
        n=m[0]
        if re.match('p_(murek_|windy_d|pawilon_d)',n): continue   # mury dachu są już w liście ścian
        if n not in BR: U.append(['U','brak modelu',n,None]); continue
        M,lo,hi,w,k=model(n); R=obr(m[4]); T=np.array([m[1],m[2],m[3]],float); X=M.rotate([0,0,float(m[5]) if len(m)>5 else 0.]).rotate([0,float(m[4]),0]).translate([float(q) for q in T]); a,b=pud(X); O.append(dict(i=i,n=n,M=X,a=a,b=b,R=R,T=T,wisi=w,lo=lo,hi=hi,k=[(q[0],) for q in k],p=R@np.array([0,0,-1.]),pl=bool(re.search(PLASKIE,n)),tk=bool(re.search(TKAN,n))))
    # wnętrze: prostokąty podłogi (siatka 5 cm)
    bb=r['bb']; q=.05; X0,Z0=bb[0]-.3,bb[2]-.3; nx,nz=int((bb[1]-bb[0]+.6)/q)+1,int((bb[3]-bb[2]+.6)/q)+1; G=np.zeros((nz,nx),bool)
    for x0,x1,z0,z1 in r['F']: G[round((z0-Z0)/q):round((z1-Z0)/q),round((x0-X0)/q):round((x1-X0)/q)]=1
    wn=lambda x,z:(lambda i,j:0<=i<nz and 0<=j<nx and G[i,j])(int((z-Z0)/q),int((x-X0)/q))
    N={'n':(0,1),'s':(0,-1),'w':(1,0),'e':(-1,0)}; SC=[]; DR=[]; OK=[]
    def pas(s,a,b,d0,d1,y0,y1):   # prostopadłościan przy ścianie: d0..d1 od lica do środka pokoju
        c=s['c']; nx_,nz_=N[s['s']]; u=sorted((c+d0*(nx_ or nz_),c+d1*(nx_ or nz_))); return box(a,b,y0,y1,*u) if s['s'] in 'ns' else box(*u,y0,y1,a,b)
    for s in r['S']:
        if s.get('ot'): continue
        SC.append((s,pas(s,s['a']+.01,s['b']-.01,-.14,-.004,0,H)))
        for h in s['h']: (DR if h[4] in 'dp' else OK).append((s,h))
    PRZ=[(s,h,pas(s,h[0],h[1],-.2,.03,h[2],h[3])) for s,h in DR+OK]
    wsp=lambda A,B_:not(np.any(A['a']>B_['b']) or np.any(B_['a']>A['b']))
    # A mebel–mebel
    for x,A in enumerate(O):
        for B_ in O[x+1:]:
            if not wsp(A,B_) or A['pl'] or B_['pl']: continue
            X=A['M']^B_['M']
            if X.is_empty(): continue
            d=grubosc(X); v=X.volume()*1e6
            if re.search('woda_[bn]|zielen_',A['n']+B_['n']): continue   # woda dotyka basenu, liście donicy
            if {A['n'],B_['n']}=={'p_bulki','p_koszyk_p'} or 'p_balustr' in A['n']==B_['n']: continue
            if d>(.02 if A['tk'] or B_['tk'] else .006) and v>1.5: U.append(['B','kolizja mebli',f"{A['n']} wchodzi w {B_['n']} na {d*100:.1f} cm",skrot(np.mean(pud(X),0))] if 0 else ['B','kolizja mebli',f"{A['n']} wchodzi w {B_['n']} na {d*100:.1f} cm",[round(float(v_),2) for v_ in np.mean(pud(X),0)]])
    sk=lambda v:[round(float(x),2) for x in v]
    for A in O:
        n=A['n']; c=(A['a']+A['b'])/2
        zk=lambda i:np.linspace(min(A['a'][i]+.03,c[i]-.04),max(A['b'][i]-.03,c[i]+.04),4)   # płaska rzecz na ścianie: obrys podłogi bywa zaokrąglony do 2-3 cm
        if not re.search('lina_b|pilka_p|kolo_p|woda_b',n) and not any(wn(x,z) for x in zk(0) for z in zk(2)): U.append(['B','poza pokojem',n+' stoi za ścianą, w sąsiednim pomieszczeniu',sk(c)]); A['poza']=1; continue
        # B ściany i otwory
        W_=A['M']
        for s,h,b in PRZ: W_=W_-b if A['tk'] else W_
        for s,b in SC:
            X=W_^b
            if X.is_empty(): continue
            for s2,h,o in PRZ:
                if s2 is s: X=X-pas(s,h[0],h[1],-.2,.0,h[2],h[3])
            if X.is_empty(): continue
            a_,b_=pud(X); d=(b_-a_)[2 if s['s'] in 'ns' else 0]
            if d>.012 and X.volume()>3e-6: U.append(['B','wchodzi w ścianę',f"{n} wchodzi w ścianę {s['s']} na {d*100:.0f} cm",sk((a_+b_)/2)])
        # C drzwi: skrzydło (0,9 m w głąb, 2,1 m wys.) i przejście
        if not A['pl'] and A['a'][1]<2.1:
            for s,h in DR:
                if h[2]>.5: continue   # okienko w ścianie, nie drzwi: pod nim ma stać lada
                X=A['M']^pas(s,h[0]+.02,h[1]-.02,.0,.85 if h[4]=='d' else .55,.04,2.05)
                if not X.is_empty() and X.volume()>1e-5: U.append(['B','zastawione drzwi',f"{n} stoi w świetle drzwi ({s['s']}, {h[0]:.2f}–{h[1]:.2f})",sk(c)])
        # D okno: mebel zasłania szybę albo wchodzi w parapet
        if not A['tk'] and not re.search('lamp|kwiat|donica|kinkiet|zaslon',n):
            for s,h in OK:
                b=pas(s,h[0],h[1],-.1,.30,h[2]+.12,h[3]); X=A['M']^b
                if not X.is_empty():
                    a_,b_=pud(X); e=0 if s['s'] in 'ns' else 2; p=(b_-a_)[e]*(b_-a_)[1]/((h[1]-h[0])*(h[3]-h[2]))
                    if p>.04 and re.search(NASCIENNE+'|szafa|regal|kredens|witryna|lodowka',n): U.append(['B','zasłonięte okno',f'{n} zasłania {p*100:.0f}% okna',sk(c)])
                X=A['M']^pas(s,h[0]-.06,h[1]+.06,-.12,r['o'].get('pw',.075),h[2]-.05,h[2]+.012)
                if h[2]>.3 and not X.is_empty() and grubosc(X)>.006: U.append(['B','kolizja z parapetem',f'{n} wchodzi w parapet',sk(np.mean(pud(X),0))])
        elif A['tk']:
            for s,h in OK:
                X=A['M']^pas(s,h[0]-.06,h[1]+.06,-.12,r['o'].get('pw',.075),h[2]-.045,h[2])
                if h[2]>.3 and not X.is_empty() and grubosc(X)>.004: U.append(['B','kolizja z parapetem',f'{n} wchodzi w parapet',sk(np.mean(pud(X),0))])
        # E podparcie
        if .03<A['a'][1]<2.4 and not A['tk'] and not re.search('tablica_pieter|kanal|rury|lampa_bilard|okap',n):
            pod=box(A['a'][0],A['b'][0],A['a'][1]-.012,A['a'][1]+.006,A['a'][2],A['b'][2]); st=any(B_ is not A and not(pod^B_['M']).is_empty() for B_ in O if not B_.get('poza')) or abs(r['o'].get('h',99)-A['b'][1])<.02   # albo wisi u sufitu
            sc=min([abs((s['c']-(A['a'] if N[s['s']][0 if s['s'] in 'we' else 1]>0 else A['b'])[0 if s['s'] in 'we' else 2])) for s,_ in SC if min(s['b'],(A['b'] if s['s'] in 'ns' else A['b'])[0 if s['s'] in 'ns' else 2])-max(s['a'],A['a'][0 if s['s'] in 'ns' else 2])>.02] or [9])
            if re.search('plaszcz|palto|ramiaczko',A['n']) and any(re.search('wieszak|stojak_p$',B_['n']) and wsp(A,B_) for B_ in O): st=True   # wisi hakiem na drążku
            if not st and sc>.05 and n not in('p_lina_b','p_tablica_m','p_okno_loza','p_okno_loza_s'): U.append(['B','lewituje',f"{n} na wysokości {A['a'][1]:.2f} m: nic pod spodem"+(f', {sc*100:.0f} cm od ściany' if sc<1 else ''),sk(c)])
            if not st and sc<=.05:   # wisi na ścianie: plecami do niej
                pl=-A['p']; do=min(((abs((s['c']-(A['a'] if N[s['s']][0 if s['s'] in 'we' else 1]>0 else A['b'])[0 if s['s'] in 'we' else 2])),s) for s,_ in SC if min(s['b'],A['b'][0 if s['s'] in 'ns' else 2])-max(s['a'],A['a'][0 if s['s'] in 'ns' else 2])>.02),key=lambda v:v[0])[1]; ns=np.array([N[do['s']][0],0,N[do['s']][1]])
                if A['p']@ns<.7 and re.search(NASCIENNE,n): U.append(['B','tyłem do pokoju',f'{n} wisi przodem do ściany albo bokiem',sk(c)])
    # E2 listwa na ścianie (lamperia, pas nad płytkami, listwa boazerii) nie może przecinać rzeczy przy ścianie
    o_=r['o']; BO=lambda t:bool(re.match('s-(boaz|panele)',t or ''))
    for s,_ in SC:
        gl=s.get('w') or (o_.get('a') or {}).get(s['s']) or o_.get('w'); la=s.get('l') or (not s.get('w') and not (o_.get('a') or {}).get(s['s']) and o_.get('l')); lh=s.get('lh') or o_.get('lh'); lt=(s.get('lt') or o_.get('c')) if s.get('l') else o_.get('lt'); L_=[]
        if BO(gl): L_.append((H-.075,H-.004,.028))
        if la and lt: L_+=[(lh-.050,lh+.022,.020),(lh-.004,lh+.022,.060)] if BO(la) else [(lh-.035,lh+.035,.030)]
        for y0,y1,d in L_:
            b=pas(s,s['a'],s['b'],.0,d,y0,y1)
            for h in s['h']: b=b-pas(s,h[0]-.075,h[1]+.075,-.1,.2,h[2],h[3]+.075)
            for A in O:
                if A['tk'] or A.get('poza'): continue
                X=A['M']^b
                if not X.is_empty() and grubosc(X)>.004: U.append(['B','przecina listwę',f"{A['n']} wchodzi w listwę na ścianie {s['s']} (wysokość {y0:.2f}–{y1:.2f} m)",sk((A['a']+A['b'])/2)])
    # E3 drobiazg na meblu musi stać na nim całą podstawą
    for A in O:
        if A.get('poza') or A['tk'] or not .2<A['a'][1]<2.2 or 'wieszak' in A['n']: continue
        y=A['a'][1]; pod=box(A['a'][0],A['b'][0],y-.012,y+.006,A['a'][2],A['b'][2])
        if not any(B_ is not A and not(pod^B_['M']).is_empty() for B_ in O if not B_.get('poza')): continue   # wisi na ścianie albo pod sufitem
        D_=A['M'].trim_by_plane([0,-1,0],-(y+.012)).rotate([90,0,0]).project()
        for B_ in O:
            if B_ is A or B_.get('poza') or B_['a'][1]>y-.004 or np.any(B_['a'][[0,2]]>A['b'][[0,2]]) or np.any(A['a'][[0,2]]>B_['b'][[0,2]]): continue
            T_=B_['M'].trim_by_plane([0,-1,0],-(y+.006)).trim_by_plane([0,1,0],y-.35)
            if not T_.is_empty(): D_=D_-T_.rotate([90,0,0]).project()
        p=D_.area()
        if re.search('palto|ramiaczko|listwa_s|materac_|recznik_l|lina_b',A['n']) or any(B_['n']=='p_stojak_p' and not (pod^B_['M']).is_empty() for B_ in O): continue   # wisi na drążku albo leży na półce z rurek
        if p>2e-4 and p>.04*A['M'].rotate([90,0,0]).project().area(): U.append(['B','wystaje poza blat',f"{A['n']}: {p*1e4:.0f} cm² podstawy wisi w powietrzu",sk((A['a']+A['b'])/2)])
    Z=[A for A in O if not A.get('poza')]
    # zajętość podłogi do 1,9 m
    ZA=np.zeros_like(G); IX={}
    for A in Z:
        if A['pl'] or A['tk'] or A['a'][1]>1.9: continue
        X=A['M'] if A['b'][1]<1.9 else A['M'].trim_by_plane([0,-1,0],-1.9)
        if A['a'][1]>=.5: continue   # rzeczy na meblach
        m_=np.zeros_like(G); cs=X.trim_by_plane([0,1,0],.05); 
        if cs.is_empty(): continue
        v=np.array(cs.to_mesh().vert_properties)[:,:3]; t=np.array(cs.to_mesh().tri_verts); T_=v[t][:,:,[0,2]]
        for tr in T_:
            a_,b_=tr.min(0),tr.max(0); j0,j1=int((a_[0]-X0)/q),int((b_[0]-X0)/q); i0,i1=int((a_[1]-Z0)/q),int((b_[1]-Z0)/q)
            if (j1-j0)*(i1-i0)<=1: m_[max(0,i0):i1+1,max(0,j0):j1+1]=1; continue
            jj,ii=np.meshgrid(np.arange(max(0,j0),min(nx,j1+1)),np.arange(max(0,i0),min(nz,i1+1))); px,pz=X0+(jj+.5)*q,Z0+(ii+.5)*q; e=[]
            for a in range(3): p1,p2=tr[a],tr[(a+1)%3]; e.append((p2[0]-p1[0])*(pz-p1[1])-(p2[1]-p1[1])*(px-p1[0]))
            e=np.array(e); m_[ii,jj]|=(e>=-1e-3).all(0)|(e<=1e-3).all(0)
        IX[id(A)]=m_
        if not re.search(r'_krzes|taboret|hoker',A['n']): ZA|=m_
    wolne=G&~ZA; kr=lambda R_:(lambda y,x:x*x+y*y<=(R_/q)**2)(*np.ogrid[-int(R_/q+1):int(R_/q+2),-int(R_/q+1):int(R_/q+2)])
    pel=np.pad(~wolne,20,constant_values=True)
    for R_,poz in ((.29,'B'),(.39,'U')):
        st=~binary_dilation(pel,kr(R_))[20:-20,20:-20]; L,nl=label(st); wej=set()
        for s,h in DR:
            if h[2]>.5: continue
            e=(h[0]+h[1])/2; n_=N[s['s']]
            for d in (.35,.45,.6,.8):
                x,z=(e,s['c']+n_[1]*d) if s['s'] in 'ns' else (s['c']+n_[0]*d,e); i,j=int((z-Z0)/q),int((x-X0)/q)
                if 0<=i<nz and 0<=j<nx and L[i,j]: wej.add(int(L[i,j])); break
            else:
                if poz=='B' : U.append(['B','brak przejścia',f"nie da się wejść drzwiami {s['s']} {h[0]:.2f}–{h[1]:.2f}",None])
        if len(wej)>1 and poz=='B': U.append(['B','brak przejścia','między drzwiami nie ma przejścia szerokiego na 60 cm',None])
        if len(sys.argv)>3: from PIL import Image; Image.fromarray(np.where(wolne,np.where(st,255,160),0).astype(np.uint8)).resize((nx*4,nz*4)).save(sys.argv[3]+f'-{r["id"]}-{poz}.png')
        dos=np.isin(L,list(wej)) if wej else np.zeros_like(st)
        for A in Z:
            if id(A) not in IX or not DR or A['pl'] or re.search(r'okno_loza|stolik_d|woda_b|p_szkl$|lina_b|kolo_p|kwiat|donica|lampa|kosz|dywan|filar|rury|pion|kanal|parasol|walizka|torba|gitara|_mis|szczotka$|mop$|winda_|suszarka$|klapki|pilka',A['n']): continue
            z_=binary_dilation(IX[id(A)],kr(R_+(.30 if R_<.3 else .34)))
            if re.search('nocn',A['n']) and any('lozko' in B_['n'] and max(max(A['a'][0]-B_['b'][0],B_['a'][0]-A['b'][0]),max(A['a'][2]-B_['b'][2],B_['a'][2]-A['b'][2]))<.16 for B_ in O): continue   # do szafki nocnej sięga się z łóżka
            if re.search('wc',A['n']) and any('p_kabina' in B_['n'] for B_ in O): continue   # drzwi kabiny są w modelu zamknięte
            if not (z_&dos).any(): U.append([poz,'nie da się podejść',f"do {A['n']} nie ma dojścia"+('' if poz=='B' else ' bez przeciskania się bokiem'),sk((A['a']+A['b'])/2)])
    # E4 dojście do każdego siedzenia (uwaga autora 2026-12-28): od drzwi wolne przejście na 60 cm, krzesła liczą się jak stoją; do fotela i sofy od przodu albo od przedniego rogu, do krzesła przy stole z boku albo od tyłu, do pufa i hokera z dowolnej strony
    if DR and IX:
      ZLE=set()
      for RS in (.18,.30):   # najpierw bokiem (postać ma animację przeciskania), potem normalnie
          ZB=np.zeros_like(G); [ZB.__ior__(m_) for m_ in IX.values()]; st=~binary_dilation(np.pad(~(G&~ZB),20,constant_values=True),kr(RS))[20:-20,20:-20]; L,nl=label(st); wej=set()
          for s,h in DR:
              if h[2]>.5: continue
              e=(h[0]+h[1])/2; n_=N[s['s']]
              for d in (.35,.45,.6,.8,1.0):
                  x,z=(e,s['c']+n_[1]*d) if s['s'] in 'ns' else (s['c']+n_[0]*d,e); i,j=int((z-Z0)/q),int((x-X0)/q)
                  if 0<=i<nz and 0<=j<nx and L[i,j]: wej.add(int(L[i,j])); break
          zi,xi=np.where(np.isin(L,list(wej))); PX,PZ=X0+(xi+.5)*q,Z0+(zi+.5)*q
          SIE=[]
          for A in Z:
              if A['a'][1]>.5 or not re.search(r'^._(krzes|fotel|sofa|puf|hoker|taboret|lawka|wersalka|loza|lezak)',A['n']) or 'stos' in A['n']: continue
              c=A['T']+A['R']@((A['lo']+A['hi'])/2*np.array([1,0,1])); hw=(A['hi']-A['lo'])/2; dx,dz=PX-c[0],PZ-c[2]; ux,uz=A['R'][0,0],A['R'][2,0]; a_=np.abs(dx*ux+dz*uz)-hw[0]; f_=dx*A['p'][0]+dz*A['p'][2]; od=np.hypot(np.maximum(a_,0),np.maximum(np.abs(f_)-hw[2],0))
              if re.search('krzes|fotel_biur|fotel_b$',A['n']): ok=(od<RS+.16)&(f_<hw[2]+.10)
              elif re.search('puf|hoker|taboret',A['n']): ok=od<RS+.16
              else: ok=(od<RS+.30)&(f_>hw[2]-.15)
              SIE.append([A,c,ok.any()])
          for _ in range(12):   # rząd krzeseł jak na widowni: wchodzi się bokiem wzdłuż rzędu
              for s1 in SIE:
                  if not s1[2] and 'krzes' in s1[0]['n'] and any(s2[2] and 'krzes' in s2[0]['n'] and s1[0]['p']@s2[0]['p']>.97 and abs((s2[1]-s1[1])@s1[0]['p'])<.12 and np.linalg.norm(s2[1]-s1[1])<.90 for s2 in SIE): s1[2]=2
          for A,c,o in SIE:
              if not o and RS<.2: ZLE.add(id(A)); U.append(['B','nie da się usiąść',f"{A['n']}: nie ma jak dojść i usiąść",sk(c)])
              elif not o and id(A) not in ZLE: U.append(['U','siada się bokiem',f"{A['n']}: trzeba się przecisnąć bokiem",sk(c)])
    # E5 wnęka albo uskok węższy niż 30 cm w obrysie ścian: niczemu nie służy
    for s in r['S']:
        if .13<s['b']-s['a']<.30 and not s.get('ot') and not re.match('go_|d_|k[mol]_|prl',rn) and rn!='hol': U.append(['B','zbędna wnęka',f"ściana {s['s']} ma odcinek {100*(s['b']-s['a']):.0f} cm",[s['c'],0,s['a']]])
    # F krzesła przodem do stołu, przód mebla wolny
    ST=[A for A in Z if re.search(r'^._(stol(?!y)|biurko|bar$|lada|pulpit|pianino|fortepian|luneta|maszyna_szycia|konsola|stanowisko|magnetofony|toaletka|ping|hoker)',A['n'])]
    for A in Z:
        c=(A['a']+A['b'])/2
        if re.search(r'^._(krzeslo|krzeselko|fotel_biur|hoker|taboret)',A['n']) and ST and 'stos' not in A['n']:
            b=[]
            for B_ in ST:
                if B_ is A: continue
                d=np.maximum(np.maximum(B_['a']-c,c-B_['b']),0)[[0,2]]; v=np.clip(c,B_['a'],B_['b'])-c; b.append((np.hypot(*d),v,B_))
            if b:
                d,v,B_=min(b,key=lambda t:t[0]); 
                if 'konf' in rn and A['n']=='p_krzeslo_l': pass   # rzędy patrzą na podium
                elif d>1.0 and not re.search('konf|kino|dansing|muzycz|szkol',rn): U.append(['U','krzesło bez stołu',f"{A['n']}: najbliższy stół {d:.1f} m dalej",sk(c)])
                elif not re.search('taboret|hoker',A['n']) or re.search('taboret_f|c_taboret',A['n']) and 0:
                    v=((B_['a']+B_['b'])/2-c) if np.hypot(v[0],v[2])<.05 else v; v=v[[0,2]]/max(1e-9,np.hypot(v[0],v[2])); k_=np.degrees(np.arccos(np.clip(A['p'][[0,2]]@v,-1,1)))
                    if k_>50: U.append(['B','krzesło tyłem lub bokiem do stołu',f"{A['n']} względem {B_['n']}: {k_:.0f}°",sk(c)])
        if re.search(r'telefon|maszyna$',A['n']) or re.search('mikrofon',A['n']):
            w=None
            if 'mikrofon' in A['n']:
                sc_=[B_ for B_ in Z if re.search('estrada|scena',B_['n'])]; pn=[B_ for B_ in Z if re.search('perkusja|pianino|fortepian',B_['n'])]
                if pn: v=np.mean([(B_['a']+B_['b'])/2 for B_ in pn],0)-c; g=A['R']@np.array([0,0,.0]); G_=BR[A['n']][0]; gora=G_[G_[:,1]>1.40].mean(0); kier=(A['R']@np.array([gora[0],0,gora[2]]))[[0,2]]; k_=np.degrees(np.arccos(np.clip(kier@v[[0,2]]/max(1e-9,np.linalg.norm(kier)*np.hypot(v[0],v[2])),-1,1))); w=('B','sprzęt odwrócony',f"{A['n']}: główka skierowana na widownię, nie na śpiewającą osobę") if k_>90 else None
            else:
                kz=[((B_['a']+B_['b'])/2-c)[[0,2]] for B_ in Z if re.search(r'krzeslo|fotel',B_['n'])]; wl=[((B_['a']+B_['b'])/2-c)[[0,2]] for B_ in Z if 'fotel_b' in B_['n']]; wl=[v for v in wl if np.hypot(*v)<1.3];   # wystarczy, że sprzęt stoi do fotela gospodarza, a nie do krzesła gościa
                lz=[((B_['a']+B_['b'])/2-c)[[0,2]] for B_ in Z if re.search(r'lozko',B_['n'])]; kz=[v for v in kz if np.hypot(*v)<1.3] or [v for v in lz if np.hypot(*v)<1.8]
                if kz:
                    blis=lambda K:min(K,key=lambda v:np.hypot(*v)); k_=min(np.degrees(np.arccos(np.clip(A['p'][[0,2]]@v/np.hypot(*v),-1,1))) for v in [blis(kz)]+([blis(wl)] if wl else []))
                    if k_>60: w=('B','sprzęt odwrócony',f"{A['n']} odwrócony od człowieka o {k_:.0f}°")
            if w: U.append([*w,sk(c)])
        if id(A) in IX and not re.search(BEZPRZODU,A['n']) and not re.match('[ng]_',A['n']):
            w=(A['hi']-A['lo'])[0]; p=A['T']+A['R']@np.array([(A['hi']+A['lo'])[0]/2,0,A['lo'][2]]); u=A['R']@np.array([1.,0,0]); zl=0; n_=0
            for a in np.linspace(-.35,.35,5):
                for d in (.12,.3,.45):
                    y=p+u*a*w+A['p']*d; i,j=int((y[2]-Z0)/q),int((y[0]-X0)/q); n_+=1; ok=0<=i<nz and 0<=j<nx and G[i,j]; zl+=not ok
            if zl/n_>.4: U.append(['B','przodem do ściany',f"{A['n']}: przed frontem jest ściana",sk(c)])
    # G telewizor na wprost łóżka albo sofy
    for A in Z:
        if re.search(r'_tv(_[ol])?$|telewizor$',A['n']):
            c=(A['a']+A['b'])/2; S_=[B_ for B_ in Z if re.search(r'lozko|sofa|fotel(?!_biur)|kanapa|krzeslo',B_['n'])]; k_=[np.degrees(np.arccos(np.clip(A['p'][[0,2]]@(((B_['a']+B_['b'])/2-c)[[0,2]]/np.hypot(*((B_['a']+B_['b'])/2-c)[[0,2]])),-1,1))) for B_ in S_]
            if k_ and min(k_)>30: U.append(['B','sprzęt odwrócony',f"{A['n']} nie jest zwrócony do żadnego miejsca do siedzenia ani leżenia",sk(c)])
    # H powtórki
    c=defaultdict(list); [c[A['n']].append(A) for A in Z]
    for n,L_ in c.items():
        rz=[u for u in BL.get(n,[]) if u[1]=='przedmioty wbudowane w mebel']
        if len(L_)>1 and rz and n[:2]!='p_': U.append(['B','identyczna zawartość',f'{n} ×{len(L_)}: {rz[0][2][:70]}',None])
        elif len(L_)>1 and re.search(r'fliper|automat|bilard|fotele_kin|wieszak_|dywanik|maszyna_szycia|regal|szachowy|skrzynia|koziol|lozko_sch',n) and n[:2]!='p_': U.append(['B','identyczna zawartość',f'{n} ×{len(L_)} bez żadnej różnicy',None])
    # I sens
    for n in c:
        for w,gdz in SENS:
            if re.search(w,n) and not('lazienka' in gdz and re.search('łazienka|natrysk|Dach',r['n'])) and rn.split('_',1)[-1] not in gdz and rn not in gdz and not re.match('k[mol]_',rn): U.append(['B','nie pasuje do pokoju',f'{n} w pomieszczeniu „{r["n"]}”',None]); break
    # J chodnik w osi drzwi i w całości na podłodze
    for A in Z:
        if re.search('chodnik|dywan(?!ik)',A['n']) and not re.search('stos|regal',A['n']):
            pts=[wn(x,z) for x in np.linspace(A['a'][0]+.05,A['b'][0]-.05,9) for z in np.linspace(A['a'][2]+.05,A['b'][2]-.05,9)]
            if np.mean(pts)<.97: U.append(['B','dywan poza podłogą',f"{A['n']}: {100-100*np.mean(pts):.0f}% wchodzi pod ścianę",sk(A['T'])])
            w=A['b']-A['a']
            if 'chodnik' in A['n'] or max(w[0],w[2])>3*min(w[0],w[2]):
                e=0 if w[2]>w[0] else 2
                for s,h in DR:
                    if (s['s'] in 'ns')==(e==0) and h[0]-.3<A['T'][e]<h[1]+.3 and abs((h[0]+h[1])/2-A['T'][e])>.08: U.append(['B','chodnik nie w osi drzwi',f"{A['n']}: {abs((h[0]+h[1])/2-A['T'][e])*100:.0f} cm obok osi drzwi",sk(A['T'])])
    # K ławy sauny i basen dochodzą do narożnika: ustawienia narożne bez szczeliny
    for A in Z:
        if re.search('basenik|lawa_s|n_lawa',A['n']):
            d=sorted(min([abs(s['c']-(A['a'] if N[s['s']][0 if s['s'] in 'we' else 1]>0 else A['b'])[0 if s['s'] in 'we' else 2]) for s,_ in SC if (s['s'] in 'ns')==(e==2)] or [9]) for e in (0,2))
            if d[0]>.03 : U.append(['B','szczelina przy ścianie',f"{A['n']} stoi {d[0]*100:.0f} cm od ściany",sk(A['T'])])
            if 'basenik' in A['n']:
                v=BR[A['n']][0]; cs=A['M'].trim_by_plane([0,1,0],.05).project(); f=cs.area()/((A['b']-A['a'])[0]*(A['b']-A['a'])[2])
                if f<.985: U.append(['B','szczelina przy ścianie',f"{A['n']}: ścięte narożniki zostawiają dziury przy ścianie ({100-100*f:.0f}% obrysu)",sk(A['T'])])
    W[rn]=U
json.dump(W,open(S+f'test/d/p-{__import__("os").environ.get("TAG","")}{I_}.json','w'),ensure_ascii=False); print(I_,len(W),'czas',round(time.time()-t0,1)); from collections import Counter; print(Counter(u[1] for U in W.values() for u in U))
