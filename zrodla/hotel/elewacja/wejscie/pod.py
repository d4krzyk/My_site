from PIL import Image
o=Image.new('RGB',(2000,1300),(30,30,30))
def p(n,x,y,s,box=None):
  i=Image.open('t/'+n+'.png').convert('RGB'); i=i.crop(box) if box else i; o.paste(i.resize((int(i.width*s),int(i.height*s)),Image.BILINEAR),(x,y))
p('plyty',0,0,1.2);p('plyty',620,0,3,(0,0,192,205));p('beton',1200,0,1.55);p('deski',1600,0,1.55)
p('okna',0,620,1.3);p('szklo',670,620,1.4);p('detale',670,985,1.2);p('taras',1200,405,1.55);p('stopnie',1600,405,1.55);p('kamien-w',1200,810,1.55);p('kamien',1600,810,1.55);p('deski-w',985,985,.8);p('okna-swiatlo',985,1100,.7)
o.save('rob/z.png')
