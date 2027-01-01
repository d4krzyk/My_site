# rzeczy przy ścianach: czy nic nie wchodzi w mur ani nie wisi w powietrzu. python3 przysciany.py [wym.json]
# Ściana to linia z pokoje.json; rzecz należy do ściany, do której jest zwrócona tyłem i której długość obejmuje jej środek.
import json,math,sys
R=json.load(open('www/pokoje.json')); W=json.load(open(sys.argv[1] if len(sys.argv)>1 else '../pok/wym.json')); zle=0; ile=0
POM=('p_dywan','p_wykl','p_okno','p_drzwi','p_zaslon','p_firan','p_roleta','p_zaluzj','p_schody','p_listwa','p_plafon','p_zyrandol','p_skrzydlo','p_parapet','p_opaska','p_palma')   # liście palmy mogą dotykać ściany
for k,r in R.items():
    for q in r['m']:
        n,x,y,z,rot=q[:5]
        if n not in W or n.startswith(POM) or rot%90: continue
        a=W[n]; h=math.radians(rot); c,s=round(math.cos(h)),round(math.sin(h)); P=[(x+u*c+v*s,z-u*s+v*c) for u in (a[0],a[3]) for v in (a[2],a[5])]
        # granica bryły w układzie planu (jak na_ w popr.py)
        x0,x1=min(p[0] for p in P),max(p[0] for p in P); z0,z1=min(p[1] for p in P),max(p[1] for p in P); ile+=1
        if k in('hol','d_dach'): continue   # hol to jedna bryła, a dach ma murki zamiast ścian
        for w in r['S']:
            po=w['s'] in 'ns'; t0,t1=(x0,x1) if po else (z0,z1); d0,d1=(z0,z1) if po else (x0,x1); m=(t0+t1)/2
            if not w['a']<m<w['b']: continue
            if any(o[0]<m<o[1] and o[2]<y+(a[1]+a[4])/2<o[3] for o in w['h']): continue   # w otworze
            g=(w['c']-d1) if w['s'] in 'se' else (d0-w['c'])   # odstęp od lica: ujemny to wejście w mur
            d=(w['c']-d0) if w['s'] in 'se' else (d1-w['c'])
            if g<-.006 and d>.0: print('ŹLE',k,n,(x,y,z,rot),w['s'],f'w murze {-g*100:.1f} cm'); zle+=1
print('rzeczy',ile,'złych',zle); sys.exit(1 if zle else 0)
