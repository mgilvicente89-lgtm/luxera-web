/* LuXera Digital · Newsletter (pie de página). Crea o actualiza el contacto en HubSpot con el mensaje "Newsletter". */
(function(){function init(){var C=window.LUXERA_CONFIG||{};[].forEach.call(document.querySelectorAll('.lx-nl-f'),function(f){f.addEventListener('submit',function(e){e.preventDefault();var o=f.querySelector('.lx-nl-out'),m=f.email.value.trim();
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(m)||!f.consent.checked){o.textContent=f.dataset.err;return}
 f.querySelector('button').disabled=true;try{if(window.fbq)fbq('track','Subscribe');if(window.gtag)gtag('event','sign_up',{method:'newsletter'})}catch(x){}
 var p=(C.hubspotPortalId&&C.hubspotFormGuid)?fetch('https://api.hsforms.com/submissions/v3/integration/submit/'+C.hubspotPortalId+'/'+C.hubspotFormGuid,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'email',value:m},{name:'message',value:'Newsletter ['+(document.documentElement.lang||'es')+']'}],context:{pageUri:location.href,pageName:document.title}})}).catch(function(){}):Promise.resolve();
 p.then(function(){o.textContent=f.dataset.ok;f.email.value=''})})})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init()})();
