/* Imágenes para compartir (1200×630): un fotograma de la película, la esfera o el mundo de la página y el logo.
   Sin texto, para que valgan en todos los idiomas. Uso: node compartir.js <carpeta de salida> [clave,clave…]
   TODO VA CENTRADO: WhatsApp enseña solo el cuadrado del medio (x de 285 a 915). El dibujo ocupa como mucho 510 px,
   así que ni el logo ni la esfera se cortan. Los fondos elegidos no tienen ninguna figura partida por ese cuadrado.
   La luz es la de la web: el mismo filtro que `--dia` en css/lx.css. Si cambia allí, cambia aquí.
   Deja PNG; el paso a JPG progresivo lo hace compartir.py. Necesita Playwright (solo en el ordenador que genera la web). */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const R=path.join(__dirname,'..'),S=process.argv[2],Q=process.argv[3]&&process.argv[3].split(',');
const T={'.avif':'image/avif','.webp':'image/webp','.woff2':'font/woff2','.png':'image/png'};
const claves=(d,x)=>[...new Set(fs.readdirSync(R+'/assets/v3/'+d).filter(f=>f.endsWith('.webp')&&!f.includes('-p.')).map(f=>f.replace('.webp','')))].map(k=>[k,d]);
/* fotograma de fondo de cada tema; los mundos se reparten entre G */
const F={equis:1,web:38,asistentes:37,apps:39,redes:36,publicidad:57,seo:54,voz:38,integraciones:39,tienda:55,video:56,formacion:53,auditoria:37,cristal:38,astro:37,guia:54,cita:55,calculo:57,escudo:57,globo:37,estrella:39,demo:36,pluma:53,balanza:56,galleta:38};
const G=[57,54,38,55,37,56,39,53,36];
const suma=t=>[...t].reduce((a,c)=>(a*31+c.charCodeAt(0))%9973,7);
/* esfera de diámetro D y logo de ancho A, los dos centrados. Las medidas son las del dibujo, sin el aire que traen los archivos:
   la esfera ocupa el 72,2 % de su imagen; el logo, de 2 a 1051 y de 11 a 310 en un PNG de 1274×320 */
const esfera=(k,d,cy,D)=>{const w=D/.722;return `<img style="left:${600-w/2}px;top:${cy-w/2}px;width:${w}px" src="/assets/v3/${d}/${k}${d==='esf'?'-720':'-960'}.avif">`};
const logo=(cy,A)=>{const s=A/1049;return `<img style="left:${600-A/2-2*s}px;top:${cy-160.5*s}px;width:${1274*s}px" src="/_generador/material/logo-header-brown.png">`};
(async()=>{fs.mkdirSync(S,{recursive:true});const b=await chromium.launch(),c=await b.newContext({viewport:{width:1200,height:630}});
await c.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='og.local')return r.abort();if(u.pathname==='/')return r.fulfill({contentType:'text/html',body:'<!doctype html>'});const f=R+u.pathname;return r.fulfill({contentType:T[path.extname(f)],body:fs.readFileSync(f)})});
const cola=[...claves('esf'),...claves('mun')].filter(([k])=>!Q||Q.includes(k));let n=0;
const uno=async()=>{const p=await c.newPage();await p.goto('http://og.local/');
 while(cola.length){const [k,d]=cola.shift(),f=String(F[k]!==undefined?F[k]:G[suma(k)%G.length]).padStart(3,'0'),marca=k==='equis';
  /* la general lleva solo el logo, grande; las demás, su esfera y el logo debajo */
  const luz=marca?'radial-gradient(ellipse 470px 300px at 50% 50%,rgba(233,219,208,.93),rgba(231,216,205,.76) 50%,rgba(222,205,193,.12) 100%)'
   :'radial-gradient(ellipse 420px 190px at 50% 80%,rgba(233,219,208,.93),rgba(231,216,205,.62) 55%,rgba(222,205,193,0) 100%),radial-gradient(ellipse 560px 460px at 50% 46%,rgba(226,210,198,.42),rgba(222,205,193,.14) 100%)';
  await p.setContent(`<style>body{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;background:#d8c7bb}div,img{position:absolute}
  .f{inset:0;background:url(/_generador/material/g-${f}.avif) center/cover;filter:saturate(.74) hue-rotate(-4deg) brightness(1.05) contrast(1.1)}.v{inset:0;background:${luz}}</style>
  <div class="f"></div><div class="v"></div>${marca?logo(315,510):esfera(k,d,214,352)+logo(501,470)}`,{waitUntil:'load'});
  await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));await p.screenshot({path:`${S}/${k}.png`});n++}await p.close()};
await Promise.all([uno(),uno(),uno()]);await b.close();console.log(n+' imágenes')})();
