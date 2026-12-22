/* Piezas pequeñas de páginas sueltas: la pregunta a una IA, la galería de vídeos, el blog y la lista de la guía. */
(function(){
var d=document,$=function(s,c){return(c||d).querySelector(s)},$$=function(s,c){return[].slice.call((c||d).querySelectorAll(s))};
// lo que preguntaría un cliente, según el sector elegido
var q=$('[data-pregunta]');
if(q)$$('[data-q]').forEach(function(i){i.addEventListener('change',function(){q.classList.add('cam');setTimeout(function(){q.textContent=i.dataset.q;q.classList.remove('cam')},170)})});
})();
