# tekstury pokoi i holu w dwóch plikach zamiast stu
import base64,glob,os,json
d='/tmp/claude-0/s/111232509825/scratchpad/chodh/'; b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
open(d+'www/tekstury.js','w').write('window.TEK='+json.dumps({os.path.basename(f)[:-5]:b(f) for f in sorted(glob.glob(d+'t-osobno/*.webp'))},separators=(',',':')))
