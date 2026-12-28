"""Las páginas de servicio y su índice."""
from base import *
from serv_es import S as SES
from serv_en import S as SEN
from serv_otros import O
from serv_sect import SS
from hoy import HOY_T,HAZ
from foto_txt import F as FOTO,RE as RETR
from proyectos import proy,visual
L={
'sect':('Qué resuelve en tu sector','What it solves in your sector','Was es in Ihrer Branche löst','Wat het oplost in jouw sector','Ce que cela règle dans votre secteur'),
'inc':('Qué recibes','What you get','Was Sie bekommen','Wat je krijgt','Ce que vous recevez'),
'pas':('Cómo lo hacemos','How we do it','So gehen wir vor','Zo pakken we het aan','Comment nous procédons'),
'pru':('Un trabajo nuestro donde se ve','Our own work, where you can see it','Eine Arbeit von uns, die es zeigt','Eigen werk waarin je het ziet','Un travail à nous où cela se voit'),
'pre':('De qué depende el precio','What the price depends on','Wovon der Preis abhängt','Waar de prijs van afhangt','De quoi dépend le prix'),
'pre-n':('Después del diagnóstico gratuito lo recibes a medida y por escrito.','After the free audit you get it tailored to you and in writing.','Nach der kostenlosen Analyse erhalten Sie ihn individuell und schriftlich.','Na de gratis analyse krijg je hem op maat en op papier.','Après le diagnostic gratuit, vous le recevez sur mesure et par écrit.'),
'pid':('Qué necesitamos de ti','What we need from you','Was wir von Ihnen brauchen','Wat we van je nodig hebben','Ce que nous vous demandons'),
'no':('Qué no prometemos','What we don’t promise','Was wir nicht versprechen','Wat we niet beloven','Ce que nous ne promettons pas'),
'fu':('Fuentes','Sources','Quellen','Bronnen','Sources'),
'ideal':('Ideal para','Ideal for','Ideal für','Ideaal voor','Idéal pour'),
'demo-h':('Habla con uno antes de decidir','Talk to one before you decide','Sprechen Sie mit einem, bevor Sie entscheiden','Praat er eerst met één','Parlez-en à l’un d’eux avant de décider'),
'demo-p':('En la demo conversas con el asistente de LuXera Digital. Pregúntale lo que te preguntan a ti, cámbiale de idioma y comprueba dónde se para.','In the demo you talk to LuXera Digital’s assistant. Ask it what your clients ask you, switch language and see where it stops.','In der Demo sprechen Sie mit dem Assistenten von LuXera Digital. Fragen Sie ihn, was Ihre Kunden fragen, wechseln Sie die Sprache und sehen Sie, wo er aufhört.','In de demo praat je met de assistent van LuXera Digital. Stel hem de vragen van je klanten, wissel van taal en kijk waar hij stopt.','Dans la démo, vous parlez avec l’assistant de LuXera Digital. Posez-lui les questions de vos clients, changez de langue et voyez où il s’arrête.'),
'mide-h':('Mídela tú mismo, y mide también la nuestra','Test yours, and test ours too','Messen Sie Ihre Website, und unsere gleich mit','Meet je eigen site, en die van ons erbij','Mesurez votre site, et le nôtre aussi'),
'mide-p':('La herramienta gratuita de Google da los mismos datos que usamos nosotros. Pon tu dirección y mira la pestaña de móvil.','Google’s free tool shows the same figures we use. Enter your address and look at the mobile tab.','Das kostenlose Werkzeug von Google zeigt dieselben Werte, mit denen wir arbeiten. Geben Sie Ihre Adresse ein und sehen Sie sich die mobile Ansicht an.','De gratis tool van Google geeft dezelfde cijfers die wij gebruiken. Vul je adres in en bekijk het tabblad voor mobiel.','L’outil gratuit de Google donne les mêmes chiffres que ceux que nous utilisons. Entrez votre adresse et regardez l’onglet mobile.'),
'mide-b':('Medir mi web en Google','Test my site on Google','Meine Website bei Google messen','Mijn site meten bij Google','Mesurer mon site sur Google'),
'mide-b2':('Medir la de LuXera Digital','Test LuXera Digital’s','Die von LuXera Digital messen','Die van LuXera Digital meten','Mesurer celui de LuXera Digital'),
'i-zh':('Tu agencia de marketing, cerca de ti','Your marketing agency, close to you','Ihre Marketingagentur, ganz in Ihrer Nähe','Je marketingbureau, dicht bij jou','Votre agence de marketing, près de chez vous'),
'i-zp':('Somos de Marbella y trabajamos en toda la Costa del Sol. Elige tu localidad y verás qué frena a los negocios de allí. Y si buscas {}, tiene su propia página.','We’re based in Marbella and work across the Costa del Sol. Pick your town and see what holds businesses back there. And if you’re after {}, it has its own page.','Wir sitzen in Marbella und arbeiten an der gesamten Costa del Sol. Wählen Sie Ihren Ort und sehen Sie, was Betriebe dort bremst. Und wenn Sie {} suchen: Dafür gibt es eine eigene Seite.','We zitten in Marbella en werken aan de hele Costa del Sol. Kies je plaats en zie wat bedrijven daar afremt. En zoek je {}, dan heeft dat een eigen pagina.','Nous sommes à Marbella et travaillons sur toute la Costa del Sol. Choisissez votre ville et voyez ce qui freine les entreprises là-bas. Et si vous cherchez {}, il y a une page dédiée.'),
'i-zi':('IA para negocios en Marbella','AI for business in Marbella','KI für Unternehmen in Marbella','AI voor bedrijven in Marbella','l’IA pour les entreprises à Marbella'),
'i-t':('Servicios de marketing, web e IA en Marbella | LuXera Digital','Marketing, web & AI services in Marbella | LuXera Digital','Marketing, Web und KI in Marbella | LuXera Digital','Marketing, web en AI in Marbella | LuXera Digital','Services marketing, web et IA à Marbella | LuXera Digital'),
'i-d':('Diseño web, redes sociales, branding, publicidad, SEO local e inteligencia artificial en Marbella y la Costa del Sol. Empieza con un diagnóstico gratuito.','Web design, social media, branding, advertising, local SEO and artificial intelligence in Marbella and the Costa del Sol. Start with a free audit.','Webdesign, Social Media, Branding, Werbung, lokales SEO und künstliche Intelligenz in Marbella und an der Costa del Sol. Mit kostenloser Analyse.','Webdesign, social media, branding, advertenties, lokale SEO en kunstmatige intelligentie in Marbella en aan de Costa del Sol. Begin met de gratis analyse.','Site web, réseaux sociaux, branding, publicité, SEO local et intelligence artificielle à Marbella et sur la Costa del Sol. Diagnostic gratuit.'),
'i-h':('Servicios de marketing, web e IA en Marbella. Empieza por el que te está frenando.','Marketing, web and AI services in Marbella. Start with the one holding you back.','Marketing, Web und KI in Marbella. Beginnen Sie mit dem, was Sie gerade bremst.','Marketing, web en AI in Marbella. Begin met wat je nu tegenhoudt.','Services marketing, web et IA à Marbella. Commencez par celui qui vous freine.'),
'i-l':('No hace falta contratarlos todos. Lo normal es arreglar primero una cosa, comprobar que funciona y decidir después si merece la pena seguir.','You don’t need all of them. The usual way is to fix one thing first, check that it works and then decide whether to go on.','Sie brauchen nicht alle. Üblich ist, zuerst eine Sache zu lösen, zu prüfen, ob sie wirkt, und dann über den nächsten Schritt zu entscheiden.','Je hebt ze niet allemaal nodig. Meestal pakken we eerst één ding aan, kijken of het werkt en beslissen dan of je verder wilt.','Vous n’avez pas besoin de tous. En général, on règle d’abord une chose, on vérifie que cela marche, puis on décide de la suite.'),
'i-q':('¿No sabes cuál es el tuyo?','Not sure which one is yours?','Sie wissen nicht, welche passt?','Weet je niet welke bij je past?','Vous ne savez pas lequel choisir ?'),
'i-qp':('Contesta diez preguntas y te ordenamos tres prioridades. Lo ves en pantalla, sin dejar tus datos.','Answer ten questions and we put three priorities in order. You see them on screen, without leaving your details.','Beantworten Sie zehn Fragen, und wir ordnen drei Prioritäten. Sie sehen sie am Bildschirm, ohne Ihre Daten anzugeben.','Beantwoord tien vragen en we zetten drie prioriteiten op een rij. Je ziet ze op het scherm, zonder je gegevens achter te laten.','Répondez à dix questions et nous classons trois priorités. Vous les voyez à l’écran, sans laisser vos coordonnées.'),
}
def t_(k,l): return L[k][ix(l)]
# servicio -> (proyecto, vídeo que lo demuestra)
PRU={'web':[('panueva','pjv-pa1'),('paev','pjv-stand')],'redes':[('sys','pjv-sys1'),('e404',None)],'marca':[('r404',None),('e404',None)],'video':[('sys','pjv-sys3')],'apps':[('lia','pjv-lia')],'integraciones':[('lia','pjv-lia')],'tienda':[('panueva','pjv-pa2')]}
REL={k:v['rel'] for k,v in SES.items()}
# tramo del viaje de cada servicio: la IA con el cerebro, la voz con las ondas, las webs con las láminas de cristal, el SEO con el globo y Marbella encendida, los anuncios con los pilares que suben...
CINE={'asistentes':(24,72),'voz':(36,84),'formacion':(12,60),'integraciones':(48,96),'apps':(60,108),'seo':(72,120),'publicidad':(90,141),'tienda':(66,114),'redes':(102,141),'marca':(84,132),'video':(108,141),'web':(54,102),'auditoria':(78,126)}
def prueba(l,k):
    if k in('asistentes','voz'):
        return (f'<section class="s m" data-z="prueba"><div class="w demo2"><div data-ap><h2>{e(t_("demo-h",l))}</h2><p class="g1">{e(t_("demo-p",l))}</p><div class="acc">{b(u("demo",l),r("/demo-asistente-ia/",l))}</div></div>{visual("lia","pjv-lia",sizes="(max-width:900px) 92vw, 46vw")}</div></section>')
    if k=='auditoria':
        q='https://pagespeed.web.dev/analysis?form_factor=mobile&url='
        return (f'<section class="s m" data-z="prueba"><div class="w vel"><div data-ap><h2>{e(t_("mide-h",l))}</h2><p>{e(t_("mide-p",l))}</p></div><div class="acc">{b(t_("mide-b",l),"https://pagespeed.web.dev/",ext=True)}{b(t_("mide-b2",l),q+"https%3A%2F%2Fluxera-digital.es%2F","g",ext=True)}</div></div></section>')
    if k not in PRU: return ''
    P=proy(l); o=''
    for pj,v in PRU[k]:
        x=P[pj]; pv=dict(x['v']).get(v,'')
        o+=(f'<article class="pj" data-ap>{visual(pj,v,pv,alt=x["t"])}<div><p class="pj-c">{e(x["cat"])}</p><h3>{e(x["t"].replace(" · ",chr(160)+"· "))}</h3><p>{e(x["d"])}</p>{f"<p class=nota>{e(pv)}.</p>" if pv else ""}<div class="acc">{enl(u("pj-ver",l),r("/proyectos/",l)+"#"+pj)}</div></div></article>')
    return f'<section class="s m" data-z="prueba"><div class="w">{cab(t_("pru",l))}<div class="pjs">{o}</div></div></section>'
def fotos(l):
    'la misma foto antes y después de la IA, con la línea que se arrastra; solo en «Vídeo, foto y avatares con IA»'
    x=FOTO[l]; im=lambda n,a,c='':f'<picture><source type="image/avif" srcset="/assets/v3/{n}.avif"><img{c} src="/assets/v3/{n}.webp" width="868" height="1446" alt="{e(a)}" loading="lazy" decoding="async"></picture>'
    return (f'<section class="s m" id="fotos" data-z="fotos"><div class="w fts"><div class="fts-a" data-ap><h2>{e(x["h"])}</h2><p class="g1">{e(x["p"][0])}</p></div>'
      f'<div class="fts-c" data-ap><div class="cmp v">{im("foto-ia",x["b1"])}{im("foto-antes",x["a1"]," class=cmp-a")}<input type="range" min="0" max="100" value="50" aria-label="{e(x["ar"])}"><i></i><b>{e(x["a"])}</b><b>{e(x["b"])}</b></div><p class="cmp-p">{e(x["n"])} <a href="{r("/videos/",l)}#v06">{e(x["v"])}</a></p></div>'
      f'<div class="fts-b" data-ap><p>{e(x["p"][1])}</p>{lis([e(y) for y in x["li"]])}</div></div></section>')
def retratos(l):
    'la misma persona en cuatro escenas: fotogramas de los vídeos de María, sin retocar; solo en «Vídeo, foto y avatares con IA»'
    x=RETR[l]; o=''.join(f'<li><picture><source type="image/avif" srcset="/assets/v3/ret-{n}.avif"><img src="/assets/v3/ret-{n}.webp" width="560" height="700" alt="{e(a)}" loading="lazy" decoding="async"></picture></li>' for n,a in enumerate(x['al'],1))
    return (f'<section class="s" id="retratos" data-z="retratos"><div class="w">{cab(x["h"],e(x["p"][0]),True)}<div class="rets" data-ap><ul>{o}</ul><b>{e(x["c"])}</b></div>'
      f'<p class="cmp-p" data-ap>{e(x["n"])} <a href="{r("/videos/",l)}">{e(x["v"])}</a></p><div class="rets-b" data-ap><p>{e(x["p"][1])}</p>{lis([e(y) for y in x["li"]])}</div></div></section>')
def sectores(l,k):
    o=''.join(f'<li class="dl">{mun(SECT[c][1],"104px")}<h3><a href="{rc(c,l)}">{e(nc(c,l))}</a></h3><p>{e(SS[k][c][ix(l)])}</p></li>' for c in SECT)
    return f'<section class="s n" data-z="sectores"><div class="w">{cab(t_("sect",l))}<ul class="dls ic" data-ap>{o}</ul></div></section>'
def haz(l,k): return f'<aside class="haz vd"><b>{e(HOY_T[ix(l)])}</b><p>{e(HAZ[k][ix(l)])}</p></aside>'
def relac(l,ks):
    c=''.join(f'<a class="tc vd" data-3d="6" href="{rs(k,l)}"><div class="tc-i cielo">{esf(k)}</div><div class="tc-t"><h3>{e(ns(k,l))}</h3><p>{e(SERV[k][2][ix(l)])}</p><span class="en"><span>{u("ver",l)}</span>{F}</span></div></a>' for k in ks)
    return f'<section class="s" data-z="relacionados"><div class="w">{cab(u("relac",l))}<div class="tcs desl" data-ap>{c}</div></div></section>'
def pasos(l,ps): return f'<ol class="fas{" cor" if sum(1 for _,c in ps if c)*2<len(ps) else ""}" data-ap>'+''.join(f'<li class="fa"><h3>{e(a)}</h3>{f"<p>{e(c)}</p>" if c else ""}</li>' for a,c in ps)+'</ol>'
def textos(k,l):
    if l=='es': return SES[k]
    if l=='en': return {**SEN[k],'rel':REL[k]}
    if isinstance(O[k][l],dict): x=dict(O[k][l]); x['inc']=[(y,'') for y in x['inc']]; x['pas']=[(y,'') for y in x['pas']]; x['rel']=REL[k]; return x   # escrita entera en marca_txt
    t,d,h,lead,ph=O[k][l]; B=H[rs(k,l)]['b']; c=[x for x in B if x['t']=='cols'][0]['c']; q=[x for x in B if x['t']=='faq'][0]['q']
    inc=list(c[0].get('l') or [])
    if k=='video': inc[3:3]=[FOTO[l]['inc'],RETR[l]['inc']]
    if k=='web': inc[1]={'de':'Die Sprachen Ihrer Kunden, jede Version eigens geschrieben','nl':'De talen van je klanten, elke versie apart geschreven','fr':'Les langues de vos clients, chaque version écrite pour elles'}[l]
    return {'t':t,'d':d,'h':h,'l':lead,'ph':ph,'pp':[[x for x in B if x['t']=='int'][0]['p']]+([FOTO[l]['pp']] if k=='video' else []),'inc':[(x,'') for x in inc],'ideal':c[1].get('l') or [],'pas':[(x,'') for x in (c[2].get('o') or c[2].get('l'))],'q':[tuple(x) for x in q[:2]]+([FOTO[l]['q'],RETR[l]['q']] if k=='video' else []),'rel':REL[k]}
def servicio(k,l):
    x=textos(k,l); url=rs(k,l); m=[(r('/',l),u('inicio',l)),(r('/servicios/',l),u('servicios',l)),(None,ns(k,l))]
    he=cabeza(l,m,x['h'],e(x['l']),'',bdiag(l)+bwa(l,u('wa-hola',l)+ns(k,l)+'.'),esfera=esf(k,'(max-width:899px) 72vw, 41vw',True))
    pr=f'<section class="s a" data-z="problema"><div class="w prb"><h2 data-ap>{e(x["ph"])}</h2><div class="vd vb" data-ap>{"".join(f"<p>{e(p)}</p>" for p in x["pp"])}{haz(l,k)}</div></div></section>'
    if x['inc'][0][1]: ent='<ul class="ent" data-ap>'+''.join(f'<li class="vd"><h3>{e(a)}</h3><p>{e(c)}</p></li>' for a,c in x['inc'])+'</ul>'
    else: ent=f'<div class="col2" data-ap><div class="vd">{lis([e(a) for a,_ in x["inc"]])}</div><div class="vd"><h3>{e(t_("ideal",l))}</h3>{lis([e(a) for a in x["ideal"]])}</div></div>'
    inc=f'<section class="s" data-z="recibes"><div class="w">{cab(t_("inc",l))}{ent}<h2 class="sub" data-ap>{e(t_("pas",l))}</h2>{pasos(l,x["pas"])}</div></section>'
    ex=''
    if 'sab' in x:
        fu=f'<p class="nota fue">{e(t_("fu",l))}: '+' · '.join(f'<a href="{e(h)}" target="_blank" rel="noopener">{e(a)}</a>' for a,h in x['fu'])+'</p>' if x.get('fu') else ''
        ex=(f'<section class="s m m2" data-z="saber"><div class="w">{cab(x["sh"])}<div class="sab">'+''.join(f'<article data-ap><h3>{e(a)}</h3><p>{e(c)}</p></article>' for a,c in x['sab'])+f'</div>{fu}</div></section>'
            f'<section class="s n" data-z="precio"><div class="w col3" data-ap>'+''.join(f'<div class="vd"><h2>{e(t_(a,l))}</h2>{lis([e(y) for y in x[a]],c)}{f"<p class=nota>{e(t_(chr(112)+chr(114)+chr(101)+chr(45)+chr(110),l))}</p>" if a=="pre" else ""}</div>' for a,c in(('pre',''),('pid',''),('no','no')))+'</div></section>')
    q=[(a,e(c)) for a,c in x['q']]
    c=he+pr+(fotos(l)+retratos(l) if k=='video' else '')+sectores(l,k)+inc+prueba(l,k)+ex+faq(l,q)+relac(l,x['rel'])+cierre(l)
    sv={'@type':'Service','@id':DOM+url+'#service','name':ns(k,l),'serviceType':ns(k,l),'description':x['d'],'url':DOM+url,'provider':{'@id':DOM+'/#org'},'areaServed':[{'@type':'City','name':n} for _,n in ZONAS]+[{'@type':'AdministrativeArea','name':'Costa del Sol'}],'audience':{'@type':'BusinessAudience','audienceType':', '.join(nc(s,l) for s in SECT)}}
    return pagina('/servicios/'+SERV[k][0]+'/',l,x['t'],x['d'],c,ld=grafo(url,l,x['t'],x['d'],m,[sv,ld_faq(x['q'])]),cine=CINE[k])
def enlace_ia(l): return f'<a href="{r("/agencia-ia-marbella/",l)}">{e(t_("i-zi",l))}</a>'
def indice(l):
    from portada import familias
    m=[(r('/',l),u('inicio',l)),(None,u('servicios',l))]; t,d=t_('i-t',l),t_('i-d',l); url=r('/servicios/',l)
    he=cabeza(l,m,t_('i-h',l),e(t_('i-l',l)),'',bdiag(l)+bwa(l,u('wa-diag',l)),esfera=esf('equis','(max-width:899px) 72vw, 41vw',True))
    q=f'<section class="s m" data-z="duda"><div class="w vel"><div data-ap><h2>{e(t_("i-q",l))}</h2><p>{e(t_("i-qp",l))}</p></div><div class="acc">{bdiag(l)}<button type="button" class="b g" data-ori>{u("ori",l)}</button></div></div></section>'
    zo=f'<section class="s n" data-z="zonas"><div class="w">{cab(t_("i-zh",l),e(t_("i-zp",l)).format(enlace_ia(l)),True)}<ul class="chs" data-ap>{chips([(r(f"/zonas/{k}/",l),n) for k,n in ZONAS])}</ul></div></section>'
    li={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':n+1,'url':DOM+rs(k,l),'name':ns(k,l)} for n,k in enumerate(k for f in FAM for k in f[2])]}
    return pagina('/servicios/',l,t,d,he+familias(l,'','')+zo+q+cierre(l),ld=grafo(url,l,t,d,m,[li],tipo='CollectionPage'),cine=(60,112))
