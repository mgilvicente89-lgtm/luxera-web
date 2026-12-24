/* Fotos del mundo LuXera: las que se ven al abrir la página y las que lleva quien no tiene tarjeta gráfica. Se sacan con el mismo motor de la web
   (js/mundo.js), así que hay que repetirlas cada vez que cambie el aspecto del mundo.
   Uso: node estaciones.js <carpeta de salida> <d|m> [punto,punto…]    d: 2560×1440 para ordenador · m: 1080×2160 para móvil
   Después: python3 estaciones.py <la misma carpeta>, que las guarda en assets/v3/uni. Los puntos son los de PARADAS, en ../base.py, y los de EST, en js/universo.js: tienen que coincidir.
   Necesita Playwright. Sin tarjeta gráfica tarda unos segundos por foto. */
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const R=path.join(__dirname,'..','..'),[,,S,X='d',Q]=process.argv,mv=X==='m';
const EST=JSON.parse('['+/^PARADAS=\(([\d,]+)\)/m.exec(fs.readFileSync(path.join(__dirname,'..','base.py'),'utf8'))[1]+']');
const [w,h,pr]=mv?[1080,2160,2.6]:[2560,1440,1.5],T={'.avif':'image/avif','.js':'text/javascript'};
(async()=>{fs.mkdirSync(S,{recursive:true});const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERROR',e.message));
await p.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='mundo.local')return r.abort();if(u.pathname==='/')return r.fulfill({contentType:'text/html',body:'<!doctype html><canvas id="c"></canvas>'});const f=R+u.pathname;return r.fulfill({contentType:T[path.extname(f)],body:fs.readFileSync(f)})});
await p.goto('http://mundo.local/');await p.addScriptTag({url:'/js/mundo.js'});
await p.evaluate(async mv=>{const q=mv?'p':'g',im=s=>fetch('/assets/v3/uni/'+s+'.avif').then(r=>r.blob()).then(b=>createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'}));
 const gl=document.getElementById('c').getContext('webgl2',{alpha:false,antialias:false,depth:false,preserveDrawingBuffer:true}),I=await Promise.all(['cielo-'+q,'mujer-'+q,'mujer-'+q+'a'].map(im)),m=LXMundo(gl,{a:0,z:141,movil:mv});
 await new Promise((si,no)=>m.prepara(ok=>ok?si():no(new Error('no arranca'))));m.cielo(I[0]);m.mujer.color(I[1]);m.mujer.tapa(I[2]);
 /* el instante .3 es el primero que se ve al entrar: así la foto y el mundo en directo casan */
 window.foto=(k,w,h,pr)=>{m.espejo=.5;m.fino=1;m.talla(w,h,1,4,pr);m.escena(k,.3);m.monta({noche:[9,.2],luz:[0,0,0],equis:[0,0,1,0],tono:[.71,.642,.598,.95,.45],lentes:new Float32Array(56),nl:0,letras:null,css:[w/pr,h/pr],t:.3,z:.3,vel:0});gl.finish();return document.getElementById('c').toDataURL('image/png')}},mv);
for(const k of Q?Q.split(',').map(Number):EST){fs.writeFileSync(path.join(S,`${X}-${k}.png`),Buffer.from((await p.evaluate(a=>foto(...a),[k,w,h,pr])).split(',')[1],'base64'));console.log(X,k)}
await b.close()})();
