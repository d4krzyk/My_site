# Materiały do renderu w Blenderze i własny zapis glb: siatki scalone według materiału, tekstury w osobnych plikach t/*.webp (EXT_texture_webp)
import bpy,json,struct,numpy as np,os
KAFLE=('kamien-w','deski-w','beton','gladki','deski','taras','basen','szklo'); ZE_=os.environ.get('ZESTAW','biala'); Z_=os.path.dirname(os.path.abspath(__file__))+'/zestawy/'
def PNG(n):      # zestawy morska i ceglasta to te same tekstury co biala i własna wersja daleka
    p=Z_+ZE_+'/'+n+'.png'; return p if os.path.exists(p) or n[:6]=='daleka' or n=='x' else Z_+'biala/'+n+'.png'
ROZ=dict(plyty=(2048,1024),beton=(512,512),gladki=(512,512),deski=(512,512),taras=(512,512),szklo=(512,512),basen=(256,256),okna=(2048,2048),**{'okna-swiatlo':(1024,1024),'daleka':(2048,1024),'kamien-w':(256,256),'deski-w':(512,256),'stopnie':(256,256),'wejscie-metal':(32,16),'wejscie-szyba':(16,128),'daleka-swiatlo':(1024,512)})      # rozmiary źródeł; zestaw może mieć też od razu połowę
SKALA=.5      # styl wczesnego PS2 i Dreamcasta: na stronę idą tekstury o połowę mniejsze (71 px na metr) z miękkim filtrowaniem
SZO=dict(okna=.35,szklo=.18,basen=.35,woda=.12)
def materialy(MM,K_):
    for m,M in MM.items():
        M.use_nodes=True; N=M.node_tree; b=N.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=SZO.get(m,.9); b.inputs['Specular IOR Level'].default_value=.5 if m in('szklo','woda') else .35 if m=='okna' else .15
        if m=='woda': b.inputs['Base Color'].default_value=(.10,.36,.40,1); b.inputs['Alpha'].default_value=.55; continue
        t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(PNG(m),check_existing=True); t.extension='REPEAT' if m in KAFLE else 'EXTEND'; a=N.nodes.new('ShaderNodeVertexColor'); a.layer_name='ton'; x=N.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; N.links.new(t.outputs[0],x.inputs[6]); N.links.new(a.outputs[0],x.inputs[7]); N.links.new(x.outputs[2],b.inputs['Base Color'])
        if m=='wejscie-szyba': N.links.new(t.outputs[1],b.inputs['Alpha'])
        if m in('okna','daleka'): e=N.nodes.new('ShaderNodeTexImage'); e.image=bpy.data.images.load(PNG(m+'-swiatlo'),check_existing=True); N.links.new(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.
def glb(plik,OB):
    G={'asset':{'version':'2.0','generator':'eksport.py'},'extensionsUsed':['EXT_texture_webp','KHR_materials_unlit','KHR_mesh_quantization'],'extensionsRequired':['KHR_mesh_quantization'],'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'meshes':[],'materials':[],'textures':[],'images':[],'samplers':[{'wrapS':10497,'wrapT':10497,'magFilter':9729,'minFilter':9987},{'wrapS':33071,'wrapT':33071,'magFilter':9729,'minFilter':9987}],'accessors':[],'bufferViews':[]}
    B=bytearray(); MI={}; TI={}; W=dict(tr=0,w=0,prym=0)
    def tex(n,s):
        if n not in TI: G['images'].append({'uri':'t/%s.webp'%n,'mimeType':'image/webp'}); G['textures'].append({'sampler':s,'extensions':{'EXT_texture_webp':{'source':len(G['images'])-1}}}); TI[n]=len(G['textures'])-1
        return {'index':TI[n]}
    def mat(n):
        n=n[2:].split('.')[0]
        if n not in MI:
            q={'name':n,'pbrMetallicRoughness':{'metallicFactor':0,'roughnessFactor':SZO.get(n,.9)}}
            if n=='woda': q['pbrMetallicRoughness']['baseColorFactor']=[.10,.36,.40,.55]; q['alphaMode']='BLEND'
            else: q['pbrMetallicRoughness']['baseColorTexture']=tex(n,0 if n in KAFLE else 1)
            if n in('okna','daleka'): q['emissiveTexture']=tex(n+'-swiatlo',1); q['emissiveFactor']=[1,1,1]
            if n in('okna','szklo','wejscie-szyba'): q['doubleSided']=True
            if n=='wejscie-szyba': q['alphaMode']='BLEND'
            q['extensions']={'KHR_materials_unlit':{}}      # światło jest już w kolorze wierzchołków
            G['materials'].append(q); MI[n]=len(G['materials'])-1
        return MI[n]
    def acc(a,ct,typ,cel,norm=False,mm=False):
        while len(B)%4: B.append(0)
        d=a.tobytes(); st=a.strides[0] if cel==34962 else None; v={'buffer':0,'byteOffset':len(B),'byteLength':len(d),'target':cel}
        if st: v['byteStride']=st
        G['bufferViews'].append(v); B.extend(d); q={'bufferView':len(G['bufferViews'])-1,'componentType':ct,'count':len(a),'type':typ}
        if norm: q['normalized']=True
        if mm: q['min'],q['max']=[float(x) for x in a.min(0)],[float(x) for x in a.max(0)]
        G['accessors'].append(q); return len(G['accessors'])-1
    for o in OB:
        m=o.data; m.calc_loop_triangles(); n=len(m.loops); vi=np.zeros(n,int); m.loops.foreach_get('vertex_index',vi); P=np.zeros(len(m.vertices)*3); m.vertices.foreach_get('co',P); P=P.reshape(-1,3)[vi]; N=np.zeros(n*3); m.corner_normals.foreach_get('vector',N); N=N.reshape(-1,3); U=np.zeros(n*2); m.uv_layers[0].data.foreach_get('uv',U); U=U.reshape(-1,2)
        C=np.ones(n*4); c=m.color_attributes.get('ton'); c and c.data.foreach_get('color',C); C=C.reshape(-1,4); T=np.zeros(len(m.loop_triangles)*3,int); m.loop_triangles.foreach_get('loops',T); T=T.reshape(-1,3); mi=np.zeros(len(T),int); m.loop_triangles.foreach_get('material_index',mi); pr=[]
        P=P[:,[0,2,1]]*[1,1,-1]; N=N[:,[0,2,1]]*[1,1,-1]
        ar=np.linalg.norm(np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]),axis=1); T,mi=T[ar>2e-7],mi[ar>2e-7]      # trójkąty o zerowym polu z podziału wielokątów
        for k in sorted(set(mi)):
            t=T[mi==k]; l=np.unique(t); u=U[l].copy(); re=np.zeros(len(U),int); 
            rec=np.concatenate([np.round(P[l],4),np.round(N[l]*127),np.round(u,6),np.round(C[l]*255)],1); _,ix,inv=np.unique(rec,axis=0,return_index=True,return_inverse=True); re[l]=inv.ravel(); l=l[ix]; t=re[t]
            nb=np.zeros((len(l),4),'i1'); nb[:,:3]=np.round(N[l]*127); uu=np.stack([U[l,0],1-U[l,1]],1).astype('f4'); cc=np.clip(np.round(C[l]*255),0,255).astype('u1'); ii=t.ravel().astype('u4' if len(l)>65535 else 'u2')
            pr.append({'attributes':{'POSITION':acc(P[l].astype('f4'),5126,'VEC3',34962,mm=True),'NORMAL':acc(nb,5120,'VEC3',34962,True),'TEXCOORD_0':acc(uu,5126,'VEC2',34962),'COLOR_0':acc(cc,5121,'VEC4',34962,True)},'indices':acc(ii,5125 if ii.dtype=='u4' else 5123,'SCALAR',34963),'material':mat(m.materials[k].name)}); W['tr']+=len(t); W['w']+=len(l); W['prym']+=1
        G['meshes'].append({'name':o.name,'primitives':pr}); G['nodes'].append({'name':o.name,'mesh':len(G['meshes'])-1,**({'translation':[round(o.location.x,5),round(o.location.z,5),round(-o.location.y,5)]} if o.location.length>1e-6 else {})}); G['scenes'][0]['nodes'].append(len(G['nodes'])-1)
    while len(B)%4: B.append(0)
    G['buffers']=[{'byteLength':len(B)}]; j=json.dumps(G,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
    open(plik,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(B))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(B),b'BIN\0')+B); print(os.path.basename(plik),'kB',os.path.getsize(plik)//1024,'trójkąty',W['tr'],'wierzchołki',W['w'],'materiały',len(G['materials']),'rysowania',W['prym']); return W
def webp(K_='./',T='t'):      # zestaw z zestawy/<nazwa>/*.png (albo KATALOG spoza tego katalogu) -> t/*.webp
    from PIL import Image; s=0; z=os.path.dirname(PNG('x'))+'/'; os.makedirs(K_+T,exist_ok=True); px=0
    for f in sorted(os.listdir(z)):
        if f.endswith('.png') and f[:-4] in ROZ: n=f[:-4]; I=Image.open(z+f).convert('RGBA' if n=='wejscie-szyba' else 'RGB'); r=tuple(int(v*SKALA) for v in ROZ.get(n,I.size)); I=I if I.size==r else I.resize(r,Image.BOX); I.save(K_+T+'/'+n+'.webp',quality=92,method=6,lossless=n.startswith('wejscie')); q=os.path.getsize(K_+T+'/'+n+'.webp'); s+=q; px+=I.width*I.height; print(n,I.size,q//1024,'kB')
    print('razem webp',s//1024,'kB, w pamięci karty z mipmapami ok.',round(px*4*1.33/1048576,1),'MB')
