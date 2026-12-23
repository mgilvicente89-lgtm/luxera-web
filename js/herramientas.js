/* LuXera Digital · Herramientas gratuitas.
   Todo se calcula aquí, en el navegador de la persona. No se guarda ni se envía ninguna respuesta. */
(function(){
'use strict';
var D=document,W=window,J=D.getElementById('d-he');if(!J)return;
var T=JSON.parse(J.textContent),t=T.T||{},L=D.documentElement.lang,LX=W.LX,quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
var FL='<svg class="f" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
function $(s,c){return (c||D).querySelector(s)}
function $$(s,c){return [].slice.call((c||D).querySelectorAll(s))}
function el(tag,cl,x){var n=D.createElement(tag);if(cl)n.className=cl;if(x!=null)n.textContent=x;return n}
function pon(p){for(var i=1;i<arguments.length;i++)if(arguments[i])p.appendChild(arguments[i]);return p}
function bot(x,cl,f){var n=el('button',cl,x);n.type='button';n.addEventListener('click',f);return n}
function enl(x,cl,h){var n=el('a',cl,x);n.href=h||'#';return n}
function track(n,p){if(W.luxeraTrack)W.luxeraTrack(n,Object.assign({herramienta:T.k},p||{}))}
function num(v,d){return new Intl.NumberFormat(L,{useGrouping:'always',maximumFractionDigits:d&&v<100?d:0}).format(v)}
function eur(v){return new Intl.NumberFormat(L,{style:'currency',currency:'EUR',maximumFractionDigits:0,useGrouping:'always'}).format(v)}
function entra(x){if(!quieto&&x.animate)x.animate([{opacity:0,transform:'translateY(18px)'},{opacity:1,transform:'none'}],{duration:380,easing:'cubic-bezier(.2,.7,.2,1)'})}
function copia(x,av){navigator.clipboard.writeText(x).then(function(){av.textContent=LX.T.cop},function(){})}
/* el astro: se llena de 0 a 1 y dice un número y lo que significa */
function astro(a,v,n,x){a.style.setProperty('--v',v.toFixed(3));if(n!=null){a.style.setProperty('--n',Math.max(3,n.length));$$('[data-n]',a).forEach(function(b){b.textContent=n})}if(x!=null)$$('[data-t]',a).forEach(function(b){b.textContent=x})}
/* salida común: WhatsApp, email, llamada, copiar e imprimir */
function salida(cta,texto,largo){
  var c=el('div','an-x'),iz=el('div'),de=el('div'),ac=el('div','acc'),ut=el('div','an-u'),av=el('p','av');av.setAttribute('role','status');
  pon(iz,el('h3','',t.mirar),el('p','',t['mirar-p']));
  var wa=enl(cta,'b');wa.addEventListener('click',function(){this.href=LX.wa(texto());this.target='_blank';this.rel='noopener';track('generate_lead',{method:'herramienta'})});
  var ma=enl(t.mail,'b g');ma.addEventListener('click',function(){this.href=LX.correo(T.wa,texto());track('generate_lead',{method:'herramienta'})});
  var ci=enl(t.cita,'b g',t['cita-u']);ci.dataset.ev='cta_reserva';
  pon(ac,wa,ma,ci);pon(ut,bot(t.copiar,'',function(){copia((largo||texto)(),av)}),bot(t.imprimir,'',function(){print()}));
  return pon(c,iz,pon(de,ac,ut,av))}

/* ---------- calculadoras ---------- */
var F=$('[data-calc]');
if(F){
  var A=$('[data-ast]'),voz=$('[data-voz]'),usada=0,tv,CU={
    ahorro:function(x){var h=x.q*30*x.m/60*x.p/100,g=h*x.c;return {v:x.p/100,pc:x.p,o:[h,g,g*12,h/8]}},
    perdidos:function(x){var k=x.o*x.l/1e4,p=x.q*k,c=p*x.c/10,g=c*x.v;return {v:1-k,pc:k*100,o:[p,c,g,g*12]}}}[T.k];
  var lee=function(){var x={};T.in.forEach(function(n){var i=F.elements[n],v=parseFloat(i.value);x[n]=isFinite(v)?Math.min(+i.max,Math.max(+i.min,v)):+i.dataset.d});return x};
  var pinta=function(){var x=lee(),r=CU(x);
    T.R.forEach(function(q){var s=q[1]?eur(r.o[q[0]]):num(r.o[q[0]],q[2]);$$('[data-r="'+q[0]+'"]').forEach(function(b){b.textContent=s});if(q[0]===T.g)astro(A,r.v,s)});
    $('[data-pc]').textContent=num(r.pc)+'\u00a0%';
    T.in.forEach(function(n){var d=$('[data-de="'+n+'"]',F);d.style.setProperty('--p',Math.min(100,Math.max(0,(d.value-d.min)/(d.max-d.min)*100)).toFixed(1)+'%')});
    clearTimeout(tv);if(usada)tv=setTimeout(function(){voz.textContent=T.eo[T.g]+': '+$('[data-r="'+T.g+'"]').textContent},900)};
  F.addEventListener('input',function(e){var i=e.target;if(i.dataset.de)F.elements[i.dataset.de].value=i.value;else{var d=$('[data-de="'+i.name+'"]',F);if(d&&i.value!=='')d.value=i.value}
    if(!usada){usada=1;$('.he-e',F).classList.add('ido');track('herramienta_uso')}pinta()});
  F.addEventListener('change',function(e){var i=e.target;if(!i.dataset.de)i.value=lee()[i.name]});
  F.addEventListener('submit',function(e){e.preventDefault()});
  var resumen=function(){var x=lee(),r=CU(x);return T.wa+'\n'+T.in.map(function(n,i){return T.et[i]+': '+num(x[n],2)}).join('\n')+'\n\n'+T.R.map(function(q){return T.eo[q[0]]+': '+(q[1]?eur(r.o[q[0]]):num(r.o[q[0]],q[2]))}).join('\n')};
  var wb=$('.he-x .acc a');wb.addEventListener('click',function(){this.href=LX.wa(resumen());track('generate_lead',{method:'herramienta'})});
  var cb=$('[data-enlace]'),ct=cb.textContent;cb.addEventListener('click',function(){var x=lee(),u=location.origin+location.pathname+'?'+T.in.map(function(n){return n+'='+x[n]}).join('&');
    navigator.clipboard.writeText(u).then(function(){cb.textContent=LX.T.cop;setTimeout(function(){cb.textContent=ct},2200)},function(){})});
  var ur=new URLSearchParams(location.search);T.in.forEach(function(n){var v=parseFloat(ur.get(n));if(isFinite(v)){F.elements[n].value=v;F.elements[n].value=lee()[n];$('[data-de="'+n+'"]',F).value=F.elements[n].value;$('.he-e',F).classList.add('ido')}});
  pinta()}

/* ---------- pruebas y configurador, paso a paso ---------- */
var R=$('.an.he-q'),res=$('#resultado');
if(R&&T.st){
  var caja=$('.an-c',R),G=$('[data-ast]',R),n=0,rs=[],total=T.st.length,ini=caja.innerHTML,ra=($('.cine')||{dataset:{r:'0,40'}}).dataset.r.split(',').map(Number),pa=0;
  var avanza=function(p){if(W.LXU&&LXU.ve)LXU.ve(p?Math.round(ra[0]+(ra[1]-ra[0])*.76*p):0,p===pa?0:p>pa?(p===1?.95:.55):-.35);pa=p};
  var sube=function(){var y=R.getBoundingClientRect().top;if(Math.abs(y)>4)scrollTo({top:scrollY+y,behavior:'auto'})};
  var paso=function(){
    var q=T.st[n],m=!!q.m,ya=rs[n];R.classList.remove('fin');avanza(n/total);G.classList.add('va');astro(G,.04+.9*n/total,(n+1)+'/'+total,'');res.hidden=true;caja.textContent='';
    var pr=el('div','an-pr'),ba=el('div','an-ba');ba.setAttribute('aria-hidden','true');for(var i=0;i<total;i++)ba.appendChild(el('i',i<n?'ya':i===n?'ah':''));
    pon(pr,ba,el('p','an-n',t.paso.replace('{n}',n+1).replace('10',total)));caja.appendChild(pr);
    var f=el('fieldset','an-f'),lg=el('legend','',q.p),o=el('div','an-o'+(q.o.length>4?' dos':''));lg.tabIndex=-1;f.appendChild(lg);if(m)f.appendChild(el('p','an-v',t.varias));
    q.o.forEach(function(x,i){var on=m?ya&&ya.indexOf(i)>-1:ya===i,b=bot('','an-b'+(m?' mu':'')+(on?' ya':''),function(){
        if(!m){rs[n]=i;sigue();return}
        var a=rs[n]=rs[n]||[],k=a.indexOf(i);if(k>-1)a.splice(k,1);else if(q.nada===i)rs[n]=[i];else{a.push(i);k=a.indexOf(q.nada);if(q.nada!=null&&k>-1)a.splice(k,1)}
        $$('.an-b',o).forEach(function(z,j){var y=rs[n].indexOf(j)>-1;z.classList.toggle('ya',y);z.setAttribute('aria-pressed',y)})});
      b.setAttribute('aria-pressed',!!on);b.appendChild(el('span','',x));b.insertAdjacentHTML('beforeend',m?'<i class="mk" aria-hidden="true"></i>':FL);o.appendChild(b)});
    f.appendChild(o);caja.appendChild(f);
    var pie=el('div','an-pie');if(m){var s=bot(n===total-1?t.verplan:t.sig,'b',sigue);s.insertAdjacentHTML('beforeend',FL);pie.appendChild(s)}
    pie.appendChild(bot(t.atras,'an-at',function(){if(n===0){caja.innerHTML=ini;G.classList.remove('va');avanza(0);prepara()}else{n--;paso()}}));caja.appendChild(pie);
    entra(f);lg.focus({preventScroll:true});sube()};
  var sigue=function(){if(n===0)track('herramienta_uso');n++;if(n<total)paso();else(T.k==='config'?plan:nota)()};
  var otra=function(){rs=[];n=0;paso()};
  var cierra=function(eb,tit,txt,irx){avanza(1);R.classList.add('fin');G.classList.add('va');caja.textContent='';caja.appendChild(el('p','eb',eb));var h=el('h2','an-h',tit);h.tabIndex=-1;pon(caja,h,el('p','an-l',txt));
    var ac=el('div','acc'),ir=enl(irx,'b','#resultado');ir.insertAdjacentHTML('beforeend',FL);caja.appendChild(pon(ac,ir,bot(t.repetir,'b g',otra)));entra(caja);res.hidden=false;h.focus({preventScroll:true});sube();return res.firstElementChild};
  var chip=function(s){var l=el('li');l.appendChild(enl(s[0],'chip',s[1]));return l};
  /* puntuación de 0 a 100 y las tres cosas que más pesan */
  var nota=function(){
    var d=T.st[0].n?1:0,v=rs.slice(d),p=Math.round(v.reduce(function(a,b){return a+b},0)/(2*v.length)*100),lv=T.niv[p<T.cor[0]?0:p<T.cor[1]?1:2];
    var pr=v.map(function(x,i){return [x,i]}).filter(function(x){return x[0]<2}).sort(function(a,b){return a[0]-b[0]||a[1]-b[1]}).slice(0,3);
    astro(G,Math.max(.03,p/100),String(p),'/ 100');
    var C=cierra(T.kk,lv,T.nota,t.verpr);C.textContent='';
    var pa=d&&rs[0]&&rs[0].length?rs[0].map(function(i){return T.st[0].o[i]}).join(', '):'';
    if(T.ar){C.appendChild(el('h2','an-h2',T.ah));var u=el('ul','bas');T.ar.forEach(function(a,i){var l=el('li'),b=el('i');b.style.setProperty('--p',(v[i]*50||4)+'%');b.setAttribute('aria-hidden','true');pon(l,el('span','',a),b,el('small','',T.st[i].o[v[i]]));u.appendChild(l)});C.appendChild(u)}
    if(pr.length){C.appendChild(el('h2','an-h2',T.pr));var ol=el('ol','an-p');pr.forEach(function(x,k){var i=x[1],li=el('li','vd'),a=el('div'),b=el('div','an-y'),ul=el('ul');
      pon(a,el('p','an-q',T.ar?T.ar[i]:T.st[i+d].p),el('h3','',T.rec[i]));pon(ul,chip(T.sv[i]));pon(b,el('h4','',T.st[i+d].p),el('p','',T.st[i+d].o[x[0]]),ul);if(!T.ar)b.removeChild(b.firstChild);pon(li,el('b','an-k',String(k+1)),a,b);ol.appendChild(li)});C.appendChild(ol)}
    var tx=function(){return T.wa+'\n'+T.kk+': '+p+'/100 ('+lv+')'+(pa?'\n'+pa:'')+(pr.length?'\n'+T.pr+':\n'+pr.map(function(x,k){return (k+1)+') '+T.rec[x[1]]}).join('\n'):'')};
    C.appendChild(salida(t.comenta,tx));track('herramienta_fin',{puntos:p})};
  /* plan del configurador: cada respuesta suma peso a unos servicios y se ordenan */
  var plan=function(){
    var s=rs[0],g=rs[1]||[],h=rs[2]||[],id=rs[3]||[],w={web:0,seo:0,ads:0,asis:0,redes:0,shop:0,form:0},q=function(a,i){return a.indexOf(i)>-1},mas=function(k,v){w[k]+=v};
    if(!q(h,0))mas('web',3);if(!q(h,2))mas('seo',2);
    if(q(g,0)){mas('ads',2.4);mas('asis',2);mas('seo',1)}if(q(g,1)){mas('web',2);mas('redes',2.2)}if(q(g,2))mas('seo',3);if(q(g,3))mas('shop',3.4);if(q(g,4))mas('asis',3.2);if(q(g,5))mas('form',3);
    if(id.filter(function(x){return x>0}).length){mas('web',1);mas('asis',.6)}if(q(h,4)&&!q(g,3))w.shop=0;if(s===4&&!q(h,4)&&q(g,0))mas('shop',1.5);if(!q(h,1)&&q(g,1))mas('redes',.6);
    var ks=Object.keys(w).filter(function(k){return w[k]>=1.4}).sort(function(a,b){return w[b]-w[a]});['web','seo'].forEach(function(k){if(ks.length<2&&ks.indexOf(k)<0)ks.push(k)});ks=ks.slice(0,5);
    var S=ks.map(function(k){return T.sv[k]});astro(G,1,String(S.length),T.srv);
    var C=cierra(T.st[0].o[s],T.h,T.hp+' '+S[0][0]+'.',t.verplan);C.textContent='';C.appendChild(el('h2','an-h2',T.ho));
    var ol=el('ol','cfg');S.forEach(function(x,i){var li=el('li','vd'+(i?'':' pr')),e=el('div','cfg-e cielo'),d=el('div','cfg-t');
      e.innerHTML='<picture><source type="image/avif" srcset="/assets/v3/esf/'+x[3]+'-'+(i?360:720)+'.avif"><img src="/assets/v3/esf/'+x[3]+'.webp" width="720" height="720" alt=""></picture>';
      var hh=el('h3');hh.appendChild(enl(x[0],'',x[1]));pon(d,el('p','eb',T.ni[i===0?0:i<3?1:2]),hh,el('p','',x[2]));ol.appendChild(pon(li,e,d))});C.appendChild(ol);
    if(T.sec[s])C.appendChild(pon(el('div','acc'),enl(T.ver,'b g',T.sec[s])));
    var li=function(k){return (rs[k]||[]).map(function(i){return T.st[k].o[i]}).join(', ')};
    var tx=function(){return T.wa+'\n'+S.map(function(x,i){return (i+1)+') '+x[0]}).join('\n')+'\n\n'+T.eti[0]+': '+T.st[0].o[s]+[1,2,3].map(function(k){return li(k)?'\n'+T.eti[k]+': '+li(k):''}).join('')};
    C.appendChild(salida(T.env,tx));track('herramienta_fin',{plan:ks.join('-')})};
  var prepara=function(){var b=$('[data-an]',R);if(b){b.hidden=false;b.addEventListener('click',function(){n=0;paso()})}};prepara()}

/* ---------- visibilidad en IA ---------- */
var V=$('[data-vis]');
if(V){
  var av=$('.av',V),pas=[['ChatGPT','https://chatgpt.com/?q='],['Perplexity','https://www.perplexity.ai/search?q='],['Google','https://www.google.com/search?q=']];
  V.addEventListener('submit',function(e){e.preventDefault();
    var x={},mal=null;['n','s','t','c'].forEach(function(k){var i=V.elements[k];x[k]=i.value.trim();i.removeAttribute('aria-invalid');if(!x[k]&&k!=='c'&&!mal)mal=i});
    if(mal){mal.setAttribute('aria-invalid','true');av.textContent=T.falta;mal.focus();return}av.textContent='';
    var qs=T.qt.filter(function(q){return x.c||q.indexOf('{c}')<0}).map(function(q){return q.replace(/\{(\w)\}/g,function(_,k){return x[k]})}),st=qs.map(function(){return 0}),C=res.firstElementChild,A=$('[data-ast]').cloneNode(true);
    C.textContent='';A.classList.add('va');A.classList.remove('con-i');var ic=$('.ast-i',A);if(ic)ic.remove();var G=el('div','vi-g'),iz=el('div'),de=el('div','vi-a'),ol=el('ol','vi-l'),h=el('h2','',T.que);h.tabIndex=-1;
    qs.forEach(function(q,i){var li=el('li','vd'),f=el('fieldset'),lg=el('legend','','«'+q+'»'),ab=el('div','vi-e'),op=el('div','ops');ab.appendChild(el('span','',T.abrir));
      pas.forEach(function(p){var a=enl(p[0],'chip',p[1]+encodeURIComponent(q));a.target='_blank';a.rel='noopener noreferrer';ab.appendChild(a)});
      [1,2,3].forEach(function(k){var l=el('label','op'),r=el('input');r.type='radio';r.name='v'+i;r.value=k;r.addEventListener('change',function(){st[i]=k;cuenta()});ol.appendChild(li);op.appendChild(pon(l,r,el('span','',T.st[k])))});
      li.appendChild(pon(f,lg,ab,op))});
    var co=el('label','ca'),ci=el('input');ci.type='text';ci.maxLength=160;ci.placeholder=T.compp;ci.autocomplete='off';pon(co,el('span','',T.comp),ci);
    var ve=bot(T.ver,'b',function(){if(!st.some(Boolean)){aviso.textContent=T.cero;return}aviso.textContent='';informe()}),aviso=el('p','av');aviso.setAttribute('role','status');var fin=el('div','vi-f');
    var cuenta=function(){var m=st.filter(function(z){return z===1}).length,k=st.filter(Boolean).length;astro(A,m/qs.length,m+'/'+qs.length,T.num);if(k===1)track('herramienta_uso')};
    pon(iz,ol,co,pon(el('div','acc'),ve),aviso);de.appendChild(A);C.appendChild(pon(el('div','cab'),h));C.appendChild(pon(G,iz,de));C.appendChild(fin);cuenta();res.hidden=false;h.focus({preventScroll:true});res.scrollIntoView({block:'start',behavior:quieto?'auto':'smooth'});track('herramienta_paso',{consultas:qs.length});
    var informe=function(){
      var m=st.filter(function(z){return z===1}).length,no=qs.filter(function(q,i){return st[i]>1}),f=new Intl.DateTimeFormat(L,{dateStyle:'long'}).format(new Date());fin.textContent='';
      var hh=el('h2','an-h2',T.kk+': '+m+'/'+qs.length);hh.tabIndex=-1;fin.appendChild(hh);var c=el('div','col2'),a=el('div','vd'),b=el('div','vd'),u=el('ul','lis no'),o=el('ul','lis nu');
      if(no.length){no.forEach(function(q){u.appendChild(el('li','',q))});pon(a,el('h3','',T.sin),u)}else a.appendChild(el('h3','',T.ok));T.op.forEach(function(z){o.appendChild(el('li','',z))});pon(b,el('h3','',T.oph),o);
      pon(fin,pon(c,a,b),el('p','nota',T.met.replace('{d}',f)));
      var tx=function(){return T.wa+'\n'+T.eti[0]+': '+x.n+'\n'+x.s+' · '+x.t+'\n'+T.kk+': '+m+'/'+qs.length+(no.length?'\n'+T.sin+':\n'+no.map(function(q){return '– '+q}).join('\n'):'')+(ci.value.trim()?'\n'+T.comp+': '+ci.value.trim():'')};
      fin.appendChild(salida(T.cta,tx));entra(fin);hh.focus({preventScroll:true});hh.scrollIntoView({block:'center',behavior:quieto?'auto':'smooth'});track('herramienta_fin',{aparece:m})}});
  var se=new URLSearchParams(location.search).get('s');if(se)V.elements.s.value=se.slice(0,70)}
})();
