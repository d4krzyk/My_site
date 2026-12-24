import sys; from PIL import Image,ImageDraw
o,kol,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[(p,Image.open(p).convert('RGB')) for p in sys.argv[4:]]; I=[(p,i.resize((w,i.height*w//i.width),1)) for p,i in I]; h=max(i.height for _,i in I); W=(len(I)+kol-1)//kol; A=Image.new('RGB',(kol*w,W*(h+16)),'#222'); D=ImageDraw.Draw(A)
for k,(p,i) in enumerate(I): x,y=k%kol*w,k//kol*(h+16); A.paste(i,(x,y+16)); D.text((x+4,y+2),p.split('/')[-1],fill='white')
A.save(o)
