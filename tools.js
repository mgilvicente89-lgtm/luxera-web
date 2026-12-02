/* LuXera Digital · Herramientas: calculadora de ahorro IA, clientes perdidos y configurador */
(function(){var C=window.LUXERA_CONFIG||{},L=document.documentElement.lang||'es';
var nf=new Intl.NumberFormat(L,{maximumFractionDigits:0}),ef=new Intl.NumberFormat(L,{style:'currency',currency:'EUR',maximumFractionDigits:0});
function hs(fields,msg){return (C.hubspotPortalId&&C.hubspotFormGuid)?fetch('https://api.hsforms.com/submissions/v3/integration/submit/'+C.hubspotPortalId+'/'+C.hubspotFormGuid,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:fields.concat([{name:'message',value:msg}]),context:{pageUri:location.href,pageName:document.title}})}).catch(function(){}):Promise.resolve()}
function track(n){try{if(window.fbq)fbq('track','Lead',{content_name:n});if(window.gtag)gtag('event','generate_lead',{method:n})}catch(x){}}
function sliders(w,fn){var ins=[].slice.call(w.querySelectorAll('input[type=range]'));function v(k){return +w.querySelector('[data-k="'+k+'"]').value}
 function up(){ins.forEach(function(i){var o=w.querySelector('[data-v="'+i.dataset.k+'"]');if(o)o.textContent=nf.format(+i.value)});fn(v)}ins.forEach(function(i){i.addEventListener('input',up)});up()}
function out(w,k,t){var o=w.querySelector('[data-o="'+k+'"]');if(o)o.textContent=t}
var R={};
var c=document.getElementById('lxCalc');if(c)sliders(c,function(v){var h=v('q')*30*v('m')/60*v('p')/100;R={h:h,e:h*v('c'),y:h*v('c')*12,q:v('q'),m:v('m'),c:v('c'),p:v('p')};
 out(c,'h',nf.format(h)+' '+c.dataset.hrs);out(c,'e',ef.format(R.e));out(c,'y',ef.format(R.y));out(c,'d',nf.format(h/8)+' '+c.dataset.days)});
var lo=document.getElementById('lxLost');if(lo)sliders(lo,function(v){var p=v('q')*v('o')/100*v('l')/100,cl=p*v('c')/10,m=cl*v('v');out(lo,'p',nf.format(p));out(lo,'c',nf.format(cl));out(lo,'m',ef.format(m));out(lo,'y',ef.format(m*12))});
var f=document.getElementById('lxCalcLead'),o2=document.getElementById('lxCalcOut');
if(f)f.addEventListener('submit',function(e){e.preventDefault();var n=f.firstname.value.trim(),m=f.email.value.trim();
 if(!n||!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(m)||!f.consent.checked){o2.textContent=f.dataset.err;o2.className='lx-err';return}
 f.querySelector('button').disabled=true;track('calculadora_ia');
 hs([{name:'firstname',value:n},{name:'email',value:m}],'Calculadora IA ['+L+']: '+R.q+' consultas/día, '+R.m+' min, '+R.c+' €/h, '+R.p+'% → '+Math.round(R.h)+' h/mes, '+Math.round(R.e)+' €/mes').then(function(){f.hidden=true;o2.className='lx-ok';o2.textContent=f.dataset.ok})});
var cf=document.getElementById('lxCfg');if(cf){var D=JSON.parse(cf.dataset.map||'{}');cf.addEventListener('submit',function(e){e.preventDefault();
 var sec=(cf.querySelector('input[name=s]:checked')||{}).value,g=[].map.call(cf.querySelectorAll('input[name=g]:checked'),function(x){return x.value}),hv=[].map.call(cf.querySelectorAll('input[name=h]:checked'),function(x){return x.value}),lg=[].map.call(cf.querySelectorAll('input[name=l]:checked'),function(x){return x.value});
 var rec=[];function add(k){if(rec.indexOf(k)<0)rec.push(k)}
 if(hv.indexOf('0')<0||g.indexOf('1')>=0)add('web');if(g.indexOf('2')>=0||hv.indexOf('2')<0)add('seo');if(g.indexOf('0')>=0){add('ads');add('asis')}if(g.indexOf('1')>=0)add('redes');if(g.indexOf('3')>=0)add('shop');if(g.indexOf('4')>=0)add('asis');if(g.indexOf('5')>=0)add('form');if(lg.length>1)add('web');if(!rec.length){add('web');add('seo')}
 var box=document.getElementById('lxCfgOut');box.innerHTML='';var h=document.createElement('h2');h.className='h2s';h.textContent=cf.dataset.planh;box.appendChild(h);var p=document.createElement('p');p.textContent=cf.dataset.planp;box.appendChild(p);
 var ul=document.createElement('div');ul.className='rel';rec.forEach(function(k){var a=document.createElement('a');a.href=D[k].u;var b=document.createElement('b');b.textContent=D[k].n;var s=document.createElement('span');s.textContent=D[k].r;a.appendChild(b);a.appendChild(s);ul.appendChild(a)});box.appendChild(ul);
 var w=document.createElement('a');w.className='btn p';w.style.marginTop='24px';w.textContent=cf.dataset.send;w.href='https://wa.me/34711297128?text='+encodeURIComponent(cf.dataset.wa+' '+rec.map(function(k){return D[k].n}).join(', '));w.rel='noopener';box.appendChild(w);
 box.hidden=false;box.scrollIntoView({behavior:'smooth',block:'start'});track('configurador')})}
})();
