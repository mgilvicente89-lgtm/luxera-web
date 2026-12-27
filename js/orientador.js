/* LuXera Digital · Orientador.
   Un menú de respuestas escritas por el equipo: no es una IA, no da precios, no pide datos y no envía nada.
   Si no sabe responder lo dice y pasa la pregunta a una persona. Los textos están en /js/datos/<idioma>.js */
(function(){
'use strict';
var D=document,X=window.LXD,LX=window.LX||{},T=X.t,caja,hist,campo,origen;
function el(t,c,x){var n=D.createElement(t);if(c)n.className=c;if(x!=null)n.textContent=x;return n}
function nor(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,' ').replace(/[^a-z0-9ß/ -]+/g,' ').replace(/ß/g,'ss').replace(/\s+/g,' ').trim()}
function track(k){if(LX.track)LX.track('orientador',{tema:k})}
function baja(){hist.scrollTop=hist.scrollHeight}
function burbuja(txt,yo){var m=el('p','ori-m'+(yo?' yo':''),txt);hist.appendChild(m);baja();return m}
function opciones(xs){var o=el('div','ori-o');xs.forEach(function(x){var b;
  if(x.h){b=el('a','',x.n);b.href=x.h;if(/^https?:/.test(x.h)){b.target='_blank';b.rel='noopener'}}
  else{b=el('button','',x.n);b.type='button';b.addEventListener('click',function(){burbuja(x.n,true);x.f()})}
  o.appendChild(b)});hist.appendChild(o);baja()}

/* ---------- respuestas ---------- */
function inicio(){return X.ini.map(function(k){return k==='sector'?{n:T.sec,f:sectores}:{n:X.g[k].n,f:function(){general(k)}}})}
function enlace(k,q){
  if(k==='diag')return {n:T.diag,h:X.u.diag+(q||'')};
  if(k==='wa')return {n:T.wa,h:LX.wa(T.msg+'.')};
  if(k==='cita')return {n:T.cita,h:X.u.cita};
  if(k.slice(0,2)==='s:'){var s=X.s[k.slice(2)];return {n:s.n,f:function(){servicio(k.slice(2))}}}
  return {n:X.l[k][0],h:X.l[k][1]}}
function general(k){track(k);var g=X.g[k];burbuja(g.a);if(g.l.length)opciones(g.l.map(function(x){return enlace(x)}).concat([{n:T.mas,f:vuelve}]));else opciones(inicio())}
function servicio(k){track(k);var s=X.s[k];burbuja(s.a);burbuja(X.hoy+': '+s.y);opciones([{n:T.ver,h:s.u},enlace('diag'),{n:T.mas,f:vuelve}])}
function sectores(){burbuja(T['sec-p']);opciones(Object.keys(X.c).map(function(k){return {n:X.c[k].n,f:function(){sector(k)}}}))}
function sector(k){track(k);var c=X.c[k];burbuja(T.pas);opciones(c.d.map(function(d,i){return {n:d[0],f:function(){dolor(k,i)}}}))}
function dolor(k,i){var d=X.c[k].d[i];burbuja(d[1]+'. '+d[2]);opciones([enlace('diag','?s='+k+'&d='+i),{n:X.s[d[3]].n,h:X.s[d[3]].u},{n:X.c[k].n,h:X.c[k].u},{n:T.mas,f:vuelve}])}
function vuelve(){burbuja(T.hola);opciones(inicio());campo.focus({preventScroll:true})}

/* ---------- buscar la respuesta que mejor encaja con lo que escriben ---------- */
function puntos(ks,txt,pal){var n=0;ks.forEach(function(k){var g=k.charAt(0)==='~';if(g)k=k.slice(1);if(k.indexOf(' ')>-1){if((' '+txt+' ').indexOf(' '+k)>-1)n+=g?.5:2.4}else if(pal.some(function(p){return p===k||(k.length>3&&p.indexOf(k)===0)}))n+=g?.5:k.length>5?1.2:1});return n}
function busca(q){var txt=nor(q),pal=txt.split(' '),r=[];
  [['g',general],['s',servicio],['c',sector]].forEach(function(z){Object.keys(X[z[0]]).forEach(function(k){var x=X[z[0]][k],p=puntos(x.k,txt,pal);if(p&&(k==='saludo'||k==='gracias'))p=.4;if(p)r.push({p:p,n:x.n,f:function(){z[1](k)}})})});
  r.sort(function(a,b){return b.p-a.p});return r}
function responde(q){var r=busca(q);
  if(!r.length){track('sin_respuesta');burbuja(T.no);opciones([{n:T.wa,h:LX.wa(T.msg+': '+q)},enlace('cita'),{n:T.mas,f:vuelve}]);return}
  if(r.length>1&&r[1].p>=r[0].p*.8&&r[0].p<2.4&&r[1].n){burbuja(T.dud);opciones(r.filter(function(x){return x.n}).slice(0,4).map(function(x){return {n:x.n,f:x.f}}));return}
  r[0].f()}

/* ---------- ventana ---------- */
function monta(){
  caja=el('div','ori');caja.setAttribute('role','dialog');caja.setAttribute('aria-labelledby','ori-t');
  var h=el('header'),d=el('div'),b=el('b','',T.tit),x=el('button','x','×');b.id='ori-t';d.appendChild(b);d.appendChild(el('small','',T.sub));x.type='button';x.setAttribute('aria-label',T.cer);x.addEventListener('click',cierra);h.appendChild(d);h.appendChild(x);
  hist=el('div','ori-h');hist.setAttribute('role','log');hist.setAttribute('aria-live','polite');hist.tabIndex=0;hist.setAttribute('aria-label',T.tit);
  var f=el('form');campo=el('input');campo.type='text';campo.maxLength=200;campo.placeholder=T.pon;campo.setAttribute('aria-label',T.pon);campo.autocomplete='off';
  var s=el('button');s.setAttribute('aria-label',T.env);s.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  f.addEventListener('submit',function(e){e.preventDefault();var q=campo.value.trim();if(!q)return;campo.value='';burbuja(q,true);responde(q)});f.appendChild(campo);f.appendChild(s);
  caja.appendChild(h);caja.appendChild(hist);caja.appendChild(f);D.body.appendChild(caja);
  caja.addEventListener('keydown',function(e){if(e.key==='Escape'){e.stopPropagation();cierra()}});
  burbuja(T.hola);opciones(inicio())}
function cierra(){caja.hidden=true;caja.style.display='none';D.documentElement.classList.remove('con-ori');if(origen)origen.focus({preventScroll:true})}
window.LXOri=function(b){origen=b;if(!caja){monta();track('abrir')}else{caja.hidden=false;caja.style.display=''}D.documentElement.classList.add('con-ori');if(matchMedia('(pointer:fine)').matches)campo.focus({preventScroll:true});else hist.focus({preventScroll:true})};
})();
