/* Imágenes para compartir (1200×630): un fotograma de la película, la esfera o el mundo de la página y el logo.
   Sin texto, para que valgan en todos los idiomas. Uso: node compartir.js <carpeta de salida> [clave,clave…]
   Deja PNG; el paso a JPG progresivo lo hace compartir.py. Necesita Playwright (solo en el ordenador que genera la web). */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const R=path.join(__dirname,'..'),S=process.argv[2],Q=process.argv[3]&&process.argv[3].split(',');
const T={'.avif':'image/avif','.webp':'image/webp','.woff2':'font/woff2'};
const claves=(d,x)=>[...new Set(fs.readdirSync(R+'/assets/v3/'+d).filter(f=>f.endsWith('.webp')&&!f.includes('-p.')).map(f=>f.replace('.webp','')))].map(k=>[k,d]);
/* fotograma de fondo: el de la escena que mejor acompaña a cada tema; el resto se reparte */
const F={equis:1,web:88,asistentes:21,apps:27,redes:45,publicidad:97,seo:78,voz:15,integraciones:48,tienda:104,video:135,formacion:30,auditoria:66,cristal:111,astro:117,guia:72,cita:123,calculo:100,escudo:36,globo:75,estrella:120,demo:18,pluma:114,balanza:84,galleta:106};
const G=[57,111,120,66,78,117,54,88,126,72,135,104,60,138];
const suma=t=>[...t].reduce((a,c)=>(a*31+c.charCodeAt(0))%9973,7);
(async()=>{fs.mkdirSync(S,{recursive:true});const b=await chromium.launch(),c=await b.newContext({viewport:{width:1200,height:630}});
await c.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='og.local')return r.abort();if(u.pathname==='/')return r.fulfill({contentType:'text/html',body:'<!doctype html>'});const f=R+u.pathname;return r.fulfill({contentType:T[path.extname(f)],body:fs.readFileSync(f)})});
const cola=[...claves('esf'),...claves('mun')].filter(([k])=>!Q||Q.includes(k));let n=0;
const uno=async()=>{const p=await c.newPage();await p.goto('http://og.local/');
 while(cola.length){const [k,d]=cola.shift(),f=String(F[k]!==undefined?F[k]:G[suma(k)%G.length]).padStart(3,'0'),fo=`url(/assets/v3/cine/g-${f}.avif)`;
  await p.setContent(`<style>@font-face{font-family:Inter;src:url(/assets/fonts/inter-latin-600-normal.woff2);font-weight:600}
  body{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;background:#1d130d}div,img{position:absolute}
  .f{inset:0;background:${fo} center/cover}.v{inset:0;background:linear-gradient(90deg,rgba(24,15,10,.94),rgba(24,15,10,.84) 30%,rgba(24,15,10,.32) 58%,rgba(24,15,10,.06) 80%),linear-gradient(0deg,rgba(24,15,10,.55),transparent 45%)}
  .h{right:-6px;top:-6px;width:642px;height:642px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,214,160,.22),rgba(255,190,140,.08) 62%,transparent)}
  .r{right:119px;top:119px;width:392px;height:392px;border-radius:50%;background:linear-gradient(rgba(46,28,19,.5),rgba(46,28,19,.5)),${fo} 78% 50%/820px auto;box-shadow:inset 0 0 90px rgba(34,19,11,.6);transform:rotate(180deg);opacity:.95}
  .e{right:40px;top:40px;width:550px;height:550px}.l{left:74px;top:214px;width:470px;filter:drop-shadow(0 2px 18px rgba(0,0,0,.45))}
  .o{left:78px;top:388px;width:74px;height:2px;background:#e3c89c}.u{left:78px;top:416px;font:600 25px/1 Inter;letter-spacing:.13em;color:#f6f0e6;text-transform:uppercase}</style>
  <div class="f"></div><div class="v"></div><div class="h"></div>${d==='esf'?'<div class="r"></div>':''}<img class="e" src="/assets/v3/${d}/${k}${d==='esf'?'-720':'-960'}.avif"><img class="l" src="/assets/v3/logo.webp"><div class="o"></div><div class="u">luxera-digital.es</div>`,{waitUntil:'load'});
  await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]));await p.screenshot({path:`${S}/${k}.png`});n++}await p.close()};
await Promise.all([uno(),uno(),uno()]);await b.close();console.log(n+' imágenes')})();
