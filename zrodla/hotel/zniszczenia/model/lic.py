# wielokąty wyrw dla podglądu: pnącza, trawa i szyby wiedzą, gdzie ściany już nie ma
import pickle,json
from shapely.ops import unary_union
from shapely.affinity import translate
roz=lambda g,sf:unary_union([translate(g,a*(1 if sf=='G' else -1),-b) for a in(0,.8,1.6,2.4) for b in(0,.8,1.6,2.4)])   # strop kończy się na ścianie, a nie w powietrzu

L=pickle.load(open('lica.pkl','rb')); PL=pickle.load(open('spad.pkl','rb'))['PL']
def r(g): g=g.simplify(.06); return [[[round(x,2),round(y,2)] for x,y in q.exterior.coords[:-1]] for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>.1]
O={k:r(L[k]) for k in('fr','le','pr','pf','pl','sz0','sz1','sz2')}
O['s']={f"{sf}{p}":r(roz(unary_union([q['ubyt'] for q in PL if q['r']=='s' and q['s']==sf and q['p']==p and not q.get('wyk')]),sf)) for sf in 'GR' for p in range(1,35) if any(q['r']=='s' and q['s']==sf and q['p']==p and not q['ubyt'].is_empty for q in PL)}
O['kepy']=json.load(open('kepy.json'))
json.dump(O,open('../ruina4/wyrwy.json','w'),separators=(',',':')); print(len(json.dumps(O)))
