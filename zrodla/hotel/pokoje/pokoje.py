# POKOJE: z planu hotelu (pietra.json) wycina wybrane pomieszczenia; powierzchnie świata Nugis dla każdego -> pokoje.json (czyta je pokoj3d.js)
# pole: f podłoga, w ściana, l lamperia/okładzina dołu, lh jej wysokość, lt listwa nad nią, c cokół, cw wys. cokołu, a={'n','s','e','w': inna tekstura ściany} (n = z małe = front hotelu), h wysokość, kadr=[x0,x1,z0,z1] przycięcie
import json,numpy as np; from scipy.ndimage import label; from znajdz import siatka,P,q
BO=dict(l='s-boazeria',lh=.96,lt='drewno',c='listwa'); MI=dict(l='s-boazeria-miod',lh=.96,lt='drewno',c='listwa'); GL=lambda k,h=2.1,f='s-gres':dict(f=f,l='s-glazura-'+k,lh=h,lt=None,w='s-tynk',c=None)
R=[
 ('Parter',[
  ('hol','Hol z recepcją',0,12.5,6.6,dict(f='s-posadzka',w='s-tynk',l='s-boazeria',lh=.96,lt='drewno',m='s-tapeta-luki',mh=2.9,c='listwa',cw=.14,h=4.2,ob=-35,kadr=[7.35,17.65,3.4,12.6])),
  ('bar','Bar nocny',0,3,15,dict(f='s-parkiet',w='s-tynk-granat',**MI)),
  ('kawiarnia','Kawiarnia',0,21,17,dict(f='s-lastryko-plyty',w='s-tynk-piasek',**BO)),
  ('fryzjer','Fryzjer',0,3,20,dict(f='s-lastryko-plyty',w='s-tynk',l='s-glazura-niebieska',lh=1.2,lt='drewno',c='listwa')),
  ('szatnia','Szatnia',0,3,2,dict(f='s-lastryko-plyty',w='s-tynk',**MI)),
  ('kierownik','Gabinet kierownika',0,21,10,dict(f='s-jodelka',w='s-tapeta-fale',**MI)),
  ('kuchnia_b','Kuchnia kawiarni',0,21,25,GL('biala',3.4,'s-gres-ceglasty'))]),
 ('Pierwsze piętro',[
  ('klub','Klub: bilard i brydż',1,3,6,dict(f='s-parkiet',w='s-tynk-szalwia',**MI)),
  ('konferencje','Sala konferencyjna',1,12,18,dict(f='s-wykladzina-granat',w='s-tynk',**MI)),
  ('biblioteka','Biblioteka',1,21,18,dict(f='s-jodelka',w='s-tynk-piasek',**MI)),
  ('lekarz','Lekarz',1,21,22.5,dict(f='s-lastryko-plyty',w='s-tynk',l='s-olejna-piasek',lh=1.5,lt=None,c='listwa')),
  ('toaleta','Toaleta gości',1,4,21,GL('szalwia'))]),
 ('Rozrywka i sport',[
  ('flipery','Salon fliperów',2,5,18,dict(f='s-lastryko-plyty',w='s-tynk-niebieski',**MI)),
  ('kregielnia','Kręgielnia',2,20,28,dict(f='s-klepka',w='s-tynk-piasek',l='s-olejna-niebieska',lh=1.2,lt='drewno',c='listwa')),
  ('kino','Sala kinowa',2,12,6,dict(f='s-wykladzina-granat',w='s-tynk-granat',l='s-boazeria-miod',lh=1.2,lt='drewno',c='listwa',h=5.6)),
  ('dansing','Dansing',3,21,16,dict(f='s-wykladzina-granat',w='s-tapeta-kola',**MI)),
  ('radiowezel','Radiowęzeł',4,5,16,dict(f='s-wykladzina-piasek',w='s-perforacja',l='s-boazeria-miod',lh=.96,lt='drewno',c='listwa')),
  ('silownia','Siłownia',5,21,15,dict(f='s-guma',w='s-tynk',l='s-sosna',lh=1.8,lt=None,c='listwa')),
  ('szatnia_sport','Szatnia sportowa',5,8,16,GL('niebieska')),
  ('ciemnia','Ciemnia fotograficzna',6,5,20,dict(f='s-lastryko-plyty',w='s-tynk-granat',l='s-olejna-piasek',lh=1.2,lt='drewno',c='listwa')),
  ('swietlica','Świetlica dla dzieci',6,21,14,dict(f='s-wykladzina-piasek',w='s-tynk-niebieski',**BO)),
  ('szachy','Klub szachowy',6,21,21,dict(f='s-parkiet',w='s-tapeta-pasy',**MI))]),
 ('Pokoje gości',[
  ('pokoj2','Pokój dwuosobowy',7,23,13,dict(f='s-wykladzina-granat',w='s-tynk',a={'n':'s-tapeta-luki'},c='drewno')),
  ('lazienka','Łazienka w pokoju',7,19,14,GL('piasek')),
  ('narozny','Pokój narożny: sypialnia',7,23,5,dict(f='s-parkiet',w='s-tynk',ob=35,a={'w':'s-tapeta-liscie'},c='drewno')),
  ('korytarz','Hol wind na piętrze',7,9,25,dict(f='s-parkiet',w='s-tynk',l='s-boazeria',lh=.96,lt='drewno',c='listwa',kadr=[.42,17.6,22.8,33.2])),
  ('vip_salon','Apartament VIP: salon',13,13,5,dict(f='s-jodelka',w='s-tapeta-fale',**MI)),
  ('vip_sypialnia','Apartament VIP: sypialnia',13,3,7,dict(f='s-wykladzina-granat',w='s-tynk',ob=145,a={'n':'s-tapeta-pasy'},c='drewno')),
  ('vip_lazienka','Apartament VIP: łazienka',13,2,2.7,GL('niebieska')),
  ('sauna','Sauna',19,21,11,dict(f='s-gres',w='s-sosna',c=None)),
  ('laznia','Łaźnia z ciepłym basenem',19,21,18,GL('niebieska',2.4)),
  ('masaz','Masaż i kąpiele',18,21,21,dict(f='s-lastryko-plyty',w='s-tynk',l='s-glazura-szalwia',lh=1.5,lt='drewno',c=None))]),
 ('Kuchnia i sale',[
  ('przygotowalnia','Przygotowalnia',21,21,19,GL('biala',3.4,'s-gres-ceglasty')),
  ('cukiernia','Winiarnia',21,13,7,dict(f='s-gres-ceglasty',w='s-tynk',l='s-kamien',lh=1.6,lt='drewno',c=None)),
  ('bar_k','Bar koktajlowy',22,21,5,dict(f='s-parkiet',w='s-tynk-granat',**MI)),
  ('gabinet','Gabinet do kolacji',24,3,3,dict(f='s-jodelka',w='s-tapeta-liscie',**BO)),
  ('muzyczny','Pokój muzyczny',26,3,3,dict(f='s-parkiet',w='s-tynk-niebieski',**BO)),
  ('tv','Salon telewizyjny',26,3,20,dict(f='s-wykladzina-piasek',w='s-tapeta-kola',**MI)),
  ('czytelnia','Czytelnia',26,21,9,dict(f='s-parkiet',w='s-tynk-szalwia',**MI))]),
 ('Zaplecze',[
  ('pralnia','Pralnia',-1,8,30,GL('biala',1.5)),
  ('wezel','Węzeł cieplny',-1,3,18,dict(f='s-beton',w='s-deski-beton',l='s-olejna-szalwia',lh=1.2,lt=None,c=None)),
  ('warsztat','Warsztat',-1,21,9,dict(f='s-beton',w='s-deski-beton',l='s-olejna-niebieska',lh=1.2,lt=None,c=None)),
  ('schron','Schron',-1,6,6,dict(f='s-beton',w='s-deski-beton',c=None)),
  ('stolowka','Stołówka personelu',-1,21,30,dict(f='s-lastryko-plyty',w='s-tynk',l='s-olejna-piasek',lh=1.4,lt=None,c='listwa')),
  ('personel','Pokój personelu',6.4,23,16,dict(f='s-lastryko-plyty',w='s-tynk',l='s-olejna-szalwia',lh=1.2,lt=None,c='listwa')),
  ('szwalnia','Szwalnia',6.4,3,3,dict(f='s-lastryko-plyty',w='s-tynk-piasek',**BO)),
  ('dyzurka','Kuchenka piętrowa',7,4,32,GL('szalwia',1.5))]),
]
ZAM={'fotel':'w_fotel','stolik':'w_stolik','lampa_stojaca':'w_lampa'}
def prosto(O,F,mx=.16):   # narożnik z drobnym uskokiem (styk ścian różnej grubości) staje się zwykłym, prostym narożnikiem
    kon=lambda A,t:(A[t],A['c']) if A['s'] in 'ns' else (A['c'],A[t]); bl=lambda p,r:abs(p[0]-r[0])+abs(p[1]-r[1])<.03
    while True:
        KR=[A for A in O if A['b']-A['a']<=mx and not A['h'] and not A['ot']]; zm=0
        for A in KR:
            for B in KR:
                if (A['s'] in 'ns')==(B['s'] in 'ns') or A['s'] not in 'ns' or zm: continue
                for ta in 'ab':
                    for tb in 'ab':
                        if zm or not bl(kon(A,ta),kon(B,tb)): continue
                        ya,yb='ab'[ta=='a'],'ab'[tb=='a']; dl=lambda X,p,po:[(C,t) for C in O if C is not A and C is not B and (C['s'] in 'ns')==po and C['b']-C['a']>mx for t in 'ab' if bl(kon(C,t),p)]
                        V=dl(A,kon(A,ya),False); H=dl(B,kon(B,yb),True)   # długa pionowa przy końcu A, długa pozioma przy końcu B
                        if not V or not H: continue
                        (v,tv),(h,th)=V[0],H[0]; x0,x1=sorted((A['a'],A['b'])); z0,z1=sorted((B['a'],B['b'])); v[tv]=h['c']; h[th]=v['c']; O=[C for C in O if C is not A and C is not B]; zm=1
                        cx,cz=(x0+x1)/2,(z0+z1)/2
                        if any(f[0]<cx<f[1] and f[2]<cz<f[3] for f in F):   # uskok był wcięciem w murze: podłoga też się tam kończy
                            N=[]
                            for a,b,c,d in F:
                                if b<=x0 or a>=x1 or d<=z0 or c>=z1: N.append([a,b,c,d]); continue
                                N+=[r for r in ([a,b,c,max(c,z0)],[a,b,min(d,z1),d],[a,max(a,x0),max(c,z0),min(d,z1)],[min(b,x1),b,max(c,z0),min(d,z1)]) if r[1]-r[0]>.001 and r[3]-r[2]>.001]
                            F=[[round(q_,3) for q_ in r] for r in N]
                        else: F=F+[[round(q_,3) for q_ in (x0,x1,z0,z1)]]
        if zm: continue
        # ściany po tej samej stronie, które różnią się o 2–3 cm (inna grubość muru za nimi), leżą w jednej linii
        for A in sorted(O,key=lambda A:A['b']-A['a']):
            G=[B for B in O if B is not A and B['s']==A['s'] and 0<abs(B['c']-A['c'])<=.03 and B['b']-B['a']>=A['b']-A['a']]
            if not G or A['ot']: continue
            c0,c1=A['c'],max(G,key=lambda B:B['b']-B['a'])['c']; ps='we' if A['s'] in 'ns' else 'ns'
            for C in O:
                if C['s'] in ps:
                    for t in 'ab':
                        if abs(C[t]-c0)<.002 and A['a']-.03<=C['c']<=A['b']+.03: C[t]=c1
            A['c']=c1
        return O,F
def pokoj(k,x,z,o):
    k=str(k); g=siatka(k); 
    if 'kadr' in o: x0,x1,z0,z1=o['kadr']; m=np.zeros_like(g); m[round(z0/q):round(z1/q),round(x0/q):round(x1/q)]=1; g=g&m
    L,_=label(g); i=L[int(z/q),int(x/q)]; assert i,(k,x,z); M=L==i; W=P[k]['W']; Z,X=M.shape; S=[]
    def przyc(c,a,b,o_):  # dokładna współrzędna lica ściany
        for w in W:
            if w['o']==o_:
                for l in (w['c']-w['t']/2,w['c']+w['t']/2):
                    if abs(l-c)<.056 and min(b,w['b'])-max(a,w['a'])>.1: return l,w
        return c,None
    # brzegi maski -> odcinki; strona = gdzie jest ściana względem wnętrza
    for o_,st,D in (('x','n',M&~np.roll(M,1,0)),('x','s',M&~np.roll(M,-1,0)),('z','w',M&~np.roll(M,1,1)),('z','e',M&~np.roll(M,-1,1))):
        A=D if o_=='x' else D.T
        for r in np.where(A.any(1))[0]:
            v=np.r_[0,A[r].astype(int),0]; p=np.where(np.diff(v)==1)[0]; e=np.where(np.diff(v)==-1)[0]
            for a,b in zip(p,e): S.append([st,(r+(st in 'se'))*q,a*q,b*q])
    # scal odcinki z sąsiednich wierszy siatki (różnica 1 kratki = zaokrąglenie)
    O=[]
    for st,c,a,b in S:
        o_='x' if st in 'ns' else 'z'; l,w=przyc(c,a,b,o_); H=[]
        if w: H=[[max(a,h[0]),min(b,h[1]),h[2],h[3],h[4],w['e']] for h in w['h'] if min(b,h[1])-max(a,h[0])>.25]
        ot=1 if ('kadr' in o and w is None) else 0; O.append(dict(s=st,c=round(l,3),a=a,b=b,h=H,ot=ot))
    # końce odcinków do dokładnych lic ścian prostopadłych
    for A in O:
        for t in 'ab':
            kd=[B['c'] for B in O if (B['s'] in 'ns')!=(A['s'] in 'ns') and abs(B['c']-A[t])<.056 and B['a']-.06<=A['c']<=B['b']+.06]
            if kd: A[t]=round(min(kd,key=lambda c:abs(c-A[t])),3)
    zz,xx=np.where(M); bb=[xx.min()*q,(xx.max()+1)*q,zz.min()*q,(zz.max()+1)*q]
    # podłoga: prostokąty z maski (zachłannie)
    F=[]; N=M.copy()
    while N.any():
        r,c=np.argwhere(N)[0]; c1=c
        while c1<X and N[r,c1]: c1+=1
        r1=r
        while r1<Z and N[r1,c:c1].all(): r1+=1
        N[r:r1,c:c1]=0; F.append([round(v*q,3) for v in (c,c1,r,r1)])
    me=[]
    for f in P[k]['M']:
        a,b=int(f['x']/q),int(f['z']/q)
        if 0<=b<Z and 0<=a<X and M[max(0,b-5):b+6,max(0,a-5):a+6].any():
            if 'kadr' in o and not M[min(Z-1,b),min(X-1,a)] and not M[max(0,b-3):b+4,max(0,a-3):a+4].any(): continue
            me.append([ZAM.get(f['id'],f['id']),round(f['x'],3),round(f.get('y',0),3),round(f['z'],3),f.get('obr',0)])
    O,F=prosto(O,F)
    return dict(S=O,F=F,bb=[round(v,3) for v in bb],m=me)
KAT=json.load(open('kat.json'))
def widok(d,kadr): # narożnik, z którego meble i okna widać najlepiej: przy bliskich ścianach ma stać jak najmniej wysokich rzeczy
    w={}
    for ob,vis in ((35,'sw'),(-35,'se'),(145,'nw'),(-145,'ne')):
        k=0
        for s in d['S']:
            if s['s'] in vis: k-=sum((h[1]-h[0])*(1.2 if h[4]=='o' else .3) for h in s['h'])+(0 if s['ot'] else .4*(s['b']-s['a']))
        for m in d['m']:
            if m[2]>2.4: continue
            r=KAT.get(m[0]); H=r.get('h',1) if r else 1
            for s in d['S']:
                if s['s'] in vis or s['ot']: continue
                v,u=(m[3],m[1]) if s['s'] in 'ns' else (m[1],m[3])
                if abs(v-s['c'])<.7 and s['a']<u<s['b']: k+=max(0,H-.7)*1.6
        w[ob]=k
    return min(w,key=w.get)
if __name__=='__main__':
    G=[]; U=set(); br=set(); kat=set(x[0] for g in json.load(open('../kat/lista.json')) for x in g[1])|{'w_fotel','w_stolik','w_lampa'}
    for n,L in R:
        q_=[]
        for id_,naz,k,x,z,o in L:
            d=pokoj(k,x,z,o); o=dict(o); o.pop('kadr',None); o.setdefault('h',3.34); o['zp']=int(n=='Zaplecze' or id_ in('kuchnia_b','przygotowalnia')); o.setdefault('ob',widok(d,None)); d.update(id=id_,n=naz,o=o); q_.append(d); U|={v for v in list(o.values())+list(o.get('a',{}).values()) if isinstance(v,str)}; br|={m[0] for m in d['m']}-kat
            print(id_,'ścian',len(d['S']),'podłóg',len(d['F']),'mebli',len(d['m']),'okien',sum(h[4]=='o' for s in d['S'] for h in s['h']),'drzwi',sum(h[4]=='d' for s in d['S'] for h in s['h']),d['bb'])
        G.append([n,q_])
    json.dump(G,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':')); print('tekstury',sorted(U)); print('modele spoza katalogu:',sorted(br))
