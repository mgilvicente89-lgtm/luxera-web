/* LuXera Digital · Demo del asistente de IA (ElevenLabs). Se carga solo al pulsar el botón.
   Si no puede cargarse en la página (vista previa, bloqueo), lo abre en una pestaña nueva. */
(function(){var b=document.getElementById('lxDemoBtn');if(!b)return;var C=window.LUXERA_CONFIG||{};
var L=(document.documentElement.lang||'es').slice(0,2);
var TX={es:['El asistente se ha abierto en una pestaña nueva.','Abrir otra vez'],en:['The assistant has opened in a new tab.','Open again'],de:['Der Assistent wurde in einem neuen Tab geöffnet.','Erneut öffnen'],nl:['De assistent is in een nieuw tabblad geopend.','Opnieuw openen'],fr:["L'assistant s'est ouvert dans un nouvel onglet.",'Ouvrir à nouveau']}[L]||['El asistente se ha abierto en una pestaña nueva.','Abrir otra vez'];
b.addEventListener('click',function(){var id=C.elevenAgentId||'agent_4801m8gdbx0tfm6s8n4c71sp592n';var box=document.getElementById('lxDemoBox');
 var url='https://elevenlabs.io/app/talk-to?agent_id='+id;
 function fb(){window.open(url,'_blank','noopener');box.innerHTML='<div class="lx-demo-fb"><span class="lx-demo-ic" aria-hidden="true"></span><p>'+TX[0]+'</p><a class="btn" href="'+url+'" target="_blank" rel="noopener">'+TX[1]+'</a></div>'}
 try{if(window.fbq)fbq('track','ViewContent',{content_name:'demo_asistente'});if(window.gtag)gtag('event','demo_open')}catch(x){}
 var inFrame=false;try{inFrame=window.top!==window.self}catch(e){inFrame=true}
 if(inFrame){fb();return}
 var keep=box.innerHTML;b.disabled=true;
 var w=document.createElement('elevenlabs-convai');w.setAttribute('agent-id',id);w.setAttribute('variant','expanded');document.body.appendChild(w);
 var done=false,ok=function(){if(done)return;var n=0,t=setInterval(function(){n++;var r=w.shadowRoot,x=r&&r.querySelector('button');if(x){clearInterval(t);done=true;x.click();var no=document.getElementById('lxDemoNote');if(no)no.hidden=false;b.disabled=false}else if(n>40){clearInterval(t);w.remove();fb()}},150)};
 if(window.customElements&&customElements.get('elevenlabs-convai')){ok();return}
 var s=document.createElement('script');s.src='https://unpkg.com/@elevenlabs/convai-widget-embed';s.async=true;s.type='text/javascript';
 var to=setTimeout(function(){if(!(window.customElements&&customElements.get('elevenlabs-convai'))){w.remove();fb()}},7000);
 s.onerror=function(){clearTimeout(to);w.remove();fb()};
 s.onload=function(){customElements.whenDefined('elevenlabs-convai').then(function(){clearTimeout(to);ok()})};
 document.body.appendChild(s)})})();
