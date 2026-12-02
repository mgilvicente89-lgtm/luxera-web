/* Servicios: tarjetas en recuadros + detalle en ventana (sustituye al acordeón) */
(function(){
var dlg;
function box(){if(dlg)return dlg;dlg=document.createElement('dialog');dlg.className='lx-svm';dlg.innerHTML='<button type="button" class="lx-svm-x" aria-label="Cerrar">×</button><div class="lx-svm-c"></div>';document.body.appendChild(dlg);
dlg.addEventListener('click',function(e){if(e.target===dlg||e.target.closest('.lx-svm-x'))dlg.close()});return dlg}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('#svGrid a[data-go],#svGrid a[href^="#svc-"]');if(!a)return;
var id=a.dataset.go||a.getAttribute('href').slice(1),d=document.getElementById(id);if(!d)return;e.preventDefault();e.stopPropagation();
var b=box(),c=b.querySelector('.lx-svm-c'),t=d.querySelector('.sc-n b'),s=d.querySelector('.sc-n small'),body=d.querySelector('.sc-b');
c.innerHTML='';var h=document.createElement('h3');h.textContent=t?t.textContent:'';c.appendChild(h);if(s){var p=document.createElement('p');p.className='lx-svm-s';p.textContent=s.textContent;c.appendChild(p)}
if(body){c.appendChild(body)}
b.addEventListener('close',function r(){if(body)d.appendChild(body);b.removeEventListener('close',r)});
b.showModal?b.showModal():b.setAttribute('open','')},true);
})();
