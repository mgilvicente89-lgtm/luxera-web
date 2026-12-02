/* LuXera: asistente de voz, barra móvil y portada por sector */
(function(){
var L=(function(x){return 'es en de nl fr'.indexOf(x)>-1?x:'en'})((document.documentElement.lang||'es').slice(0,2)),C=window.LUXERA_CONFIG||{};
var T={es:['Habla con nuestra IA','Llamar','Analizar mi web','/analizar/','Hola, me gustaría información'],
en:['Talk to our AI','Call','Analyse my site','/en/analyze/','Hi, I would like some information'],
de:['Mit unserer KI sprechen','Anrufen','Website analysieren','/de/analysieren/','Hallo, ich hätte gerne Informationen'],
nl:['Praat met onze AI','Bellen','Analyseer mijn site','/nl/analyseren/','Hallo, ik wil graag informatie'],
fr:['Parlez à notre IA','Appeler','Analyser mon site','/fr/analyser/','Bonjour, je souhaite des informations']}[L]||null;
if(!T)return;
/* 1. Asistente de voz (se carga solo al pulsar) */
var id=C.elevenAgentId||'agent_4801m8gdbx0tfm6s8n4c71sp592n';
if(id&&!/demo-asistente|demo-ai|ki-demo|ai-demo|demo-ia/.test(location.pathname)){
 var b=document.createElement('button');b.type='button';b.className='lx-voice';b.setAttribute('aria-label',T[0]);
 b.innerHTML='<span class="lx-voice-dot" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="lx-voice-t">'+T[0]+'</span>';
 b.addEventListener('click',function(){
  if(b.dataset.on)return;b.dataset.on=1;b.classList.add('on');
  var w=document.createElement('elevenlabs-convai');w.setAttribute('agent-id',id);w.setAttribute('variant','expanded');document.body.appendChild(w);
  var fb=function(){b.classList.remove('on');delete b.dataset.on;window.open('https://elevenlabs.io/app/talk-to?agent_id='+id,'_blank','noopener')};
  var ready=function(){var n=0,t=setInterval(function(){n++;var r=w.shadowRoot,x=r&&r.querySelector('button');if(x){clearInterval(t);b.style.display='none';x.click()}else if(n>40){clearInterval(t);w.remove();fb()}},150)};
  var inFrame=false;try{inFrame=window.top!==window.self}catch(e){inFrame=true}
  if(inFrame){w.remove();fb();return}
  if(window.customElements&&customElements.get('elevenlabs-convai')){ready();return}
  var s=document.createElement('script');s.src='https://unpkg.com/@elevenlabs/convai-widget-embed';s.async=true;s.type='text/javascript';
  var to=setTimeout(function(){if(!(window.customElements&&customElements.get('elevenlabs-convai'))){w.remove();fb()}},7000);
  s.onerror=function(){clearTimeout(to);w.remove();fb()};
  s.onload=function(){(window.customElements?customElements.whenDefined('elevenlabs-convai'):Promise.resolve()).then(function(){clearTimeout(to);ready()})};
  document.body.appendChild(s);
 });
 document.body.appendChild(b);
}
/* 2. Barra fija en móvil */
var bar=document.createElement('div');bar.setAttribute('role','navigation');bar.className='lx-mbar';bar.setAttribute('aria-label','Contacto rápido');
bar.innerHTML='<a href="https://wa.me/34711297128?text='+encodeURIComponent(T[4])+'" rel="noopener">WhatsApp</a><a href="tel:+34711297128">'+T[1]+'</a><a class="p" href="'+T[3]+'">'+T[2]+'</a>';
document.body.appendChild(bar);document.documentElement.classList.add('has-mbar');
/* 3. Portada según el sector del visitante */
var q=new URLSearchParams(location.search),S=window.LX_SECTORS||{};
var k=q.get('s')||q.get('sector')||'';
if(!k){var u=(q.get('utm_campaign')||'')+' '+(q.get('utm_content')||'');for(var x in S){if(u.toLowerCase().indexOf(x)>=0){k=x;break}}}
try{localStorage.removeItem('lxSec')}catch(e){}

var hero=document.querySelector('body.lx-home #top .hero-txt');
if(hero&&k&&S[k]&&S[k][L]){var d=S[k][L],h=hero.querySelector('h1'),p=hero.querySelector('.sub'),c=hero.querySelector('.ctas');
 if(h)h.innerHTML='<span class="rv">'+d[0]+'</span> <span class="rv">'+d[1]+'</span>';
 if(p)p.textContent=d[2];
 if(c&&!c.querySelector('.lx-seclink')){var a=document.createElement('a');a.className='lnk lx-seclink';a.href=d[4];a.textContent=d[3]+' →';c.appendChild(a)}
 document.documentElement.setAttribute('data-sector',k);}
})();

/* estela de estrellas al mover el ratón (solo ordenador) */
(function(){
if(!matchMedia('(pointer:fine)').matches||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var c=document.createElement('canvas');c.setAttribute('aria-hidden','true');
c.style.cssText='position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:9998';
document.body.appendChild(c);var x=c.getContext('2d'),P=[],W,H,d=Math.min(devicePixelRatio||1,2),run=0,lx=-1,ly=-1;
function sz(){W=c.width=innerWidth*d;H=c.height=innerHeight*d}sz();addEventListener('resize',sz);
var COL=['255,248,235','240,200,150','255,215,160','214,160,110'];
function add(px,py,n){for(var i=0;i<n;i++){var a=Math.random()*6.283,v=Math.random()*.6+.1;
P.push({x:px*d,y:py*d,vx:Math.cos(a)*v*d,vy:Math.sin(a)*v*d-.15*d,r:(Math.random()*2.2+1)*d,l:1,dl:Math.random()*.01+.008,c:COL[Math.random()*4|0],s:Math.random()<.22})}
if(P.length>220)P.splice(0,P.length-220);if(!run){run=1;requestAnimationFrame(f)}}
addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;var dx=e.clientX-lx,dy=e.clientY-ly;
if(lx<0||dx*dx+dy*dy>36){add(e.clientX,e.clientY,3);lx=e.clientX;ly=e.clientY}},{passive:true});
addEventListener('click',function(e){add(e.clientX,e.clientY,14)},{passive:true});
function star(p,a){var r=p.r*2.6;x.strokeStyle='rgba('+p.c+','+a+')';x.lineWidth=.8*d;x.beginPath();
x.moveTo(p.x-r,p.y);x.lineTo(p.x+r,p.y);x.moveTo(p.x,p.y-r);x.lineTo(p.x,p.y+r);x.stroke()}
function f(){x.clearRect(0,0,W,H);x.globalCompositeOperation='source-over';x.shadowBlur=0;
for(var i=P.length-1;i>=0;i--){var p=P[i];p.x+=p.vx;p.y+=p.vy;p.vx*=.97;p.vy*=.97;p.l-=p.dl;
if(p.l<=0){P.splice(i,1);continue}var a=p.l*(.55+.45*Math.sin(p.l*20));
var g=x.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r*4);g.addColorStop(0,'rgba(255,255,255,'+a+')');g.addColorStop(.25,'rgba('+p.c+','+a+')');g.addColorStop(1,'rgba('+p.c+',0)');
x.fillStyle=g;x.beginPath();x.arc(p.x,p.y,p.r*4,0,6.283);x.fill();if(p.s)star(p,a*.8)}
x.globalCompositeOperation='source-over';if(P.length)requestAnimationFrame(f);else{run=0;x.clearRect(0,0,W,H)}}
})();

/* iconos finos en vez de fotos en el listado de servicios */
(function(){
var P={web:'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
redes:'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/>',
ads:'<path d="M3 11v2a1 1 0 0 0 1 1h3l6 4V6L7 10H4a1 1 0 0 0-1 1z"/><path d="M17 9a4 4 0 0 1 0 6M19.5 6.5a8 8 0 0 1 0 11"/>',
seo:'<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.3-4.3"/><path d="M11 8v3l2 1.5"/>',
asis:'<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h.01M12 10h.01M16 10h.01"/>',
voz:'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
apps:'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><path d="M17.5 14v7M14 17.5h7"/>',
dev:'<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
shop:'<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
video:'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3z"/>',
form:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5M22 9v5"/>',
mant:'<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>'};
function go(){document.querySelectorAll('a.lx-card-img img').forEach(function(im){var m=(im.getAttribute('src')||'').match(/svc-([a-z]+)/);if(!m||!P[m[1]])return;
var s=document.createElement('span');s.className='lx-ic';s.setAttribute('aria-hidden','true');
s.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">'+P[m[1]]+'</svg>';im.replaceWith(s)})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();

/* analizador: anillos y números que se animan al aparecer el resultado */
(function(){var o=document.getElementById('auOut');if(!o||!window.MutationObserver)return;
var rm=matchMedia('(prefers-reduced-motion:reduce)').matches,busy=0;
function anim(){if(rm||busy)return;busy=1;
o.querySelectorAll('.au-ring .fg,.au-mr .fg').forEach(function(c){if(c.dataset.an)return;c.dataset.an=1;var t=c.getAttribute('stroke-dashoffset'),f=c.getAttribute('stroke-dasharray');c.style.transition='none';c.style.strokeDashoffset=f;c.getBoundingClientRect();requestAnimationFrame(function(){c.style.transition='';c.style.strokeDashoffset=t})});
o.querySelectorAll('.au-sc b,.au-tile b').forEach(function(b){if(b.dataset.an)return;b.dataset.an=1;var n=parseInt(b.textContent,10);if(isNaN(n))return;var s=performance.now();
(function st(now){var p=Math.min(1,(now-s)/1300),e=1-Math.pow(1-p,3);b.textContent=Math.round(n*e);if(p<1)requestAnimationFrame(st)})(s)});
setTimeout(function(){busy=0},50)}
new MutationObserver(function(){setTimeout(anim,30)}).observe(o,{childList:true});})();
/* Analizador: antes de analizar, la persona deja sus datos (lead a HubSpot) */
(function(){var f=document.getElementById('auForm');if(!f)return;var C=window.LUXERA_CONFIG||{},lg=(function(x){return 'es en de nl fr'.indexOf(x)>-1?x:'en'})((document.documentElement.lang||'es').slice(0,2));
var T={es:['Antes de analizar tu web','Déjanos tus datos y te mostramos el diagnóstico al momento.','Nombre','Email','WhatsApp (opcional)','Acepto la <a href="/privacidad/">política de privacidad</a>','Ver mi diagnóstico','Escribe tu nombre y un email válido.','Acepta la política de privacidad para continuar.'],
en:['Before we analyse your website','Leave your details and we will show your diagnosis right away.','Name','Email','WhatsApp (optional)','I accept the <a href="/en/privacy/">privacy policy</a>','See my diagnosis','Please enter your name and a valid email.','Please accept the privacy policy to continue.'],
de:['Bevor wir Ihre Website analysieren','Hinterlassen Sie Ihre Daten und Sie sehen die Diagnose sofort.','Name','E-Mail','WhatsApp (optional)','Ich akzeptiere die <a href="/de/datenschutz/">Datenschutzerklärung</a>','Meine Diagnose ansehen','Bitte Namen und gültige E-Mail eingeben.','Bitte akzeptieren Sie die Datenschutzerklärung.'],
nl:['Voordat we je website analyseren','Laat je gegevens achter en je ziet de diagnose meteen.','Naam','E-mail','WhatsApp (optioneel)','Ik accepteer het <a href="/nl/privacy/">privacybeleid</a>','Bekijk mijn diagnose','Vul je naam en een geldig e-mailadres in.','Accepteer het privacybeleid om verder te gaan.'],
fr:['Avant d\'analyser votre site','Laissez vos coordonnées et voyez votre diagnostic tout de suite.','Nom','E-mail','WhatsApp (facultatif)','J\'accepte la <a href="/fr/confidentialite/">politique de confidentialité</a>','Voir mon diagnostic','Indiquez votre nom et un e-mail valide.','Acceptez la politique de confidentialité pour continuer.']}[lg]||null;
if(!T)T=['Antes de analizar tu web','Déjanos tus datos y te mostramos el diagnóstico al momento.','Nombre','Email','WhatsApp (opcional)','Acepto la <a href="/privacidad/">política de privacidad</a>','Ver mi diagnóstico','Escribe tu nombre y un email válido.','Acepta la política de privacidad para continuar.'];
function ok(){try{return sessionStorage.getItem('lxLead')==='1'}catch(e){return false}}
var g=null;
function gate(){if(g){g.hidden=false;g.querySelector('input').focus();return}
 g=document.createElement('form');g.className='lx-gate';g.noValidate=true;
 g.innerHTML='<p class="lx-gate-t">'+T[0]+'</p><p class="lx-gate-s">'+T[1]+'</p><div class="lx-gate-f"><input name="n" autocomplete="name" placeholder="'+T[2]+'"/><input name="e" type="email" autocomplete="email" placeholder="'+T[3]+'"/><input name="w" type="tel" autocomplete="tel" placeholder="'+T[4]+'"/></div><label class="lx-gate-c"><input type="checkbox" name="p"/> <span>'+T[5]+'</span></label><button class="lx-gate-b" type="submit">'+T[6]+'</button><p class="lx-gate-m" role="alert"></p>';
 f.parentNode.insertBefore(g,f.nextSibling);g.querySelector('input').focus();
 g.addEventListener('submit',function(ev){ev.preventDefault();var n=g.n.value.trim(),e=g.e.value.trim(),w=g.w.value.trim(),m=g.querySelector('.lx-gate-m');
  if(!n||!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e)){m.textContent=T[7];return}if(!g.p.checked){m.textContent=T[8];return}
  var url=(document.getElementById('auUrl')||{}).value||'',b=g.querySelector('.lx-gate-b');b.disabled=true;
  var done=function(){try{sessionStorage.setItem('lxLead','1');sessionStorage.setItem('lxLeadN',n);sessionStorage.setItem('lxLeadE',e)}catch(x){}g.hidden=true;b.disabled=false;var bt=f.querySelector('.btn');bt?bt.click():f.requestSubmit()};
  try{if(window.gtag)gtag('event','generate_lead',{form:'analizador'})}catch(x){}
  C=window.LUXERA_CONFIG||C;if(C.hubspotPortalId&&C.hubspotFormGuid){fetch('https://api.hsforms.com/submissions/v3/integration/submit/'+C.hubspotPortalId+'/'+C.hubspotFormGuid,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'firstname',value:n},{name:'email',value:e},{name:'message',value:'Analizador web ['+lg+']: '+url+(w?' · WhatsApp: '+w:'')}],context:{pageUri:location.href,pageName:document.title}})}).catch(function(){}).then(done)}else done()})}
function stop(ev){if(ok())return;var u=(document.getElementById('auUrl')||{}).value||'';if(!u.trim())return;ev.preventDefault();ev.stopImmediatePropagation();gate()}
window.addEventListener('submit',function(ev){if(ev.target&&ev.target.id==='auForm')stop(ev)},true);
window.addEventListener('click',function(ev){if(ev.target.closest&&ev.target.closest('#auForm .btn'))stop(ev)},true);
window.addEventListener('keydown',function(ev){if(ev.key==='Enter'&&ev.target.id==='auUrl')stop(ev)},true);
})();

/* WhatsApp del diagnóstico: el mensaje lleva los resultados que ha visto la persona */
window.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('#auOut a[href*="wa.me"]');if(!a)return;
 var o=document.getElementById('auOut'),t=function(el){return el?el.textContent.replace(/\s+/g,' ').trim():''},L=[];
 var base=decodeURIComponent((a.href.split('?text=')[1]||'').replace(/\+/g,' ')).split(' (')[0];L.push(base+':');
 var nm='',em='';try{nm=sessionStorage.getItem('lxLeadN')||'';em=sessionStorage.getItem('lxLeadE')||''}catch(x){}
 var url=t(document.getElementById('auUrl'))||(document.getElementById('auUrl')||{}).value||'';
 if(nm)L.push('👤 '+nm+(em?' · '+em:''));if(url)L.push('🌐 '+url);
 var sc=o.querySelector('.au-sc b');if(sc)L.push('⭐ '+t(sc)+'/100');
 var tl=o.querySelectorAll('.au-tiles .au-tile');if(tl.length){L.push('');[].forEach.call(tl,function(b){var n=t(b.querySelector('b')),l=t(b.querySelector('span')),q=t(b.querySelector('i'));if(n&&l)L.push('• '+l+': '+n+'/100'+(q?' ('+q+')':''))})}
 var pr=o.querySelectorAll('.au-3 ol li');if(pr.length){L.push('');var h=t(o.querySelector('.au-3 h3'));if(h)L.push(h+':');[].forEach.call(pr,function(li,i){var bb=li.querySelector('b'),k=t(bb);L.push((i+1)+'. '+(k?k+': '+t(li).slice(k.length).trim():t(li)))})}
 var num=(a.href.match(/wa\.me\/(\d+)/)||[])[1];if(!num)return;
 ev.preventDefault();ev.stopImmediatePropagation();window.open('https://wa.me/'+num+'?text='+encodeURIComponent(L.join('\n')),'_blank','noopener')},true);
