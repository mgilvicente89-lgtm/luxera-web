"""Sobre LuXera Digital y Proyectos."""
from media_txt import M as MT
NL={'es':'Español','en':'English','de':'Deutsch','nl':'Nederlands','fr':'Français'}
from base import *
import base
from bs4 import BeautifulSoup as BS
from nosotros_txt import NT,AREAS
from paginas import camino,x_,grupo
from paginas_txt import TP
from portada import resenas
from portada_txt import P
from proyectos import proy,movil,visual,foto
from sectores import tarjetas
def n_(k,l): return NT[k][ix(l)]
def tx(n): return n.get_text(' ',strip=True)
MIA_AL=('certificado-miami','taller-miami-1','ponencia-miami','vilma-ai-miami','aula-miami','taller-miami-2')   # orden de los textos alternativos heredados
MIA=(('certificado-miami',825,1100,''),('ponencia-miami',750,1000,''),('vilma-ai-miami',750,1000,'esp'),('taller-miami-2',750,1000,''),('aula-miami',1200,900,'anc'))   # taller-miami-1 fuera: en el portátil se ve el logo antiguo
AG={'es':('una firma digital con sede','una agencia de marketing digital e inteligencia artificial con sede'),'en':('a digital firm based','a digital marketing and AI agency based'),'de':('einer digitalen Firma mit Sitz','einer Agentur für digitales Marketing und KI mit Sitz'),'nl':('een digitaal bureau gevestigd','een bureau voor digitale marketing en AI, gevestigd'),'fr':('une maison digitale basée','une agence de marketing digital et d’IA basée')}
ROL=(('equis',('marca','redes','video')),('asistentes',()),('web',('web','apps','tienda')),('cita',()),('video',('video','redes')),('seo',('seo','publicidad','auditoria')))
def retrato(l):
    'el retrato, dentro de una esfera de cristal, con cuatro servicios en órbita'
    return f'<span class="cua ret"><b><picture><source type="image/avif" srcset="/assets/v3/maria-esfera-560.avif 560w,/assets/v3/maria-esfera-1116.avif 1116w" sizes="(max-width:899px) 54vw,31vw"><img src="/assets/v3/maria-esfera.webp" width="1116" height="1116" alt="{e(n_("so-alt",l))}" fetchpriority="high" decoding="async"></picture></b>'+''.join(f'<i>{esfp(k)}</i>' for k in('redes','web','asistentes','seo'))+'</span>'
def sobre(l):
    es='/sobre-nosotros/'; url=r(es,l); B=[BS(b_.get('x') or '','lxml') for b_ in H[url]['b']]; W=B[1]; m=camino(l,(None,u('sobre',l))); t,d=tit(n_('so-t',l)),n_('so-d',l)
    ps=[tx(p) for p in W.find(class_='who-bio').find_all('p')]; assert AG[l][0] in ps[0],l; ps[0]=ps[0].replace(*AG[l]).replace("'",'’'); ps=[p.replace("'",'’') for p in ps]; ps[0]=re.split(r'(?<=\))\. ',ps[0],maxsplit=1)[1] # nombre y cargo ya van en el titular
    ro=[tx(z) for z in W.find(class_='who-team').find_all('li')]; ro[3]=n_('so-pre',l); rs_=''
    for (k,sv),n in zip(ROL,ro):
        ch=chips([(rs(z,l),ns(z,l)) for z in sv]) if sv else ''.join(f'<li class="chip" lang="{z}">{z.upper()}</li>' for z in IDI) if k=='asistentes' else chips([(r('/contacto/',l),u('contacto',l)),(r('/planes/',l),u('planes',l))])
        rs_+=f'<li class="vd rol">{esfp(k)}<h3>{e(n)}</h3><ul class="chs">{ch}</ul></li>'
    cr=W.find(class_='who-cred'); ci=[tx(z) for z in cr.find_all('li')]; mv=W.find(class_='who-media'); al=[i['alt'].replace("'",'’') for i in mv.find_all('img')]; cap=tx(mv.find('figcaption')); av=mv.video['aria-label']
    al=dict(zip(MIA_AL,al)); ga=[f'<li{f" class={c_}" if c_ else ""}><img src="/assets/autoridad/{k}-w600.webp" srcset="/assets/autoridad/{k}-w600.webp 600w,/assets/autoridad/{k}.webp {w}w" sizes="(max-width:899px) 62vw, {43 if c_=="anc" else 21}vw" width="{w}" height="{h}" alt="{e(al[k])}" loading="lazy" decoding="async"></li>' for k,w,h,c_ in MIA]
    su=f'/assets/videos/subs/miami-{l}.vtt?v={base.V}'; pis=f'<track kind="{"captions" if l=="es" else "subtitles"}" srclang="{l}" label="{NL[l]}" src="{su}" default>'
    vi=f'<li class="gal-v"><div class="sv"><video controls playsinline preload="none" data-sub="{l}|{NL[l]}|{su}|{int(l=="es")}" poster="/assets/autoridad/video-poster.webp" width="720" height="1280" aria-label="{e(av)}"><source src="/assets/autoridad/masterclass-miami.mp4" type="video/mp4">{pis}</video></div></li>'
    S=B[3]; no=[tx(z) for z in S.find(class_='no').find_all('li')]; ye=[tx(z) for z in S.find(class_='yes').find_all('li')]
    ar=W.find(class_='sp-tr').find_all(class_='sp-g'); q=[(a,e(z)) for a,z in n_('so-q',l)]
    ac=''.join(f'<details class="fq"><summary>{e(AREAS[l][i] if l in AREAS else tx(g.h4))}</summary><div>{lis([e(tx(z).rstrip(".")) for z in g.find_all("li")])}</div></details>' for i,g in enumerate(ar))
    c=(cabeza(l,m,n_('so-h',l),e(n_('so-l',l)),'',bdiag(l)+bwa(l,u('wa-hola',l).strip()),mundo=retrato(l))
       +f'<section class="s m" data-z="maria"><div class="w bio"><div data-ap><h2>{e(n_("so-yo",l))}</h2><p class="eb">{e(n_("so-ca",l))}</p></div><div class="tx" data-ap><p class="en1">{e(ps[0])}</p><p>{e(ps[1])}</p><p>{e(ps[3])}</p></div></div></section>'
       +f'<section class="s a" data-z="estandar"><div class="w std"><div data-ap><h2 class="eb">{e(tx(S.h2))}</h2><ul class="std-n">{"".join(f"<li>{e(z)}</li>" for z in no)}</ul></div><div><p class="eb" data-ap>{e(n_("so-si",l))}</p><ul class="std-s" style="--k:{ancho(" ".join(ye))+.15:.2f}">{"".join(f"<li data-ap style={chr(34)}--i:{i}{chr(34)}>{e(z)}</li>" for i,z in enumerate(ye))}</ul></div></div></section>'
       +f'<section class="s" data-z="equipo"><div class="w">{cab(n_("so-eq",l),e(n_("so-dir",l)),True)}<ul class="ent" data-ap>{rs_}</ul></div></section>'
       +f'<section class="s m m2" data-z="formacion"><div class="w"><div class="cab dos" data-ap><h2>{e(tx(cr.h3))}</h2><p>{e(ci[0])}. {e(ci[1])}</p></div><ul class="gal" data-ap>{vi+"".join(ga)}</ul><div class="gal-p" data-ap><div><p>{e(cap)}</p><p class="nota">{e(MT["v-mi"][ix(l)])}</p></div>{lis([e(tx(cr.find(class_="cr-n"))),e(ci[2]),e(ci[3].rstrip("."))])}</div></div></section>'
       +f'<section class="s" data-z="areas"><div class="w fqg">{cab(n_("so-ar",l))}<div class="fqs" data-ap>{ac}</div></div></section>'
       +resenas(l,P[l],'s m')
       +faq(l,q)
       +f'<section class="s a" data-z="relacionados"><div class="w"><div class="sol1" data-ap><h2>{e(n_("so-res",l))}</h2>{pes([("equis",r("/como-trabajamos/",l),u("metodo",l)),("estrella",r("/planes/",l),u("planes",l)),("web",r("/proyectos/",l),u("proyectos",l)),("escudo",r("/uso-responsable-ia/",l),u("ia-resp",l))])}</div></div></section>'+cierre(l))
    pe={'@type':'Person','@id':DOM+'/#maria-gil','name':'María Gil','jobTitle':n_('so-ca',l),'image':DOM+'/assets/v3/maria-esfera.webp','worksFor':{'@id':DOM+'/#org'},'knowsLanguage':['es']}
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,[pe,ld_faq(q)],tipo='AboutPage'),cine=(108,141))
# ---------- proyectos ----------
PJ=(('panueva',('web','tienda'),'https://pulsoarguto.com','pr-web'),('r404',('marca',),'',''),('paev',('web',),'',''),('sys',('redes','video'),'',''),('paweb',('web',),'',''),('e404',('marca','redes'),'',''))
OWN=(('lia',('apps','voz'),'',''),('alma',('apps','asistentes'),'https://almateayuda.com','pr-app'))
def pieza(l,k,ks,h,ht):
    p=proy(l)[k]; n=len(p['v'])
    if k in('panueva','paweb'): v='<div class="tels dos cielo">'+''.join(f'<figure>{movil(a,z)}<figcaption>{e(z)}</figcaption></figure>' for a,z in p['v'])+'</div>'
    elif k=='sys': v=f'<div class="pj-m">{im(foto(k),p["t"],"(max-width:900px) 92vw, 56vw")}</div><div class="tels">'+''.join(f'<figure>{movil(a,z)}<figcaption>{e(z)}</figcaption></figure>' for a,z in p['v'])+'</div>'
    elif k=='e404': v=f'<div class="pj-m">{im(foto(k),p["t"],"(max-width:900px) 92vw, 56vw")}</div>'
    else: v=visual(k,p['v'][0][0] if n else None,p['v'][0][1] if n else '',alt=p['t'])
    li=lis([e(z) for z in p['li']]); bt=b(n_(ht,l),h,ext=True) if h else ''
    return (f'<article class="pjl" id="{k}"><div class="pjl-v" data-ap>{v}</div><div data-ap><p class="pj-c">{e(p["cat"])}</p><h2>{e(p["t"].split(" · ")[0])} <span>{e(p["t"].split(" · ",1)[1])}</span></h2><p class="g1">{e(p["d"])}</p><h3>{e(n_("pr-que",l))}</h3>{li}'
            f'<div class="acc">{bt}</div>{pes([(z,rs(z,l),ns(z,l)) for z in ks])}</div></article>')
def proyectos(l):
    es='/proyectos/'; url=r(es,l); m=camino(l,(None,u('proyectos',l))); t,d=tit(n_('pr-t',l)),n_('pr-d',l); Q=proy(l)
    ir=''.join(f'<li><a class="chip" href="#{k[0]}">{e(Q[k[0]]["t"].split(" · ")[0] if k[0] not in("panueva","paweb","paev") else Q[k[0]]["t"].split(",")[0].replace("Pulso Arguto · GENERA","GENERA"))}</a></li>' for k in PJ+OWN)
    c=(cabeza(l,m,n_('pr-h',l),e(n_('pr-l',l)),'',bdiag(l),mundo=grupo(('web','redes','apps')),extra=f'<ul class="chs ira">{ir}</ul>')
       +f'<section class="s" data-z="clientes"><div class="w pjls">{"".join(pieza(l,*k) for k in PJ)}</div></section>'
       +f'<section class="s m" data-z="propios"><div class="w">{cab(n_("pr-own",l),e(n_("pr-ownp",l)),True)}<div class="pjls">{"".join(pieza(l,*k) for k in OWN)}</div></div></section>'
       +f'<section class="s a" data-z="esta-web"><div class="w hoy"><h2 data-ap>{e(n_("pr-esta",l))}</h2><p class="g1" data-ap>{e(n_("pr-estap",l))}</p><div class="acc" data-ap>{b(u("ia-lux",l),r("/ia-en-luxera/",l))}</div></div></section>'
       +cierre(l,h=n_('pr-fin',l)))
    li={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'item':{'@type':'CreativeWork','name':Q[k[0]]['t'],'description':Q[k[0]]['d'],'url':DOM+url+'#'+k[0],'creator':{'@id':DOM+'/#org'}}} for i,k in enumerate(PJ+OWN)]}
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,[li],tipo='CollectionPage'),cine=(90,138))
