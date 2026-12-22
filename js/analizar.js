/* LuXera Digital · Diagnóstico interactivo.
   Todo se calcula aquí, en el navegador de la persona. No se guarda ni se envía ninguna respuesta. */
(function(){
'use strict';
var D=document,R=D.querySelector('.an'),J=D.getElementById('d-an');if(!R||!J)return;
var T=JSON.parse(J.textContent),t=T.t,C=window.LUXERA_CONFIG||{},LX=window.LX,caja=R.querySelector('.an-c'),res=D.getElementById('resultado');
var quieto=matchMedia('(prefers-reduced-motion: reduce)').matches,total=2+T.q.length;
var FL='<svg class="f" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
var r={s:-1,d:-1,q:[]},n=0,ini=caja.innerHTML;
function el(tag,cl,txt){var x=D.createElement(tag);if(cl)x.className=cl;if(txt!=null)x.textContent=txt;return x}
function track(n,p){if(window.luxeraTrack)luxeraTrack(n,p)}
function entra(x){if(!quieto&&x.animate)x.animate([{opacity:0,transform:'translateY(18px)'},{opacity:1,transform:'none'}],{duration:380,easing:'cubic-bezier(.2,.7,.2,1)'})}

/* ---------- las cinco esferas ---------- */
function nivel(d){var a=[];T.q.forEach(function(q,i){if(q.d===d&&r.q[i]!=null)a.push(q.o[r.q[i]][1])});if(!a.length)return null;
  a=a.filter(function(v){return v!==null});if(!a.length)return 'n';var m=a.reduce(function(x,y){return x+y},0)/a.length;return m>=1.5?2:m>=.75?1:0}
function columnas(){T.dims.forEach(function(d){var li=R.querySelector('[data-d="'+d+'"]'),v=nivel(d);li.className=v===null?'':'v'+v;var o=li.querySelector('small');o.className=v===null?'oculto':'';o.textContent=v===null?t.np:t['n'+v]})}

/* ---------- preguntas ---------- */
/* cada respuesta adelanta la película de fondo con un tirón de velocidad */
var ra=(D.querySelector('.cine')||{dataset:{r:'36,126'}}).dataset.r.split(',').map(Number),pAnt=0;
function avanza(p){R.style.setProperty('--p',p.toFixed(3));if(window.LXU&&LXU.ve)LXU.ve(p?Math.round(ra[0]+(ra[1]-ra[0])*.76*p):0,p===pAnt?0:p>pAnt?(p===1?.95:.55):-.35);pAnt=p}
function pinta(){
  var leg,ops,ya,dos=false;
  if(n===0){leg=t['p-sector'];ops=T.s.map(function(s){return s.n});ya=r.s;dos=true}
  else if(n===1){leg=t['p-dolor'];ops=T.s[r.s].d.map(function(d){return d.q});ya=r.d}
  else{var q=T.q[n-2];leg=q.p;ops=q.o.map(function(o){return o[0]});ya=r.q[n-2]}
  avanza(n/total);R.classList.add('va');R.classList.remove('fin');res.hidden=true;caja.textContent='';
  var pr=el('div','an-pr'),ba=el('div','an-ba');ba.setAttribute('aria-hidden','true');for(var i=0;i<total;i++)ba.appendChild(el('i',i<n?'ya':i===n?'ah':''));
  pr.appendChild(ba);pr.appendChild(el('p','an-n',t.paso.replace('{n}',n+1)));caja.appendChild(pr);
  var f=el('fieldset','an-f'),lg=el('legend','',leg);lg.tabIndex=-1;f.appendChild(lg);
  var o=el('div','an-o'+(dos?' dos':''));ops.forEach(function(x,i){var b=el('button','an-b'+(i===ya?' ya':''));b.type='button';b.appendChild(el('span','',x));b.insertAdjacentHTML('beforeend',FL);if(i===ya)b.setAttribute('aria-pressed','true');b.addEventListener('click',function(){elige(i)});o.appendChild(b)});
  f.appendChild(o);caja.appendChild(f);
  var at=el('button','an-at',t.atras);at.type='button';at.addEventListener('click',function(){if(n===0){caja.innerHTML=ini;R.classList.remove('va');avanza(0);prepara()}else{n--;pinta()}});caja.appendChild(at);
  entra(f);columnas();lg.focus({preventScroll:true});
  var y=R.getBoundingClientRect().top;if(Math.abs(y)>4)scrollTo({top:scrollY+y,behavior:'auto'});
}
function elige(i){
  if(n===0){if(r.s!==i)r.d=-1;r.s=i;track('diagnostico_paso',{paso:1,sector:T.s[i].k})}
  else if(n===1){r.d=i;track('diagnostico_paso',{paso:2,sector:T.s[r.s].k,problema:i})}
  else{r.q[n-2]=i}
  n++;if(n<total)pinta();else fin()}

/* ---------- resultado ---------- */
function prioridades(){
  var S=T.s[r.s],d=S.d[r.d],out=[{h:d.h,w:d.x,y:d.y,v:d.v,q:d.q}],usados={};d.v.slice(0,1).forEach(function(k){usados[k]=1});
  var fl=T.q.map(function(q,i){return {q:q,i:i,n:q.o[r.q[i]][1]}}).filter(function(x){return x.n!==null&&x.n<2}).sort(function(a,b){return a.n-b.n||a.i-b.i});
  function mete(x){var p=T.p[x.q.k];out.push({h:p.h,w:p.w,y:p.y,v:p.v});usados[p.v[0]]=1;x.ya=1}
  fl.forEach(function(x){if(out.length<3&&!usados[T.p[x.q.k].v[0]])mete(x)});fl.forEach(function(x){if(out.length<3&&!x.ya)mete(x)});return out}
function mensaje(pr){var S=T.s[r.s],w=web();return t.msg+'\n'+t['msg-s']+': '+S.n+'\n'+t['msg-d']+': '+S.d[r.d].q+'\n'+t['msg-p']+': '+pr.map(function(p,i){return (i+1)+') '+p.h}).join('  ')+(w?'\n'+t['msg-w']+': '+w:'')+'\n'+t['msg-f']}
function web(){var i=D.querySelector('[data-vel] input');return i?i.value.trim():''}
function boton(txt,cl,f){var b=el('a','b '+cl,txt);b.href='#';b.addEventListener('click',f);return b}
function fin(){
  var ns=T.q.map(function(q,i){return q.o[r.q[i]][1]}).filter(function(x){return x!==null}),k=ns.reduce(function(a,b){return a+b},0)/(2*ns.length),lv=k>=.8?'alto':k>=.45?'medio':'bajo',pr=prioridades();
  avanza(1);R.classList.add('fin');R.classList.remove('va');columnas();caja.textContent='';
  caja.appendChild(el('p','eb',T.s[r.s].n));var h=el('h2','an-h',t['r-'+lv]);h.tabIndex=-1;caja.appendChild(h);caja.appendChild(el('p','an-l',t['r-p']));
  var ac=el('div','acc'),ir=el('a','b',t['r-ir']);ir.href='#resultado';ir.insertAdjacentHTML('beforeend',FL);ac.appendChild(ir);
  var ot=el('button','b g',t.otra);ot.type='button';ot.addEventListener('click',function(){r={s:-1,d:-1,q:[]};n=0;pinta()});ac.appendChild(ot);caja.appendChild(ac);entra(caja);
  var W=res.firstElementChild;W.textContent='';W.appendChild(el('h2','an-h2',t['r-h']));
  var ol=el('ol','an-p');pr.forEach(function(p,i){var li=el('li','vd'),a=el('div'),b=el('div','an-y');li.appendChild(el('b','an-k',String(i+1)));if(p.q)a.appendChild(el('p','an-q','«'+p.q+'»'));a.appendChild(el('h3','',p.h));a.appendChild(el('p','',p.w));
    b.appendChild(el('h4','',t.hoy));b.appendChild(el('p','',p.y));b.appendChild(el('h4','',t.nos));var ul=el('ul');p.v.slice(0,2).forEach(function(s){var l=el('li'),c=el('a','chip',T.v[s][0]);c.href=T.v[s][1];l.appendChild(c);ul.appendChild(l)});b.appendChild(ul);li.appendChild(a);li.appendChild(b);ol.appendChild(li)});W.appendChild(ol);
  var c=el('div','an-x'),ct=el('div');ct.appendChild(el('h3','',t['c-h']));ct.appendChild(el('p','',t['c-p']));c.appendChild(ct);var av=el('p','av');av.setAttribute('role','status');
  var bt=el('div','acc');
  bt.appendChild(boton(t['c-wa'],'',function(){this.href=LX.wa(mensaje(pr));this.target='_blank';this.rel='noopener';track('generate_lead',{method:'diagnostico'})}));
  bt.appendChild(boton(t['c-mail'],'g',function(){this.href=LX.correo(t.msg,mensaje(pr));track('generate_lead',{method:'diagnostico'})}));
  var ci=el('a','b g',t['c-cita']);ci.href=T.cita;ci.dataset.ev='cta_reserva';bt.appendChild(ci);
  var ut=el('div','an-u'),co=el('button','',t.copiar),im=el('button','',t.imprimir);co.type=im.type='button';
  co.addEventListener('click',function(){var x=mensaje(pr)+'\n\n'+pr.map(function(p,i){return (i+1)+') '+p.h+'\n'+p.w+'\n'+t.hoy+': '+p.y}).join('\n\n');navigator.clipboard.writeText(x).then(function(){av.textContent=LX.T.cop})});im.addEventListener('click',function(){print()});ut.appendChild(co);ut.appendChild(im);
  var de=el('div');de.appendChild(bt);de.appendChild(ut);de.appendChild(av);c.appendChild(de);W.appendChild(c);res.hidden=false;
  h.focus({preventScroll:true});scrollTo({top:scrollY+R.getBoundingClientRect().top,behavior:'auto'});
  track('diagnostico_fin',{sector:T.s[r.s].k,problema:r.d,nivel:lv})}

/* ---------- medir la web con la herramienta de Google ---------- */
var fv=D.querySelector('[data-vel]');
if(fv)fv.addEventListener('submit',function(ev){ev.preventDefault();var i=fv.web,o=fv.querySelector('.av'),v=i.value.trim(),x;try{x=new URL(/^https?:\/\//i.test(v)?v:'https://'+v)}catch(e){}
  if(!v||!x||!/\.[a-z]{2,}$/i.test(x.hostname)){o.textContent=t['v-mal'];i.setAttribute('aria-invalid','true');i.focus();return}
  i.removeAttribute('aria-invalid');o.textContent='';track('medir_web',{});
  window.open('https://pagespeed.web.dev/analysis?form_factor=mobile&url='+encodeURIComponent(x.origin+x.pathname),'_blank','noopener')});

/* ---------- arranque: también se puede llegar con el sector y el problema elegidos (?s=villas&d=0) ---------- */
function prepara(){var b=R.querySelector('[data-an]');if(b){b.hidden=false;b.addEventListener('click',function(){track('diagnostico_inicio',{});n=0;pinta()})}}
prepara();
var u=new URLSearchParams(location.search),s=T.s.map(function(x){return x.k}).indexOf(u.get('s')),d=parseInt(u.get('d'),10);
if(s>-1){r.s=s;n=1;if(d>=0&&d<T.s[s].d.length){r.d=d;n=2}track('diagnostico_inicio',{sector:u.get('s')});pinta()}
})();
