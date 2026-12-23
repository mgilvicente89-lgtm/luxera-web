/* LuXera Digital · Página 404: habla el idioma de la dirección que falló y propone las páginas más parecidas */
(function(){
'use strict';
var d=document,H=d.documentElement,x=d.getElementById('d-404');if(!x)return;
var J=JSON.parse(x.textContent),ru='';try{ru=decodeURIComponent(location.pathname).toLowerCase()}catch(e){ru=location.pathname.toLowerCase()}
var m=ru.match(/^\/(en|de|nl|fr|ru)(?:\/|$)/),l=m?m[1]:'es',T=J.t[l],P=J.r[l]||J.r.en;
function $(s){return d.querySelector(s)}
function pon(a,t){var n=[].filter.call(a.childNodes,function(x){return x.nodeType===3&&x.textContent.trim()})[0],s=a.querySelector('span');if(n)n.textContent=t+' ';else (s||a).textContent=t}
function sin(t){return t.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()}
function trozos(t){return sin(t).split(/[^a-z0-9]+/).filter(function(w){return w.length>2&&!/^(html|index|marbella|the|and|fur|und|for|van|een|het|para|con|los|las|del|des|les|pour|your|php)$/.test(w)})}
function nota(q,p){var c=trozos(p[0]+' '+p[1]),n=0;q.forEach(function(w){var v=0;c.forEach(function(z){if(z===w)v=3;else if(v<2&&w.length>4&&z.length>4&&z.slice(0,5)===w.slice(0,5))v=2});n+=v});return n/Math.sqrt(c.length)}
/* idioma */
if(l!=='es'){
  H.lang=l;H.classList.add('otra');d.title=T.h+' | LuXera Digital';
  $('h1').textContent=T.h;$('.ph .en1').textContent=T.p;
  var lg=$('.bar .lg');if(lg)lg.href=T.u;
  [].forEach.call(d.querySelectorAll('.bar .b,.mov .b,.e4-c'),function(a){a.href=T.a;pon(a,T.cta)});
  var i=$('.e4-i');i.href=T.u;pon(i,T.ini);
  var bi=$('.idi button');if(bi)[].forEach.call(bi.childNodes,function(n){if(n.nodeType===3)n.textContent=l.toUpperCase()});
}
/* sugerencias */
var q=trozos(ru),S=P.map(function(p){return[nota(q,p),p]}).filter(function(a){return a[0]>=.9}).sort(function(a,b){return b[0]-a[0]}).slice(0,3).map(function(a){return a[1]}),hay=S.length>0;
if(!hay)S=P.filter(function(p){return T.d.indexOf(p[0])>-1});
$('.e4-s').textContent=hay?T.s:T.n;
var ul=$('.e4 .pes');ul.textContent='';
S.forEach(function(p){var li=d.createElement('li'),a=d.createElement('a'),im=d.createElement('img');a.className='pe';a.href=p[0];im.src='/assets/v3/esf/'+p[2]+'-p.webp';im.width=im.height=144;im.alt='';a.appendChild(im);a.appendChild(d.createTextNode(p[1]));li.appendChild(a);ul.appendChild(li)});
if(window.luxeraTrack)window.luxeraTrack('pagina_404',{ruta:location.pathname.slice(0,90),sugerencias:hay?S.length:0});
})();
