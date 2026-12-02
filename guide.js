(function(){var f=document.getElementById('lxGuide');if(!f)return;var C=window.LUXERA_CONFIG||{},out=document.getElementById('lxGuideOut');
f.addEventListener('submit',function(e){e.preventDefault();var n=f.firstname.value.trim(),m=f.email.value.trim();
 if(!n||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(m)||!f.consent.checked){out.textContent=f.dataset.err;out.className='lx-err';return}
 f.querySelector('button').disabled=true;
 try{if(window.fbq)fbq('track','Lead',{content_name:'guia_chatgpt'});if(window.gtag)gtag('event','generate_lead',{method:'guia_chatgpt'})}catch(x){}
 var p=(C.hubspotPortalId&&C.hubspotFormGuid)?fetch('https://api.hsforms.com/submissions/v3/integration/submit/'+C.hubspotPortalId+'/'+C.hubspotFormGuid,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'firstname',value:n},{name:'email',value:m},{name:'message',value:f.dataset.msg}],context:{pageUri:location.href,pageName:document.title}})}).catch(function(){}):Promise.resolve();
 p.then(function(){f.hidden=true;out.className='lx-ok';out.innerHTML='<p></p><a class="btn p" download></a>';out.querySelector('p').textContent=f.dataset.ok;var a=out.querySelector('a');a.href=f.dataset.pdf;a.textContent=f.dataset.dl})})})();
