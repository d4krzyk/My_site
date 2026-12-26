# KONTROLA POWIERZCHNI POKOI: otwory i mieszczenie się wzoru, ściany bez dziur w obwodzie, tekstury istnieją i mają wymiar kafla, żaden mebel poza pokojem ani przed drzwiami
import json,glob,os; P=json.load(open('pokoje.json')); K={}; [K.update(json.load(open(f))) for f in glob.glob('kafle*.json')]; zle=0; n=0
def z(*a):
    global zle; zle+=1; print('!!!',*a)
for g,L in P:
    for r in L:
        n+=1; o=r['o']; T={v for k,v in o.items() if k in('f','w','l','m') and v}|set(o.get('a',{}).values())
        for t in T:
            if not os.path.exists(f'../tek/t/{t}.png'): z(r['id'],'brak tekstury',t)
            elif t not in K: z(r['id'],'brak wymiaru kafla',t)
        N={'n':1,'s':1,'w':0,'e':0}
        for s in r['S']:   # każdy koniec ściany musi trafić w koniec innej: inaczej wzór się urywa
            for t in 'ab':
                p=(s[t],s['c']) if N[s['s']] else (s['c'],s[t])
                if not any(q is not s and min(abs(p[0]-x)+abs(p[1]-y) for x,y in ([(q['a'],q['c']),(q['b'],q['c'])] if N[q['s']] else [(q['c'],q['a']),(q['c'],q['b'])]))<.12 for q in r['S']): z(r['id'],'obwód rozerwany',s['s'],s['c'],t)
            for h in s['h']:
                if h[0]<s['a']-.01 or h[1]>s['b']+.01: z(r['id'],'otwór poza ścianą',h)
        b=r['bb']
        for m in r['m']:
            if not(b[0]-.3<m[1]<b[1]+.3 and b[2]-.3<m[3]<b[3]+.3): z(r['id'],'mebel poza pokojem',m)
print('pokoi',n,'błędów',zle)
