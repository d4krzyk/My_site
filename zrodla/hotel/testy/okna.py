# zasłony, firanki i żaluzje: czy nie wchodzą w parapet, sąsiednią ścianę i meble. python3 okna.py
import json,math
D=json.load(open('chodh/www/pokoje.json')); W=json.load(open('pok/wym.json'))
L=[]
def zb(o):
    if isinstance(o,dict):
        if 'S' in o and 'm' in o: L.append(o)
        else: [zb(v) for v in o.values()]
    elif isinstance(o,list): [zb(v) for v in o]
zb(D); print('pokoi',len(L)); zle=0
def bb(m):
    w=W.get(m[0]); 
    if not w: return
    sk=m[6] if len(m)>6 and isinstance(m[6],(int,float)) else 1
    a=math.radians(m[4]); P=[(m[1]+x*sk*math.cos(a)+z*math.sin(a), m[3]+(z*math.cos(a)-x*sk*math.sin(a))) for x in(w[0],w[3]) for z in(w[2],w[5])]
    return min(p[0] for p in P),max(p[0] for p in P),m[2]+w[1],m[2]+w[4],min(p[1] for p in P),max(p[1] for p in P)
for r in L:
    for m in r['m']:
        if not m[0].startswith('p_okno') or m[0][-2:] in('_z','_m','_s'): continue
        b=bb(m)
        for o in r['m']:
            if o is m or o[0].startswith(('p_dywan','p_lampa_w')): continue
            c=bb(o)
            if c and all(min(b[i+1],c[i+1])-max(b[i],c[i])>.015 for i in(0,2,4)): zle+=1; print('mebel',r['id'],m[0],o[0],[round(min(b[i+1],c[i+1])-max(b[i],c[i]),2) for i in(0,2,4)],round(m[1],2),round(m[3],2))
        for q in r['S']:
            i=(4 if q['s'] in 'ns' else 0); j=4-i; 
            if b[i]+.02<q['c']<b[i+1]-.02 and min(b[j+1],q['b'])-max(b[j],q['a'])>.02: zle+=1; print('ściana',r['id'],m[0],q['s'],q['c'],[round(v,2) for v in b])
print('kolizji',zle)
