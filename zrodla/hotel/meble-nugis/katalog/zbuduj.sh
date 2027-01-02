# składa stronę katalogu: www-gotowe (tekstury webp, modele z pr-*, pokoje)
cd /tmp/hotel/tek; rm -rf www-gotowe; mkdir -p www-gotowe/t www-gotowe/m; cp www/{index.html,katalog.js,mebel3d.js,pokoj3d.js,three.min.js,josefin.woff2,josefin-ext.woff2} ../kat/lista.json www-gotowe/; (cd ../pok; ../bl/v/bin/python pokoje.py | tail -1; ../bl/v/bin/python komplety.py | tail -1); cp ../pok/pokoje.json www-gotowe/
for f in W:kon A2:kon B2:kon C1:kon C2:kon D2:kon V2:kon; do for e in bin json; do [ -f ${f#*:}/${f%:*}.$e ] && cp ${f#*:}/${f%:*}.$e www-gotowe/m/ || echo "BRAK ${f%:*}.$e"; done; done
../bl/v/bin/python - <<'P'
import json,glob,os; from PIL import Image
k={}; [k.update(json.load(open(f))) for f in sorted(glob.glob('../pok/kafle*.json'))]; json.dump(k,open('www-gotowe/kafle.json','w'))
U=set(); 
for f in glob.glob('www-gotowe/m/*.json'):
    for v in json.load(open(f)).values(): U|={q[0] for q in v[3]}
s=open('../pok/pokoje.json').read(); U|={n[2:-4] for n in glob.glob('t/s-*.png') if '"'+n[2:-4]+'"' in s}|{'s-tynk','s-drzwi','s-drzwi-zaplecze','s-widok','szklo','drewno','listwa'}
br=[n for n in U if not os.path.exists(f't/{n}.png')]
J={}; L=sorted((Image.open(f't/{n}.png').convert('RGB'),n) for n in U-set(br)) if 0 else [(n,Image.open(f't/{n}.png').convert('RGB')) for n in sorted(U-set(br))]
L.sort(key=lambda q:(-q[1].height,-q[1].width)); N=4; k=0; BOK=3072
A=Image.new('RGB',(BOK,BOK)); x=y=h=0; mx=0
def zap():
    global k,A,x,y,h; A.crop((0,0,BOK,y+h)).save(f'www-gotowe/t/ark{k}.webp',quality=86,method=6); k+=1; A=Image.new('RGB',(BOK,BOK)); x=y=h=0
for n,I in L:
    if x+I.width>BOK: x=0; y+=h; h=0
    if y+I.height>BOK: zap()
    A.paste(I,(x,y)); J[n]=[k,x,y,I.width,I.height]; x+=I.width; h=max(h,I.height)
zap(); json.dump(J,open('www-gotowe/arkusze.json','w'))
print('tekstur',len(U),'brak',br)
P
du -sh www-gotowe www-gotowe/m; find www-gotowe -type f | wc -l
