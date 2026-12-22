"""Contacto y reserva de llamada."""
from base import *
from contacto_txt import K,PASOS
from mapa import mapa
def k_(k,l): return K[k][ix(l)]
def generica(l,n): 
    'preguntas comunes que antes se repetían en todas las páginas: 2 precio, 3 zona, 4 idiomas, 5 permanencia, 6 qué necesitáis, 7 cómo sabré, 8 IA, 9 combinar'
    q=[b for b in H[r('/servicios/diseno-web-marbella/',l)]['b'] if b['t']=='faq'][0]['q']; return [tuple(q[i]) for i in n]
def campos(l,extra=''):
    return (f'<div class="dos"><label class="ca"><span>{u("f-nombre",l)}</span><input name="firstname" autocomplete="name" required data-l="{u("f-nombre",l)}"></label><label class="ca"><span>{u("f-tel",l)}</span><input name="phone" type="tel" inputmode="tel" autocomplete="tel" required data-l="{u("f-tel",l)}"></label></div>{extra}')
def acepto(l): return f'<label class="ck1"><input type="checkbox" required value="ok"><span>{priv(l,"f-acepto")}</span></label>'
def reserva(l):
    op=lambda n,v,c='':f'<label class="op"><input type="radio" name="{n}" value="{e(v)}" required data-l="{e(k_(n,l))}"{c}><span>{e(v)}</span></label>'
    return (f'<section class="s m" id="cita" data-z="reserva"><div class="w">{cab(k_("c-h",l),e(k_("c-p",l)),True)}<div class="cit vd" data-ap><form class="fo" data-cita novalidate data-tipo="reserva" data-msg="{e(k_("c-msg",l))}" data-asunto="{e(k_("c-msg",l))}">'
      f'<fieldset><legend>{e(k_("dia",l))}</legend><div class="ops dias" data-dias data-l="{e(k_("dia",l))}"></div><noscript><p>{e(k_("c-nojs",l))}</p>{bwa(l,k_("c-msg",l),cls="")}</noscript></fieldset>'
      f'<div class="dos"><fieldset><legend>{e(k_("franja",l))}</legend><div class="ops">{"".join(op("franja",k_(x,l)) for x in("f1","f2","f3"))}</div></fieldset><fieldset><legend>{e(k_("como",l))}</legend><div class="ops">{"".join(op("como",k_(x,l)) for x in("v1","v2","v3"))}</div></fieldset></div>'
      f'<fieldset><legend>{e(k_("datos",l))}</legend>{campos(l)}</fieldset>{acepto(l)}<div class="acc"><button class="b" name="canal" value="wa">{e(k_("c-wa",l))}</button><button class="b g" name="canal" value="mail">{e(k_("c-mail",l))}</button></div><p class="av" role="status"></p><p class="nota">{e(u("f-nota",l))}</p><p class="nota" data-cal hidden><a href="#" target="_blank" rel="noopener">{e(k_("c-cal",l))}</a></p></form></div></div></section>')
def mensaje(l):
    ops=''.join(f'<option>{e(ns(k,l))}</option>' for k in SERV)
    ex=(f'<div class="dos"><label class="ca"><span>{u("f-empresa",l)} <small>({u("f-opc",l)})</small></span><input name="company" autocomplete="organization" data-l="{u("f-empresa",l)}"></label><label class="ca"><span>{e(k_("m-serv",l))}</span><select name="tema" data-l="{e(k_("m-serv",l))}"><option>{e(k_("m-nose",l))}</option>{ops}</select></label></div>'
        f'<label class="ca"><span>{u("f-que",l)}</span><textarea name="mensaje" required data-l="{u("f-que",l)}"></textarea></label>')
    return (f'<section class="s" id="mensaje" data-z="mensaje"><div class="w msg"><div><h2>{e(k_("m-h",l))}</h2><p>{e(k_("m-p",l))}</p><p class="nota">{e(u("f-resp",l))}</p><p>{e(k_("ori-p",l))}</p><div class="acc"><button type="button" class="b g" data-ori>{u("ori",l)}</button></div></div>'
      f'<form class="fo vd" novalidate data-tipo="contacto" data-msg="{e(k_("m-msg",l))}" data-asunto="{e(k_("m-msg",l))}">{campos(l,ex)}{acepto(l)}<div class="acc"><button class="b" name="canal" value="wa">{u("f-wa",l)}</button><button class="b g" name="canal" value="mail">{u("f-mail",l)}</button></div><p class="av" role="status"></p></form></div></section>')
def contacto(l):
    t,d=k_('title',l),k_('desc',l); m=[(r('/',l),u('inicio',l)),(None,u('contacto',l))]; url=r('/contacto/',l)
    v=lambda pr,a,b_,c,h,x='':f'<a class="via vd{" pr" if pr else ""}" data-3d="5" href="{e(h)}"{x}><b>{a}</b><span>{e(b_)}</span><span class="en"><span>{e(c)}</span>{F}</span></a>'
    he=(f'<section class="fi cto" data-z="directo">{escena(True)}<div class="w">{migas(l,m)}<h1>{e(k_("h1",l))}</h1><p class="int1">{e(k_("lead",l))}</p><div class="vias">'
        +v(1,'WhatsApp',k_('wa-p',l),u('wa',l),wa(k_('m-msg',l)),' target=_blank rel=noopener')+v(0,u('llamar',l),k_('tel-p',l),'+34 711 29 71 28','tel:+34711297128')+v(0,'Email',k_('mail-p',l),'info@luxera-digital.es','mailto:info@luxera-digital.es')+'</div></div></section>')
    ps=''.join(f'<li class="fa"><h3>{e(a)}</h3><p>{e(b_)}</p></li>' for a,b_ in PASOS[l])
    q=generica(l,(3,4,6,5))
    donde=f'<section class="s n" data-z="mapa"><div class="w don"><div><h2>{e(q[0][0])}</h2><p>{e(q[0][1])}</p><ul class="chs">{chips([(r(f"/zonas/{k}/",l),n) for k,n in ZONAS])}</ul></div>{mapa(l)}</div></section>'
    c=he+reserva(l)+f'<section class="s" data-z="llamada"><div class="w">{cab(k_("q-h",l))}<ol class="fas" data-ap>{ps}</ol></div></section>'+mensaje(l).replace('class="s"','class="s m m2"',1)+donde+faq(l,q[1:])
    ld=grafo(url,l,t,d,m,[ld_faq(q[1:])],tipo='ContactPage')
    dd='/assets/v3/portada-d'; mo='/assets/v3/portada-m'
    pre=(f'<link rel="preload" as="image" type="image/avif" media="(max-width:899px)" imagesrcset="{mo}-720.avif 720w, {mo}.avif 1000w" imagesizes="100vw" fetchpriority="high"><link rel="preload" as="image" type="image/avif" media="(min-width:900px)" imagesrcset="{dd}-1400.avif 1400w, {dd}.avif 2000w" imagesizes="100vw" fetchpriority="high">')
    return pagina('/contacto/',l,t,d,c,ld=ld,pre=pre,js=f'<script defer src="/js/contacto.js?v={V}"></script>')
