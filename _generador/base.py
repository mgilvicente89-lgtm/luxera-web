"""Piezas comunes: rutas entre idiomas, cabecera, menús, pie, cierre, imágenes y datos estructurados."""
import json,os,re,html,sys,datetime,hashlib
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.dirname(AQUI); sys.path.insert(0,AQUI+'/textos')
from comun import IDI,SERV,FAM,SECT,NOMBRE_IDI
from ui import U
from dolores import DOL
DOM='https://luxera-digital.es'; V='12'; HOY=datetime.date(2026,12,28)
VOG='3'   # imágenes para compartir: súbelo cuando cambien, para que WhatsApp, Facebook y LinkedIn no enseñen la de antes
from seo_txt import TIT,DES,HER,CAMBIA,IA_NEG
_h=open(AQUI+'/contenido/heredado.json',encoding='utf-8').read()
for _a,_b in CAMBIA: _h=_h.replace(_a,_b)
H=json.loads(_h)
for _p,_d in HER.items(): H[_p].update(_d)
WA='https://wa.me/34711297128'; RES_URL='https://maps.google.com/maps?cid=15179975795793820584'
IG='https://www.instagram.com/luxera.digital.marketing/'
PERFILES=[IG,'https://www.facebook.com/profile.php?id=61595652124054','https://www.linkedin.com/company/luxera-digital-marketing/',RES_URL]   # los mismos que la ficha de Google
HORAS={'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday'],'opens':'09:00','closes':'20:00'}   # el horario de la ficha de Google
def e(s): return html.escape(str(s),quote=True)
def u(k,l): return U[k][IDI.index(l)]
def ix(l): return IDI.index(l)
def wa(t): 
    from urllib.parse import quote
    return WA+'?text='+quote(t,safe='')
# ---------- rutas ----------
ALT={}      # ruta ES -> {idioma: ruta}
for p,d in H.items():
    es=d['alt'].get('es')
    if d['lang']=='es' and es: ALT.setdefault(es,{})['es']=es
    if d['lang'] in IDI and es: ALT.setdefault(es,{})[d['lang']]=p
for p,d in H.items():
    if d['lang']=='es' and p not in ALT: ALT[p]={'es':p}
CONSUL='/sectores/consultores-premium/'
ALT['/']['ru']='/ru/'   # la portada en ruso, hermana de las otras cinco
ALT[CONSUL]={'es':CONSUL,'en':'/en/sectors/premium-consultants/','de':'/de/branchen/premium-berater/','nl':'/nl/sectoren/premium-consultants/','fr':'/fr/secteurs/consultants-haut-de-gamme/'}
MARCA='/servicios/branding-marbella/'
ALT[MARCA]={'es':MARCA,'en':'/en/services/branding-marbella/','de':'/de/leistungen/branding-marbella/','nl':'/nl/diensten/branding-marbella/','fr':'/fr/services/branding-marbella/'}
for _l in IDI:
    _t,_h1,_d=IA_NEG[_l if _l!='es' else '/agencia-ia-marbella/']; H[ALT['/agencia-ia-marbella/'][_l]].update(title=_t,h1=_h1,desc=_d)
SANP='/zonas/san-pedro-alcantara/'
ALT[SANP]={'es':SANP,'en':'/en/areas/san-pedro-alcantara/','de':'/de/regionen/san-pedro-alcantara/','nl':'/nl/regios/san-pedro-alcantara/','fr':'/fr/zones/san-pedro-alcantara/'}
def r(es,l):
    a=ALT.get(es)
    if not a: raise KeyError(es)
    return a.get(l) or a['es']
def rs(k,l): return r('/servicios/'+SERV[k][0]+'/',l)
def rc(k,l): return r('/sectores/'+SECT[k][0]+'/',l)
def ns(k,l): return SERV[k][1][ix(l)]
def nc(k,l): return SECT[k][2][ix(l)]
SERV_DE={v[0]:k for k,v in SERV.items()}; SECT_DE={v[0]:k for k,v in SECT.items()}
ESDE={p:es for es,a in ALT.items() for p in a.values()}   # cualquier ruta -> su ruta en español
def enes(p):
    'nombre en español de la última parte de una ruta en cualquier idioma'
    return ESDE.get(p,p).rstrip('/').split('/')[-1]
def sinm(t): return re.sub(r'\s*[|·]\s*LuXera Digital\s*$','',t)
def tit(t):
    'título de página: la marca al final solo si cabe entera en Google'
    b=sinm(t); return b+' | LuXera Digital' if len(b)<=47 else b
VECES={}
for d in H.values():
    for b in d['b']:
        if b['t']=='faq':
            for q in b['q']: VECES[d['lang'],q[0]]=VECES.get((d['lang'],q[0]),0)+1
def propias(q,l):
    'preguntas propias de la página: se quitan las que estaban copiadas en decenas de páginas'
    return [(a,c) for a,c in q if VECES.get((l,a),0)<4]
# servicios fuera de la lista de 12: siguen accesibles, fuera de menús y del índice de Google hasta que María confirme
EXTRA={'conserjeria-ia-hospitality','crm-gestion-clientes','optimizacion-conversion','reputacion-digital'}
ZONAS=[('marbella','Marbella'),('san-pedro-alcantara','San Pedro Alcántara'),('puerto-banus','Puerto Banús'),('estepona','Estepona'),('benahavis','Benahavís'),('mijas','Mijas'),('fuengirola','Fuengirola'),('benalmadena','Benalmádena'),('malaga','Málaga'),('sotogrande','Sotogrande')]
# ---------- iconos ----------
F='<svg class="f" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CH='<svg viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M1 1.5l5 5 5-5"/></svg>'
I_WA='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.2a9.7 9.7 0 0 0-8.3 14.8L2.3 21.8l4.9-1.3A9.7 9.7 0 1 0 12 2.2Zm0 1.8a7.9 7.9 0 1 1-4.2 14.6l-.3-.2-2.8.8.8-2.8-.2-.3A7.9 7.9 0 0 1 12 4Zm-3 3.8c-.2 0-.5.1-.7.3-.3.3-1 1-1 2.4s1 2.7 1.2 2.9c.1.2 2 3.1 4.9 4.2 2.4 1 2.9.8 3.4.7.5 0 1.7-.7 1.9-1.3.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3l-1.9-.9c-.3-.1-.5-.2-.7.1l-.9 1.1c-.1.2-.3.2-.6.1-.3-.2-1.2-.5-2.3-1.4-.8-.8-1.4-1.7-1.6-2-.1-.2 0-.4.2-.5l.4-.5.3-.5v-.5L10 8.300c-.2-.5-.4-.5-.6-.5H9Z"/></svg>'
I_TEL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.500 3.500h3l1.500 4-2 1.500a12 12 0 0 0 6 6l1.500-2 4 1.500v3a2 2 0 0 1-2.200 2A17 17 0 0 1 4.500 5.700a2 2 0 0 1 2-2.200Z"/></svg>'
EST='<svg viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M10 1.600l2.600 5.300 5.800.8-4.200 4.100 1 5.800L10 14.900l-5.200 2.700 1-5.800L1.600 7.700l5.800-.8L10 1.600Z"/></svg>'
ESTR='<span class="es" aria-hidden="true">'+EST*5+'</span>'
# ---------- botones ----------
def b(txt,href,cls='',ev='',ext=False,flecha=True):
    return f'<a class="b{" "+cls if cls else ""}" href="{e(href)}"{f" data-ev={ev}" if ev else ""}{" target=_blank rel=noopener" if ext else ""}>{e(txt)}{F if flecha else ""}</a>'
def bdiag(l,txt=None,cls='',q=''): return b(txt or u('cta-pedir',l),r('/analizar/',l)+q,cls,'cta_diagnostico')
def bwa(l,msg,txt=None,cls='g'): return b(txt or u('wa',l),wa(msg),cls,ext=True,flecha=False)
def enl(txt,href,cls=''): return f'<a class="en{cls}" href="{e(href)}"><span>{e(txt)}</span>{F}</a>'
# ---------- imágenes ----------
def existe(p): return os.path.exists(RAIZ+p)
def im(src,alt='',sizes='(max-width:700px) 92vw, 46vw',ya=False,w=1200,h=900):
    'imagen de /assets/lx con su versión -w de 1200'
    base=src[:-5] if src.endswith('.webp') else None; ss=''
    if base and existe(base+'-w.webp'): ss=f' srcset="{base}.webp 720w, {base}-w.webp 1200w" sizes="{sizes}"'
    return f'<img src="{src}"{ss} width="{w}" height="{h}" alt="{e(alt)}"{" fetchpriority=high" if ya else " loading=lazy"} decoding="async">'
def esf(k,sizes='(max-width:700px) 62vw, 22vw',ya=False,alt=''):
    'esfera de cristal de cada servicio o recurso (assets/v3/esf)'
    n='/assets/v3/esf/'+k
    return (f'<picture><source type="image/avif" srcset="{n}-360.avif 360w, {n}-720.avif 720w" sizes="{sizes}">'
            f'<img src="{n}.webp" width="720" height="720" alt="{e(alt)}"{"" if ya else " loading=lazy"} decoding="async"></picture>')
def esfp(k): return f'<picture><source type="image/avif" srcset="/assets/v3/esf/{k}-p.avif"><img src="/assets/v3/esf/{k}-p.webp" width="144" height="144" alt="" loading="lazy" decoding="async"></picture>'
def mun(img,sizes='(max-width:700px) 74vw, 24vw',ya=False,alt=''):
    'mundo de cristal de cada sector (assets/v3/mun), hecho con su foto'
    n='/assets/v3/mun/'+img; g=f', {n}-960.avif 960w' if existe(n+'-960.avif') else ''
    return (f'<picture><source type="image/avif" srcset="{n}-360.avif 360w, {n}-640.avif 640w{g}" sizes="{sizes}">'
            f'<img src="{n}.webp" width="640" height="640" alt="{e(alt)}"{"" if ya else " loading=lazy"} decoding="async"></picture>')
def pes(xs): return '<ul class="pes">'+''.join(f'<li><a class="pe" href="{h}">{esfp(k)}{e(t)}</a></li>' for k,h,t in xs)+'</ul>'
# ---------- el mundo de fondo: qué tramo del viaje (0 a 141) recorre cada página ----------
# cada página empieza y acaba en una estación: son los puntos de los que hay foto (assets/v3/uni). FOCO: qué parte de la foto importa, de izquierda a derecha
PARADAS=(0,6,12,18,24,30,36,42,48,54,60,66,72,78,84,90,96,102,108,114,120,126,132,141)
FOCO=(.833,.67,.63,.66,.67,.68,.68,.68,.68,.68,.675,.67,.66,.66,.66,.67,.67,.66,.64,.62,.64,.66,.67,.67)
def cinta(r):
    'r: desde y hasta dónde; con cuatro números, los dos últimos son los del móvil (donde el texto taparía lo que se ve en el ordenador)'
    a,z,b,y=(min(PARADAS,key=lambda e_:abs(e_-x)) for x in (tuple(r)*2)[:4]); i=PARADAS.index(a); n='/assets/v3/uni/'; k=f'{a:03d}'; mv=(b,y)!=(a,z)
    return (f'<div class="cine" aria-hidden="true" data-r="{a},{z}"{f' data-m="{b},{y}"' if mv else ""}><picture><source media="(max-aspect-ratio: 7/10) and (max-width: 700px)" type="image/avif" srcset="{f'{n}m-{b:03d}.avif' if b else f'{n}m-000-800.avif 800w, {n}m-000.avif 1080w" sizes="max(100vw, 50vh)'}"><source type="image/avif" srcset="{n}d-{k}-1600.avif 1600w, {n}d-{k}.avif 2560w" sizes="max(100vw, 178vh)">'
            f'<img src="{n}d-{k}.webp" width="1600" height="900" alt="" fetchpriority="high" decoding="async" style="--f:{FOCO[i]}{";--g:0%" if a<1 else ""}{";--gm:50%" if a<1<b else ""}"></picture><canvas></canvas></div>')
# ---------- cabecera ----------
def idiomas(es,l):
    a=ALT.get(es,{}) if es else {}
    o=''.join(f'<li><a href="{a.get(k) or r("/",k)}" lang="{k}" hreflang="{k}"{" aria-current=true" if k==l else ""}>{NOMBRE_IDI[k]}</a></li>' for k in IDI)+f'<li><a href="/ru/" lang="ru" hreflang="ru"{" aria-current=true" if l=="ru" else ""}>Русский</a></li>'
    return f'<div class="idi"><button type="button" data-panel aria-expanded="false" aria-controls="idi"><span class="oculto">{"Язык" if l=="ru" else u("idioma",l)}: </span>{l.upper()}{CH}</button><ul id="idi">{o}</ul></div>'
def m1(txt,href,small=''): return f'<a href="{href}">{e(txt)}{f"<small>{e(small)}</small>" if small else ""}</a>'
def col(t,items): return f'<div><b>{e(t)}</b>{"".join(items)}</div>'
RECUR=[('leer',('Aprender','Learn','Lernen','Leren','Apprendre'),['blog','guia','videos']),('probar',('Probar','Try','Ausprobieren','Proberen','Essayer'),['cta','herramientas','demo']),
       ('ia',('Entender la IA','Understand AI','KI verstehen','AI begrijpen','Comprendre l’IA'),['chatgpt','agencia-ia','ia-lux','ia-resp']),('eleg',('Elegir','Choose','Auswählen','Kiezen','Choisir'),['planes','soluciones','metodo'])]
REC_URL={'blog':'/blog/','guia':'/guia-gratis/','videos':'/videos/','cta':'/analizar/','herramientas':'/herramientas/','demo':'/demo-asistente-ia/','chatgpt':'/visibilidad-chatgpt-ia/','agencia-ia':'/agencia-ia-marbella/','ia-lux':'/ia-en-luxera/','ia-resp':'/uso-responsable-ia/','planes':'/planes/','soluciones':'/soluciones/','metodo':'/como-trabajamos/'}
def accion(es,l,cls):
    'botón fijo: lleva al diagnóstico, y en la propia página del diagnóstico, a reservar llamada'
    if es=='/analizar/': return f'<a class="{cls}" href="{r("/contacto/",l)}#cita" data-ev="cta_reserva">{u("reservar",l)}</a>'
    return f'<a class="{cls}" href="{r("/analizar/",l)}" data-ev="cta_diagnostico">{u("cta",l)}</a>'
def cabecera(es,l):
    i=ix(l); act=lambda p:' aria-current=page' if es==p else ''
    ms=''.join(col(f[0][i],[m1(ns(k,l),rs(k,l)) for k in f[2]]) for f in FAM)
    ks=list(SECT); mc=col(u('sectores',l),[m1(nc(k,l),rc(k,l)) for k in ks[:4]])+col(' ',[m1(nc(k,l),rc(k,l)) for k in ks[4:]]+[m1(u('todos-sect',l),r('/sectores/',l))])
    z=[m1(n,r(f'/zonas/{k}/',l)) for k,n in ZONAS]; mc+=col(u('zonas',l),z[:5])+col(' ',z[5:])
    mr=''.join(col(t[i],[m1(u(k,l),r(REC_URL[k],l)) for k in ks2]) for _,t,ks2 in RECUR)
    pn=lambda k,idp:f'<button type="button" data-panel aria-expanded="false" aria-controls="{idp}">{u(k,l)}{CH}</button>'
    mega=lambda idp,c,pie='':f'<div class="mega" id="{idp}"><div class="c4">{c}</div>{pie}</div>'
    pie=f'<p class="mp"><span>{u("mega-serv",l)}</span>{enl(u("cta",l),r("/analizar/",l))}</p>'
    dr=lambda k,ls:f'<li><details><summary>{u(k,l)}</summary><ul>{"".join("<li>"+x+"</li>" for x in ls)}</ul></details></li>'
    al=lambda k,p:f'<li><a href="{r(p,l)}">{u(k,l)}</a></li>'
    caj=(dr('servicios',[m1(ns(k,l),rs(k,l)) for f in FAM for k in f[2]])+dr('sectores',[m1(nc(k,l),rc(k,l)) for k in ks]+[m1(u('todos-sect',l),r('/sectores/',l))])
         +al('proyectos','/proyectos/')+al('metodo','/como-trabajamos/')+al('sobre','/sobre-nosotros/')
         +dr('recursos',[m1(u(k,l),r(REC_URL[k],l)) for k in('blog','guia','herramientas','demo','videos','chatgpt','planes','soluciones')])+dr('zonas',z)+al('contacto','/contacto/'))
    return (f'<a class="salto" href="#main">{u("saltar",l)}</a><header class="bar" data-z="cabecera"><div class="w"><a class="lg" href="{r("/",l)}"><img src="/assets/v3/logo.webp" width="480" height="137" alt="LuXera Digital"></a>'
      f'<nav class="nav" aria-label="{u("principal",l)}">{pn("servicios","m-s")}{pn("sectores","m-c")}<a href="{r("/proyectos/",l)}"{act("/proyectos/")}>{u("proyectos",l)}</a><a href="{r("/como-trabajamos/",l)}"{act("/como-trabajamos/")}>{u("metodo",l)}</a><a href="{r("/sobre-nosotros/",l)}"{act("/sobre-nosotros/")}>{u("sobre",l)}</a>{pn("recursos","m-r")}<a class="x" href="{r("/contacto/",l)}"{act("/contacto/")}>{u("contacto",l)}</a></nav>'
      f'<div class="fin">{idiomas(es,l)}{accion(es,l,"b peq")}<button type="button" class="ham" aria-expanded="false" aria-controls="cajon" aria-label="{u("menu",l)}"><i></i><i></i></button></div>'
      f'{mega("m-s",ms,pie)}{mega("m-c",mc)}{mega("m-r",mr)}</div></header><nav class="cajon" id="cajon" aria-label="{u("principal",l)}"><ul>{caj}</ul></nav>')
# ---------- cierre y pie ----------
def cierre(l,h=None,p=None,q=''):
    v=lambda pr,t,d,bt,href,ext='':f'<a class="via vd vb{" pr" if pr else ""}" data-3d="5" href="{e(href)}"{ext}><b>{u(t,l)}</b><span>{u(d,l)}</span><span class="en"><span>{bt}</span>{F}</span></a>'
    return (f'<section class="fi" data-z="cierre"><div class="w"><div class="fi-x" data-equis></div><h2 data-ap>{e(h or u("fin-h",l))}</h2><p class="int1" data-ap>{e(p or u("fin-p",l))}</p><div class="vias" data-ap>'
      +v(1,'via1','via1-p',u('via1-b',l),r('/analizar/',l)+q,' data-ev=cta_diagnostico')+v(0,'via2','via2-p','+34 711 29 71 28',wa(u('wa-diag',l)),' target=_blank rel=noopener')+v(0,'via3','via3-p',u('via3-b',l),r('/contacto/',l)+'#cita',' data-ev=cta_reserva')+'</div></div></section>')
def leg_(p,l): return p+('' if l=='es' else '#'+l)   # los legales están en español, con un resumen en cada idioma
def priv(l,k): return f'{u(k,l)} <a href="{leg_("/privacidad/",l)}">{u("polpriv",l)}</a>.'
def pie(l,es):
    li=lambda t,h,x='':f'<li><a href="{h}"{x}>{e(t)}</a></li>'
    c1=''.join(li(ns(k,l),rs(k,l)) for f in FAM for k in f[2]); c2=''.join(li(nc(k,l),rc(k,l)) for k in SECT)+li(u('todos-sect',l),r('/sectores/',l))
    c3=''.join(li(n,r(f'/zonas/{k}/',l)) for k,n in ZONAS)
    c4=''.join(li(u(k,l),r(p,l)) for k,p in(('sobre','/sobre-nosotros/'),('metodo','/como-trabajamos/'),('proyectos','/proyectos/'),('planes','/planes/'),('soluciones','/soluciones/'),('blog','/blog/'),('guia','/guia-gratis/'),('herramientas','/herramientas/'),('demo','/demo-asistente-ia/'),('videos','/videos/'),('chatgpt','/visibilidad-chatgpt-ia/'),('contacto','/contacto/')))
    nl=(f'<div class="nl"><h2>{u("nl-h",l)}</h2><p>{u("nl-p",l)}</p><form class="fo" novalidate data-msg="{e(u("nl-msg",l))}" data-tipo="newsletter"><label class="ca"><span>{u("email",l)}</span><input type="email" name="email" autocomplete="email" required data-l="Email"></label>'
        f'<label class="ck1"><input type="checkbox" required value="ok"><span>{priv(l,"nl-c")}</span></label><button class="b g" name="canal" value="wa">{u("nl-b",l)}</button><p class="av" role="status"></p></form></div>')
    leg=''.join(f'<a href="{h}">{u(k,l)}</a>' for k,h in(('aviso',leg_('/aviso-legal/',l)),('priv',leg_('/privacidad/',l)),('cook',leg_('/cookies/',l)),('ia-resp',r('/uso-responsable-ia/',l))))
    return (f'<footer class="pie" data-z="pie"><div class="w"><div class="g"><div><a class="lg" href="{r("/",l)}"><img src="/assets/v3/logo.webp" width="480" height="137" alt="LuXera Digital" loading="lazy"></a><p style="margin-top:1.1rem">{u("pie-p",l)}</p>'
      f'<p><a href="tel:+34711297128">+34 711 29 71 28</a><br><a href="mailto:info@luxera-digital.es">info@luxera-digital.es</a><br><a href="{IG}" rel="noopener" target="_blank">@luxera.digital.marketing</a></p>{nl}</div>'
      f'<div class="cols"><div><h2>{u("servicios",l)}</h2><ul>{c1}</ul></div><div><h2>{u("sectores",l)}</h2><ul>{c2}</ul></div><div><h2>{u("zonas",l)}</h2><ul>{c3}</ul></div><div><h2>{u("agencia",l)}</h2><ul>{c4}</ul></div></div></div>'
      f'<div class="baj"><span>© {HOY.year} LuXera Digital</span>{leg}<button type="button" data-ck-open>{u("cfg-ck",l)}</button></div></div></footer>'
      f'<nav class="mov" data-z="movil" aria-label="{u("rapido",l)}">{accion(es,l,"b")}<a class="ic" href="{e(wa(u("wa-diag",l)))}" target="_blank" rel="noopener" aria-label="WhatsApp">{I_WA}</a><a class="ic" href="tel:+34711297128" aria-label="{u("llamar",l)}">{I_TEL}</a></nav>'
      f'<button type="button" class="ori-b" data-ori data-z="orientador">{esfp("equis")}<span>{u("ori",l)}</span></button>')
# ---------- datos estructurados ----------
def negocio(l='es'):
    i=ix(l)
    return {'@type':['Organization','ProfessionalService'],'@id':DOM+'/#org','name':'LuXera Digital','url':DOM+'/','logo':{'@type':'ImageObject','url':DOM+'/assets/icons-site/icon-512.png','width':512,'height':512},
      'image':DOM+'/assets/og/luxera-digital.jpg','slogan':u('claim',l),'description':u('pie-p',l),'email':'info@luxera-digital.es','telephone':'+34711297128',
      'address':{'@type':'PostalAddress','addressLocality':'Marbella','addressRegion':'Málaga','addressCountry':'ES'},
      'areaServed':[{'@type':'City' if k not in('puerto-banus','sotogrande','san-pedro-alcantara') else 'Place','name':n} for k,n in ZONAS]+[{'@type':'AdministrativeArea','name':'Costa del Sol'}],'knowsLanguage':list(IDI),'sameAs':PERFILES,'hasMap':RES_URL,'openingHoursSpecification':HORAS,
      'contactPoint':{'@type':'ContactPoint','contactType':'customer service','telephone':'+34711297128','email':'info@luxera-digital.es','availableLanguage':list(IDI)},
      'founder':{'@type':'Person','@id':DOM+'/#maria-gil','name':'María Gil','jobTitle':('Fundadora y directora creativa','Founder and creative director','Gründerin und Kreativdirektorin','Oprichter en creatief directeur','Fondatrice et directrice de création')[i],'url':DOM+r('/sobre-nosotros/',l),'image':DOM+'/assets/v3/maria.webp','worksFor':{'@id':DOM+'/#org'}}}
def catalogo(l): return {'@type':'OfferCatalog','name':u('servicios',l),'itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':ns(k,l),'url':DOM+rs(k,l),'description':SERV[k][2][ix(l)]}} for f in FAM for k in f[2]]}
_LL=set()
def locales_ld():
    if not _LL: _LL.update(r(x,l) for l in IDI for x in ('/contacto/','/zonas/','/sobre-nosotros/',*(f'/zonas/{k}/' for k,_ in ZONAS)))
    return _LL
def grafo(url,l,titulo,desc,mig=None,extra=(),inicio=False,tipo='WebPage'):
    titulo=tit(TIT[url]) if url in TIT else titulo; desc=DES.get(url,desc)
    g=[{'@type':tipo,'@id':DOM+url+'#page','url':DOM+url,'name':titulo,'description':desc,'inLanguage':l,'isPartOf':{'@id':DOM+'/#web'},'about':{'@id':DOM+'/#org'}}]
    if inicio or url in locales_ld():   # la portada, Contacto y las páginas de zona llevan los datos completos del negocio
        n=negocio(l); n.update({'hasOfferCatalog':catalogo(l)} if inicio else {}); g=[n,{'@type':'WebSite','@id':DOM+'/#web','url':DOM+'/','name':'LuXera Digital','inLanguage':list(IDI),'publisher':{'@id':DOM+'/#org'}}]+g
    else: g+=[{'@type':'WebSite','@id':DOM+'/#web','url':DOM+'/','name':'LuXera Digital'}]; g.append({'@type':['Organization','ProfessionalService'],'@id':DOM+'/#org','name':'LuXera Digital','url':DOM+'/','telephone':'+34711297128','image':DOM+'/assets/og/luxera-digital.jpg','address':{'@type':'PostalAddress','addressLocality':'Marbella','addressRegion':'Málaga','addressCountry':'ES'},'sameAs':PERFILES})
    if mig: g.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':n+1,'name':t,**({'item':DOM+h} if h else {'item':DOM+url})} for n,(h,t) in enumerate(mig)]})
    return {'@context':'https://schema.org','@graph':g+list(extra)}
def ld_faq(q): return {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':re.sub('<[^>]+>','',c)}} for a,c in q]}
# ---------- página completa ----------
OGK=re.compile(r'class="ph-e[^>]*>(?!<span class="tri">)<picture><source[^>]*?srcset="/assets/v3/(?:esf|mun)/(.+?)-\d+\.avif')
def og_de(c):
    'imagen para compartir: la esfera o el mundo que preside la página'
    m=OGK.search(c); p=f'/assets/og/{m.group(1)}.jpg' if m else ''; return p if p and existe(p) else '/assets/og/luxera-digital.jpg'
TODAS=set(); VIDEOS={}; NOINDEX=set()   # para el mapa del sitio
def pagina(es,l,titulo,desc,cuerpo,url=None,og=None,ld=None,noindex=False,css='',js='',pre='',cls='',og_tipo='website',alt=None,cine=(0,40),cab_='',pie_=''):
    url=url or r(es,l); a=alt if alt is not None else ALT.get(es,{}); titulo=tit(TIT[url]) if url in TIT else titulo; desc=DES.get(url,desc); (NOINDEX if noindex else TODAS).add(url)
    hl=''.join(f'<link rel="alternate" hreflang="{k}" href="{DOM+a[k]}">' for k in (*IDI,'ru') if k in a) if len(a)>1 else ''
    if hl: hl+=f'<link rel="alternate" hreflang="x-default" href="{DOM+a["es"]}">'
    og=DOM+(og or og_de(cuerpo))+'?v='+VOG; loc={'es':'es_ES','en':'en_GB','de':'de_DE','nl':'nl_NL','fr':'fr_FR','ru':'ru_RU'}[l]
    lc=l if l in IDI else 'en'
    return (f'<!doctype html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><script>document.documentElement.className="js"</script>'
      f'<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{"noindex,follow" if noindex else "index,follow,max-image-preview:large,max-snippet:-1"}">'
      f'<link rel="canonical" href="{DOM+url}">{hl}<meta property="og:type" content="{og_tipo}"><meta property="og:site_name" content="LuXera Digital"><meta property="og:locale" content="{loc}"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{DOM+url}"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(sinm(titulo))}"><meta name="twitter:card" content="summary_large_image">'
      f'<meta name="theme-color" content="#2a1d15"><link rel="icon" href="/favicon.ico?v=2" sizes="any"><link rel="icon" href="/assets/icons-site/favicon-32.png?v=2" type="image/png" sizes="32x32"><link rel="apple-touch-icon" href="/assets/icons-site/apple-touch-icon.png?v=2">'
      f'<link rel="preload" href="/assets/fonts/syne-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>{pre}'
      f'<style>@media (prefers-reduced-motion:no-preference){{@view-transition{{navigation:auto}}}}</style><link rel="stylesheet" href="/css/lx.css?v={V}">{css}<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False,separators=(",",":")) if ld else "{}"}</script>'
      f'<script defer src="/config.js"></script><script defer src="/js/lx.js?v={V}"></script>{js}<script defer src="/js/universo.js?v={V}"></script></head>\n<body{f" class={cls}" if cls else ""}{f' data-vid="{e(u("vid",lc))}"' if "data-v=" in cuerpo else ""}>{cinta(cine)}{cab_ or cabecera(es,lc)}\n<main id="main">{cuerpo}</main>\n{pie_ or pie(lc,es)}</body></html>\n')
# ---------- titulares que nunca se cortan: ancho de la palabra más larga, en veces el cuerpo de letra ----------
ANCHO=json.load(open(AQUI+'/contenido/anchos.json',encoding='utf-8'))['800']
def ancho(t,l=''):
    t=html.unescape(re.sub('<[^>]+>',' ',t))
    if l=='fr': t=re.sub(r' ([:;?!»])',r'·\1',t).replace('« ','«·')   # en francés van pegados (véase frances)
    ws=[w for x in t.split() for w in ([x] if l=='fr' and len(re.sub(r'·.*','',x))<16 else re.findall('[^-/]+[-/]?',x))]
    return max([sum(ANCHO.get(c,700) for c in w)/1000-.035*len(w) for w in ws] or [1])
def encaja(h,l=''):
    def f(m):
        if '--k' in m.group(2) or 'class="dt' in m.group(2): return m.group(0)
        k=ancho(m.group(3),l); st=f'--k:{k+.12:.2f}'
        if k<7: return m.group(0)
        a=m.group(2); a=a.replace('style="',f'style="{st};') if 'style="' in a else a+f' style="{st}"'
        return f'<{m.group(1)}{a}>{m.group(3)}</{m.group(1)}>'
    return re.sub(r'<(h1|h2)((?:\s[^>]*)?)>(.*?)</\1>',f,h,flags=re.S)
# ---------- titulares con dos cuerpos: una parte abre en grande (.tg) y la otra sigue en pequeño (.tm). El texto no cambia ----------
# palabras por las que se puede partir un titular: fuertes (que, para, sin…), suaves (artículos y pronombres), copulativas y las que nunca (de)
PARTE={
 'es':('que para sin con en a al antes cuando donde si por desde hasta hechas hechos quien aunque pero mientras','el la los las un una unos unas te se me nos le lo tu tus su sus no ya más','y e o','de del'),
 'en':('that for without with in on at to before when where if by from until who while but so than into around which','the a an your you we our it its is are not no they them','and or','of'),
 'de':('für ohne mit in im an am auf bei beim vor bevor wenn wo aus bis durch wer während aber damit dass weil als zu zum zur über nach so','der die das den dem ein eine einen einem einer Ihr Ihre Ihren Ihrem Sie wir uns sich nicht es ist sind','und oder','des von vom'),
 'fr':('que qui pour sans avec en dans à au aux avant quand où si par depuis mais sur chez entre dès','le la les un une vous votre vos nous notre nos se ne elle il','et ou','de du des'),
 'nl':('die dat voor zonder met in op bij voordat wanneer waar als door vanaf tot wie maar om naar over aan uit','de het een u je uw jouw we ons zich niet is zijn','en of','van')}
PARTE={l:[set(x.lower().split()) for x in v] for l,v in PARTE.items()}
FIJOS=json.load(open(AQUI+'/contenido/titulares.json',encoding='utf-8'))   # los que van a mano: «uno|dos», «uno<|dos» si el grande es el segundo, «» si va entero en grande y null si va entero en mediano
JUNTO=re.compile(r'(?:con|with|mit|avec|met) (?:l’)?(?:IA|AI|KI)\b',re.I)   # «vídeos con IA» es una sola cosa
CANAL=re.compile(r'(?:en|on|in|at|auf|bei|sur|dans|op|bij|to) (?:Google|Instagram|ChatGPT|WhatsApp|Meta|IA|AI|KI)\b')
LUGAR=r'(?:Marbella|San Pedro Alcántara|Mijas|Sotogrande|Puerto Banús|Estepona|Benahavís|Fuengirola|Benalmádena|Málaga)'
ZONA=re.compile(r'(.{6,34}) ((?:en|in|à) '+LUGAR+r'(?: ?\?)?)')        # «Lo que hacemos» en pequeño y «en Mijas» en grande
HORA=re.compile(r'(Son las \S+|It’s \S+ pm|Es ist \S+ Uhr,|Het is \S+ uur|Il est \d+ h \d+) (.+)')
def total(t): return sum(310 if c==' ' else ANCHO.get(c,700) for c in t)/1000-.035*len(t)
def parte(t,l):
    'dónde se parte: devuelve (grande, pequeño, orden) o None'
    if FIJOS.get(t):
        x=FIJOS[t]
        a,b=re.split(r'<?\|',x); return (b.strip(),a.strip(),1) if '<|' in x else (a.strip(),b.strip(),0)
    if t in FIJOS or l not in PARTE: return None
    m=HORA.fullmatch(t)
    if m: return (m.group(1),m.group(2),0)
    fu,su,co,nu=PARTE[l]; fun=fu|su|co|nu; w=t.split(' '); mejor=(12,None)
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:]); L,Z=len(a),w[i-1]; r=w[i].lower().strip('«¿¡"')
        limpio=re.sub(r'[^\w’\'-]','',Z).lower() or (re.sub(r'\W','',w[i-2]).lower() if i>1 and Z in ':?!»' else '')
        if limpio in fun or not limpio or not any(len(re.sub(r'\W','',x))>3 and x.lower() not in fun for x in w[:i]): continue
        if re.search(r'[.?!:…]$',Z): p=100
        elif Z.endswith(','):
            x=b.split(' ')   # «web, redes y campañas»: una enumeración no se parte
            if r not in co and any(y.lower() in co for y in x[1:3]) or re.search(r',.*,',a): continue
            p=80
        elif r in fu:
            if JUNTO.match(b): continue
            p=36 if CANAL.match(b) else 60
        elif re.match(r"(?:l|qu|s|n|c)[’']",r): p=40
        elif r in su: p=36
        elif r in co: p=20 if ',' not in a else 0
        else: continue
        p-=max(0,L-24)*3+max(0,8-L)*5+max(0,8-len(b))*4+.4*abs(L-17)
        if p>mejor[0]: mejor=(p,(a,b,0))
    return mejor[1]
def con_(at,c): return at.replace('class="',f'class="{c} ') if 'class="' in at else re.sub(r' class=([\w-]+)',f' class="{c} \\1"',at) if ' class=' in at else at+f' class="{c}"'
from blog_txt import BT as _BT
APOYO={*U['faq'],*U['relac'],*_BT['mas']}   # títulos de apoyo: siempre en pequeño
def dos(h,l):
    def f(m):
        n,at,t=m.group(1),m.group(2),m.group(3).strip()
        if '--k' in at or re.search(r'class="?(?:eb|sub|i|h3|e4-s|oculto)\b',at): return m.group(0)
        x=html.unescape(t); 
        if n=='h2' and len(x)>76: return m.group(0)
        if x in APOYO: return f'<{n}{con_(at,"dp")}>{t}</{n}>'
        v=lambda y:f'--k:{ancho(y,l)+.12:.2f};--t:{total(y):.1f}'
        def con(c,st=''):
            a=con_(at,c); return a+(f' style="{st}"' if st and 'style=' not in a else '')
        z=ZONA.fullmatch(x) if n=='h2' and x not in FIJOS else None
        if not z and ((len(x)<=24 and x not in FIJOS) or FIJOS.get(x)=='' or re.fullmatch('Was wir in '+LUGAR+' machen',x)): return f'<{n}{con("du",v(x))}>{t}</{n}>'
        p=(z.group(2),z.group(1),1) if z else parte(x,l)
        if not p: return f'<{n}{con("dm",v(x))}>{t}</{n}>'
        G,P=f'<span class="tg" style="{v(p[0])}">{e(p[0])}</span>',f'<span class="tm">{e(p[1])}</span>'
        k=ancho(x,l)
        return f'<{n}{con("dt",f"--k:{k+.12:.2f}" if k>=6.5 else "")}>{P+" "+G if p[2] else G+" "+P}</{n}>'
    return re.sub(r'<(h1|h2)((?:\s[^>]*)?)>([^<]+)</\1>',f,h)
def frances(h):
    'espacio fijo antes de : ; ? ! » y tras «, y palabras con guion que no se parten en los titulares'
    def t(x): return re.sub(r'« ','«\u00a0',re.sub(r' ([:;?!»])','\u00a0\\1',x))
    def tit(m): return m.group(1)+re.sub(r"(>|^)([^<]+)",lambda n:n.group(1)+re.sub(r"[\w’']+(?:-[\w’']+)+[.,]?",lambda y:f'<span class="nb">{y.group(0)}</span>' if len(y.group(0))<15 else y.group(0),n.group(2)),m.group(2))+m.group(3)
    tr=re.split(r'(<(?:script|style)\b[\s\S]*?</(?:script|style)>)',h)
    for i,x in enumerate(tr):
        if i%2: tr[i]=t(x) if re.match(r'<script[^>]*type="application/(?:ld\+)?json"',x) else x
        else: tr[i]=re.sub(r'(<h[123][^>]*>)([\s\S]*?)(</h[123]>)',tit,re.sub(r'(>)([^<]+)',lambda m:m.group(1)+t(m.group(2)),x))
    return ''.join(tr)
# ---------- palabras muy largas (alemán y neerlandés): si no caben en su línea, se parten por donde toca ----------
LARGAS={'de':'Angebots|anfrage Angebots|anfragen Anreise|informationen Antwort|geschwindigkeit automati|sieren Besichtigungs|termin Buchungs|bestätigung Eigentümer|bericht Eigentümer|berichte Ferien|vermietung Ferien|wohnungen Gesundheits|daten Immobilien|agenturen Immobilien|marketing Immobilien|verwaltung Innen|architektur Kampagnen|qualität Kauf|interessenten Marken|positionierung Maß|geschneidertes meist|verkauften meist|verkauftes Produktions|firmen Reservierungs|anrufe Reservierungs|assistent Sichtbarkeits|karte Sprach|assistent Sprach|assistentin Telefon|assistent unbe|antwortet Unternehmens|profil Urteils|vermögen Verantwortungs|volle Verantwortungs|voller veröffentlichungs|fertig Veröffent|lichung wahr|genommen Vertriebs|automatisierung Villen|renovierung',
 'nl':'aankomst|informatie advocaten|kantoren automati|seren beschikbaar|heid besparings|calculator campagne|kwaliteit content|verbeteringen eigenaars|rapport gezondheids|gegevens interieur|ontwerp Merk|positionering offerte|aanvraag onbe|antwoord oordeels|vermogen premium|sectoren productie|bedrijven Reactie|snelheid reserverings|assistent spraak|assistent stem|assistent Tandarts|praktijken telefoon|assistent vaccinatie|herinneringen vakantie|appartementen vakantie|verhuur Vastgoed|beheer Vastgoed|marketing zichtbaarheids|kaart'}
def largas(h,l):
    d={w.replace('|','').lower():w.index('|') for w in LARGAS[l].split()}
    r=re.compile(r'(?<![\w-])((?:[A-Za-zÀ-ÿ]+-)?)('+'|'.join(sorted(d,key=len,reverse=True))+r')([.,:;?!]*)(?![\w-])',re.I)
    def p(m): i=d[m.group(2).lower()]; return f'<span class="pl">{m.group(1)}{m.group(2)[:i]}&shy;{m.group(2)[i:]}{m.group(3)}</span>'
    def t(m): return m.group(1)+re.sub(r'(>|^)([^<]+)',lambda n:n.group(1)+r.sub(p,n.group(2)),m.group(2))+m.group(3)
    tr=re.split(r'(<(?:script|style)\b[\s\S]*?</(?:script|style)>)',h)
    return ''.join(x if i%2 else re.sub(r'(<h[1-4]\b[^>]*>)([\s\S]*?)(</h[1-4]>)',t,x) for i,x in enumerate(tr))
# fecha de cada página: solo cambia cuando cambia lo que se lee en ella (título, descripción, texto y enlaces), no con los estilos ni con la cabecera
FECHAS_=RAIZ+'/_generador/contenido/fechas.json'
FE=json.load(open(FECHAS_,encoding='utf-8')) if os.path.exists(FECHAS_) else {}
def huella(h):
    m=re.search(r'<main.*?</main>',h,re.S); t=re.sub(r'<(script|style|svg)\b.*?</\1>',' ',m[0] if m else h,flags=re.S)
    q=[x[1] for x in re.finditer(r'(?:<title>|<meta name="description" content=")([^<"]*)',h)]+sorted(set(re.findall(r'href="([^"]+)"',t)))
    return hashlib.sha1(re.sub(r'\s+',' ',html.unescape('|'.join(q)+re.sub(r'<[^>]+>',' ',t)).replace('\u00ad','')).encode()).hexdigest()[:12]
def fecha(url,h):
    n=huella(h)
    if url not in FE or FE[url][0]!=n: FE[url]=[n,str(HOY)]
    return FE[url][1]
def guarda_fechas():
    with open(FECHAS_,'w',encoding='utf-8') as f: f.write('{\n'+',\n'.join(f'{json.dumps(k,ensure_ascii=False)}:{json.dumps(v)}' for k,v in sorted(FE.items()) if k in TODAS)+'\n}\n')
def escribe(url,h):
    l=url[1:3] if url[3:4]=='/' else 'es'
    h=dos(h,l)
    if l=='fr': h=frances(h)
    h=encaja(h,l)
    if url[:4] in ('/de/','/nl/'): h=largas(h,url[1:3])
    f=fecha(url,h); h=re.sub(r'@@MOD:([\d-]+)@@',lambda m:max(f,m[1]),h)
    p=RAIZ+(url+'index.html' if url.endswith('/') else url); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(h)
# ---------- piezas de contenido ----------
def cab(h,p='',dos=False,tag='h2',ide=''): return f'<div class="cab{" dos" if dos else ""}" data-ap><{tag}{f" id={ide}" if ide else ""}>{e(h)}</{tag}>{f"<p>{p}</p>" if p else ""}</div>'
def faq(l,q,h=None,p=''): 
    return f'<section class="s" data-z="faq"><div class="w fqg">{cab(h or u("faq",l),p)}<div class="fqs" data-ap>'+''.join(f'<details class="fq"><summary>{e(a)}</summary><div><p>{c}</p></div></details>' for a,c in q)+'</div></div></section>'
def migas(l,m): return f'<nav class="mig" aria-label="{u("miga",l)}"><ol>'+''.join(f'<li><a href="{h}">{e(t)}</a></li>' if h else f'<li aria-current="page">{e(t)}</li>' for h,t in m)+'</ol></nav>'
def cabeza(l,m,h1,lead,eb='',acc='',media='',esfera='',mundo='',extra=''):
    'esfera: bola de cristal que refracta el fondo · mundo: bola con la foto de un sector dentro · media: imagen en marco de cristal'
    tx=f'<div class="ph-t">{f"<p class=eb>{e(eb)}</p>" if eb else ""}<h1>{e(h1)}</h1><p class="en1">{lead}</p>{f"<div class=acc>{acc}</div>" if acc else ""}{extra}</div>'
    d=f'<div class="ph-e" data-lente=".7">{esfera}</div>' if esfera else f'<div class="ph-e mu">{mundo}</div>' if mundo else f'<div class="ph-m"><figure data-3d="7">{media}</figure></div>' if media else ''
    return f'<section class="ph{" con" if esfera or mundo else "" if media else " sin"}{" lar" if len(h1)>46 else ""}" data-z="cabeza"><div class="w">{migas(l,m)}<div class="ph-g">{tx}{d}</div></div></section>'
def lis(xs,c=''): return f'<ul class="lis{" "+c if c else ""}">'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'
def chips(xs): return ''.join(f'<li><a class="chip" href="{h}">{e(t)}</a></li>' for h,t in xs)
