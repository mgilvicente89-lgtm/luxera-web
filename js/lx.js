/* LuXera Digital · Comportamiento común de toda la web.
   Sin dependencias. La medición (GA4, Clarity, Meta) solo se carga si la persona acepta. */
(function(){
'use strict';
var D=document,W=window,C=W.LUXERA_CONFIG||{},H=D.documentElement;
var L=(H.lang||'es').slice(0,2);
var quieto=W.matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,r){return (r||D).querySelector(s)}
function $$(s,r){return [].slice.call((r||D).querySelectorAll(s))}
function cuandoLibre(f){W.requestIdleCallback?requestIdleCallback(f,{timeout:2500}):setTimeout(f,400)}
function script(src,cb){var s=D.createElement('script');s.src=src;s.async=true;if(cb)s.onload=cb;D.head.appendChild(s);return s}

/* ---------- textos de la interfaz ---------- */
var T={
 es:{ck:'Usamos cookies de analítica y marketing para mejorar la web y medir nuestros anuncios. Solo se activan si las aceptas.',si:'Aceptar',no:'Rechazar',pol:'Política de cookies',mal:'Revisa los campos marcados: falta algún dato o la casilla de privacidad.',ok:'Recibido. Te responderemos lo antes posible.',ko:'No se ha podido enviar. Escríbenos por WhatsApp o a info@luxera-digital.es y lo vemos.',abre:'Se ha abierto tu aplicación con el mensaje preparado. Solo queda pulsar enviar.',cop:'Copiado'},
 en:{ck:'We use analytics and marketing cookies to improve this website and measure our ads. They are only switched on if you accept them.',si:'Accept',no:'Reject',pol:'Cookie policy',mal:'Please check the form: a detail or the privacy box is missing.',ok:'Received. We will reply as soon as we can.',ko:'It could not be sent. Message us on WhatsApp or at info@luxera-digital.es and we will sort it out.',abre:'Your app has opened with the message ready. All you have to do is press send.',cop:'Copied'},
 de:{ck:'Wir verwenden Analyse- und Marketing-Cookies, um die Website zu verbessern und unsere Anzeigen zu messen. Sie werden nur mit Ihrer Zustimmung aktiviert.',si:'Akzeptieren',no:'Ablehnen',pol:'Cookie-Richtlinie',mal:'Bitte prüfen Sie das Formular: Es fehlt eine Angabe oder die Datenschutz-Einwilligung.',ok:'Erhalten. Wir antworten so schnell wie möglich.',ko:'Das Senden hat nicht geklappt. Schreiben Sie uns per WhatsApp oder an info@luxera-digital.es.',abre:'Ihre App wurde mit der vorbereiteten Nachricht geöffnet. Sie müssen nur noch auf Senden tippen.',cop:'Kopiert'},
 nl:{ck:'We gebruiken analytische en marketingcookies om de website te verbeteren en onze advertenties te meten. Ze worden alleen ingeschakeld als je ze accepteert.',si:'Accepteren',no:'Weigeren',pol:'Cookiebeleid',mal:'Controleer het formulier: er ontbreekt een gegeven of het privacyvakje.',ok:'Ontvangen. We antwoorden zo snel mogelijk.',ko:'Verzenden is niet gelukt. Stuur ons een bericht via WhatsApp of naar info@luxera-digital.es.',abre:'Je app is geopend met het bericht klaar. Je hoeft alleen nog op verzenden te tikken.',cop:'Gekopieerd'},
 fr:{ck:'Nous utilisons des cookies d’analyse et de marketing pour améliorer le site et mesurer nos publicités. Ils ne s’activent que si vous les acceptez.',si:'Accepter',no:'Refuser',pol:'Politique de cookies',mal:'Vérifiez le formulaire : il manque une information ou la case de confidentialité.',ok:'Bien reçu. Nous vous répondrons dès que possible.',ko:'L’envoi n’a pas abouti. Écrivez-nous sur WhatsApp ou à info@luxera-digital.es.',abre:'Votre application s’est ouverte avec le message prêt. Il ne reste plus qu’à envoyer.',cop:'Copié'},
 ru:{ck:'Мы используем cookie для аналитики и рекламы, чтобы улучшать сайт и оценивать нашу рекламу. Они включаются только с вашего согласия.',si:'Принять',no:'Отклонить',pol:'Политика cookie (на испанском)',mal:'',ok:'',ko:'',abre:'',cop:'Скопировано'}
}[L]||null;
if(!T)T={ck:'We use analytics and marketing cookies. They are only switched on if you accept them.',si:'Accept',no:'Reject',pol:'Cookie policy',mal:'',ok:'',ko:'',abre:'',cop:''};

/* ---------- medición con consentimiento ---------- */
var META={generate_lead:'Lead',click_whatsapp:'Contact',click_phone:'Contact',click_email:'Contact',sign_up:'Subscribe'};
function track(n,p){p=p||{};try{
  if(W.gtag)gtag('event',n,p);
  if(C.gtm&&W.dataLayer)dataLayer.push(Object.assign({event:n},p));
  if(W.fbq&&META[n])fbq('track',META[n],{content_name:p.method||p.lugar||n});
  if(n==='generate_lead'&&C.adsId&&C.adsLeadLabel&&W.gtag)gtag('event','conversion',{send_to:C.adsId+'/'+C.adsLeadLabel});
}catch(e){}}
W.luxeraTrack=track;
var K='luxera-consent',DOS=63072e6;   // el permiso vale 24 meses; después se vuelve a preguntar
function lee(){try{return JSON.parse(localStorage.getItem(K)||'null')}catch(e){return null}}
function guarda(v){try{localStorage.setItem(K,JSON.stringify(v))}catch(e){}}
function mide(c){
  if(c.a&&(C.ga4||C.gtm||C.adsId)){W.dataLayer=W.dataLayer||[];W.gtag=W.gtag||function(){dataLayer.push(arguments)};
    if(C.gtm){dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'});script('https://www.googletagmanager.com/gtm.js?id='+C.gtm)}
    else{script('https://www.googletagmanager.com/gtag/js?id='+(C.ga4||C.adsId));gtag('js',new Date());if(C.ga4)gtag('config',C.ga4,{anonymize_ip:true});if(C.adsId)gtag('config',C.adsId)}}
  if(c.a&&C.clarity){W.clarity=W.clarity||function(){(W.clarity.q=W.clarity.q||[]).push(arguments)};script('https://www.clarity.ms/tag/'+C.clarity)}
  if(c.m&&C.metaPixel&&!W.fbq){var n=W.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};W._fbq=n;n.push=n;n.loaded=true;n.version='2.0';n.queue=[];script('https://connect.facebook.net/en_US/fbevents.js');fbq('init',C.metaPixel);fbq('track','PageView')}
}
/* quien retira el permiso: se borran las cookies de medición de esta web y la página se recarga sin ellas */
function limpia(){var h=location.hostname.replace(/^www\./,'');D.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(/^_(ga|gid|gat|gcl|clck|clsk|fbp|fbc)/.test(n))['','; domain='+h,'; domain=.'+h].forEach(function(x){D.cookie=n+'=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/'+x})})}
function aviso(desde){if($('.ck'))return;var d=D.createElement('div');d.className='ck';d.setAttribute('role','dialog');d.setAttribute('aria-label','Cookies');
  d.innerHTML='<p></p><div><button type="button" data-c="0"></button><button type="button" data-c="1"></button></div>';
  var p=$('p',d),a=D.createElement('a');p.textContent=T.ck+' ';a.href='/cookies/'+(/^(en|de|nl|fr)$/.test(L)?'#'+L:'');a.textContent=T.pol;p.appendChild(a);
  $('[data-c="0"]',d).textContent=T.no;$('[data-c="1"]',d).textContent=T.si;
  d.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var s=+b.dataset.c,v={v:1,a:s,m:s,t:Date.now()},habia=W.gtag||W.clarity||W.fbq;guarda(v);d.remove();H.classList.remove('con-ck');D.dispatchEvent(new CustomEvent('lx:ck'));if(desde)desde.focus();
    if(s){if(!habia)mide(v)}else{limpia();if(habia)location.reload()}});
  D.body.appendChild(d);H.classList.add('con-ck');if(desde)$('button',d).focus()}
var c0=lee();if(c0&&c0.v===1&&!c0.t){c0.t=Date.now();guarda(c0)}
if(c0&&c0.v===1&&Date.now()-c0.t<DOS)cuandoLibre(function(){mide(c0)});else if(C.ga4||C.gtm||C.clarity||C.metaPixel)setTimeout(aviso,1200);

/* ---------- clics que importan ---------- */
D.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a,button');if(!a)return;
  if(a.hasAttribute('data-ck-open')){e.preventDefault();aviso(a);return}
  var h=a.getAttribute('href')||'',z=a.closest('[data-z]'),lugar=z?z.dataset.z:'';
  if(h.indexOf('wa.me')>-1)track('click_whatsapp',{lugar:lugar});
  else if(h.indexOf('tel:')===0)track('click_phone',{lugar:lugar});
  else if(h.indexOf('mailto:')===0)track('click_email',{lugar:lugar});
  else if(a.dataset.ev)track(a.dataset.ev,{lugar:lugar,destino:h});
});

/* ---------- cabecera ---------- */
/* lo que se desliza de lado sin enlaces dentro también se puede mover con el teclado */
function desliza(){$$('.gal').forEach(function(x){if(x.scrollWidth>x.clientWidth+4)x.tabIndex=0;else x.removeAttribute('tabindex')})}desliza();W.addEventListener('resize',desliza);
var bar=$('.bar'),mov=$('.mov'),orb=$('.ori-b'),ham=$('.ham'),caj=$('.cajon'),cie=$('.fi'),enCie=false;
/* el cierre ha pasado de media pantalla: lo avisa el navegador, sin medir la página en cada movimiento */
if(orb&&cie&&W.IntersectionObserver)new IntersectionObserver(function(es){es.forEach(function(e){enCie=e.isIntersecting||e.boundingClientRect.top<0});alBajar()},{rootMargin:'0px 0px -50% 0px'}).observe(cie);
/* en la portada, el orientador no se despliega hasta haber pasado los trabajos: taparía el nombre del último */
var enTj=!!($('.tjs')&&W.IntersectionObserver);
if(enTj)new IntersectionObserver(function(es){es.forEach(function(e){enTj=e.boundingClientRect.top>0||e.intersectionRatio>.3});alBajar()},{threshold:[0,.3]}).observe($('.tjs'));
/* lo que se mueve sin parar se queda quieto mientras no se ve */
if(W.IntersectionObserver){var iq=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('pz',!e.isIntersecting)})},{rootMargin:'60px 0px'});$$('.po-u,.tri,.cua,.hue,.ast,.bv-t,.lz,.mapa').forEach(function(x){iq.observe(x)})}
function alBajar(){var y=W.scrollY;if(bar)bar.classList.toggle('fija',y>30);var v=y>W.innerHeight*.55&&!H.classList.contains('con-ck');if(mov)mov.classList.toggle('ve',v);if(orb){var o=v&&!enCie;orb.classList.toggle('ve',o);if(o&&!enTj&&!orb.LX){orb.LX=1;orb.classList.add('di');setTimeout(function(){orb.classList.remove('di')},5000)}}}
alBajar();W.addEventListener('scroll',alBajar,{passive:true});
function cierra(menos){$$('[data-panel][aria-expanded=true]').forEach(function(b){if(b===menos)return;b.setAttribute('aria-expanded','false');var p=D.getElementById(b.getAttribute('aria-controls'));if(p)(p.closest('.idi')||p).classList.remove('ab')})}
$$('[data-panel]').forEach(function(b){var p=D.getElementById(b.getAttribute('aria-controls'));if(!p)return;var caja=p.closest('.idi')||p,t,h=0;
  function pon(v){if(v)cierra(b);b.setAttribute('aria-expanded',v?'true':'false');caja.classList.toggle('ab',v)}
  /* si acaba de abrirse al pasar el ratón, el clic no lo cierra */
  b.addEventListener('click',function(){if(Date.now()-h>600)pon(b.getAttribute('aria-expanded')!=='true')});
  /* con teclado, el foco entra en el panel abierto y al salir sigue por donde iba el menú */
  if(p.classList.contains('mega')){
    b.addEventListener('keydown',function(e){if(e.key==='Tab'&&!e.shiftKey&&b.getAttribute('aria-expanded')==='true'){var a=$('a',p);if(a){e.preventDefault();a.focus()}}});
    p.addEventListener('keydown',function(e){if(e.key!=='Tab')return;var a=$$('a',p);if(e.shiftKey&&D.activeElement===a[0]){e.preventDefault();b.focus()}else if(!e.shiftKey&&D.activeElement===a[a.length-1]){pon(false);b.focus()}})}
  if(W.matchMedia('(hover:hover)').matches&&p.classList.contains('mega')){
    [b,p].forEach(function(x){x.addEventListener('mouseenter',function(){clearTimeout(t);t=setTimeout(function(){if(b.getAttribute('aria-expanded')!=='true')h=Date.now();pon(true)},x===b?90:0)});x.addEventListener('mouseleave',function(){clearTimeout(t);t=setTimeout(function(){pon(false)},220)})})}
});
D.addEventListener('click',function(e){if(!e.target.closest('[data-panel],.mega,.idi'))cierra()});
function cajon(v){if(!caj)return;caj.classList.toggle('ab',v);caj.inert=!v;ham.setAttribute('aria-expanded',v?'true':'false');D.body.classList.toggle('quieta',v);var m=$('main'),p=$('.pie');if(m)m.inert=v;if(p)p.inert=v}
if(ham&&caj){caj.inert=true;ham.addEventListener('click',function(){cajon(ham.getAttribute('aria-expanded')!=='true')});caj.addEventListener('click',function(e){if(e.target.closest('a'))cajon(false)});
  W.matchMedia('(min-width:1240px)').addEventListener('change',function(m){if(m.matches)cajon(false)})}
D.addEventListener('keydown',function(e){if(e.key!=='Escape')return;var ab=$('[data-panel][aria-expanded=true]');cierra();if(ab)ab.focus();if(ham&&ham.getAttribute('aria-expanded')==='true'){cajon(false);ham.focus()}});

/* ---------- aparición, una sola vez ---------- */
var ap=$$('[data-ap]');
if(ap.length){if(quieto||!W.IntersectionObserver)ap.forEach(function(x){x.classList.add('ve')});
  else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('ve');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05});ap.forEach(function(x){io.observe(x)})}}

/* ---------- cristal que se inclina con el cursor ---------- */
if(!quieto&&W.matchMedia('(hover:hover) and (pointer:fine)').matches){
  $$('[data-3d]').forEach(function(x){var g=+x.dataset['3d']||6,r,raf;
    x.addEventListener('pointerenter',function(){r=x.getBoundingClientRect();x.classList.add('va')});
    x.addEventListener('pointermove',function(e){if(raf)return;raf=requestAnimationFrame(function(){raf=0;r=x.getBoundingClientRect();var a=(e.clientX-r.left)/r.width,b=(e.clientY-r.top)/r.height;x.style.setProperty('--x',a*100+'%');x.style.setProperty('--y',b*100+'%');x.style.transform='rotateX('+((.5-b)*g).toFixed(2)+'deg) rotateY('+((a-.5)*g*1.15).toFixed(2)+'deg)'})});
    x.addEventListener('pointerleave',function(){x.classList.remove('va');x.style.transform=''})})}

/* ---------- los trabajos de la portada ----------
   Cada móvil se mueve mientras se ve de verdad, y un solo botón los para todos. Entran de uno en uno, para no dar un tirón al fondo. Con "reducir
   movimiento" o ahorro de datos no se baja ningún vídeo hasta que la persona lo pide. */
$$('.tjs').forEach(function(u){var V=$$('video',u),b=$('.tj-b',u.parentNode),L=(b&&b.dataset.t||'').split('|'),pa=quieto||!!(navigator.connection||{}).saveData;if(!W.IntersectionObserver)return;
  function va(v,i){clearTimeout(v.LXt);v.closest('.tj').classList.toggle('mv',v.LXv&&!pa);if(!v.LXv||pa){if(!v.paused)v.pause();return}
    v.LXt=setTimeout(function(){if(!v.src)v.src=v.dataset.v;var p=v.play();if(p&&p.catch)p.catch(function(){})},120+i*140)}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;v.LXv=e.intersectionRatio>=.4;va(v,V.indexOf(v))})},{threshold:[0,.4]});
  V.forEach(function(v){v.muted=true;v.addEventListener('playing',function(){v.classList.add('va')});io.observe(v)});
  if(!b||L.length<2)return;
  function pinta(){b.innerHTML='<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="'+(pa?'M4 2.5v11l9-5.5z':'M3.5 2.5h3v11h-3zM9.5 2.5h3v11h-3z')+'"/></svg>';b.appendChild(D.createElement('span')).textContent=L[pa?1:0]}
  b.addEventListener('click',function(){pa=!pa;V.forEach(va);pinta()});pinta();b.hidden=false});

/* ---------- vídeos: solo se cargan y se mueven cuando se ven ---------- */
var vs=$$('video[data-v]').filter(function(v){return !v.closest('.tjs')});
if(vs.length&&W.IntersectionObserver){var iv=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(quieto&&v.closest('.bv'))return;if(!v.src)v.src=v.dataset.v;if(!quieto&&!v.dataset.pa&&!$('dialog[open]')){var p=v.play();if(p&&p.catch)p.catch(function(){})}}else if(!v.paused)v.pause()})},{rootMargin:'120px'});
  vs.forEach(function(v){v.muted=true;if(quieto&&!v.closest('.bv'))v.controls=true;iv.observe(v);
    var t=v.closest('.tel,.bv'),L=(D.body.dataset.vid||'').split('|');if(!t||quieto||L.length<2)return;
    var b=D.createElement('button');b.type='button';b.className='tel-b';
    function pinta(){b.setAttribute('aria-label',v.dataset.pa?L[1]:L[0]);b.innerHTML='<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="'+(v.dataset.pa?'M4 2.5v11l9-5.5z':'M3.5 2.5h3v11h-3zM9.5 2.5h3v11h-3z')+'"/></svg>'}
    b.addEventListener('click',function(){if(v.dataset.pa){delete v.dataset.pa;v.play()}else{v.dataset.pa=1;v.pause()}pinta()});pinta();t.appendChild(b)})}

/* ---------- subtítulos de los vídeos: una sola vez y en el idioma de la página ---------- */
/* los pinta la página sobre el vídeo (dentro de .sv); a pantalla completa, donde la página no llega, los pone el propio reproductor */
var LX=W.LX=W.LX||{};
LX.subt=function(v){var c=v.parentNode,p=D.createElement('p'),k=null,q=null,w=[],si=true,na=false,id=0,tm=0;
  p.className='su';p.hidden=true;p.setAttribute('aria-hidden','true');c.appendChild(p);
  function modo(){if(k)k.mode=na?(si?'showing':'disabled'):'hidden'}
  function pon(){var a=k&&!na&&si&&k.activeCues&&k.activeCues[0]||null,t=v.currentTime;
    if(a!==q){q=a;w=[];p.hidden=!a;p.textContent='';
      if(a){p.classList.toggle('al',typeof a.line==='number'&&!a.snapToLines&&a.line<85);
        a.text.split(/<(?=\d\d:)/).forEach(function(x){var m=x.match(/^(\d\d):(\d\d):([\d.]+)>/),s=D.createElement('span');s.textContent=m?x.slice(m[0].length):x;p.appendChild(s);w.push([m?m[1]*3600+m[2]*60+ +m[3]:0,s])})}}
    if(q)w.forEach(function(x){x[1].classList.toggle('no',!quieto&&x[0]>t+.03)})}
  function gira(){pon();id=v.paused||v.ended?0:requestAnimationFrame(gira)}
  /* con los mandos del vídeo a la vista, el subtítulo sube para no quedar debajo */
  function mandos(){c.classList.add('ct');clearTimeout(tm);tm=setTimeout(function(){if(!v.paused)c.classList.remove('ct')},3200)}
  ['pointermove','pointerdown','keydown','focusin'].forEach(function(e){c.addEventListener(e,mandos,{passive:true})});
  v.addEventListener('pause',mandos);v.addEventListener('play',function(){mandos();if(!id)gira()});
  ['seeked','timeupdate','loadeddata'].forEach(function(e){v.addEventListener(e,pon)});
  /* quien los quite o los ponga desde el menú del reproductor manda; y nunca salen dos a la vez */
  v.textTracks.addEventListener('change',function(){if(!k||na)return;if(k.mode==='showing'){si=true;modo()}else if(k.mode==='disabled')si=false;pon()});
  function llena(x){if(x===na)return;na=x;modo();pon()}
  ['fullscreenchange','webkitfullscreenchange'].forEach(function(e){D.addEventListener(e,function(){llena((D.fullscreenElement||D.webkitFullscreenElement)===v)})});
  v.addEventListener('webkitbeginfullscreen',function(){llena(true)});v.addEventListener('webkitendfullscreen',function(){llena(false)});
  /* pone la pista del idioma de la página: x = {l: idioma, n: nombre, s: archivo, c: el vídeo habla ese idioma} */
  return function(x){$$('track',v).forEach(function(t){v.removeChild(t)});k=q=null;w=[];p.hidden=true;si=true;if(!x)return;
    var t=D.createElement('track');t.kind=x.c?'captions':'subtitles';t.srclang=x.l;t.label=x.n;t.src=x.s;v.appendChild(t);k=t.track;modo();
    k.addEventListener('cuechange',pon);t.addEventListener('load',pon)}};
$$('.sv video[data-sub]').forEach(function(v){var x=v.dataset.sub.split('|');LX.subt(v)({l:x[0],n:x[1],s:x[2],c:x[3]==='1'})});

/* ---------- comparador antes / después ---------- */
/* se arrastra desde cualquier punto; con el dedo, solo si el gesto va de lado. La primera vez que se ve, la línea baja sola hasta la mitad */
$$('.cmp').forEach(function(c){var i=$('input',c),id=0,x0=null,mv=0,tm=0;
  function u(x){c.style.setProperty('--c',x+'%');c.classList.toggle('x0',x<18);c.classList.toggle('x1',x>82)}
  function para(){clearTimeout(tm);cancelAnimationFrame(id)}
  function fin(){track('comparador',{valor:Math.round(i.value)})}
  function a(e){var r=c.getBoundingClientRect(),x=Math.max(0,Math.min(100,(e.clientX-r.left)/r.width*100));i.value=x;u(x)}
  i.addEventListener('input',function(){para();u(+i.value)});i.addEventListener('change',fin);
  c.addEventListener('pointerdown',function(e){if(e.button)return;para();x0=e.clientX;mv=e.pointerType!=='touch';if(mv){c.setPointerCapture(e.pointerId);a(e)}});
  c.addEventListener('pointermove',function(e){if(x0===null)return;if(!mv&&Math.abs(e.clientX-x0)<5)return;mv=1;a(e)});
  c.addEventListener('pointerup',function(e){if(x0===null)return;a(e);x0=null;fin()});
  c.addEventListener('pointercancel',function(){x0=null});
  if(quieto||!W.IntersectionObserver)return u(+i.value);
  u(100);new IntersectionObserver(function(es,o){if(!es[0].isIntersecting)return;o.disconnect();if(x0!==null)return;
    tm=setTimeout(function(){var t0=0;id=requestAnimationFrame(function f(t){t0=t0||t;var p=Math.min(1,(t-t0)/1600),q=p<.5?4*p*p*p:1-Math.pow(2-2*p,3)/2;u(100-50*q);if(p<1)id=requestAnimationFrame(f)})},450)},{threshold:.5}).observe(c)});

/* ---------- mensajes: WhatsApp, email o CRM ---------- */
LX.tel='34711297128';LX.mail='info@luxera-digital.es';LX.T=T;LX.track=track;
LX.wa=function(t){return 'https://wa.me/'+LX.tel+'?text='+encodeURIComponent(t)};
LX.correo=function(a,t){return 'mailto:'+LX.mail+'?subject='+encodeURIComponent(a)+'&body='+encodeURIComponent(t)};
LX.esMail=function(m){return /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(m)};
/* Los datos SOLO van al CRM si en config.js pone enviarACRM: true. Si no, el mensaje lo envía la propia persona. */
LX.crm=function(){return C.enviarACRM===true&&!!C.hubspotPortalId&&!!C.hubspotFormGuid};
LX.aCRM=function(campos){return fetch('https://api.hsforms.com/submissions/v3/integration/submit/'+C.hubspotPortalId+'/'+C.hubspotFormGuid,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:campos,context:{pageUri:location.href.split('?')[0],pageName:D.title}})}).then(function(r){if(!r.ok)throw new Error('crm '+r.status);return r})};
$$('form[data-msg]').forEach(function(f){
  var out=$('.av',f),canal='wa';
  $$('button[name=canal]',f).forEach(function(b){b.addEventListener('click',function(){canal=b.value})});
  f.addEventListener('submit',function(e){e.preventDefault();
    var malo=$$('input,select,textarea',f).filter(function(x){return !x.checkValidity()})[0];
    $$('[aria-invalid]',f).forEach(function(x){x.removeAttribute('aria-invalid')});
    if(malo){malo.setAttribute('aria-invalid','true');out.textContent=T.mal;malo.focus();return}
    var li=[],campos=[];$$('input[data-l],select[data-l],textarea[data-l]',f).forEach(function(x){var v=x.type==='checkbox'||x.type==='radio'?(x.checked?x.value:''):x.value.trim();if(!v)return;li.push(x.dataset.l+': '+v);if(x.name==='firstname'||x.name==='email'||x.name==='phone')campos.push({name:x.name,value:v})});
    var txt=f.dataset.msg+'\n'+li.join('\n'),tipo=f.dataset.tipo||'contacto';
    track(tipo==='newsletter'?'sign_up':'generate_lead',{method:tipo});
    if(LX.crm()){var b=$$('button',f);b.forEach(function(x){x.disabled=true});
      LX.aCRM(campos.concat([{name:'message',value:txt}])).then(function(){out.textContent=f.dataset.ok||T.ok;f.reset()},function(){out.textContent=T.ko}).then(function(){b.forEach(function(x){x.disabled=false})});return}
    if(canal==='mail')location.href=LX.correo(f.dataset.asunto||f.dataset.msg,txt);else W.open(LX.wa(txt),'_blank','noopener');
    out.textContent=T.abre})});

/* ---------- selector: sector + lo que te pasa ---------- */
var sel=$('.sel'),dat=$('#d-sel');
if(sel&&dat){var J=JSON.parse(dat.textContent),cs=$('[data-pasa]',sel),R=$('.sel-r',sel),s=0,d=0;
  function pinta(){var S=J.s[s],P=S.d[d],mu=$('.sel-m',R),im=$('img',mu),so=$('source',mu),n='/assets/v3/mun/'+S.i;if(im.getAttribute('src')!==n+'.webp'){mu.classList.add('cam');setTimeout(function(){im.onload=function(){mu.classList.remove('cam')};so.srcset=n+'-360.avif 360w, '+n+'-640.avif 640w';im.src=n+'.webp'},260)}
    $('h3',R).textContent=P.h;$('[data-x]',R).textContent=P.x;var ul=$('ul',R);ul.textContent='';P.v.forEach(function(k){var l=D.createElement('li'),a=D.createElement('a');a.className='chip';a.href=J.v[k][1];a.textContent=J.v[k][0];l.appendChild(a);ul.appendChild(l)});
    $('[data-ir]',R).href=J.a+'?s='+S.k+'&d='+d;$('[data-wa]',R).href=LX.wa(J.w.replace('{s}',S.n).replace('{d}',P.q))}
  function lista(){cs.textContent='';J.s[s].d.forEach(function(P,i){var l=D.createElement('label');l.className='op';l.innerHTML='<input type="radio" name="pasa"><span></span>';l.firstChild.value=i;l.firstChild.checked=i===d;l.lastChild.textContent=P.q;cs.appendChild(l)})}
  sel.addEventListener('change',function(e){var x=e.target;if(x.name==='sector'){s=+x.value;d=0;lista()}else if(x.name==='pasa')d=+x.value;pinta();track('selector',{sector:J.s[s].k,problema:d})})}

/* ---------- orientador: se descarga solo si alguien lo abre ---------- */
var abre=$$('[data-ori]'),cargando;
abre.forEach(function(b){b.addEventListener('click',function(){
  if(W.LXOri){W.LXOri(b);return}if(cargando)return;cargando=true;b.setAttribute('aria-busy','true');
  script('/js/datos/'+(T?L:'en')+'.js',function(){script('/js/orientador.js',function(){b.removeAttribute('aria-busy');cargando=false;W.LXOri(b)})})})});
})();
