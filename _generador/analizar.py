"""Diagnóstico interactivo /analizar/."""
from base import *
from analizar_txt import A,DIM,Q,P,OTRO,FQ
from hoy import HAZ
def a_(k,l): return A[k][ix(l)]
def datos(l):
    i=ix(l)
    dol=lambda xs:[{'q':t[l][0],'h':t[l][1],'x':t[l][2],'y':HAZ[s[0]][i],'v':list(s)} for s,t in xs]
    return {'t':{k:a_(k,l) for k in A if k not in('title','desc','miga','h1','lead','q-h','q-p','nojs','v-h','v-p','v-l','v-b','v-n')},
      'dims':list(DIM),'s':[{'k':k,'n':nc(k,l),'d':dol(DOL[k])} for k in SECT]+[{'k':'otro','n':a_('otro',l),'d':dol(OTRO)}],
      'q':[{'k':k,'d':d,'p':p[i],'o':[[o[i],n] for o,n in ops]} for k,d,p,ops in Q],
      'p':{k:{'v':list(v),'h':h[i],'w':w[i],'y':y[i]} for k,(v,h,w,y) in P.items()},
      'v':{k:[ns(k,l),rs(k,l)] for k in SERV},'cita':r('/contacto/',l)+'#cita'}
def diagnostico(l):
    i=ix(l); titulo,desc=a_('title',l),a_('desc',l)
    cols=''.join(f'<li data-d="{k}"><i><b></b></i><span>{e(v[0][i])}</span><small class="oculto">{e(a_("np",l))}</small></li>' for k,v in DIM.items())
    m=[(r('/',l),u('inicio',l)),(None,a_('miga',l))]
    c=(f'<section class="an" data-z="diagnostico"><div class="an-i">{escena(True)}</div><div class="w an-g"><div class="an-c"><p class="eb">{e(a_("miga",l))}</p><h1>{e(a_("h1",l))}</h1><p class="an-l">{e(a_("lead",l))}</p>'
       f'<div class="acc"><button type="button" class="b" data-an hidden>{e(a_("empezar",l))}{F}</button></div><p class="nota">{e(a_("sin",l))}</p><noscript><p>{e(a_("nojs",l))}</p>{bwa(l,u("wa-diag",l),cls="")}</noscript></div>'
       f'<div class="lz-c"><p class="oculto" id="lz-t">{e(a_("dim-h",l))}</p><ol class="lz" aria-labelledby="lz-t">{cols}</ol></div></div></section>'
       f'<section class="s n an-r" id="resultado" data-z="resultado" hidden><div class="w"></div></section>'
       f'<section class="s luz" data-z="medir"><div class="w vel"><div><h2>{e(a_("v-h",l))}</h2><p>{e(a_("v-p",l))}</p></div><form class="fo" data-vel novalidate><label class="ca"><span>{e(a_("v-l",l))}</span><input type="text" inputmode="url" name="web" autocomplete="url" autocapitalize="none" spellcheck="false" required></label><button class="b">{e(a_("v-b",l))}{F}</button><p class="av" role="status"></p><p class="nota">{e(a_("v-n",l))}</p><div class="vel-r" hidden></div></form></div></section>'
       f'<section class="s m" data-z="que-miramos"><div class="w">{cab(a_("q-h",l),e(a_("q-p",l)),True)}<ol class="fas" data-ap>'+''.join(f'<li class="fa"><h3>{e(v[0][i])}</h3><p>{e(v[1][i])}</p></li>' for v in DIM.values())+'</ol></div></section>'
       +faq(l,FQ[l])
       +f'<script type="application/json" id="d-an">{json.dumps(datos(l),ensure_ascii=False,separators=(",",":")).replace("</","<"+chr(92)+"/")}</script>')
    ld=grafo(r('/analizar/',l),l,titulo,desc,m,[{'@type':'WebApplication','name':a_('miga',l),'url':DOM+r('/analizar/',l),'applicationCategory':'BusinessApplication','operatingSystem':'Web','inLanguage':l,'isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'EUR'},'provider':{'@id':DOM+'/#org'}},ld_faq(FQ[l])])
    d='/assets/v3/portada-d'; mo='/assets/v3/portada-m'
    pre=(f'<link rel="preload" as="image" type="image/avif" media="(max-width:899px)" imagesrcset="{mo}-720.avif 720w, {mo}.avif 1000w" imagesizes="100vw" fetchpriority="high"><link rel="preload" as="image" type="image/avif" media="(min-width:900px)" imagesrcset="{d}-1400.avif 1400w, {d}.avif 2000w" imagesizes="100vw" fetchpriority="high">')
    return pagina('/analizar/',l,titulo,desc,c,ld=ld,pre=pre,js=f'<script defer src="/js/analizar.js?v={V}"></script>')
