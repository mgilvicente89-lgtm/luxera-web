/* Efectos: aparición al hacer scroll, imagen flotante al pasar por encima, contadores */
(function(){
var rm=matchMedia('(prefers-reduced-motion:reduce)').matches,R=document.documentElement;
/* 1. aparición */
if(!rm&&'IntersectionObserver' in window){R.classList.add('fx-on');
 var sel='.lx-card,.card,.rel a,.lx-rv-c,.rl,.ed-rows li,.lx-sv-list li,.lx-chat,.lx-vd,.sv-card,.lx-stat,.chk li,.lx-flow li,.h2s,.lx-chips li,.lx-who-g img,.hs-f,.lx-rv-score';
 var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('fx-in');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px'});
 function scan(){[].forEach.call(document.querySelectorAll(sel),function(el){if(el.dataset.fx)return;el.dataset.fx=1;var sib=el.parentElement?[].indexOf.call(el.parentElement.children,el):0;el.style.setProperty('--fxd',Math.min(sib,8)*70+'ms');el.classList.add('fx');io.observe(el)})}
 scan();setTimeout(scan,1500);}
/* 2. imagen flotante */
if(matchMedia('(hover:hover) and (pointer:fine)').matches){
 var box=document.createElement('div');box.className='fx-peek';box.innerHTML='<img alt=""/>';document.body.appendChild(box);var im=box.firstChild,x=0,y=0,tx=0,ty=0,on=0;
 document.addEventListener('mouseover',function(e){var a=e.target.closest&&e.target.closest('a[data-img]');if(a){if(im.getAttribute('src')!==a.dataset.img)im.src=a.dataset.img;box.classList.add('on');on=1}else if(on){box.classList.remove('on');on=0}});
 document.addEventListener('mousemove',function(e){tx=e.clientX;ty=e.clientY});
 (function loop(){x+=(tx-x)*.18;y+=(ty-y)*.18;box.style.transform='translate('+(x+28)+'px,'+(y-110)+'px) rotate('+((tx-x)*.04)+'deg)';requestAnimationFrame(loop)})();}
/* 3. contadores */
var cs=document.querySelectorAll('[data-count]');if(cs.length&&'IntersectionObserver' in window){var co=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;co.unobserve(en.target);var el=en.target,to=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,t0=null,sep=el.dataset.sep||'.';if(rm){return}function st(t){t0=t0||t;var p=Math.min(1,(t-t0)/1400),v=to*(1-Math.pow(1-p,3));el.textContent=v.toFixed(dec).replace('.',sep);if(p<1)requestAnimationFrame(st)}requestAnimationFrame(st)})},{threshold:.4});[].forEach.call(cs,function(c){co.observe(c)})}
})();
