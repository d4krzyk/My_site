# DANE RUINY: każde piętro w jednym miejscu: ściany (najnowsze rzuty), stropy, pokoje z powierzchniami i meble -> dane.pkl
# Układ hotelu: x w prawo, y w górę, z w głąb. Mebel: [model, x, y, z, obrót, przechył]; x' = x + cos*mx + sin*mz, z' = z - sin*mx + cos*mz
import json,pickle,copy,re,sys
S='/tmp/claude-0/s/111232509825/scratchpad/'; RH='/home/user/My_site/zrodla/hotel/'
PL=json.load(open(RH+'model/plan.json')); MB=json.load(open(RH+'model/meble.json'))['meble']; RZ=json.load(open(S+'rzuty/dane.json'))['O']; PP=json.load(open(S+'pok/pokoje.json')); K={r['id']:r for g in PP for r in g[1]}
WYM={}
for f in ['W','A2','B2','C1','C2','D2','V2','P1']:
    for n,v in json.load(open(S+f'tek/kon/{f}.json')).items(): WYM[n]=(f,v[1])
SYN=dict(fotel='w_fotel',stolik='w_stolik',lampa_stojaca='w_lampa',n_dywan='b_dywan')
LIT={**{p:'A' for p in range(8,13)},**{p:'B' for p in range(13,18)},**{p:'C' for p in range(19,22)},**{p:'V' for p in (22,23,26)},24:'V',25:'V'}   # front i lewa strona; prawa strona 24–25 to masaże i sauna
PRAWE=['go_narozny','go_narozny_lazienka','go_jeden','go_jeden_lazienka','prl_pokoj','prl_lazienka','go_trzy','go_trzy_lazienka','go_cztery','go_cztery_lazienka','go_jeden2','go_jeden2_lazienka']
POK={'A':['go_rodz_a','go_rodz_a2','go_rodz_al','go_rodz_al2','go_front_a','go_front_al','go_front_b','go_front_bl','go_lewy','go_lewy_lazienka','go_lewy3','go_lewy3_lazienka']+PRAWE,
 'B':['go_rodz_b','go_rodz_bl','go_front_a','go_front_al','go_front_b','go_front_bl','go_wykusz','go_wykusz_p','go_wykusz_lazienka','go_wykusz_d']+PRAWE,
 'C':['go_rw','go_rw_tv','go_rw_s','go_rw_d','go_rw_h','go_rw_lazienka']+PRAWE,'V':['go_vip','go_vip_tv','go_vip_s','go_vip_h','go_vip_g','go_vip_lazienka']+PRAWE}
GR={0:'Parter',1:'Pierwsze piętro',2:'Drugie piętro',3:'Trzecie piętro',4:'Czwarte piętro',5:'Piąte piętro',6:'Szóste piętro',7:'Siódme piętro'}
REST={27:['r_wino'],28:['r_bar_k','r_bufet_b'],30:['r_gab1','r_gab2','r_gab3','r_gab4','r_bufet'],31:['r_antr'],32:['r_bar_w','r_kaw','r_salon']}
# barwa ogólna piętra tam, gdzie pokoi jeszcze nie ma: [ściana, podłoga]
OG={27:('s-plytki-prl','s-terakota'),28:('s-tapeta-prl-paski','s-parkiet'),29:('s-tapeta-prl-paski','s-wykladzina-sliwka'),30:('s-tapeta-prl-kola','s-wykladzina-luki'),31:('s-tapeta-prl-kola','s-wykladzina-luki'),32:('s-boazeria-sosna','s-parkiet'),33:('s-tynk','beton'),18:('s-tynk','beton')}
W_KAT={'A':'s-wykladzina-luki','B':'s-wykladzina-luki'}
P={}
for p in range(0,34):
    L=LIT.get(p); w=copy.deepcopy(RZ[L]['W'] if L else PL['pietra'][str(p)]['sciany']); q=PL['pietra'][str(p)]
    for s in w: s.setdefault('v1',3.34 if not s.get('e') else 3.6)
    r=[]; m=[]
    ids=POK[L] if L else [x['id'] for g in PP if g[0]==GR.get(p) for x in g[1]] or REST.get(p,[])
    if p in(24,25): ids=[i for i in ids if i not in PRAWE]
    for i in ids:
        if i not in K: print('brak pokoju',i); continue
        x=K[i]; r.append(dict(id=i,S=x['S'],F=x['F'],o=x['o'])); m+=[[SYN.get(a[0],a[0]),a[1],a[2],a[3],a[4],a[5] if len(a)>5 and not('okno' in a[0]) else 0] for a in x['m']]
    bb=[(min(f[0] for f in x['F']),max(f[1] for f in x['F']),min(f[2] for f in x['F']),max(f[3] for f in x['F'])) for x in r]
    wp=lambda x,z:any(a-.15<x<b+.15 and c-.15<z<d+.15 for a,b,c,d in bb)
    n0=len(m)
    st=[[a['id'],a['x'],a.get('y',0),a['z'],a.get('obr',0)] for a in RZ[L]['M']] if L else [[a[5],a[0],0,a[1],a[4]] for a in MB[str(p)]]
    for a in st:   # reszta piętra: rozłożenie z planu
        id=SYN.get(a[0],a[0])
        if wp(a[1],a[3]) or id not in WYM or re.search('dywan|zaslon|chodnik|piony|kanal|plafon|firan',id): continue
        if not L and WYM[id][1][4]<.45: continue      # plan nie zna wysokości drobiazgów stojących na meblach
        m.append([id,a[1],a[2],a[3],a[4],0])
    m=[a for a in m if not re.search(r'okno|plafon|zyrandol|schody|drzwik|_dywan|chodnik|klamka',a[0])]
    st=copy.deepcopy(q['strop']); P[p]=dict(W=w,R=r,M=m,st=st,otw=q['otw'],og=OG.get(p,('s-tapeta-prl-paski','s-wykladzina-luki')),nowe=n0)
    print(p,L or '-',len(w),'ścian',len(r),'pokoi',n0,'+',len(m)-n0,'mebli')
P[34]=dict(W=[],R=[],M=[],st=PL['pietra']['33']['strop'],otw=[[[10.925,28.4],[14.275,28.4],[14.275,33.3],[10.925,33.3]]],og=('s-tynk','beton'))
pickle.dump(dict(P=P,WYM=WYM,WYK=json.load(open(S+'rzuty/dane.json'))['WYK']),open('dane.pkl','wb'))
