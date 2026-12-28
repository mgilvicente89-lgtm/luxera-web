/* LuXera Digital · Escenas en órbita de la portada
   .ob[data-modo=orbita]  los doce servicios giran alrededor de la X mientras bajas
   .ob[data-modo=viaje]   atraviesas los mundos de los siete sectores, uno detrás de otro
   Se maneja con el scroll, con las flechas, con el tabulador o arrastrando. Sin JavaScript, o con "reducir movimiento",
   queda una cuadrícula normal con los mismos enlaces. */
(function(){
'use strict';
var D=document,W=window,M=Math,TAU=M.PI*2;
var quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
function entre(x,a,b){return x<a?a:x>b?b:x}
function suave(t){t=entre(t,0,1);return t*t*(3-2*t)}
var escenas=quieto?[]:[].map.call(D.querySelectorAll('.ob'),function(S){
  var E=S.querySelector('.ob-e'),li=[].slice.call(S.querySelectorAll('.ob-l>li')),n=li.length,F=S.querySelector('.ob-f'),anillo=S.querySelector('.ob-r'),sol=S.querySelector('.ob-s'),viaje=S.dataset.modo==='viaje';
  var fa=F.querySelector('.ob-k'),fh=F.querySelector('h3'),fd=F.querySelector('.ob-d'),fb=F.querySelector('.b'),fn=F.querySelector('.ob-n'),fl=[].slice.call(F.querySelectorAll('[data-d]'));
  var o={ve:false,f:0,meta:0,/* cuánto le falta o le sobra a la escena para estar fija en pantalla */dy:0},w,h,vh,alto,mv,G,ry,cy,ya=-1,cam=0,arr=null,quita=0,orden='';
  S.classList.add('on');F.hidden=false;
  function mide(){w=E.clientWidth;h=E.clientHeight;vh=W.innerHeight;alto=S.offsetHeight-h;mv=w<900;ya=-1;
    G=viaje?mv?M.min(h*.33,w*.72):M.min(h*.64,w*.40):mv?M.min(h*.27,w*.50):M.min(h*.375,w*.25);ry=viaje?0:mv?h*.105:h*.205;cy=viaje?mv?h*.445:h*.5:mv?h*.385:h*.475;if(mv)encaja()}
  /* en el móvil caben justo entre el título y la ficha más alta: si la pantalla es baja, encogen para no pisar ningún texto */
  function encaja(){var e=E.getBoundingClientRect(),m=0,x=fh.textContent,y=fd.textContent;li.forEach(function(q){if(fa)fa.textContent=q.dataset.k||'';fh.textContent=q.querySelector('b').textContent;fd.textContent=q.querySelector('span').textContent;m=M.max(m,F.offsetHeight)});fh.textContent=x;fd.textContent=y;
    var ar=S.querySelector('.ob-h').getBoundingClientRect().bottom-e.top,ab=F.getBoundingClientRect().bottom-e.top-m,a1=viaje?.5:.28,a2=viaje?0:.62,k=entre((ab-ar)/((a1+.5)*G+(a2+1)*ry),.4,1);G*=k;ry*=k;cy=entre(cy,ar+a1*G+a2*ry,M.max(ar+a1*G+a2*ry,ab-ry-.5*G))}
  function avance(){var q=S.getBoundingClientRect(),x=entre(-q.top/alto,0,1)*n-.5;o.dy=q.top>0?q.top:M.min(0,q.bottom-h);x=entre(x,0,n-1);var i=M.floor(x),t=x-i;return entre(i+suave((t-.5)/.66+.5),0,n-1)}
  function ve(i,suaveMente){i=entre(i,0,n-1);var y=S.getBoundingClientRect().top+W.scrollY+alto*(i+.5)/n;W.scrollTo({top:y,behavior:suaveMente===false?'instant':'smooth'})}
  function ficha(i){if(i===ya)return;var pri=ya<0;ya=i;var x=li[i],a=x.querySelector('a'),pon=function(){if(fa)fa.textContent=x.dataset.k||'';fh.textContent=x.querySelector('b').textContent;fh.classList.toggle('pal',/[^\s-]{12,}/.test(fh.textContent));fd.textContent=x.querySelector('span').textContent;fb.href=a.href;fn.textContent=(i+1)+' / '+n;F.classList.remove('cam')};
    li.forEach(function(q,j){q.classList.toggle('ya',j===i);var c=((j-i+n*1.5)%n)-n/2;q.classList.toggle('de',!viaje&&c===1);q.classList.toggle('iz',!viaje&&c===-1)});fl.forEach(function(b){b.disabled=+b.dataset.d<0?i===0:i===n-1});li.forEach(function(q){if(q.style.getPropertyValue('--e'))q.style.setProperty('--e','')});
    clearTimeout(cam);if(pri)pon();else{F.classList.add('cam');cam=setTimeout(pon,140)}}
  function coloca(t){var f=o.f,L=[],cx,i,d,x,y,s,a,z;
    if(viaje){cx=mv?w*.5:w*.685;
      for(i=0;i<n;i++){d=i-f;var an=(i%2?3.5:-.42)+((i*7)%5-2)*.17;
        if(d>=0){var p=1/(1+d*1.55);s=p;a=d>4.2?0:suave((4.2-d)/1.4);x=cx+M.cos(an)*(mv?.36:i%2?.235:.25)*w*(1-p)*1.42;y=cy+M.sin(an)*(mv?.24:.42)*h*(1-p)*1.4}
        else{var k=-d;s=1+k*k*3.2+k*.9;a=1-suave(k/.62);x=cx+w*(mv?.5:.34)*k*(1+k);y=cy-h*.16*k}
        y+=M.sin(t*.6+i*1.7)*h*.007;pon(i,x,y,s*G/.7,a)}}
    else{cx=mv?w*.5:w*.695;var rx=mv?w*.41:M.min(w*.265,h*.62),ro=mv?-.10:-.13,co=M.cos(ro),si=M.sin(ro);
      if(anillo&&!anillo.LX){anillo.setAttribute('viewBox','0 0 '+w+' '+h);[].forEach.call(anillo.querySelectorAll('ellipse'),function(q,j){var e=j?1.17:1;q.setAttribute('cx',cx);q.setAttribute('cy',cy);q.setAttribute('rx',rx*e);q.setAttribute('ry',ry*e);q.setAttribute('transform','rotate('+(ro*57.296)+' '+cx+' '+cy+')')});anillo.LX=1;
        if(sol){var ss=G*(mv?.56:.54)/.7;sol.style.width=ss+'px';sol.style.transform='translate('+(cx-ss/2)+'px,'+(cy-ry*(mv?.62:.5)-ss/2)+'px)'}}
      for(i=0;i<n;i++){d=i-f;var an2=d*TAU/n;an2+=M.sin(an2)*.32;var c=M.cos(an2),q=(1+c)/2,ce=1-suave(M.abs(((d+n*1.5)%n)-n/2)/1);
        s=.17+.27*M.pow(q,1.4)+.56*ce;x=rx*M.sin(an2);y=ry*c;z=M.round(q*100+ce*100);
        var X=cx+x*co-y*si,Y=cy+x*si+y*co+M.sin(t*.7+i*1.9)*h*.005;a=.42+.58*M.pow(q,.8);pon(i,X,Y,s*G/.7,a);L.push([X,Y,s*G/2,a,i,z,s])}
      /* quién tapa a quién: solo se escribe cuando cambia el orden, porque obliga al navegador a volver a montar las capas */
      L.sort(function(p,q){return p[5]-q[5]||p[4]-q[4]});var or=L.map(function(p){return p[4]}).join();if(or!==orden){orden=or;L.forEach(function(p,j){li[p[4]].style.zIndex=j+1})}
      /* refractan el fondo las esferas de delante; en las del fondo, tan pequeñas, no se aprecia y cada una cuesta */
      if(W.LXU)W.LXU.lentes=L.filter(function(p){return p[6]>(mv?.23:.19)}).map(function(p){return[p[0],p[1]+o.dy,p[2],p[3]*suave((p[6]-(mv?.23:.19))/.07),1]}).sort(function(p,q){return q[2]-p[2]})}}
  /* en cada cuadro solo cambian el sitio, el tamaño y la transparencia, que el navegador resuelve sin volver a pintar la esfera */
  function pon(i,x,y,s,a){var e=li[i],st=e.style,b=o.lado,v=a<.01;e.LXe=s/b;if(v!==e.LXo){e.LXo=v;st.visibility=v?'hidden':'visible'}if(v)return;st.transform='translate3d('+(x-b/2).toFixed(1)+'px,'+(y-b/2).toFixed(1)+'px,0) scale('+(s/b).toFixed(4)+')';st.opacity=a.toFixed(3)}
  /* --e: la escala de las dos esferas de al lado, las que llevan rótulo; así la letra mide siempre lo mismo. En el viaje, la primera va delante */
  o.mide=function(){mide();o.lado=mv?320:560;if(anillo)anillo.LX=0;S.style.setProperty('--lado',o.lado+'px');if(viaje)li.forEach(function(x,i){x.style.zIndex=n-i});
    else{var a=TAU/n;a+=M.sin(a)*.32;S.style.setProperty('--e',((.17+.27*M.pow((1+M.cos(a))/2,1.4))*G/.7/o.lado).toFixed(3))}};
  o.paso=function(t,dt){o.meta=avance();o.f+=(o.meta-o.f)*(1-M.exp(-dt*9));if(M.abs(o.meta-o.f)<.0008)o.f=o.meta;coloca(t);ficha(M.round(o.f))};
  o.sal=function(){if(W.LXU&&!viaje)W.LXU.lentes=[]};o.entra=function(){o.f=o.meta=avance()};
  F.addEventListener('click',function(e){var b=e.target.closest('[data-d]');if(b){F.setAttribute('aria-live','polite');ve(M.round(o.meta)+ +b.dataset.d)}});
  li.forEach(function(x,i){var a=x.querySelector('a');
    /* al pasar el ratón por una del fondo, su rótulo sale al mismo tamaño que los demás */
    if(!viaje)a.addEventListener('pointerenter',function(e){if(e.pointerType!=='touch'&&x.LXe)x.style.setProperty('--e',x.LXe.toFixed(3))});
    a.addEventListener('focus',function(){if(a.matches(':focus-visible')&&M.round(o.meta)!==i)ve(i)});
    a.addEventListener('click',function(e){if(quita){e.preventDefault();return}if(M.round(o.f)!==i&&!e.metaKey&&!e.ctrlKey&&e.detail){e.preventDefault();ve(i)}});a.draggable=false});
  E.addEventListener('pointerdown',function(e){if(e.button||e.target.closest('.ob-f'))return;arr={x:e.clientX,y:e.clientY,s:W.scrollY,m:0}});
  W.addEventListener('pointermove',function(e){if(!arr)return;var dx=e.clientX-arr.x,dy=e.clientY-arr.y;if(!arr.m){if(M.abs(dx)<9||M.abs(dx)<M.abs(dy))return;arr.m=1;quita=1;E.classList.add('tira')}W.scrollTo({top:arr.s-dx/(mv?62:105)*alto/n,behavior:'instant'})});
  function suelta(){if(!arr)return;if(arr.m){E.classList.remove('tira');ve(M.round(avance()));setTimeout(function(){quita=0},60)}arr=null}
  W.addEventListener('pointerup',suelta);W.addEventListener('pointercancel',suelta);
  o.S=S;return o});

/* ---------- raíl de órbita: dónde estás y a dónde puedes ir ---------- */
var secs=[].slice.call(D.querySelectorAll('[data-n]')),rail,pts=[],luna;
if(secs.length>3){rail=D.createElement('nav');rail.className='rail';rail.setAttribute('aria-label',D.body.dataset.rail||'LuXera Digital');var ul=D.createElement('ul');
  secs.forEach(function(x,i){if(!x.id)x.id='z-'+(x.dataset.z||i);var l=D.createElement('li'),a=D.createElement('a'),b=D.createElement('span');a.href='#'+x.id;b.textContent=x.dataset.n;a.appendChild(b);l.appendChild(a);ul.appendChild(l);pts.push(a)});
  luna=D.createElement('i');rail.appendChild(ul);rail.appendChild(luna);D.body.appendChild(rail)}
function railea(){if(!rail||!rail.LXw)return;var y=W.innerHeight*.45,k=0,fr=0;for(var i=0;i<secs.length;i++){var r=secs[i].getBoundingClientRect();if(r.top<=y){k=i;fr=entre((y-r.top)/r.height,0,1)}}
  pts.forEach(function(a,i){if(i===k)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});luna.style.transform='translateY('+((k+M.min(fr,.999))*rail.LXp).toFixed(1)+'px)';rail.classList.toggle('ve',W.scrollY>W.innerHeight*.4)}

/* con el fondo en marcha, las esferas van en su mismo reloj y justo antes que él (js/universo.js) */
var raf=0,ant=0;function pide(f){return W.LXturno?W.LXturno(1,f):requestAnimationFrame(f)}
function bucle(n){raf=0;var dt=M.min(.05,(n-ant)/1000||.016),vivo=false;ant=n;
  escenas.forEach(function(o){if(o.ve){vivo=true;o.paso(n/1000,dt)}});
  if(vivo&&!D.hidden)raf=pide(bucle)}
function ya(){if(!raf&&!D.hidden)raf=pide(bucle)}
function mide(){escenas.forEach(function(o){o.mide()});if(rail){rail.LXw=rail.offsetWidth;rail.LXp=pts.length>1?pts[1].offsetTop-pts[0].offsetTop:0}railea();ya()}
if(W.IntersectionObserver){var io=new IntersectionObserver(function(es){es.forEach(function(e){escenas.forEach(function(o){if(o.S===e.target){if(e.isIntersecting&&!o.ve)o.entra();if(!e.isIntersecting&&o.ve)o.sal();o.ve=e.isIntersecting}})});ya()},{rootMargin:'8% 0px'});
  escenas.forEach(function(o){io.observe(o.S)})}
mide();var rz;W.addEventListener('resize',function(){clearTimeout(rz);rz=setTimeout(mide,120)});W.addEventListener('load',mide);if(D.fonts&&D.fonts.ready)D.fonts.ready.then(mide);
W.addEventListener('scroll',function(){railea();ya()},{passive:true});D.addEventListener('visibilitychange',ya);
})();
