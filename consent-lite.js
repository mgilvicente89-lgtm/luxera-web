/* LuXera Digital · Consentimiento de cookies para páginas interiores.
   Carga Google Analytics 4, Microsoft Clarity y el píxel de Meta SOLO si la persona acepta. */
(function(){var K='luxera-consent',C=window.LUXERA_CONFIG||{},L=(function(x){return 'es en de nl fr'.indexOf(x)>-1?x:'en'})((document.documentElement.lang||'es').slice(0,2));
var T={es:['Usamos cookies de analítica y marketing para mejorar la web y medir nuestros anuncios, solo si las aceptas.','Aceptar','Rechazar','Política de cookies'],
en:['We use analytics and marketing cookies to improve the website and measure our ads, only if you accept them.','Accept','Reject','Cookie policy'],
de:['Wir verwenden Analyse- und Marketing-Cookies, um die Website zu verbessern und unsere Anzeigen zu messen – nur mit Ihrer Zustimmung.','Akzeptieren','Ablehnen','Cookie-Richtlinie'],
nl:['We gebruiken analytische en marketingcookies om de website te verbeteren en onze advertenties te meten, alleen als je ze accepteert.','Accepteren','Weigeren','Cookiebeleid'],
fr:['Nous utilisons des cookies d’analyse et de marketing pour améliorer le site et mesurer nos publicités, uniquement si vous les acceptez.','Accepter','Refuser','Politique de cookies']}[L]||null;
function get(){try{return JSON.parse(localStorage.getItem(K)||'null')}catch(e){return null}}
function set(v){try{localStorage.setItem(K,JSON.stringify(v))}catch(e){}}
function js(src){var s=document.createElement('script');s.async=true;s.src=src;document.head.appendChild(s);return s}
function load(c){
 if(c.a&&C.ga4){js('https://www.googletagmanager.com/gtag/js?id='+C.ga4);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',C.ga4,{anonymize_ip:true})}
 if(c.a&&C.clarity){(function(c2,l,a,r,i){c2[a]=c2[a]||function(){(c2[a].q=c2[a].q||[]).push(arguments)};var t=l.createElement(r);t.async=1;t.src='https://www.clarity.ms/tag/'+i;var y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y)})(window,document,'clarity','script',C.clarity)}
 if(c.m&&C.metaPixel){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init',C.metaPixel);fbq('track','PageView')}}
function banner(){if(!T)return;var d=document.createElement('div');d.className='lx-ck';d.setAttribute('role','dialog');d.setAttribute('aria-label','Cookies');
 d.innerHTML='<p>'+T[0]+' <a href="/cookies/">'+T[3]+'</a></p><div class="r"><button class="y" type="button">'+T[1]+'</button><button type="button">'+T[2]+'</button></div>';
 var b=d.querySelectorAll('button');b[0].onclick=function(){var v={v:1,a:1,m:1};set(v);d.remove();load(v)};b[1].onclick=function(){set({v:1,a:0,m:0});d.remove()};document.body.appendChild(d)}
function init(){var c=get();if(c&&c.v===1)load(c);else banner();
 document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-ck-open]');if(a){e.preventDefault();try{localStorage.removeItem(K)}catch(x){}if(!document.querySelector('.lx-ck'))banner()}})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();
