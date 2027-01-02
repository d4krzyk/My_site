import re
R='/home/user/My_site/'
p=open(R+'public/krzyk/nugis/postac.js').read(); e=open(R+'public/krzyk/nugis/emotki.js').read(); g=open(R+'zrodla/hotel/chodzenie/gracz.js').read()
def z(t,a,b,n=1):
    assert t.count(a)==n,(a,t.count(a)); return t.replace(a,b)
p=z(p,'return {S0,cialo,DLON,','return {reka,S0,cialo,DLON,')
p=z(p,' if(ko(9.)) c=mix(','c=noc(c,T,w,m,V,ko(3.)||ko(10.)?1.:0.);\n if(ko(9.)) c=mix(') if p.count(' if(ko(9.)) c=mix(')==1 else p
g=z(g,'   p=ZA.krok(','   p=ZA.krok(')
g=z(g,'POST.position.set(P.x','if(o.lampa) p=o.lampa(p,P,dt,cz); POST.position.set(P.x')
open('podglad/cialo.js','w').write('window.CIALO=(()=>{'+p+'\n'+e+'\nconst RM=matchMedia("(prefers-reduced-motion:reduce)").matches, RUCH=STYL3.RUCH, POST=STYL3.zrob({}), EM=EMOTKI(POST,RUCH);\n'+g+'\nreturn {POST,RUCH,EM,GRACZ,RM}; })();')
print('noc(' in p)
