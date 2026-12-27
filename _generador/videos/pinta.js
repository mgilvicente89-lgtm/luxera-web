/* pinta.js <salida> <vNN…> [--ver f,f,f | --cada n | --portada] : rehace los vídeos de la web con la identidad actual.
   Sin --ver/--cada monta el vídeo entero en <salida>/vNN.mp4 (mismo audio, mismos fotogramas y mismo ritmo). «miami» es el de Sobre nosotros.
   Los originales salen de git (última versión con lo antiguo), así que se puede repetir siempre. */
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process');
const AQ=__dirname,RAIZ=path.resolve(AQ,'../..'),ORI='38de3ce';
const A=process.argv.slice(2),S=path.resolve(A[0]),opt=k=>{const i=A.indexOf(k);return i>0?A[i+1]:null},ids=A.slice(1).filter(x=>/^(v\d\d|miami)$/.test(x));
const ORG=v=>v==='miami'?'assets/autoridad/masterclass-miami.mp4':`assets/videos/${v}.mp4`,CL=v=>v==='miami'?v:v.slice(1); // fichero original y clave de la receta
const T={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.png':'image/png','.webp':'image/webp','.avif':'image/avif','.woff2':'font/woff2'};
(async()=>{fs.mkdirSync(S,{recursive:true});let F='';
 const sv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),b={'/w/':RAIZ,'/g/':AQ,'/f/':F}[u.slice(0,3)];const f=b&&path.join(b,u.slice(3));if(!f||!f.startsWith(b)||!fs.existsSync(f)){console.log('FALTA',u);r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':T[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
 await new Promise(r=>sv.listen(0,'127.0.0.1',r));const B='http://127.0.0.1:'+sv.address().port;
 const nav=await chromium.launch({args:['--font-render-hinting=none']});
 for(const v of ids){const t0=Date.now(),D=path.join(S,'.'+v);fs.rmSync(D,{recursive:true,force:true});fs.mkdirSync(D+'/f',{recursive:true});F=D+'/f';const org=D+'/o.mp4';
  fs.writeFileSync(org,execFileSync('git',['-C',RAIZ,'show',`${ORI}:${ORG(v)}`],{maxBuffer:1<<28}));
  execFileSync('ffmpeg',['-v','error','-i',org,'-vf',`scale=${v==='miami'?'720:1280:flags=lanczos:':''}in_color_matrix=bt709:out_color_matrix=bt601:in_range=tv:out_range=pc,format=yuvj444p`,'-q:v','1','-qmin','1',F+'/%04d.jpg']);
  const FPS=execFileSync('ffprobe',['-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',org]).toString().trim(),N=fs.readdirSync(F).length,p=await nav.newPage({viewport:{width:720,height:1280}});p.on('pageerror',e=>console.log(v,'ERROR',String(e).slice(0,300)));
  await p.goto(B+'/g/motor.html');const av=await p.evaluate(([id,n,po])=>{V[id].n=n;/* en la portada el logo va a la derecha: a la izquierda va el botón de la web */if(po){const s=V[id].esc.find(s=>s.a<=V[id].po&&V[id].po<s.b);if(s.z==='fs'&&id!=='miami')s.el.unshift({z:'logo',x:474,y:-14})}if(po)V[id].esc.forEach(s=>(s.el||[]).forEach(e=>{if(e.z==='logo'&&e.y<130&&e.x<200)e.x=720-e.x-(e.w||206)}));return monta(id)},[CL(v),N,A.includes('--portada')]);av.forEach(x=>console.log(v,'AVISO',x));
  const c=await p.context().newCDPSession(p),foto=async q=>Buffer.from((await c.send('Page.captureScreenshot',{format:'jpeg',quality:q,optimizeForSpeed:true})).data,'base64');
  const ver=opt('--ver')||opt('--cada')||opt('--esc');
  if(A.includes('--portada')){await p.addStyleTag({content:'.sub{display:none!important}'});await p.evaluate(id=>{const v=V[id],s=v.esc.find(s=>s.a<=v.po&&v.po<s.b);/* escena entera nuestra: baja un poco para que el título no quede bajo el botón */if(s.z==='fs')s.E.querySelectorAll(':scope>.e').forEach(e=>e.style.marginTop='58px');return pinta(v.po)},CL(v));fs.writeFileSync(`${S}/${v}-portada.jpg`,await foto(98));await p.close();fs.rmSync(D,{recursive:true,force:true});console.log(v,'portada');continue}
  if(ver){const L=opt('--ver')?ver.split(',').map(Number):opt('--esc')?await p.evaluate(id=>V[id].esc.flatMap(s=>{const d=s.b-s.a;return (d>110?[.2,.5,.93]:d>45?[.3,.9]:[.72]).map(u=>Math.min(s.b-1,Math.round(s.a+d*u)))}),CL(v)):Array.from({length:Math.ceil(N/ver)},(_,i)=>Math.min(N-1,i*ver+(ver>>1)));for(const n of L){await p.evaluate(n=>pinta(n),n);fs.writeFileSync(`${S}/${v}-${String(n).padStart(4,'0')}.jpg`,await foto(93))}}
  else{const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-i',org,'-map','0:v','-map','1:a?','-vf','scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf',opt('--crf')||'24','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-g','50','-c:a','copy','-movflags','+faststart',`${S}/${v}.mp4`],{stdio:['pipe','inherit','inherit']});
   for(let n=0;n<N;n++){await p.evaluate(n=>pinta(n),n);if(!ff.stdin.write(await foto(98)))await new Promise(r=>ff.stdin.once('drain',r))}
   ff.stdin.end();await new Promise(r=>ff.on('close',r))}
  await p.close();fs.rmSync(D,{recursive:true,force:true});console.log(v,N,'fotogramas',((Date.now()-t0)/1000).toFixed(0)+' s',ver?'':(fs.statSync(`${S}/${v}.mp4`).size/1e6).toFixed(2)+' MB')}
 await nav.close();sv.close()})().catch(e=>{console.log('PARADO',e);process.exit(1)});
