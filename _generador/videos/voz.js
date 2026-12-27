/* voz.js [carpeta con p1.json, p2.json y miami.json] : junta en contenido/voz.json lo que hace falta para los subtítulos de la web.
   Por vídeo: f = fotogramas por segundo; w = palabras dichas [palabra,ini,fin]; s = subtítulos en el idioma hablado [de,a,texto,[inicio de cada palabra]] (null: el vídeo no los tenía); fin = [de,a] del cierre.
   Sin carpeta, conserva las palabras y solo pone al día s y fin (cuando cambian subs.js o recetas.js). */
const fs=require('fs'),path=require('path'),vm=require('vm');
const D=path.join(__dirname),SAL=path.join(D,'..','contenido','voz.json'),L=f=>fs.readFileSync(path.join(D,f),'utf8');
const {S,V}=vm.runInNewContext(L('subs.js')+'\n'+L('recetas.js')+'\n;({S,V})',{console});
let W={};const c=process.argv[2];
if(c){W={...JSON.parse(fs.readFileSync(c+'/p1.json')),...JSON.parse(fs.readFileSync(c+'/p2.json')),miami:JSON.parse(fs.readFileSync(c+'/miami.json')).flat()}}
else{const A=JSON.parse(fs.readFileSync(SAL));for(const k in A)W[k]=A[k].w}
const R={};
for(const k of Object.keys(W).sort()){const v=V[k],s=S[k]||null;if(!v||!s&&v.subs!==null)throw Error('falta '+k);const u=v.esc[v.esc.length-1];
 R[k]={f:k==='miami'?24:25,w:W[k],s:s&&s.map(([a,b,t,q={}])=>[Math.max(0,a),b,t.replace('|',' '),q.p||null]),fin:u.z==='fin'?[u.a,u.b]:null}}
fs.writeFileSync(SAL,'{\n'+Object.entries(R).map(([k,x])=>JSON.stringify(k)+':'+JSON.stringify(x)).join(',\n')+'\n}\n');console.log(Object.keys(R).length,'vídeos',(fs.statSync(SAL).size/1e3).toFixed(0)+' KB');
