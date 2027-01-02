# rzut szyb z przodu: promienie prostopadłe do okien, od zewnątrz; wynik = ile z nich trafia w beton przed oknem
import bpy,json; from mathutils import Vector; from mathutils.bvhtree import BVHTree
bpy.ops.wm.open_mainfile(filepath='elewacja.blend'); o=bpy.data.objects['elewacja']; T=BVHTree.FromPolygons([tuple(v.co) for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]); O=json.load(open('rob/otwory.json'))
def zm(naz,W,f,d):
    for a,e,u,v in W:
        z=n=0
        for i in range(24):
            for j in range(24): n+=1; z+=T.ray_cast(f(a+(e-a)*(i+.5)/24,u+(v-u)*(j+.5)/24),d,12.)[0] is not None
        print(naz,(a,e,u,v),'zasłonięte %d z %d'%(z,n))
L=[w for w in O['lewy'] if 43<w[2]<46]; zm('lewy bok, piętro 12',L,lambda s,y:Vector((-12.55,s,y)),Vector((-1,0,0)))
zm('tył przy dostawach',[w for w in O['tyl'] if w[2]<8 and w[0]>20],lambda s,y:Vector((s-12.5,33.65,y)),Vector((0,1,0)))
zm('front, piętra 17-18',[w for w in O['front'] if 60<w[2]<67],lambda s,y:Vector((s-12.5,-.05,y)),Vector((0,-1,0)))
for z in (9.5,12.25,14.45,17.2): print('wspornik',z-.2,z+.2,'odstęp od okien w bok',round(min(max(w[0]-z-.2,z-.2-w[1]) for w in L),2),'m')
