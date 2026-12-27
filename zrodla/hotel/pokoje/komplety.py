# te same trzy pokoje z zatwierdzonych rzutów (rzuty/dane.json) umeblowane trzema kompletami -> grupy dopisane na początek pokoje.json
import json,sys; from pokoje import *
D=json.load(open('../rzuty/dane.json'))['O']['A']; [w.setdefault('e',0) for w in D['W']]; P['nA']=D
V=set(json.load(open('../tek/kon/V2.json')))
KO=dict(m=('Miód','',dict(f='s-wykladzina-granat',w='s-tynk',a={'%':'s-tapeta-luki'},c='drewno')),
 o=('Orzech','_o',dict(f='s-wykladzina-piasek',w='s-tynk',a={'%':'s-tapeta-pasy'},c='s-tynk')),
 l=('Lakier i rurka','_l',dict(f='s-parkiet',w='s-tynk',a={'%':'s-tapeta-liscie'},c='drewno')))
# pokój: nazwa, punkt w środku, ściana z tapetą, kąt widoku, drobiazgi gości [id,x,y,z,obr]
PO=[('dwuosobowy','Pokój dwuosobowy',22,13.2,'s',-35,[['g_kapelusz',23.95,.75,12.42,20],['g_ksiazka',20.32,.5,13.42,70],['g_klapki',22.05,0,13.72,90],['g_torba',21.95,0,14.5,8]]),
 ('trzyosobowy','Pokój trzyosobowy',21.5,18,'n',-145,[['g_walizka',20.0,0,18.6,-60],['g_mis',23.5,.52,16.75,180],['g_aparat',23.75,.75,19.1,25],['g_pocztowki',23.45,.75,18.85,-15]]),
 ('jednoosobowy','Pokój jednoosobowy',22,10.2,'n',-145,[['g_termos',22.62,.75,11.33,180],['g_gitara',23.2,0,9.15,150],['g_parasol',20.25,0,11.55,0]])]
DY={'dwuosobowy':'1','trzyosobowy':'2','jednoosobowy':'3'}
G=[]
for k,(kn,su,o) in KO.items():
    q_=[]
    for id_,n,x,z,sc,ob,gosc in PO:
        d=pokoj('nA',x,z,o); o_=json.loads(json.dumps(o).replace('%',sc)); o_.update(h=3.34,zp=0); o_['ob']=ob if ob is not None else widok(d,None); M=[]
        for m in d['m']:
            i=m[0]
            if i in('n_dywan','b_dywan'): i='n_dywan_'+{'m':'a','o':'b','l':'c'}[k]+DY[id_]
            elif su:
                b=i.replace('w_','b_') if i[:2]=='w_' else i
                if b+su in V: i=b+su
            M.append([i]+m[1:])
        d['m']=M+[list(g) for g in gosc]; d.update(id=f'k{k}_{id_}',n=n,o=o_); q_.append(d); print(k,id_,o_['ob'],[m[0] for m in M if m[0][:2]=='b_' and su and su not in m[0]])
    G.append(['Komplet: '+kn,q_])
R_=[g for g in json.load(open('pokoje.json')) if not g[0].startswith('Komplet')]
json.dump(G+R_,open('pokoje.json','w'),ensure_ascii=False,separators=(',',':'))
