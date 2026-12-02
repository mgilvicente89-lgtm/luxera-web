/* LuXera Digital · Reserva de sesión estratégica (HubSpot Meetings). Se muestra solo si meetingsUrl está en config.js */
(function(){function go(){var s=document.getElementById('lxBook'),C=window.LUXERA_CONFIG||{},u=(C.meetingsUrl||'').trim();if(!s||!/^https:\/\/meetings[\w.-]*\.hubspot\.com\//.test(u))return;
var c=s.querySelector('.lx-bk-cal'),d=document.createElement('div');d.className='meetings-iframe-container';d.setAttribute('data-src',u+(u.indexOf('?')<0?'?':'&')+'embed=true');c.appendChild(d);
var sc=document.createElement('script');sc.src='https://static.hsappstatic.net/MeetingsEmbed/ex/MeetingsEmbedCode.js';sc.async=true;document.body.appendChild(sc);s.hidden=false;
window.addEventListener('message',function(e){if(String(e.origin).indexOf('hubspot.com')<0)return;if(e.data&&e.data.meetingBookSucceeded){try{if(window.fbq)fbq('track','Schedule');if(window.gtag)gtag('event','generate_lead',{method:'reserva_sesion'})}catch(x){}}})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
