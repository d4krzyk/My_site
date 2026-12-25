import json,sys
S='/tmp/claude-0/s/111232509825/scratchpad/'; G=[]
for l in open(S+'kat/nazwy.txt'):
    l=l.strip()
    if l[0]=='#': n,p=l[2:].split('|'); G.append([n,p,[]]); continue
    G[-1][2]=[[G[-1][1]+'_'+a.split('=')[0],a.split('=')[1]] for a in l.split(';')]
P=json.load(open(S+'meb2/podzial.json')); W=[x for v in P.values() for x in v]; J=[i[0] for g in G for i in g[2]]
print('grup',len(G),'rzeczy',len(J),'dubel',{x for x in J if J.count(x)>1},'\nbrak w nazwach',[x for x in W if x not in J],'\nzbędne',[x for x in J if x not in W and x[:2]!='w_'])
json.dump([[g[0],g[2]] for g in G],open(S+'kat/lista.json','w'),ensure_ascii=False)
