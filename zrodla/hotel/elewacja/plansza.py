# Składa podglad-biala.png ze zrzutów rob/*.png (node podglad3/test.cjs <zestaw> <kadry>)
import os; from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__))); L=2580; M=40; J=20; F=lambda s,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
R=[('Cały hotel ze 160 m, tak jak widać go z łąki w grze',[('biala-p-calosc','1. Biała z akcentami'),('morska-p-calosc','2. Biała z morskim'),('ceglasta-p-calosc','3. Biała z ceglastym')]),
('Lewy bok i tył, tu druga farba zajmuje najwięcej',[('biala-p-lewy','1. Bordo tylko pod oknami we wnękach'),('morska-p-lewy','2. Wieża wind, wieża schodów, pas i wnęki'),('ceglasta-p-lewy','3. To samo w ceglastym różu i bordo')]),
('Wejście i wieża wind',[('biala-p-wieza','1. Biała z akcentami'),('morska-p-wieza','2. Biała z morskim'),('ceglasta-p-wieza','3. Biała z ceglastym')]),
('Zbliżenia wersji białej z akcentami',[('biala-wejscie','Wejście jest teraz jedną bryłą z budynkiem'),('biala-prog','Pod daszkiem: jasny piaskowiec, brązowe drzwi')]),
(None,[('biala-zebra','Front w połowie wysokości: pas, żebra i wykusze'),('biala-spod','Wysunięcie od spodu')]),
(None,[('biala-p-front','Front'),('biala-p-prawy','Prawy bok z loggiami'),('biala-p-tyl','Tył')]),
('Ta sama farba dziś i po 50 latach (na razie tylko barwy, bez zniszczeń bryły)',[('biala-wejscie','Dziś'),('stara-wejscie','Po 50 latach')])]
im=Image.new('RGB',(L+2*M,9000),(24,24,26)); d=ImageDraw.Draw(im); y=M; d.text((M,y),'Hotel: biała elewacja, trzy warianty farby',font=F(54,1),fill=(238,236,230)); y+=100
for t,K in R:
    if t: d.text((M,y),t,font=F(36,1),fill=(238,236,230)); y+=60
    x=M; h=0
    for n,p in K:
        q=Image.open('rob/%s.png'%n).convert('RGB'); q=q.resize((q.width*2,q.height*2),Image.NEAREST); im.paste(q,(x,y)); d.text((x,y+q.height+10),p,font=F(28),fill=(205,203,196)); x+=q.width+(J if len(K)==2 else 30); h=max(h,q.height)
    y+=h+78
im=im.crop((0,0,L+2*M,y)); im.save('podglad-biala.png',optimize=True); print(im.size,os.path.getsize('podglad-biala.png')//1024,'kB')
