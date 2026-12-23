# Aviso legal, privacidad y cookies: texto en español y resumen en los otros cuatro idiomas (la página es una sola)
from base import *
from legal_txt import *
from media import js_paginas
ORDEN=('/aviso-legal/','/privacidad/','/cookies/')
def tabla(cab_,filas):
    f=lambda x:x if x.startswith('<mark') else e(x)
    cel=lambda i,x:f'<th scope="row">{f(x)}</th>' if i==0 else f'<td data-c="{e(cab_[i])}">{x if "<mark" in x else e(x)}</td>'
    return '<table class="lg-t"><thead><tr>'+''.join(f'<th scope="col">{e(c)}</th>' for c in cab_)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(cel(i,x) for i,x in enumerate(r_))+'</tr>' for r_ in filas)+'</tbody></table>'
def boton(): return f'<div class="lg-c vd"><p data-ck-estado data-si="{e(CK["si"])}" data-no="{e(CK["no"])}" data-nada="{e(CK["nada"])}" data-bot="{e(CK["bot"])}" data-elige="{e(CK["elige"])}" role="status">{e(CK["nada"])}</p><button class="b" type="button" data-ck-open>{e(CK["elige"])}</button></div>'
def legal(es):
    t,h1,lead,d,bola,cine,B=LEG[es]; m=[(r('/','es'),u('inicio','es')),(None,h1)]
    pend=sum(str(x).count('class="lg-fal"') for x in B)
    c=cabeza('es',m,h1,e(lead),esfera=esf(bola,'(max-width:899px) 72vw, 38vw',True),extra=f'<p class="bl-m"><span>Última actualización</span><span>{FECHA[es]}</span></p>')
    ind=''; o=''; n=0
    for b_ in B:
        if b_[0]=='h': n+=1; ind+=f'<li><a href="#p{n}"><i>{n}</i>{e(b_[1])}</a></li>'; o+=f'<h2 id="p{n}">{n}. {e(b_[1])}</h2>'
        elif b_[0]=='p': o+=f'<p>{b_[1]}</p>'
        elif b_[0]=='ul': o+='<ul class="lg-u">'+''.join(f'<li>{x}</li>' for x in b_[1])+'</ul>'
        elif b_[0]=='t': o+=tabla(b_[1],b_[2])
        elif b_[0]=='ck': o+=boton()
    borr=(f'<div class="lg-b"><b>Borrador pendiente de completar</b><p>Faltan {pend} datos, marcados [así]. Antes de publicarlo como definitivo, conviene que lo revise un profesional jurídico.</p></div>' if pend else '')
    idi='<p class="lg-i">'+''.join(f'<a class="chip" href="#{l}" lang="{l}" hreflang="es">{e(IDIOMAS[l][0])}</a>' for l in IDI if l!='es')+'</p>'
    c+=(f'<section class="s m" data-z="legal"><div class="w gg bl"><nav class="gi" aria-label="En esta página"><p>En esta página</p><ol>{ind}</ol></nav>'
        f'<article class="tx bl-tx lg-x">{borr}<div class="bl-k"><p class="eb">En corto</p>{lis([e(x) for x in CORTO[es]])}</div>{idi}{o}</article></div></section>')
    c+=('<section class="s a" data-z="resumen"><div class="w lg-r">'+''.join(f'<article class="vd vb" id="{l}" lang="{l}" data-ap><h2>{e(IDIOMAS[l][0])}</h2>{lis([e(x) for x in RES[es][l]])}<p class="nota">{e(IDIOMAS[l][1])}</p></article>' for l in IDI if l!='es')+'</div></section>')
    otras=''.join(f'<a class="chip" href="{k}">{e(LEG[k][1])}</a>' for k in ORDEN if k!=es)
    c+=f'<section class="s a j" data-z="cierre"><div class="w lg-f"><h2 class="sub">¿Alguna duda con tus datos?</h2><p>Escríbenos y te lo explica una persona.</p><div class="acc">{b("info@luxera-digital.es","mailto:info@luxera-digital.es",flecha=False)}{bwa("es","Hola, tengo una duda sobre mis datos en luxera-digital.es")}</div><p class="lg-i">{otras}</p></div></section>'
    return pagina(es,'es',t,d,c,ld=grafo(es,'es',t,d,m),noindex=True,js=js_paginas(),cine=cine)
