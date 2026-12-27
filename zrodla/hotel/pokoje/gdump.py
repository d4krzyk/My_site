import json
from pokoje import *
D=json.load(open('../rzuty/dane.json'))
K=D['K']; W=json.load(open('../test/d/x.json')) if 0 else None
for f in 'ABCV':
    d=D['O'][f]; [w.setdefault('e',0) for w in d['W']]; P['n'+f]=d
R=dict(jeden=[('A',22.75,10.5),('A',18.95,9.6)],dwojeS=[('A',13.6,16.3)],cztery3=[('A',22.5,18.25),('A',19,16)],cztery2=[('A',22.5,24.4),('A',19,22.15)],tr=[('A',22.75,31.8)],rA=[('A',3.2,3.6),('A',2.75,9.8),('A',1.55,6),('A',3.95,6)],rB=[('B',4.75,3.85),('B',3.35,6.15)],fA=[('A',7.9,5.4),('A',8.35,10.85)],fB=[('A',15.5,5.55),('A',14.35,11.25)],tyl=[('A',.5,31.6),('A',7.9,31.6)],l4a=[('A',7.4,16.2),('A',8.6,15.1)],l4b=[('A',.45,19.9),('A',8.6,21.45)],nar=[('A',18.55,4),('A',19.3,5.55)],wyk=[('B',2.75,12.8),('B',9.4,17.1),('B',8.4,15.45),('B',.45,20.6),('B',5.35,20.6)],vip=[('V',10.1,3.8),('V',.45,2.55),('V',.45,6.9),('V',10.55,9.3),('V',.45,10.75),('V',8.4,11.45),('V',11.45,11.45)],rw=[('C',10.1,3.8)])
if __name__=='__main__':
    import sys
    ids=set()
    for k,v in R.items():
        for f,x,z in v:
            r=pokoj('n'+f,x,z,{}); print('##',k,f,[round(float(a),2) for a in r['bb']],' '.join(s['s']+str(s['c'])+':'+str(round(s['a'],2))+'-'+str(round(s['b'],2))+(''.join('['+h[4]+str(round(h[0],2))+'-'+str(round(h[1],2))+']' for h in s['h'])) for s in r['S'] if s['b']-s['a']>.1) if len(sys.argv)>1 else '')
            for m in r['m']: ids.add(m[0]); print('  ',m[0],*[round(float(a),2) if not isinstance(a,(list,dict,str)) and a is not None else a for a in m[1:]],end=';')
            print()
    print({i:K.get(i) for i in sorted(ids)})
