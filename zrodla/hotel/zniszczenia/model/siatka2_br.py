import numpy as np
from shapely.geometry import Point
def brzegi(pol,ub,krok,LOS):
    u=ub.buffer(.02); O=[]
    for g in (pol.geoms if hasattr(pol,'geoms') else [pol]):
        if g.geom_type!='Polygon': continue
        for R in [g.exterior]+list(g.interiors):
            L=R.length; s=LOS()*krok
            while s<L:
                a=np.array(R.interpolate(s).coords[0]); b=np.array(R.interpolate(min(s+.02,L)).coords[0]); d=b-a; n=np.array([d[1],-d[0]])/(np.hypot(*d)+1e-9); n=-n if g.contains(Point(a+n*.03)) else n
                if u.contains(Point(a+n*.03)): O.append((a,n))
                s+=krok*(.7+LOS()*.6)
    return O
