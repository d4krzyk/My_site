import bpy,json,collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree
bpy.ops.wm.open_mainfile(filepath='bl/elewacja/hotel/model/hotel.blend')
V,F=[],[]
for o in bpy.data.objects:
    if o.type!='MESH' or o.name in('skorupa-daleka',) or o.name.startswith(('oscie','drzwi','skrzyd')): continue
    k=len(V); V+=[o.matrix_world@v.co for v in o.data.vertices]; F+=[tuple(k+i for i in p.vertices) for p in o.data.polygons]
B=BVHTree.FromPolygons(V,F)
W=[];odp=collections.Counter();ok=collections.Counter()
for m,ob,P,n in json.load(open('szyby.json')):
    r=m.split('|')[0][6:]
    if r not in('zwykle','szerokie') or len(P)!=4: continue
    xs,zs,ys=zip(*P); d=0 if abs(n[0])>.9 else 1; s=1 if n[d]>0 else -1
    u=zs if d==0 else xs; u0,u1,y0,y1=min(u),max(u),min(ys),max(ys)
    pl=[p[d] for p in P][0]
    lico={(0,1):12.7,(0,-1):-12.5,(1,1):33.6,(1,-1):0.}[(d,s)]
    if abs(pl-lico)>1.2: odp[(r,d,s,'cofniete')]+=1; continue
    def traf(a,y):
        q=[0,0,y]; q[d]=lico+s*1.2; q[1-d]=a; dd=[0,0,0]; dd[d]=-s
        h=B.ray_cast(Vector(q),Vector(dd),3); return h[3] or 9
    def czysto(e,dol):   # brzeg ramy leży w całości na płaskiej ścianie
        pts=[(u0-e+(u1-u0+2*e)*i/6,y) for i in range(7) for y in(y0-dol,y1+e)]+[(a,y0-dol+(y1-y0+e+dol)*i/6) for i in range(7) for a in(u0-e,u1+e)]
        return all(abs(traf(a,y)-1.2)<.07 for a,y in pts)
    gl=traf((u0+u1)/2,(y0+y1)/2)-1.2
    c=(1 if czysto(.42,.42) else 0)+(2 if czysto(.45,1.05) else 0)
    ok[(r,d,s,c)]+=1
    W.append([d,s,round(lico,2),round(u0,3),round(u1,3),round(y0,3),round(y1,3),round(gl,3),c])
print(ok,odp); json.dump(W,open('nug/okna.json','w'),separators=(',',':'))
print(sorted({(w[0],w[1],w[3],w[4]) for w in W})); print(sorted({(w[5],w[6]) for w in W if w[0]==1 and w[1]==-1})[:6])
