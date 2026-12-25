/* LuXera Digital · Universo LuXera
   Decide en qué punto del viaje está la página y lo lleva con el scroll, siempre en movimiento continuo. El mundo en 3D lo dibuja js/mundo.js, que solo se
   baja en los equipos con tarjeta gráfica. Sin ella, y mientras se prepara, van fotos del mismo mundo que se acercan y se funden una en otra, sin saltos.
   Con ahorro de datos o "reducir movimiento", una sola foto quieta. También une los golpes de la rueda del ratón, para que la página no avance a tirones.
   Toda la página es de día; al llegar al cierre anochece y las estrellas dibujan la X. */
(function(){
'use strict';
var D=document,W=window,H=D.documentElement,yo=(D.currentScript||{}).src||'/js/universo.js',quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
function sm(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)}
/* un solo reloj: en cada cuadro, primero la página (0), luego las esferas (1, js/orbita.js) y al final el mundo (2), que así las dibuja donde están en ese
   mismo cuadro. Con un reloj cada uno, el reflejo de una esfera iba un cuadro por detrás de ella */
var turno=[],reloj=0,U;
function pide(i,f){turno[i]=f;if(!reloj)reloj=requestAnimationFrame(function(n){var t=turno,j;turno=[];reloj=0;for(j=0;j<3;j++)if(t[j])try{t[j](n)}catch(e){console.error(e)}});return 1}
W.LXturno=pide;

/* ---------- la rueda del ratón ----------
   Una rueda con muescas mueve la página a golpes de 100 píxeles. Aquí cada muesca empuja y la inercia une unas con otras. No toca los paneles táctiles
   ni las ruedas finas ni los Mac (ya van suaves), ni el zoom, ni lo que se desplaza por su cuenta dentro de la página; y el teclado, la barra y los enlaces
   mandan siempre: en cuanto la página se mueve por otra causa, se aparta. */
if(!quieto)(function(){var y=0,v=0,meta=0,raf=0,ant=0,puesto=0,ulT=null,ulR=false,ulN=0;
  function para(){if(raf){turno[0]=null;raf=0}v=0}
  function aparte(e){var n=performance.now(),i,c,x,s;if(e.target===ulT&&n-ulN<400){ulN=n;return ulR}ulT=e.target;ulN=n;ulR=true;c=e.composedPath?e.composedPath():[];
    for(i=0;i<c.length&&c[i]!==D.body&&c[i]!==H;i++){x=c[i];if(x.nodeType!==1)continue;if(/^(iframe|select|textarea|elevenlabs-convai)$/.test(x.localName))return true;s=getComputedStyle(x);if(/auto|scroll/.test(s.overflowY)&&x.scrollHeight>x.clientHeight+1)return true}
    return ulR=/hidden|clip/.test(getComputedStyle(H).overflowY)||getComputedStyle(D.body).overflowY==='hidden'}
  function paso(n){var dt=Math.min(.05,Math.max(.001,(n-ant)/1000)),om=10.5,x,c,e;ant=n;if(Math.abs(W.scrollY-puesto)>2)return para();
    x=y-meta;e=Math.exp(-om*dt);c=(v+om*x)*dt;y=meta+(x+c)*e;v=(v-om*c)*e;if(Math.abs(y-meta)<.5&&Math.abs(v)<12){y=meta;v=0}
    W.scrollTo({top:y,behavior:'instant'});puesto=W.scrollY;raf=v||y!==meta?pide(0,paso):0}
  W.addEventListener('wheel',function(e){var w=e.wheelDeltaY;
    if(e.defaultPrevented||!e.cancelable||e.ctrlKey||e.shiftKey||e.altKey||e.metaKey||e.deltaX||!w||w%120||Math.abs(w)===Math.abs(3*e.deltaY)||aparte(e)){if(!e.ctrlKey)para();return}
    e.preventDefault();var d=e.deltaMode===1?e.deltaY*100/3:e.deltaMode===2?e.deltaY*W.innerHeight*.85:e.deltaY;
    if(!raf||Math.abs(W.scrollY-puesto)>2){y=meta=puesto=W.scrollY;v=0}if((meta-y)*d<0)meta=y;
    meta=Math.max(0,Math.min(H.scrollHeight-W.innerHeight,meta+d));if(!raf){ant=performance.now()-16;raf=pide(0,paso);if(U)mueve()}},{passive:false});
  ['pointerdown','keydown','touchstart'].forEach(function(t){W.addEventListener(t,para,{passive:true})})})();

var cine=D.querySelector('.cine');if(!cine)return;
var cv=cine.querySelector('canvas'),im=cine.querySelector('img'),nc=navigator.connection||{};
U=W.LXU={lentes:[],modo:'fija',p:0,meta:null,golpe:0,vel:0};U.ve=function(k,g){U.meta=k;U.golpe=g||0;mueve()};
if(quieto||nc.saveData||/2g/.test(nc.effectiveType||'')){H.classList.add('fija');return}   // la X del cierre va como imagen

/* ---------- qué punto del viaje toca en cada sitio de la página: k va de 0 a 141 ---------- */
var K0,K1,mq=matchMedia('(max-aspect-ratio: 7/10) and (max-width: 700px)'),movil=mq.matches;
/* data-r: el tramo de la página; data-m: el del móvil, si es otro */
function tramo(){var r=(movil&&cine.dataset.m||cine.dataset.r||'0,141').split(',');K0=+r[0];K1=+r[1]}tramo();
var BARRA=78;   // la barra de arriba: el mundo empieza debajo. La misma medida que en css/lx.css
function lim(x){return x<K0?K0:x>K1?K1:x}
var MAPA=[],ancla=[].slice.call(D.querySelectorAll('[data-f]')),vh=1,CW=1,CH=1;
/* en el móvil la medida es la del fondo, que no cambia cuando se esconde la barra del navegador: con la otra la escena daba un salto */
function mapa(){CW=cine.clientWidth||1;CH=Math.max(1,cine.clientHeight-BARRA);vh=movil?CH+BARRA:W.innerHeight;var y=W.scrollY,m=[[0,K0]],i,n;
  ancla.forEach(function(x){var r=x.getBoundingClientRect(),f=x.dataset.f.split(',').map(Number);if(!r.height)return;
    if(f.length>1){m.push([r.top+y-vh*.5,f[0]],[r.bottom+y-vh*.5,f[1]])}else m.push([r.top+y+Math.min(r.height,vh)/2-vh*.5,f[0]])});
  m.push([Math.max(1,H.scrollHeight-vh),K1]);m.forEach(function(a,i){if(i){a[0]=Math.max(a[0],m[i-1][0]+1);a[1]=Math.max(a[1],m[i-1][1])}});
  /* la velocidad cambia poco a poco de una sección a otra, sin escalones */
  n=m.length;function v(i){return(m[i+1][1]-m[i][1])/(m[i+1][0]-m[i][0])}
  for(i=0;i<n;i++){var a=i?v(i-1):v(0),b=i<n-1?v(i):v(n-2);m[i][2]=a>0&&b>0?2*a*b/(a+b):0}MAPA=m}
function sitio(y){if(y<=0)return K0;for(var i=1;i<MAPA.length;i++)if(y<=MAPA[i][0]){var a=MAPA[i-1],b=MAPA[i],h=b[0]-a[0],t=Math.max(0,(y-a[0])/h),q=t*t,c=q*t;return a[1]*(2*c-3*q+1)+a[2]*h*(c-2*q+t)+b[1]*(3*q-2*c)+b[2]*h*(c-q)}return K1}

/* ---------- el movimiento: la cámara sigue al scroll como un barco, con inercia, y nunca va más deprisa de TOPE ---------- */
var p=K0,vp=0,meta=K0,vel=0,ant=0,yAnt=W.scrollY,ultimo=0,raf=0,prox=0,punt=[0,0],pun=[0,0],luz=[.5,.4],luzT=[.5,.4],fLuz=0,ultPun=-1e9,Z=0,t0=0,TOPE=48;
function despierta(){if(!raf&&U.modo!=='fija'&&!D.hidden)raf=pide(2,bucle)}
function mueve(){ultimo=performance.now();despierta()}
function avanza(n){var dt=Math.min(.05,Math.max(.001,(n-ant)/1000)),y=W.scrollY,v=(y-yAnt)/dt/vh,a=p,x,om=movil?10:7.5,e,c;ant=n;yAnt=y;if(U.golpe){vel=U.golpe;U.golpe=0}
  meta=lim(Math.max(sitio(y),U.meta||0));x=p-meta;e=Math.exp(-om*dt);c=(vp+om*x)*dt;p=meta+(x+c)*e;vp=(vp-om*c)*e;
  if(Math.abs(p-a)>TOPE*dt){vp=p>a?TOPE:-TOPE;p=a+vp*dt}p=lim(p);if(Math.abs(p-meta)<.002&&Math.abs(vp)<.02){p=meta;vp=0}if(W.LXdebug&&U.fuerza!=null){p=meta=U.fuerza;vp=0}
  vel+=(Math.max(-1,Math.min(1,v*.11))-vel)*(1-Math.exp(-dt*7));if(Math.abs(vel)<.002)vel=0;U.p=p;U.vel=vel;return dt}

/* ---------- dónde hay letras puestas directamente sobre el mundo (las que van en una tarjeta o en un botón ya tienen su fondo) ---------- */
function escritos(){var v=[];[].forEach.call(D.querySelectorAll(':is(.po,.ph,.pn,.ob-e,.cto,.s.a,.an)'),function(s){var t=D.createTreeWalker(s,4),n,e,x,b,c;
    while(n=t.nextNode()){if(!/\S/.test(n.nodeValue)||n.parentElement.closest('.ob-l'))continue;b=null;for(e=n.parentElement;e&&e!==s;e=e.parentElement){if(e===b)continue;c=getComputedStyle(e);x=/rgba\(.*,\s*([\d.]+)\)/.exec(c.backgroundColor);if(c.backgroundImage!=='none'||!x||+x[1]>.4){b=null;break}if(!b&&!/^inline/.test(c.display))b=e;if(v.indexOf(e)>=0){b=null;break}}
      if(b){v.push(b);s.classList.add('nt')}}});return v.concat([].slice.call(D.querySelectorAll('.nt .ob-f')))}   // la ficha de las esferas se rellena después
/* en qué sitio de la pantalla están, renglón a renglón: una rejilla pequeña, con el borde muy ancho para que no se note */
var RX=48,RY=48,rej=new Uint8Array(RX*RY*2),rf=new Float32Array(RX*RY*2),tex=[];
function renglones(e,r,n){var g=D.createRange(),o=[];g.selectNodeContents(e);[].forEach.call(g.getClientRects(),function(x){if(x.width>4&&x.height>4&&x.height<r.height*2+9)o.push([x.left-r.left,x.top-r.top,x.width,x.height])});return e.LXq={w:r.width,h:r.height,t:n,r:o,p:parseFloat(getComputedStyle(e).fontSize)<27}}
/* el borde es más ancho por la izquierda y más corto por la derecha, que es donde está lo importante de la escena; en el móvil va de lado a lado */
function letras(n){rf.fill(0);var iz=movil?80:280,de=movil?80:170,ve=movil?72:200,mx=CW/RX,my=CH/RY;tex.forEach(function(e){if(!e.LXv)return;var r=e.getBoundingClientRect(),q=e.LXq,to=r.top-BARRA;if(r.width<9||r.bottom-BARRA<-ve||to>CH+ve)return;
    if(!q||Math.abs(q.w-r.width)>1||Math.abs(q.h-r.height)>1||n-q.t>700)q=renglones(e,r,n);
    q.r.forEach(function(k){var l=movil?0:r.left+k[0],t=to+k[1],d=movil?CW:l+k[2],b=t+k[3],x,y,dx,dy,a,i,x0=Math.max(0,Math.floor((l-iz)/mx)),x1=Math.min(RX-1,(d+de)/mx),y1=Math.min(RY-1,(b+ve)/my);
      for(y=Math.max(0,Math.floor((t-ve)/my));y<=y1;y++){a=(y+.5)*my;dy=(a<t?t-a:a>b?a-b:0)/ve;if(dy>=1)continue;
        for(x=x0;x<=x1;x++){a=(x+.5)*mx;dx=a<l?(l-a)/iz:a>d?(a-d)/de:0;a=1-Math.sqrt(dx*dx+dy*dy);if(a<=0)continue;a=a*a*(3-2*a)*255;i=2*(y*RX+x);if(a>rf[i])rf[i]=a;if(q.p&&a>rf[i+1])rf[i+1]=a}}})});
  /* se difumina en las dos direcciones para que no queden esquinas */
  for(var v=0;v<6;v++)for(var s=v&1?2:RX*2,m=v&1?RX:RY,o=v&1?RY:RX,z=v&1?RX*2:2,c=0;c<o;c++)for(var e=0;e<2;e++){var i=c*z+e,a=rf[i],b=a,k;for(k=0;k<m;k++,i+=s){var d=k<m-1?rf[i+s]:b;rf[i]=(a+2*b+d)/4;a=b;b=d}}
  rej.set(rf)}

/* ---------- esferas de la página que refractan el mundo, y la X de estrellas del cierre ---------- */
var lst=[],lentes=[],eqs=[],X={m:0,x:0,y:0,s:.5},cierre=D.querySelector('.fi:not(.cto)');
function mira(){if(!W.IntersectionObserver)return;var io=new IntersectionObserver(function(es){es.forEach(function(x){x.target.LXv=x.isIntersecting});despierta()},{rootMargin:'10% 0px'});
  [].forEach.call(D.querySelectorAll('[data-lente]'),function(x){io.observe(x);lst.push(x)});
  function lee(){tex=tex.filter(function(e){return e.isConnected||io.unobserve(e)});escritos().forEach(function(x){if(tex.indexOf(x)<0){io.observe(x);tex.push(x)}});despierta()}lee();
  /* el diagnóstico y las pruebas cambian de pregunta sin cambiar de página: se vuelve a mirar dónde hay letras */
  if(W.MutationObserver)[].forEach.call(D.querySelectorAll('.an'),function(s){var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(lee,40)}).observe(s,{childList:true,subtree:true})});
  [].forEach.call(D.querySelectorAll('[data-equis]'),function(x){eqs.push(x);io.observe(x)})}
function mideLentes(){lentes=[];for(var i=0;i<lst.length;i++)if(lst[i].LXv){var r=lst[i].getBoundingClientRect(),e=+(lst[i].dataset.lente||.7);if(r.width)lentes.push([r.left+r.width/2,r.top+r.height/2,r.width*e/2,+getComputedStyle(lst[i]).opacity,1])}}
function equis(dt){var i,r,q=null,v=0;for(i=0;i<eqs.length;i++)if(eqs[i].LXv){r=eqs[i].getBoundingClientRect();q=r;v=Math.max(0,Math.min(1,(vh*.92-r.top)/(vh*.62)))}
  if(q){X.x=(q.left+q.width/2)/CW*2-1;X.y=1-(q.top-BARRA+q.height/2)/CH*2;X.s=q.width/CH}X.m+=((q?v:0)-X.m)*(1-Math.exp(-dt*3.2));if(X.m<.002)X.m=0}

/* ================= con tarjeta gráfica: el mundo en directo ================= */
var gl,mu,R=1,ida=0,idas=0,nacio=0,fl=new Float32Array(56),est={noche:[9,.2],luz:[0,0,0],equis:[0,0,1,0],tono:[.71,.642,.598,.95,.45],lentes:fl,letras:rej,css:[1,1]};
/* de más a menos: escala a la que se pinta la escena, suavizado de bordes, cuántas hebras, tamaño del reflejo, y lo que cuesta respecto al primero */
var NIV=[[1,4,1,.5,1],[1,2,1,.5,.86],[.86,2,1,.42,.66],[.74,2,.75,.38,.48],[.62,0,.6,.34,.31],[.5,0,.5,.34,.22]],niv=0,cad=16.7;
function tarjeta(){gl=null;try{gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:!W.LXdebug})}catch(e){}
  if(!gl||!W.createImageBitmap||!/\.avif/.test(im.currentSrc||'.avif'))return false;
  if(!cv.LXo){cv.LXo=1;cv.addEventListener('webglcontextlost',pierde);cv.addEventListener('webglcontextrestored',function(e){if(U.modo==='espera'&&e.target===cv){clearInterval(ida);if(tarjeta())nace();else rinde()}})}
  /* si a la tarjeta gráfica la imita el procesador, el mundo iría a trompicones: mejor las fotos */
  var ri=gl.getExtension('WEBGL_debug_renderer_info');return W.LXdebug||!/swiftshader|llvmpipe|softpipe|software|basic render/i.test(gl.getParameter(ri?ri.UNMASKED_RENDERER_WEBGL:gl.RENDERER))}
function guion(u){return new Promise(function(si,no){if(W.LXMundo)return si();var s=D.createElement('script');s.src=u;s.onload=si;s.onerror=no;D.head.appendChild(s)})}
function bits(u){return fetch(u).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){return createImageBitmap(b,{premultiplyAlpha:'none',colorSpaceConversion:'none'}).catch(function(){return createImageBitmap(b)})})}
function respira(){return new Promise(function(si){setTimeout(si,0)})}
/* medir la tarjeta gráfica la tiene ocupada un momento: se espera a que la página esté quieta, pero no más de segundo y medio */
function calma(){return new Promise(function(si){var n=0;(function va(){if(performance.now()-ultimo>200||++n>30)si();else setTimeout(va,50)})()})}
function nace(){var q=movil?'p':'g',A='/assets/v3/uni/',yo2=gl,mv=movil;U.modo='espera';
  Promise.all([guion(yo.replace('universo.js','mundo.js')),bits(A+'cielo-'+q+'.avif')].concat(K0<11?[bits(A+'mujer-'+q+'.avif'),bits(A+'mujer-'+q+'a.avif')]:[])).then(function(r){if(gl!==yo2)return;
    mu=W.LXMundo(gl,{a:K0,z:K1,movil:mv});return new Promise(function(si,no){mu.prepara(function(ok){if(ok)si();else no()})}).then(respira).then(function(){mu.cielo(r[1]);r[1].close();return respira()})
    .then(function(){if(r[2]){mu.mujer.color(r[2]);r[2].close()}return respira()}).then(function(){if(r[3]){mu.mujer.tapa(r[3]);r[3].close()}return calibra()}).then(function(si){if(gl!==yo2)return;if(!si)return rinde();empieza()})
  }).catch(function(e){if(W.LXdebug)console.error(e);if(gl===yo2)rinde()})}
/* antes de enseñarlo: cada parte del viaje se dibuja una vez en pequeño, para que la tarjeta gráfica no tenga que preparar nada a mitad del scroll, y se
   mide cuánto tarda en las más pesadas. Con eso se elige la calidad de una vez; mientras bajas solo cambia si va justo (ritmo) */
function calibra(){var ks=[21,38,46,70,82,96,110,132,3].filter(function(k){return k>=K0-1&&k<=K1+1}),f=[],i;if(!ks.length)ks=[(K0+K1)/2];ks.push(K0);for(i=K0;i<=K1;i+=9)f.push(i);f.push(K1);est.nl=0;est.t=1;est.z=0;est.vel=0;est.noche=[.4,.2];
  function calienta(){if(!f.length)return;mu.talla(160,90,1,NIV[niv][1],1);mu.escena(f.shift(),1);mu.monta(est);return respira().then(calienta)}
  /* los primeros dibujos no cuentan: a una tarjeta gráfica recién despertada le cuesta mucho más */
  function mide(n){niv=n;talla();var peor=0,j=0,t=performance.now();return(function otra(){if(performance.now()-t<150){mu.mide(function(){mu.escena(ks[0],1);mu.monta(est)});return respira().then(otra)}if(j>=ks.length)return peor;var k=ks[j++],a=mu.mide(function(){mu.escena(k,1+j);mu.monta(est)}),b=mu.mide(function(){mu.escena(k,1.02+j);mu.monta(est)});peor=Math.max(peor,Math.min(a,b));return respira().then(otra)})()}
  niv=0;return Promise.resolve().then(calienta).then(calma).then(function(){if(W.LXdebug){niv=W.LXnivel||0;talla();return true}
    return mide(1).then(function(ms){var tope=9,n=0;ms/=NIV[1][4];U.coste=ms;while(n<NIV.length-1&&ms*NIV[n][4]>tope)n++;if(ms*NIV[n][4]>26)return false;if(n<2){niv=n;talla();return true}
      function vale(m2){U.coste2=m2;while(m2>tope*1.25&&niv<NIV.length-1){m2*=NIV[niv+1][4]/NIV[niv][4];niv++}talla();return m2<30}
      /* antes de quedarse con las fotos, lo prueba otra vez: el equipo podía estar ocupado con otra cosa. El tope es holgado porque medir
         cuesta más que dibujar: con una gráfica integrada, 22 ms aquí fueron 60 cuadros por segundo de verdad; y si no, ya lo corrige ritmo */
      return mide(n).then(function(m2){return vale(m2)||calma().then(function(){return mide(niv)}).then(vale)})})})}
function talla(){var N=NIV[niv],d=W.devicePixelRatio||1;R=Math.min(d,movil?2.6:2,Math.sqrt((movil?2.7e6:5.2e6)/(CW*CH)));var a=Math.round(CW*R),b=Math.round(CH*R),e=Math.min(1,Math.sqrt((movil?1.7e6:3.2e6)/(a*b)));mu.espejo=N[3];mu.fino=N[2];mu.talla(a,b,Math.min(1,e)*N[0],N[1],R);est.css=[CW,CH]}
function empieza(){mapa();ant=t1=performance.now();U.modo='completa';mueve()}
/* si el equipo le quita la tarjeta gráfica (en el móvil pasa al cambiar de aplicación y volver), se ve la foto y se espera a que se la devuelva; si tarda
   más de un segundo prueba con un lienzo nuevo, y si no puede, o si le pasa cuatro veces casi seguidas, sigue con las fotos */
function pierde(e){if(e){if(e.target!==cv)return;e.preventDefault()}if(!gl)return;U.modo='espera';gl=mu=null;cv.style.transition='none';cv.classList.remove('on');H.classList.remove('tapada');mueve();idas=performance.now()-t1<6e4?idas+1:1;if(idas>3)return rinde();
  var v=0;clearInterval(ida);ida=setInterval(function(){if(D.hidden||++v<5)return;clearInterval(ida);var k=cv.cloneNode(false);k.classList.remove('on');cv.replaceWith(k);cv=k;if(tarjeta())nace();else rinde()},250)}
function pinta(n,dt){var i,tm=(n-t0)/1000,hy=cierre?(cierre.getBoundingClientRect().top-BARRA)/CH:9,ls=U.lentes.concat(lentes),nl=Math.min(14,ls.length),fv=1-Math.min(1,Math.abs(vel)*5);
  mu.junta=lento>0&&!movil||p===meta&&!vel?1.5:.4;mu.punt[0]=pun[0];mu.punt[1]=pun[1];mu.deshace=X.m;mu.ola=(n-t1)/2600;mu.escena(p,tm);letras(n);for(i=0;i<nl;i++){fl[i*4]=ls[i][0]/CW;fl[i*4+1]=(ls[i][1]-BARRA)/CH;fl[i*4+2]=ls[i][2]/CH;fl[i*4+3]=ls[i][3]*(ls[i][4]?1:fv)}
  est.nl=nl;est.t=tm;est.z=Z;est.vel=vel;est.noche[0]=hy;est.noche[1]=Math.min(.24,190/CH);est.luz[0]=luz[0];est.luz[1]=luz[1];est.luz[2]=fLuz;est.equis[0]=X.x;est.equis[1]=X.y;est.equis[2]=X.s;est.equis[3]=X.m;mu.monta(est)}
function rinde(){if(U.modo==='fotos')return;gl=mu=null;cv.classList.remove('on');H.classList.remove('uni','tapada');H.classList.add('fija');U.modo='fotos';mueve()}
/* donde la escena se pinta más pequeña que la pantalla, al quedarse quieta el mundo junta varios cuadros y la enseña a toda la resolución. Cuesta un poco más.
   Al bajar despacio solo se hace en ordenadores y si está probado que sobra: el primer segundo después de moverse se dibuja a todos los cuadros con la página
   ya quieta, y ahí se ve sin que se note. lento: 1 si puede, 0 si aún no se sabe, -1 si se ha retrasado al bajar y ya no se intenta más */
var lento=W.LXdebug?1:0,vis=0,tar=0;
/* si de verdad va justo mientras bajas, aligera. La pantalla redondea los tiempos, así que baja de golpe lo que cuesta casi la mitad: con menos no se nota.
   Si sobra, prueba uno más de calidad; y si aligerar no sirve de nada, es que no es cosa de la tarjeta gráfica: lo devuelve y tarda cada vez más en insistir */
var med=[],n0=0,mal=0,antes=null,fallos=0,listo=0,t1=0,activo=0;
/* como: 0 si no van seguidos, 1 si la página se mueve, 2 si está quieta, o casi, y se han juntado cuadros */
function ritmo(d,como,n){if(W.LXdebug)return;if(como&&mu.nitida&&lento>=0){var ta=d*1000>cad*1.5;if(como<2){if((tar=tar*.97+ta)>1.5)lento=-1}else if((vis=ta?0:vis+1)>23)lento=1}
  if(como!==1||n<listo||n0++<8){if(como!==1){n0=0;med=[]}return}med.push(d);if(med.length<24)return;med.sort(function(a,b){return a-b});for(var m=0,i=0;i<20;i++)m+=med[i]*50;med=[];n0=2;
  var techo=Math.max(cad*1.3,18.5),fin=NIV.length-1,a=antes;antes=null;
  if(a&&a[1]){if(m>a[1]*.92){niv=a[0];listo=n+15000*Math.pow(3,fallos++);return talla()}if(m<=techo&&niv-a[0]>1){antes=[niv,0];niv--;return talla()}}
  else if(a&&m>techo){niv=a[0];return talla()}
  mal=m>techo?mal+1:0;if(mal<2)return;mal=0;if(lento>0){lento=-1;return}if(niv<fin){antes=[niv,m];do niv++;while(niv<fin&&NIV[niv][4]>NIV[antes[0]][4]*.6);talla()}else if(m>30)rinde()}

/* ================= sin tarjeta gráfica, o mientras se prepara: fotos del mismo mundo que se acercan y se funden ================= */
var EST=[0,6,12,18,24,30,36,42,48,54,60,66,72,78,84,90,96,102,108,114,120,126,132,141],FOC=[833,670,630,660,670,680,680,680,680,680,675,670,660,660,660,670,670,660,640,620,640,660,670,670],es={},caja=null,nom=[],AMP=1.21;
var VIA=[];
/* cuál de los tamaños toca, el mismo tipo que haya elegido el navegador para la primera */
function nombra(){var q=/([dm])-\d{3}(-\d+)?(\.\w+)(\?.*)?$/.exec(im.currentSrc||im.src)||[0,'d','','.webp'];return[q[1],q[1]==='m'||q[2]&&CW*AMP*(W.devicePixelRatio||1)>1700?'':q[2]||'',q[3]]}
/* van en su propia caja, no en la de la primera foto: dentro de <picture> el navegador las cambiaría todas por esa */
function album(){nom=nombra();recoge();VIA=EST.filter(function(k){return k>=K0&&k<=K1});caja=D.createElement('div');caja.className='fot';im.parentNode.after(caja)}
function recoge(){if(caja)caja.remove();caja=null;es={};im.style.visibility=''}
/* cada foto se prepara al tamaño más grande que va a tener y desde ahí se encoge: así nunca se ve estirada */
function foto(k){if(k==null||es[k])return es[k];var x=new Image();x.alt='';x.decoding='async';x.style.setProperty('--f',FOC[EST.indexOf(k)]/1000);if(!k)x.style.setProperty('--g','0%');x.style.zIndex=k+1;x.LXo=0;es[k]=x;caja.appendChild(x);x.src=k===K0&&nom[0]==='m'?im.currentSrc:'/assets/v3/uni/'+nom[0]+'-'+('00'+k).slice(-3)+nom[1]+nom[2];
  x.decode().then(function(){x.LXok=1;mueve()},function(){setTimeout(function(){if(es[k]===x&&!x.LXok){x.remove();delete es[k];mueve()}},4000)});return x}
function pon(x,o,z){x.LXo=o;if(o<.004){if(x.LXv){x.LXv=0;x.style.visibility='hidden'}return}if(!x.LXv){x.LXv=1;x.style.visibility='visible'}x.style.opacity=o>.996?1:o.toFixed(3);x.style.transform='scale('+(z/AMP).toFixed(5)+')'}
function dibujaFotos(dt){if(!caja){if(U.modo==='espera'&&p===K0)return false;/* sin moverse basta la primera */album()}var i=0,k,u,a,b,c=null,o,x,sigue=false,ka=1-Math.exp(-dt*16);while(i<VIA.length-2&&p>=VIA[i+1])i++;a=VIA[i];b=VIA[i+1];u=b==null?0:Math.min(1,(p-a)/(b-a));foto(a);foto(b);foto(vp>=0?VIA[i+2]:VIA[i-1]);
  /* si la que toca aún no ha llegado, se ve la más cercana que sí */
  if(!es[a].LXok)for(k in es)if(es[k].LXok&&(c==null||Math.abs(k-a)<Math.abs(c-a)))c=+k;
  for(k in es){k=+k;x=es[k];if(!x.LXok)continue;o=k===a||k===c?1:k===b&&c==null?sm(.30,.95,u):0;o=x.LXo+(o-x.LXo)*ka;if(Math.abs(o-x.LXo)>.004)sigue=true;
    pon(x,o,k<a?AMP:k===a?(k===K0?1+.21*u:1.08+.13*u):k===b?1+.08*u:1)}
  /* la primera foto de la página se retira cuando otra la tapa o ya queda lejos */
  im.style.visibility=es[a].LXo>.99||p-K0>9?'hidden':'';return sigue}

/* ---------- cada cuadro ---------- */
function bucle(n){raf=0;if(D.hidden)return;var act=n-ultimo<900||p!==meta||vel||X.m>0&&X.m<.99;
  if(U.modo!=='completa'){if(dibujaFotos(avanza(n))||p!==meta||n-ultimo<300)raf=pide(2,bucle);return}
  /* quieta, la escena respira a la mitad de cuadros; en marcha, a todos */
  if(!act&&n<prox){raf=pide(2,bucle);return}prox=n+(movil?48:30);
  var real=(n-ant)/1000,dt=avanza(n),au=n-ultPun>2600,tm=(n-t0)/1000;if(au){punt[0]=Math.sin(tm*.31)*.6;punt[1]=Math.cos(tm*.23)*.35}var ka=1-Math.exp(-dt*(au?.9:4));pun[0]+=(punt[0]-pun[0])*ka;pun[1]+=(punt[1]-pun[1])*ka;luz[0]+=(luzT[0]-luz[0])*(1-Math.exp(-dt*7));luz[1]+=(luzT[1]-luz[1])*(1-Math.exp(-dt*7));fLuz+=((au?0:1)-fLuz)*(1-Math.exp(-dt*2.5));
  Z+=dt*.010+vel*dt*1.1;equis(dt);mideLentes();ritmo(real,act?activo:0,n);if(U.modo!=='completa'||!mu)return;
  pinta(n,dt);activo=!act?0:mu.nitida&&(lento<1||p===meta&&!vel)?2:1;if(!cv.classList.contains('on')){cv.style.transition='';cv.classList.add('on');H.classList.add('uni');t1=n;/* cuando el mundo ya tapa la foto, se retira para que no cueste */setTimeout(function(){if(cv.classList.contains('on')){H.classList.add('tapada');recoge()}},1100)}
  raf=pide(2,bucle)}

/* ---------- arranque: siempre después de que la página esté pintada ---------- */
function arranca(){U.modo='espera';mapa();meta=p=sitio(yAnt=W.scrollY);t0=ant=performance.now();var h=0,l=0;(function mideCad(n){if(l)h=h?Math.min(h,n-l):n-l;l=n;if(++nacio<14)requestAnimationFrame(mideCad);else cad=Math.max(5,Math.min(34,h))})(0);if(tarjeta())nace();else rinde();mira();mueve();
  W.addEventListener('scroll',mueve,{passive:true});
  var rz;function re(){clearTimeout(rz);rz=setTimeout(function(){var gira=mq.matches!==movil;if(gira){movil=mq.matches;tramo()}mapa();if(caja&&(gira||nombra().join()!==nom.join()))album();if(gira){if(gl){H.classList.remove('tapada');cv.classList.remove('on');gl=mu=null;var k=cv.cloneNode(false);cv.replaceWith(k);cv=k;if(tarjeta())nace();else rinde()}}else if(mu&&U.modo==='completa')talla();mueve()},120)}
  W.addEventListener('resize',re);if(W.ResizeObserver)new ResizeObserver(re).observe(D.body);
  W.addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;ultPun=performance.now();punt[0]=(e.clientX/W.innerWidth-.5)*2;punt[1]=(e.clientY/W.innerHeight-.5)*2;luzT[0]=e.clientX/CW;luzT[1]=(e.clientY-BARRA)/CH;despierta()},{passive:true});
  D.addEventListener('visibilitychange',function(){ant=performance.now();if(!D.hidden&&gl&&gl.isContextLost())pierde();mueve()})}
function luego(){if(W.requestIdleCallback)requestIdleCallback(arranca,{timeout:1200});else setTimeout(arranca,200)}
if(D.readyState==='complete')luego();else W.addEventListener('load',luego);
})();
