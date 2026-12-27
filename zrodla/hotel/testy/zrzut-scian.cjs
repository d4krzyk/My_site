// ściany pokoju dokładnie takie, jak rysuje je podgląd (pokoj3d.js) -> d/sciany.json
const fs=require('fs'),vm=require('vm'),W=__dirname+'/../tek/www/',c={console,window:null,performance:{now:()=>0}};c.window=c;c.self=c;vm.createContext(c);
vm.runInContext(fs.readFileSync(W+'three.min.js','utf8'),c);if(!c.THREE)c.THREE=require(W+'three.min.js');vm.runInContext('Mebel3D={tex:()=>null}',c);vm.runInContext(fs.readFileSync(W+'pokoj3d.js','utf8'),c);
const P=JSON.parse(fs.readFileSync(__dirname+'/../pok/pokoje.json')).flatMap(g=>g[1]),O={};
for(const r of P){const G=vm.runInContext('Pokoj3D.zbuduj',c)(JSON.parse(JSON.stringify(r)));O[r.id]=G.userData.sc.map(g=>({n:g.userData.sc.n,p:g.userData.sc.p,m:g.children.map(m=>[m.userData.t,Array.from(m.geometry.attributes.position.array,v=>+v.toFixed(5)),Array.from(m.geometry.attributes.uv.array,v=>+v.toFixed(4))])}))}
fs.writeFileSync(__dirname+'/d/sciany.json',JSON.stringify(O));console.log(Object.keys(O).length,'pokoi')
