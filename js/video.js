/* Un vídeo en su propia página: al tocar una frase salta a ese momento, y la frase que suena se ilumina. */
(function(){
'use strict';
var d=document,vi=d.querySelector('.vp video'),gu=d.querySelector('.vp .vt');if(!vi||!gu)return;
var bs=[].slice.call(gu.querySelectorAll('[data-t]')),ya=false,quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
function track(n){if(window.luxeraTrack)window.luxeraTrack(n,{video:vi.dataset.k,idioma:vi.dataset.i})}
gu.addEventListener('click',function(e){var b=e.target.closest('[data-t]');if(!b)return;
  vi.currentTime=+b.dataset.t+.02;var p=vi.play();if(p&&p.catch)p.catch(function(){});
  var c=vi.getBoundingClientRect();if(c.top<0||c.bottom>innerHeight)vi.scrollIntoView({behavior:quieto?'auto':'smooth',block:'center'})});
vi.addEventListener('timeupdate',function(){var t=vi.currentTime,x=null;bs.forEach(function(b){if(+b.dataset.t<=t+.05)x=b});if(!t&&vi.paused)x=null;
  bs.forEach(function(b){if(b===x)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})});
vi.addEventListener('play',function(){if(!ya){ya=true;track('video_abierto')}});
vi.addEventListener('ended',function(){track('video_visto')});
})();
