import bpy,json,collections
bpy.ops.wm.open_mainfile(filepath='bl/elewacja/hotel/model/hotel.blend')
R=[];C=collections.Counter()
for o in bpy.data.objects:
    if o.type!='MESH':continue
    M=[m.name if m else '' for m in o.data.materials]
    if not any('szyba' in m or 'szklo' in m for m in M): continue
    for f in o.data.polygons:
        m=M[f.material_index]
        if 'szyba' in m or 'szklo' in m:
            P=[o.matrix_world@o.data.vertices[i].co for i in f.vertices]; C[(o.name,m)]+=1; R.append([m,o.name,[[round(c,3) for c in p] for p in P],[round(c,2) for c in f.normal]])
print(C); json.dump(R,open('szyby.json','w'))
for k in C: print(k,[r for r in R if r[0]==k[1] and r[1]==k[0]][:1])
for o in bpy.data.objects: print(o.name,[round(v,1) for v in o.dimensions],end='; ')
