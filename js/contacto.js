/* LuXera Digital · Reserva de llamada: próximos días laborables y franjas.
   Es una solicitud: la manda la persona por WhatsApp o email y se le confirma la hora.
   Si en config.js hay un enlace de calendario (meetingsUrl), se ofrece también. */
(function(){
'use strict';
var D=document,c=D.querySelector('[data-dias]'),C=window.LUXERA_CONFIG||{};if(!c)return;
var L=D.documentElement.lang||'es',f1=new Intl.DateTimeFormat(L,{weekday:'short'}),f2=new Intl.DateTimeFormat(L,{day:'numeric',month:'short'}),f3=new Intl.DateTimeFormat(L,{weekday:'long',day:'numeric',month:'long'});
/* festivos nacionales y de Andalucía de fecha fija: mes-día */
var fes=['1-1','1-6','2-28','5-1','8-15','10-12','11-1','12-6','12-8','12-25'];
var d=new Date(),n=0;d.setHours(12,0,0,0);
while(n<10){d.setDate(d.getDate()+1);var s=d.getDay();if(s===0||s===6||fes.indexOf((d.getMonth()+1)+'-'+d.getDate())>-1)continue;
  var l=D.createElement('label'),i=D.createElement('input'),t=D.createElement('span'),b=D.createElement('b');l.className='op';i.type='radio';i.name='dia';i.required=true;i.value=f3.format(d);i.dataset.l=c.dataset.l;b.textContent=f2.format(d);t.textContent=f1.format(d);t.appendChild(b);l.appendChild(i);l.appendChild(t);c.appendChild(l);n++}
if(C.meetingsUrl){var a=D.querySelector('[data-cal]');a.hidden=false;a.firstChild.href=C.meetingsUrl}
})();
