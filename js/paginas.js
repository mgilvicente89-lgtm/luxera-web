/* Piezas de páginas sueltas: la pregunta a una IA, la galería de vídeos, la prueba del asistente y la guía. */
(function(){
'use strict';
var d=document,W=window,H=d.documentElement,LX=W.LX||{},L=H.lang||'es',quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,c){return(c||d).querySelector(s)}
function $$(s,c){return[].slice.call((c||d).querySelectorAll(s))}
function track(n,p){if(W.luxeraTrack)W.luxeraTrack(n,p||{})}
function dato(id){var x=d.getElementById(id);return x?JSON.parse(x.textContent):null}
function hasta(x){x.scrollIntoView({behavior:quieto?'auto':'smooth',block:'start'})}

/* ---------- lo que preguntaría un cliente, según el sector elegido ---------- */
var q=$('[data-pregunta]');
if(q)$$('[data-q]').forEach(function(i){i.addEventListener('change',function(){q.classList.add('cam');setTimeout(function(){q.textContent=i.dataset.q;q.classList.remove('cam')},170)})});

/* ---------- vídeos: filtros, vista previa y reproductor ---------- */
var V=dato('d-vi'),dl=$('.vdl');
if(V&&dl&&dl.showModal){
  var fichas=$$('.vc'),lista=$('.vg'),cu=$('.vcu'),mas=$('.vm'),fo=$('.vfs'),vi=$('video',dl),guion=$('.vt',dl),actual='',vino=null;
  var filtro=function(){var t=fo.elements.tema.value,i=fo.elements.idi.value,n=0,todo=!!(t||i);
    fichas.forEach(function(f){var si=(!t||f.dataset.tema===t)&&(!i||f.dataset.idi===i);f.hidden=!si;if(si)n++});
    if(todo)lista.classList.add('todo');else if(!lista.dataset.ab)lista.classList.remove('todo');
    mas.hidden=lista.classList.contains('todo');cu.textContent=n>1?cu.dataset.n.replace('{n}',n):cu.dataset[n];return n};
  fo.addEventListener('change',function(){filtro();track('videos_filtro',{tema:fo.elements.tema.value||'todos',idioma:fo.elements.idi.value||'todos'})});
  fo.addEventListener('submit',function(e){e.preventDefault()});
  $('[data-todo]').addEventListener('click',function(){lista.dataset.ab=1;lista.classList.add('todo');mas.hidden=true;var s=$('[data-mas] a',lista);if(s)s.focus({preventScroll:true})});
  $$('[data-ir]').forEach(function(b){b.addEventListener('click',function(){fo.elements.tema.value=b.dataset.ir;filtro();hasta($('#galeria'))})});
  filtro();
  var orden=function(){return fichas.filter(function(f){return !f.hidden}).map(function(f){return $('a',f).dataset.vid})};
  var pinta=function(k,suena){var v=V.v[k],l=v.l,otro=l!==L;actual=k;
    $('[data-tm]',dl).textContent=v.m+' · '+V.n[l];$('h2',dl).textContent=v.t;$('[data-tx]',dl).textContent=v.p;
    $('[data-tr]',dl).textContent=otro?V.de[l]:'';
    guion.textContent='';v.c.forEach(function(c){var li=d.createElement('li'),b=d.createElement('button'),i=d.createElement('i'),s=Math.floor(c[0]);b.type='button';b.dataset.t=c[0];i.textContent=Math.floor(s/60)+':'+('0'+s%60).slice(-2);b.appendChild(i);b.appendChild(d.createElement('span')).textContent=c[1];li.appendChild(b);guion.appendChild(li)});
    var kw=$('.vdl-k',dl);kw.hidden=!v.k;if(v.k){var a=$('[data-kw]',dl);a.textContent=V.kw.replace('{k}',v.k);a.href=LX.wa(V.wa.replace('{t}',v.t).replace('{k}',v.k))}
    var sv=$('[data-sv]',dl);sv.href=v.s[1];$('span',sv).textContent=v.s[0];
    vi.textContent='';vi.poster='/assets/v3/vid/'+k+'.webp';
    (otro?[[L,1],[l,0]]:[[l,0]]).forEach(function(x){var t=d.createElement('track');t.kind=x[0]===l?'captions':'subtitles';t.srclang=x[0];t.label=V.n[x[0]];t.src='/assets/videos/subs/'+k+'-'+x[0]+'.vtt';if(x[1])t.default=true;vi.appendChild(t)});
    vi.src='/assets/videos/v'+k+'.mp4';vi.load();$('.vdl-t',dl).scrollTop=0;$('.vdl-c',dl).scrollTop=0;
    if(suena){var p=vi.play();if(p&&p.catch)p.catch(function(){})}
    history.replaceState(history.state,'','#v'+k);track('video_abierto',{video:k,idioma:l})};
  var abre=function(k,b,suena){if(!V.v[k])return;vino=b||d.activeElement;$$('video[data-v]').forEach(function(x){x.pause()});if(!dl.open)dl.showModal();pinta(k,suena);$('h2',dl).focus({preventScroll:true})};
  d.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-vid]');if(!b||b===d.body||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();abre(b.dataset.vid,b,true)});
  dl.addEventListener('click',function(e){var b=e.target.closest('[data-pa],[data-t],.vdl-x');
    if(e.target===dl||b&&b.classList.contains('vdl-x'))return dl.close();if(!b)return;
    if(b.dataset.t!=null){vi.currentTime=+b.dataset.t+.02;var p=vi.play();if(p&&p.catch)p.catch(function(){});return}
    var o=orden(),n=o.indexOf(actual);if(n<0){o=fichas.map(function(f){return $('a',f).dataset.vid});n=o.indexOf(actual)}pinta(o[(n+ +b.dataset.pa+o.length)%o.length],true)});
  vi.addEventListener('timeupdate',function(){var t=vi.currentTime,x=null;$$('[data-t]',guion).forEach(function(b){if(+b.dataset.t<=t+.05)x=b});$$('[aria-current]',guion).forEach(function(b){if(b!==x)b.removeAttribute('aria-current')});if(x&&(!vi.paused||t>0))x.setAttribute('aria-current','true')});
  vi.addEventListener('ended',function(){track('video_visto',{video:actual})});
  dl.addEventListener('close',function(){vi.pause();vi.removeAttribute('src');vi.textContent='';vi.load();history.replaceState(history.state,'',location.pathname+location.search);if(vino&&vino.focus)vino.focus({preventScroll:true});$$('video[data-v]').forEach(function(x){if(x.src&&!x.dataset.pa&&!quieto){var p=x.play();if(p&&p.catch)p.catch(function(){})}})});
  var h=(location.hash.match(/^#v?(\d\d)$/)||[])[1];if(h)abre(h,null,false);
  // al pasar el ratón, la ficha se mueve sin sonido
  if(!quieto&&matchMedia('(hover:hover) and (pointer:fine)').matches&&!(navigator.connection&&navigator.connection.saveData))
    $$('.vc a').forEach(function(a){var es,v;
      a.addEventListener('pointerenter',function(){es=setTimeout(function(){v=d.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.src=a.getAttribute('href');v.setAttribute('aria-hidden','true');v.addEventListener('playing',function(){v.classList.add('ve')});a.insertBefore(v,$('.vc-p',a));var p=v.play();if(p&&p.catch)p.catch(function(){})},260)});
      a.addEventListener('pointerleave',function(){clearTimeout(es);if(v){v.pause();v.removeAttribute('src');v.load();v.remove();v=null}})});
}

/* ---------- prueba un asistente: solo se carga al pulsar ---------- */
var P=dato('d-de'),caja=$('[data-demo]');
if(P&&caja){
  var bo=$('[data-abre]',caja),es_=$('.dm-e',caja),id=(W.LUXERA_CONFIG||{}).elevenAgentId,puesto=null;
  var falla=function(){if(puesto)return;puesto='no';bo.disabled=false;es_.textContent=P.fuera+' ';var a=d.createElement('a');a.href='https://elevenlabs.io/app/talk-to?agent_id='+encodeURIComponent(id);a.target='_blank';a.rel='noopener';a.textContent=P.otra;es_.appendChild(a);track('demo_asistente',{estado:'fallo'})};
  if(!id)caja.hidden=true;
  bo.addEventListener('click',function(){
    if(puesto==='si'){es_.textContent=P.ya;return}
    puesto=null;bo.disabled=true;es_.textContent=P.abriendo;track('demo_asistente',{estado:'abre'});
    var w=d.createElement('elevenlabs-convai');w.setAttribute('agent-id',id);w.setAttribute('override-language',H.lang);w.setAttribute('default-expanded','true');w.setAttribute('placement','bottom-right');w.setAttribute('text-contents',JSON.stringify(P.t));
    var tope=setTimeout(falla,9000),s=d.createElement('script');s.src='https://unpkg.com/@elevenlabs/convai-widget-embed';s.async=true;s.onerror=function(){clearTimeout(tope);falla()};d.head.appendChild(s);
    customElements.whenDefined('elevenlabs-convai').then(function(){clearTimeout(tope);puesto='si';H.classList.add('con-luxy');d.body.appendChild(w);bo.disabled=false;es_.textContent=P.ya})});
}
$$('[data-copia]').forEach(function(b){b.addEventListener('click',function(){var o=$('.dm-c'),f=b.dataset.copia?$(b.dataset.copia):b;track('texto_copiado',{pagina:location.pathname});navigator.clipboard.writeText(f.textContent.trim()).then(function(){o.textContent='';setTimeout(function(){o.textContent=o.dataset.ok},40)},function(){var r=d.createRange();r.selectNodeContents(f);var s=getSelection();s.removeAllRanges();s.addRange(r)})})});

/* ---------- blog: cada artículo aparece solo cuando llega su fecha, y filtro por tema ---------- */
var ah=new Date(),hoy=ah.getFullYear()+'-'+('0'+(ah.getMonth()+1)).slice(-2)+'-'+('0'+ah.getDate()).slice(-2);
$$('[data-pub]').forEach(function(x){if(x.dataset.pub<=hoy){x.hidden=false;x.removeAttribute('data-pub')}});
var bg=$('[data-blog]');
if(bg){
  /* el hueco grande es para el artículo más reciente que ya ha salido; el que estaba pasa a la lista */
  var gr=$$('template[data-gr]',bg).filter(function(t){return t.dataset.gr<=hoy})[0],an=$('[data-pub="9"]',bg);
  if(gr&&an){
    var vi=$('.bl-d',bg),nu=gr.content.firstElementChild,ha=vi.getAttribute('href'),hn=nu.getAttribute('href'),li=$('.bl-g a[href="'+hn+'"]',bg).parentNode;
    $$('a[href="'+ha+'"]').forEach(function(a){if(!a.closest('.bl-g'))a.setAttribute('href',hn)});
    vi.dataset.tema=nu.dataset.tema;vi.innerHTML=nu.innerHTML;
    an.hidden=false;an.removeAttribute('data-pub');li.hidden=true;li.dataset.pub='9';
  }
  var bf=$('.bl-f',bg),bc=$$('[data-tema]',bg).filter(function(x){return !x.dataset.pub}),bn=$('.vcu',bg);
  var criba=function(){var t=bf.elements.tema.value,n=0;bc.forEach(function(x){var si=!t||x.dataset.tema===t;x.hidden=!si;if(si)n++});bn.textContent=n===1?bn.dataset[1]:bn.dataset.n.replace('{n}',n);$$('[data-cero]',bg).forEach(function(x){x.hidden=n>0||x.dataset.cero!==t})};
  bf.addEventListener('change',function(){criba();track('blog_filtro',{tema:bf.elements.tema.value||'todos'})});
  bf.addEventListener('submit',function(e){e.preventDefault()});
  $$('[data-ir]').forEach(function(b){b.addEventListener('click',function(){bf.elements.tema.value=b.dataset.ir;criba();hasta($('#articulos'))})});
  criba();
}

/* ---------- guía: lista de diez puntos, guardada solo en este navegador ---------- */
var G=dato('d-gu'),gu=$('[data-guia]');
if(G&&gu){
  var cs=$$('.gk input',gu),as=$('.ast',gu),ok=$('.gl-o',gu),pi=$('[data-pide]',gu),cero=$('[data-cero]',gu),hecho=false;
  try{JSON.parse(localStorage.getItem('luxera-guia')||'[]').forEach(function(n){if(cs[n])cs[n].checked=true})}catch(e){}
  var cuenta=function(){var si=cs.filter(function(c){return c.checked}).length,n=si+'/'+cs.length,no=cs.filter(function(c){return !c.checked}).map(function(c){return '- '+c.parentNode.textContent.trim()});
    as.style.setProperty('--v',(si/cs.length).toFixed(3));as.style.setProperty('--n',Math.max(3,n.length));$$('[data-n]',as).forEach(function(b){b.textContent=n});if(si)as.classList.add('va');else as.classList.remove('va');
    ok.textContent=no.length?'':G.ok;pi.href=LX.wa(no.length?G.wa+'\n'+no.join('\n'):G.wo);cero.hidden=!si;return si};
  gu.addEventListener('change',function(){var si=cuenta();try{localStorage.setItem('luxera-guia',JSON.stringify(cs.map(function(c,i){return c.checked?i:-1}).filter(function(i){return i>=0})))}catch(e){}if(si===cs.length&&!hecho){hecho=true;track('guia_completa')}});
  pi.addEventListener('click',function(){track('generate_lead',{method:'guia'})});
  cero.addEventListener('click',function(){cs.forEach(function(c){c.checked=false});try{localStorage.removeItem('luxera-guia')}catch(e){}cuenta();cs[0].focus()});
  cuenta();
}
/* ---------- cookies: qué has elegido, siempre al día ---------- */
var ce=$('[data-ck-estado]');
if(ce){var cp=function(){var v=null;try{v=JSON.parse(localStorage.getItem('luxera-consent')||'null')}catch(e){}ce.textContent=v?(v.a||v.m?ce.dataset.si:ce.dataset.no):ce.dataset.nada;$('[data-ck-open]',ce.parentNode).textContent=v?ce.dataset.bot:ce.dataset.elige};cp();d.addEventListener('lx:ck',cp)}

/* índice que marca por dónde vas (guía, artículos y legales) */
var ind=$$('.gi a[href^="#"]');
if(ind.length&&W.IntersectionObserver){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;ind.forEach(function(a){if(a.getAttribute('href')==='#'+e.target.id)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})})},{rootMargin:'-22% 0px -62% 0px'});
  ind.forEach(function(a){var x=d.getElementById(a.getAttribute('href').slice(1));if(x)io.observe(x)})}
})();
