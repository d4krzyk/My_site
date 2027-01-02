# dołożenie światła (swiatlo.js) do podglądu; wykonywane na końcu latka.py, przed mapą gruzu
import re
P_=S+'ruina4/'; a=open(P_+'silnik.js').read()
z("const MGLA=`","const MGLA=SWG+`"); z("vec3 mgla(vec3 c,float d){ if(GRA<.5) return c; vec3 mk=","vec3 mgla(vec3 c,float d){ if(CIE>.5) return pak(gl_FragCoord.z); if(SWI>.5){ vec3 mk=normalize(MA+MB*gl_FragCoord.x+MC*gl_FragCoord.y), p=cameraPosition+mk*d*DK; float f=1.-exp(-pow(d*MGS.x*mix(1.,.55,smoothstep(4.,30.,cameraPosition.y)),MGS.y)); f=max(f,.9*(1.-exp(-d*.012))*exp(-max(p.y+.6,0.)/2.6)*smoothstep(30.,140.,d)*(1.-smoothstep(4.,16.,cameraPosition.y))); if(CH.y>0.) f=max(f,.97*smoothstep(CH.x,CH.y,p.y+2.6*sin(p.x*.17+1.3*sin(p.z*.11))+1.7*sin(p.z*.23+p.x*.31))); c*=EKS; c=mix(c,.82+.18*(1.-exp((.82-c)/.18)),step(.82,c)); return mix(c,CH.y>0.?mix(nieboK(mk),mix(CL,CD,.10),smoothstep(CH.x-30.,CH.y,p.y)):nieboK(mk),f); } if(GRA<.5) return c; vec3 mk=")
z("MW={MF,","MW={...SWU,MF,")
z("cieT" if 0 else "uniforms:{nt,NU,GRA,ch:cht}","uniforms:{...SWU,CH:MW.CH,nt,NU,GRA,ch:cht}"); z("uniform float GRA; ${WYPAL}","uniform float GRA; uniform vec2 CH; ${SWG} ${SWN} ${WYPAL}"); z("if(GRA<.5){ gl_FragColor=vec4(mix(vec3(.80","if(SWI>.5){ gl_FragColor=vec4(nieboM(d,nt,CH)*EKS,1.); return; } if(GRA<.5){ gl_FragColor=vec4(mix(vec3(.80")
# brud: cieplejszy i słabszy, żeby hotel nie wyglądał na spalony
z("vec3(.62,.595,.545)","vec3(.775,.757,.720)"); z("vec3(.40,.385,.355)","vec3(.585,.562,.515)"); z("vec3(.215,.21,.20)","vec3(.395,.370,.330)")
z("b*=mix(vec3(.37,.385,.405),vec3(1.07,1.045,.985),smoothstep(0.,1.,ls*.35+.65*sqrt(ls)));","float am=smoothstep(0.,1.,ls*.35+.65*sqrt(ls)); if(SWI>.5) b=oswiet(b*vec3(.965,1.,1.07),w,normalize(n3),am); else b*=mix(vec3(.37,.385,.405),vec3(1.07,1.045,.985),am);")
z("if(ST<.5||uw.z<.5) b*=pow(k.rgb,vec3(1./2.2));","if(ST<.5||uw.z<.5){ if(SWI>.5){ float am=smoothstep(0.,1.,sqrt(dot(k.rgb,vec3(.333)))*.95); b=oswiet(b,w,normalize(n3),am); } else b*=pow(k.rgb,vec3(1./2.2)); }")
# trawa i ziemia
z("gl_FragColor=vec4(mgla(c,length(w-cameraPosition)),1.); }`})); m.frustumCulled=false; return m; };","if(SWI>.5){ c=mix(vec3(dot(c,vec3(.3,.59,.11))),c,.72); c=sqrt(c*c*(AN*(.45+.75*v)+SC*(.18+.42*v)*slon(w,vec3(0.,1.,0.)))*1.05); } gl_FragColor=vec4(mgla(c,length(w-cameraPosition)),1.); }`})); m.frustumCulled=false; return m; };")
z("gl_FragColor=vec4(mgla(g,length(w-cameraPosition)),1.); }`})); m.position.y=-.6;","if(SWI>.5) { g=mix(vec3(dot(g,vec3(.3,.59,.11))),g,.72); g=sqrt(g*g*(AN*.95+SC*.46*slon(w,vec3(0.,1.,0.)))*1.05); } gl_FragColor=vec4(mgla(g,length(w-cameraPosition)),1.); }`})); window.ZIEM=m; m.position.y=-.6;")
z("c*=vec3(1.10,1.11,1.05); gl_FragColor=","if(SWI>.5) c=sqrt(c*c*(mix(AN,vec3(dot(AN,vec3(.333))),.4)*1.35+SC*.42*slon(vec3(w.x,w.y,w.z),vec3(0.,.6,0.)+SD*1.5))); else c*=vec3(1.10,1.11,1.05); gl_FragColor=")
# kolejność: cienie, scena, smugi
z(" if(!GRA.value){ r.setRenderTarget(null);"," const UK=[NIEB,...(RUINA.LATA()&&RUINA.LATA().zi?[RUINA.LATA().zi]:[]),...TLA,...SZYBY], WN=o[0]>-4.9&&o[0]<25.3&&o[2]>.1&&o[2]<41.5&&o[1]<122.3, WB=SWU.SWI.value&&(WN||o[0]>-9&&o[0]<30&&o[2]>-9&&o[2]<46&&o[1]<7||t[1]>100&&Math.hypot(t[0],t[2]-25)<9); const WC=WN&&o[1]<112; SWU.EKS.value=WC?2.7:1; SWU.INT.value=WC?1:0; CIENIE.licz(r,swiat,[...UK,ZIEM],[SWU.SD.value.x,RV.value,NU.value,POST.visible,...POST.position.toArray().map(v=>v.toFixed(1))].join());\n if(!GRA.value){ r.setRenderTarget(null);")
z("r.render(swiat,cam);return [r.info.render.calls,r.info.render.triangles] }","r.render(swiat,cam);const I0=[r.info.render.calls,r.info.render.triangles];if(WB)SMUGI.rys(r,swiat,cam,null,W,H,UK);return I0 }")
z("const I={...r.info.render};b1","const I={...r.info.render};if(WB)SMUGI.rys(r,swiat,cam,A,W,H,UK);b1")
z("m.frustumCulled=false; m.renderOrder=-10; swiat.add(m);","m.frustumCulled=false; m.renderOrder=-10; window.NIEB=m; window.SZYBY=[]; swiat.add(m);")
# elewacja podaje skróconą odległość (*MF.z): wysokość chmur liczymy z prawdziwej
z("vec3 mgla(vec3 c,float d){ if(CIE","float DK=1.; vec3 mgla(vec3 c,float d){ if(CIE"); a=a.replace("b=mgla(b,length(w-cameraPosition)*MF.z);","DK=1./MF.z; b=mgla(b,length(w-cameraPosition)*MF.z);").replace("mgla(mix(vec3(.20,.225,.16),vec3(.31,.33,.20),step(.35,gl)),length(w-cameraPosition)*MF.z)","mgla(mix(vec3(.20,.225,.16),vec3(.31,.33,.20),step(.35,gl)),length(w-cameraPosition))")
assert "1/(w*SS)" in a and "1/(h*SS)" in a; a=a.replace("1/(w*SS)","1/(w*(GRA.value?SS:1))").replace("1/(h*SS)","1/(h*(GRA.value?SS:1))")
open(P_+'silnik.js','w').write(a)
a=open(P_+'ruina.js').read()
z("b*=mix(mix(vec3(.34,.345,.35),vec3(.165,.168,.17),GRA),vec3(1.10,1.07,1.0),smoothstep(0.,1.,L*.35+.65*sqrt(L)));","float am=smoothstep(0.,1.,L*.35+.65*sqrt(L)); if(SWI>.5) b=oswiet(b,w,N,am); else b*=mix(mix(vec3(.34,.345,.35),vec3(.165,.168,.17),GRA),vec3(1.10,1.07,1.0),am);")
z("gl_FragColor=vec4(mgla(b,length(w-cameraPosition)),a); }`});\nconst _vp","if(SWI>.5) b=sqrt(b*b*(AN*.8+SC*.18*slon1(w+N*.1))); gl_FragColor=vec4(mgla(b,length(w-cameraPosition)),a); }`});\nconst _vp")
z("if(n==='szyba') m.renderOrder=5; m.name=n; kawalki(m,G);","if(n==='szyba') m.renderOrder=5; m.name=n; const i0=G.children.length; kawalki(m,G); if(n==='szyba') SZYBY.push(...G.children.slice(i0));")
open(P_+'ruina.js','w').write(a)
a=open(P_+'index.html').read(); z('<script src="silnik.js">','<script src="swiatlo.js"></script><script src="silnik.js">')
z("{const b=przyc('czas','Jak w grze'","const sw=i=>{SWJ=i;nastroj(e===1?i:0);naci('swi',i);brud=true};[['Bez światła'],...NASTROJ.slice(1).map(q=>['Światło '+q.n])].forEach(([n],i)=>przyc('swi',n,()=>sw(i)));\n{const b=przyc('czas','Jak w grze'")
z("let e=1,KD=null","let SWJ=1,e=1,KD=null"); z("naci('czas',e);brud=true}","naci('czas',e);sw(SWJ)}")
z('<div id="czas" role="group" aria-label="Oś czasu"></div>','<div id="swi" role="group" aria-label="Światło"></div><div id="czas" role="group" aria-label="Oś czasu"></div>'); z("window.__ru={idz,","window.__ru={idz,sw,")
open(P_+'index.html','w').write(a)
