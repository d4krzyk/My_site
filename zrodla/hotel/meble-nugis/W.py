# WZORCE świata Nugis: meble wspólne dla całego hotelu
from baza2 import *
@mebel
def w_fotel():
    od=pochyl(.22,.36)
    nogi(.27,.27,.22,g=.05,d=.034,rozchyl=.06)
    bryla(-.36,.36,.17,.30,-.36,.34,'obicie',.12,.04,kat=85)
    poduszka(-.27,.27,.28,.47,-.41,.20,r=.10,puch=.03)
    plyta([(-.34,.22),(.34,.22),(.36,.66),(.27,.87),(-.27,.87),(-.36,.66)],-.36,-.13,'obicie',f=.06,mac=od,kat=60)
    for s in (-1,1): bok(s*.355,.18,[(-.42,.21),(-.44,.50),(-.38,.62),(.16,.55),(.36,.46),(.36,.21)],f=.045,zb=.06)
@mebel
def w_kanapa():
    od=pochyl(.22,.36)
    for x in (-.78,.78):
        for z in (-.27,.27): noga(x,z,.22,g=.05,d=.034,rozchyl=.05)
    bryla(-.90,.90,.17,.30,-.36,.34,'obicie',.12,.04,kat=85)
    for s in (-1,1): poduszka(s*.40-.395,s*.40+.395,.28,.47,-.41,.20,r=.10,puch=.03)
    plyta([(-.86,.22),(.86,.22),(.88,.66),(.77,.86),(-.77,.86),(-.88,.66)],-.36,-.13,'obicie',f=.06,mac=od,kat=60)
    for s in (-1,1): bok(s*.885,.18,[(-.42,.21),(-.44,.50),(-.38,.62),(.16,.55),(.36,.46),(.36,.21)],f=.045,zb=.06)
@mebel
def w_krzeslo():
    od=pochyl(.18,.45)
    for sx in (-1,1): noga(sx*.17,-.16,.42,g=.036,d=.026,rozchyl=.035); rurka([(sx*.19,0,.23),(sx*.175,.44,.18),(sx*.165,.72,.235)],[.026,.036,.028],'drewno',n=8)
    bryla(-.23,.23,.37,.43,-.22,.22,'drewno',.08,.018)
    poduszka(-.205,.205,.42,.49,-.20,.18,r=.08,puch=.02)
    plyta([(-.19,.57),(.19,.57),(.23,.76),(.17,.86),(-.17,.86),(-.23,.76)],-.235,-.165,'drewno',f=.022,mac=lambda p:(p[0],p[1],p[2]+.22*(p[1]-.45)))
@mebel
def w_stolik():
    nogi(.24,.24,.36,g=.05,d=.032,rozchyl=.09)
    bryla(-.40,.40,.35,.43,-.40,.40,'drewno',.16,.024)
    bryla(-.25,.25,.15,.185,-.25,.25,'drewno',.10,.012)
@mebel
def w_stol():
    nogi(.33,.33,.68,g=.055,d=.036,rozchyl=.05)
    bryla(-.34,.34,.60,.68,-.34,.34,'drewno',.05,.01)
    bryla(-.45,.45,.67,.75,-.45,.45,'drewno',.14,.026)
@mebel
def w_biurko():
    bryla(-.68,-.24,.08,.68,-.31,.31,'drewno',.05,.02,0,.008); bryla(.52,.68,.08,.68,-.29,.29,'drewno',.05,.02)
    bryla(-.65,-.27,0,.09,-.27,.27,'listwa',.03,.004); bryla(.54,.66,0,.09,-.25,.25,'listwa',.03,.004)
    bryla(-.30,.56,.40,.62,.22,.27,'drewno',.01,.006,n=1)
    bryla(-.70,.70,.67,.75,-.35,.35,'drewno',.10,.026)
    for i,(a,b) in enumerate(((.46,.65),(.26,.44),(.10,.24))): front(-.645,-.275,a,b,-.318); galka(-.46,(a+b)/2,-.336,.028)
@mebel
def w_szafa():   # PRL: prosty korpus na skośnych nogach, bez gzymsu; bordowe wnętrze szczeliny
    nogi(.36,.17,.20,g=.055,d=.036,rozchyl=.06)
    bryla(-.50,.50,.17,2.05,-.27,.29,'drewno',.09,.045,0,.008)
    for s in (-1,1): front(min(s*.014,s*.43),max(s*.014,s*.43),.55,1.97,-.272,g=.03,r=.05); uchwyt(s*.075,1.22,-.300,.26,.018,'listwa',pion=True)
    for s in (-1,1): front(min(s*.014,s*.43),max(s*.014,s*.43),.25,.52,-.272,g=.03,r=.05); galka(s*.22,.385,-.298,.034,'listwa')
@mebel
def w_komoda():
    nogi(.46,.13,.17,g=.05,d=.034,rozchyl=.04)
    bryla(-.57,.57,.13,.68,-.18,.18,'drewno',.06,.03,0,.012)
    bryla(-.60,.60,.66,.73,-.20,.20,'drewno',.08,.024)
    for s in (-1,1):
        for a,b in ((.41,.62),(.18,.38)): front(min(s*.02,s*.53),max(s*.02,s*.53),a,b,-.190); galka(s*.275,(a+b)/2,-.21,.03)
@mebel
def w_nocna():
    nogi(.14,.12,.15,g=.04,d=.028,rozchyl=.03)
    bryla(-.20,.20,.12,.48,-.18,.18,'drewno',.06,.025,0,.01); bryla(-.22,.22,.46,.53,-.20,.20,'drewno',.08,.024)
    front(-.165,.165,.31,.44,-.188); galka(0,.375,-.208,.026); front(-.165,.165,.155,.285,-.188); galka(0,.22,-.208,.026)
@mebel
def w_lozko():
    for sx in (-1,1): noga(sx*.38,-.92,.2,g=.05,d=.036,rozchyl=.03); noga(sx*.38,.92,.2,g=.05,d=.036,rozchyl=.03)
    bryla(-.47,.47,.16,.33,-1.03,1.0,'drewno',.09,.03)
    plyta([(-.47,.12),(.47,.12),(.47,.86),(.42,.95),(.25,1.0),(0,1.02),(-.25,1.0),(-.42,.95),(-.47,.86)],-1.05,-.93,'drewno',f=.03)
    bryla(-.44,.44,.29,.52,-.98,.92,'kolory',.10,.05,kolor=K['biel'],kat=85)
    pod_(-.465,.465,.27,.57,-1.0,.36,'kolory',.12,K['niebieski'],None,.02)
    bryla(-.472,.472,.50,.60,.28,.46,'kolory',.05,.04,kolor=K['biel'],kat=85)
    pod_(-.33,.33,.51,.66,.50,.88,'kolory',.11,K['biel'],lambda p:(p[0],p[1]+.12*(p[2]-.5),p[2]),.05)
@wisi
@mebel
def w_lampka():
    toczone([(.085,0),(.09,.02),(.045,.05),(.05,.09),(.062,.14),(.05,.20),(.022,.24),(.022,.27)],'kolory',K['porcelana'],10,kat=70); klosz(.24,.45,.155,.10)
@mebel
def w_lampa():
    toczone([(.17,0),(.175,.03),(.12,.055),(.035,.09),(.028,.4),(.028,1.22)],'drewno',None,10); klosz(1.16,1.58,.24,.155,n=12)
@wisi
@mebel
def w_telefon():
    kb=K['czern']; bryla(-.115,.115,0,.085,-.10,.09,'kolory',.045,.02,.22,kolor=kb,mac=lambda p:(p[0],p[1]*(1+.35*(p[2]+.1)/.19),p[2]))
    M=lambda p:(p[0],.077+p[1]+.13*(p[2]+.02),p[2]-.02); toczone([(.058,-.01),(.058,.016),(.05,.024),(0,.024)],'kolory',K['porcelana'],10,mac=M); toczone([(.024,.018),(.022,.034),(0,.036)],'kolory',K['bordo2'],8,mac=M)
    for s in (-1,1): bryla(s*.055-.012,s*.055+.012,.09,.13,.035,.075,'kolory',.008,.006,kolor=kb,n=1)
    rurka([(-.135,.112,.055),(-.115,.135,.055),(-.07,.152,.055),(.07,.152,.055),(.115,.135,.055),(.135,.112,.055)],[.034,.032,.02,.02,.032,.034],'kolory',kb,8)
@mebel
def w_telewizor():
    nogi(.20,.13,.20,g=.034,d=.024,rozchyl=.07)
    bryla(-.33,.33,.17,.68,-.20,.12,'drewno',.07,.04,0,.012); bryla(-.22,.22,.24,.60,.10,.24,'kolory',.08,.05,.05,kolor=K['czern'])
    fr=lambda p:(p[0],p[2],-.205-p[1]); loft([(q,pierscien(.205-o,.19-o,.07,2,-.075,.425)) for q,o in ((-.01,0),(.02,0),(.028,.012),(.012,.03))],'kolory',K['krem'],40,fr,False,False)
    loft([(q,pierscien(.176-o,.161-o,.055,2,-.075,.425)) for q,o in ((.0,0),(.018,.03),(.026,.09))],'szklo',None,85,fr,False)
    for y in (.54,.44): galka(.225,y,-.212,.036,'kolory',K['krem'])
    for i in range(3): bryla(.185,.265,.285+i*.034,.300+i*.034,-.224,-.20,'kolory',.004,.003,kolor=K['czern'],n=1)
    for s in (-1,1): rurka([(s*.02,.67,0),(s*.20,.98,.02)],[.011,.008],n=5); toczone([(0,-.018),(.018,0),(0,.018)],'metal',None,6,s*.20,.02,.985)
    bryla(-.05,.05,.67,.70,-.04,.04,'kolory',.03,.012,kolor=K['czern'])
@mebel
def w_umywalka():
    k=K['porcelana']; loft([(y,pierscien(a,a*.9,a*.5,2,0,.06)) for y,a in ((0,.13),(.05,.12),(.35,.09),(.62,.12))],'kolory',k,80)
    R=[(.60,.15,.12,.06),(.72,.27,.20,.12),(.82,.29,.225,.13),(.845,.275,.21,.12),(.82,.22,.155,.10),(.74,.16,.10,.08)]; loft([(y,pierscien(a,b,c,3)) for y,a,b,c in R],'kolory',k,80)
    bryla(-.27,.27,.80,.90,.13,.225,'kolory',.03,.02,kolor=k); rurka([(0,.89,.17),(0,1.0,.17),(0,1.03,.13),(0,1.01,.06)],[.026,.024,.022,.022],n=8)
    for s,c in ((-1,K['bordo2']),(1,K['niebieski'])): toczone([(.016,0),(.016,.03),(.036,.035),(.034,.06),(0,.066)],'kolory',c,8,s*.14,.17,.895)
@mebel
def w_wc():
    k=K['porcelana']; loft([(y,pierscien(a,b,min(a,b)*.75,2,0,c)) for y,a,b,c in ((0,.13,.18,.02),(.04,.12,.17,.02),(.20,.11,.16,0),(.32,.17,.22,-.05),(.39,.19,.245,-.06))],'kolory',k,80)
    loft([(y,pierscien(a,b,a*.8,3,0,-.06)) for y,a,b in ((.385,.20,.25),(.41,.21,.26),(.435,.20,.25),(.445,.15,.20))],'drewno',None,60)
    bryla(-.20,.20,.38,.78,.15,.32,'kolory',.06,.03,-.06,.01,kolor=k); bryla(-.225,.225,.77,.83,.135,.33,'kolory',.07,.022,kolor=k); galka(0,.825,.23,.03,os_='y'); bryla(-.09,.09,.10,.42,.08,.24,'kolory',.03,.01,kolor=k)
@mebel
def w_regal():
    for s in (-1,1): bryla(s*.46-.035,s*.46+.035,0,1.86,-.17,.17,'drewno',.03,.012)
    bryla(-.50,.50,1.84,1.91,-.18,.18,'drewno',.05,.024); bryla(-.44,.44,.05,1.86,.135,.165,'drewno',.004,.002,n=1); bryla(-.44,.44,0,.10,-.14,-.10,'listwa',.004,.002,n=1)
    for y in (.09,.52,.95,1.38): klocek(-.44,.44,y,y+.05,-.16,.14,'drewno')
    rn=np.random.default_rng(4); B=[K[q] for q in ('bordo','niebieski','piasek','cegla','granat','szalwia','krem')]
    for q,y in enumerate((.57,1.0,1.43)):
        x=-.42
        while x<.30-(q==1)*.2:
            w=rn.uniform(.07,.12); h=rn.uniform(.24,.33); g=0 if x<.2 or q!=2 else .0; klocek(x,x+w-.004,y-.002,y+h,-.13,.08,'kolory',B[int(rn.integers(7))]); x+=w
    bryla(-.40,-.02,.14,.36,-.14,.11,'kolory',.03,.02,kolor=K['piasek2']); bryla(.04,.40,.14,.30,-.14,.11,'kolory',.03,.02,kolor=K['cegla'])
    toczone([(.05,0),(.085,.06),(.09,.12),(.045,.19),(.055,.22),(.03,.215)],'kolory',K['blekit'],10,.24,-.02,.998,kat=80)
@mebel
def w_lodowka():
    k=K['biel']; [toczone([(.03,0),(.03,.07)],'kolory',K['czern'],6,sx*.22,sz*.20) for sx in (-1,1) for sz in (-1,1)]
    bryla(-.30,.30,.05,1.48,-.24,.31,'kolory',.10,.06,0,.012,kolor=k); 
    fr=lambda p:(p[0],p[2],-.24-p[1])
    for a,b in ((1.04,1.43),(.12,1.01)): loft([(q,pierscien(.285-o,(b-a)/2-o,.09,2,0,(a+b)/2)) for q,o in ((-.03,0),(.035,0),(.06,.03))],'kolory',k,85,fr,False)
    uchwyt(.215,1.17,-.295,.20,.017,pion=True); uchwyt(.215,.83,-.295,.26,.017,pion=True)
@mebel
def w_kuchenka():
    k=K['biel']; bryla(-.29,.29,0,.07,-.24,.27,'kolory',.03,.004,kolor=K['czern']); bryla(-.30,.30,.06,.86,-.27,.29,'kolory',.05,.025,0,.006,kolor=k); bryla(-.30,.30,.84,1.02,.23,.30,'kolory',.03,.025,kolor=k)
    front(-.25,.25,.14,.62,-.276,'kolory',.026,.05,k); loft([(q,pierscien(.17-o,.12-o,.04,2,0,.37)) for q,o in ((0,0),(.004,.012))],'szklo',None,60,lambda p:(p[0],p[2],-.303-p[1]),False); uchwyt(0,.56,-.30,.36,.017)
    for i in range(4): galka(-.195+i*.13,.755,-.272,.034,'kolory',K['bordo'] if i else K['czern'])
    for sx in (-1,1):
        for z,r in ((-.12,.105),(.11,.085)): toczone([(r,0),(r,.018),(r*.8,.026),(r*.3,.02),(0,.02)],'kolory',K['czern'],10,sx*.145,z,.855)
@mebel
def w_kosz():
    toczone([(.10,0),(.105,.02),(.14,.38),(.155,.385),(.155,.42),(.135,.42),(.115,.10),(0,.10)],'kolory',K['szalwia'],10,kat=60)
@mebel
def w_roslina():
    toczone([(.155,0),(.17,.03),(.215,.33),(.24,.34),(.24,.41),(.205,.41),(.20,.36),(0,.375)],'kolory',K['cegla2'],10,kat=55); toczone([(.198,.355),(0,.385)],'kolory',8,10)
    for i in range(11): a=i*2.4; t=i/10; el=.45+.85*t; p=(cos(a)*.05,.36,sin(a)*.05); st=(.10+.42*t); q=(cos(a)*(.12-.06*t),.36+st,sin(a)*(.12-.06*t)); rurka([p,q],[.014,.010],'kolory',18,5); lisc_duzy(q,a,.25+.8*t,.42-.05*t,.15,16)
if __name__=='__main__': arkusz('W')
