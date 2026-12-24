# Página 404 y portada en ruso
from base import *
from sueltas_txt import E4,RU
import blog
from servicios import pasos
def rutas(l):
    'todas las páginas de un idioma, para proponer la más parecida: [dirección, nombre, esfera]'
    o=[[rs(k,l),ns(k,l),k] for f in FAM for k in f[2]]+[[rc(k,l),nc(k,l),'cristal'] for k in SECT]
    import sectores
    o+=[[r(f'/sectores/{s}/',l),sectores.nom(s,l),'cristal'] for s in sectores.IMG]
    o+=[[r(f'/zonas/{k}/',l),n,'seo'] for k,n in ZONAS]
    o+=[[r(p,l),u(k,l),q] for k,p,q in(('servicios','/servicios/','equis'),('sectores','/sectores/','cristal'),('zonas','/zonas/','seo'),('cta','/analizar/','equis'),('proyectos','/proyectos/','estrella'),('metodo','/como-trabajamos/','formacion'),('sobre','/sobre-nosotros/','astro'),('planes','/planes/','calculo'),('soluciones','/soluciones/','integraciones'),('blog','/blog/','pluma'),('guia','/guia-gratis/','guia'),('herramientas','/herramientas/','calculo'),('demo','/demo-asistente-ia/','demo'),('videos','/videos/','video'),('chatgpt','/visibilidad-chatgpt-ia/','globo'),('agencia-ia','/agencia-ia-marbella/','equis'),('ia-lux','/ia-en-luxera/','equis'),('contacto','/contacto/','cita'))]
    return o+[[r(blog.ruta(s),l),blog.h1(s,l),'pluma'] for s in blog.POST if blog.sale(s)]
def e404():
    t=E4['es']; es='/404.html'
    ini={l:[r('/',l),r('/analizar/',l),[rs('web',l),rs('asistentes',l),r('/proyectos/',l)]] for l in IDI}
    J={'t':{**{l:{**E4[l],'u':ini[l][0],'a':ini[l][1],'d':ini[l][2]} for l in IDI},'ru':{**E4['ru'],'u':'/ru/','a':wa(RU['wam']),'d':[rs('web','en'),rs('asistentes','en'),r('/proyectos/','en')]}},'r':{l:rutas(l) for l in IDI}}
    de={x[0]:x for x in rutas('es')}
    c=(f'<section class="ph con e4" data-z="error"><div class="w"><div class="ph-g"><div class="ph-t"><p class="e4-n" aria-hidden="true">404</p><h1>{e(t["h"])}</h1><p class="en1">{e(t["p"])}</p><div class="acc">{b(t["ini"],"/",cls="e4-i")}{b(t["cta"],r("/analizar/","es"),"g e4-c")}</div>'
       f'<h2 class="e4-s">{e(t["n"])}</h2>{pes([(de[p][2],p,de[p][1]) for p in ini["es"][2]])}</div><div class="ph-e mu">{mun("sec-beach","(max-width:899px) 72vw, 38vw",True)}</div></div></div></section>'
       f'<script type="application/json" id="d-404">{json.dumps(J,ensure_ascii=False,separators=(",",":"))}</script>')
    return pagina(es,'es','Página no encontrada | LuXera Digital','No encontramos esta página. Vuelve al inicio, mira los servicios o empieza el diagnóstico gratuito.',c,url='/404.html',ld=None,noindex=True,cine=(50,60),alt={},js=f'<script defer src="/js/error.js?v={V}"></script>')
# ---------- portada en ruso ----------
def cab_ru():
    li=''.join(f'<a href="#{i}">{t}</a>' for i,t in RU['nav'])
    return (f'<a class="salto" href="#main">{RU["sal"]}</a><header class="bar" data-z="cabecera"><div class="w"><a class="lg" href="/ru/"><img src="/assets/v3/logo.webp" width="480" height="137" alt="LuXera Digital"></a><nav class="nav" aria-label="{RU["prin"]}">{li}</nav>'
      f'<div class="fin">{idiomas(None,"ru")}<a class="b peq" href="{e(wa(RU["wam"]))}" target="_blank" rel="noopener">WhatsApp</a><button type="button" class="ham" aria-expanded="false" aria-controls="cajon" aria-label="{RU["menu"]}"><i></i><i></i></button></div></div></header>'
      f'<nav class="cajon" id="cajon" aria-label="{RU["prin"]}"><ul>'+''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in RU['nav'])+'</ul></nav>')
def pie_ru():
    w=e(wa(RU['wam']))
    return (f'<footer class="pie" data-z="pie"><div class="w"><div class="g"><div><a class="lg" href="/ru/"><img src="/assets/v3/logo.webp" width="480" height="137" alt="LuXera Digital" loading="lazy"></a><p style="margin-top:1.1rem">{RU["pie"]}</p><p><a href="tel:+34711297128">+34 711 29 71 28</a><br><a href="mailto:info@luxera-digital.es">info@luxera-digital.es</a><br><a href="{IG}" rel="noopener" target="_blank">@luxera.digital.marketing</a></p></div>'
      f'<div class="cols"><div><h2>{RU["idi"]}</h2><ul>'+''.join(f'<li><a href="{r("/",l)}" lang="{l}" hreflang="{l}">{NOMBRE_IDI[l]}</a></li>' for l in IDI)+'</ul></div></div></div>'
      f'<div class="baj"><span>© {HOY.year} LuXera Digital</span>'+''.join(f'<a href="{h}" hreflang="es">{t}</a>' for t,h in RU['leg'])+f'<button type="button" data-ck-open>{RU["cfg"]}</button></div></div></footer>'
      f'<nav class="mov" data-z="movil" aria-label="Быстрая связь"><a class="b" href="{w}" target="_blank" rel="noopener">{RU["wa"]}</a><a class="ic" href="tel:+34711297128" aria-label="{RU["tel"]}">{I_TEL}</a></nav>')
def ruso():
    R=RU; w=wa(R['wam']); en=lambda k:rs(R['url'][k],'en') if not R['url'][k].startswith('/') else r(R['url'][k],'en')
    c=(f'<section class="ph con lar" data-z="cabeza"><div class="w"><div class="ph-g"><div class="ph-t"><h1>{R["h1"]}</h1><p class="en1">{R["lead"]}</p><div class="acc">{b(R["wa"],w,ext=True)}{b(R["an"],r("/analizar/","en"),"g")}</div></div><div class="ph-e" data-lente=".7">{esf("equis","(max-width:899px) 72vw, 38vw",True)}</div></div></div></section>')
    c+=(f'<section class="s a" id="uslugi" data-z="servicios"><div class="w">{cab(R["sh"],R["sp"],True)}<div class="tcs" data-ap>'+''.join(f'<a class="tc vd" data-3d="6" href="{en(k)}" hreflang="en"><div class="tc-i cielo">{esf(k)}</div><div class="tc-t"><h3>{t}</h3><p>{d}</p><span class="en"><span>{R["ver"]}</span>{F}</span></div></a>' for k,t,d in R['s'])+'</div></div></section>')
    c+=f'<section class="s m" id="kak" data-z="metodo"><div class="w">{cab(R["kh"],R["kp"],True)}{pasos("en",R["k"])}<p class="nota" style="margin-top:1.8rem">{R["resp"]}</p></div></section>'
    c+=faq('en',[(q,e(a)) for q,a in R['q']],R['qh']).replace('<section class="s"','<section class="s" id="voprosy"',1)
    v=''.join(f'<a class="via vd vb{" pr" if n==0 else ""}" data-3d="5" href="{e(h)}"{x}><b>{t}</b><span>{d}</span><span class="en"><span>{bt}</span>{F}</span></a>' for n,((t,d,bt),h,x) in enumerate(zip(R['v'],(w,'tel:+34711297128','mailto:info@luxera-digital.es'),(' target=_blank rel=noopener','',''))))
    c+=f'<section class="fi" id="kontakt" data-z="cierre"><div class="w"><div class="fi-x" data-equis></div><h2 data-ap>{R["ch"]}</h2><p class="int1" data-ap>{R["cp"]}</p><div class="vias" data-ap>{v}</div></div></section>'
    n=negocio('en'); n['knowsLanguage']=list(IDI)
    ld={'@context':'https://schema.org','@graph':[n,{'@type':'WebPage','@id':DOM+'/ru/#pagina','url':DOM+'/ru/','name':R['t'],'description':R['d'],'inLanguage':'ru','about':{'@id':DOM+'/#org'}},{'@type':'FAQPage','inLanguage':'ru','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in R['q']]}]}
    return pagina('/ru/','ru',R['t'],R['d'],c,url='/ru/',ld=ld,alt=ALT['/'],cine=(60,141),cab_=cab_ru(),pie_=pie_ru())
