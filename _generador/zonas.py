"""Páginas de localidad y su índice, con el mapa de la costa."""
from base import *
from mapa import mapa
from sectores import quejas,img,nom,ld_serv
from zonas_txt import ZT,zona,cifra
L={
'dol':('Son situaciones típicas de los negocios de la zona, y por dónde se empieza a arreglarlas.','Situations typical of businesses in the area, and where to start fixing them.','Typische Situationen von Betrieben in der Gegend, und womit man anfängt, sie zu lösen.','Situaties die typisch zijn voor bedrijven in de buurt, en waar je begint om ze op te lossen.','Des situations typiques des commerces du secteur, et par où commencer pour les régler.'),
'neg':('¿Qué negocio tienes en {z}?','What’s your business in {z}?','Was für einen Betrieb haben Sie in {z}?','Wat voor bedrijf heb je in {z}?','Quelle est votre activité à {z} ?'),
'neg-p':('Entra en el tuyo: cada uno tiene sus preguntas repetidas, sus temporadas y su punto de partida.','Open yours: each has its own repeated questions, seasons and starting point.','Öffnen Sie Ihren: Jeder hat eigene wiederkehrende Fragen, Saisons und einen eigenen Anfang.','Open het jouwe: elk heeft eigen vaste vragen, seizoenen en een eigen startpunt.','Ouvrez la vôtre : chacune a ses questions récurrentes, ses saisons et son point de départ.'),
'ser':('Lo que hacemos en {z}','What we do in {z}','Was wir in {z} machen','Wat we doen in {z}','Ce que nous faisons à {z}'),
'ser-p':('Doce servicios que se hablan entre ellos. Empiezas por los que quitan tu freno y dejas el resto para cuando haga falta.','Twelve services that talk to each other. Start with the ones that remove what’s holding you back and leave the rest for when you need them.','Zwölf Leistungen, die zusammenspielen. Sie beginnen mit denen, die Ihre Bremse lösen, der Rest kommt, wenn er gebraucht wird.','Twaalf diensten die samenwerken. Je begint met wat jou nu tegenhoudt en laat de rest voor later.','Douze services qui se parlent. Vous commencez par ceux qui lèvent votre frein et gardez le reste pour plus tard.'),
'fu':('Fuente','Source','Quelle','Bron','Source'),
'vern':('Nos vemos','Let’s meet','Treffen wir uns','Spreken we af','On se voit'),
'cita':('Reservar llamada','Book a call','Anruf vereinbaren','Bel inplannen','Réserver un appel'),
'i-t':('Marketing digital e IA en la Costa del Sol | LuXera Digital','Digital marketing and AI, Costa del Sol | LuXera Digital','Digitales Marketing und KI, Costa del Sol | LuXera Digital','Digitale marketing en AI, Costa del Sol | LuXera Digital','Marketing digital et IA, Costa del Sol | LuXera Digital'),
'i-d':('De Málaga a Sotogrande: qué frena a los negocios de cada localidad de la costa y por dónde empezar con web, Google, redes e IA. Diagnóstico gratuito.','From Málaga to Sotogrande: what holds businesses back in each town and where to start with website, Google, social media and AI. Free audit.','Von Málaga bis Sotogrande: was Betriebe in jedem Ort bremst und womit man beginnt, von Website und Google bis KI. Kostenlose Analyse.','Van Málaga tot Sotogrande: wat bedrijven in elke plaats tegenhoudt en waar je begint met site, Google, social media en AI. Gratis analyse.','De Málaga à Sotogrande : ce qui freine les commerces de chaque ville et par où commencer avec le site, Google, les réseaux et l’IA. Diagnostic gratuit.'),
'i-e':('Marketing digital e IA en la Costa del Sol','Digital marketing and AI on the Costa del Sol','Digitales Marketing und KI an der Costa del Sol','Digitale marketing en AI aan de Costa del Sol','Marketing digital et IA sur la Costa del Sol'),
'i-h':('De Málaga a Sotogrande, estamos cerca','From Málaga to Sotogrande, we’re close by','Von Málaga bis Sotogrande in Ihrer Nähe','Van Málaga tot Sotogrande, altijd dichtbij','De Málaga à Sotogrande, tout près de vous'),
'i-l':('Somos de Marbella y trabajamos en toda la costa. Toca tu localidad y verás qué frena a los negocios de allí y por dónde empezar.','We’re from Marbella and work along the whole coast. Tap your town to see what holds businesses back there and where to start.','Wir sind aus Marbella und arbeiten an der ganzen Küste. Tippen Sie auf Ihren Ort und sehen Sie, was Betriebe dort bremst und womit man beginnt.','We komen uit Marbella en werken langs de hele kust. Tik op je plaats en zie wat bedrijven daar tegenhoudt en waar je begint.','Nous sommes de Marbella et travaillons sur toute la côte. Touchez votre ville pour voir ce qui y freine les commerces et par où commencer.'),
'i-z':('Cada localidad vende distinto','Every town sells differently','Jeder Ort verkauft anders','Elke plaats verkoopt anders','Chaque ville vend à sa façon'),
'i-zp':('En Benahavís dos de cada tres vecinos nacieron fuera de España. En Benalmádena manda la temporada. En Málaga, la competencia digital.','In Benahavís two out of three residents were born outside Spain. In Benalmádena the season rules. In Málaga, online competition.','In Benahavís sind zwei von drei Einwohnern außerhalb Spaniens geboren. In Benalmádena bestimmt die Saison. In Málaga der digitale Wettbewerb.','In Benahavís is twee op de drie inwoners buiten Spanje geboren. In Benalmádena bepaalt het seizoen alles. In Málaga de online concurrentie.','À Benahavís, deux habitants sur trois sont nés hors d’Espagne. À Benalmádena, c’est la saison qui commande. À Málaga, la concurrence en ligne.'),
}
def t_(k,l,z=''): return L[k][ix(l)].replace('{z}',z)
NOM=dict(ZONAS)
# nombres de página que estaban mal escritos en neerlandés
TIT={('marbella','nl'):'Digitaal marketingbureau in Marbella',('malaga','nl'):'Bureau voor digitale marketing en AI in Málaga'}
# preguntas heredadas que siguen siendo ciertas (posición en la lista de cada página)
QQ={'marbella':(1,2),'puerto-banus':(1,2),'malaga':(0,1)}
TRAMO={'marbella':(108,141),'puerto-banus':(114,141),'estepona':(96,141),'benahavis':(102,141),'mijas':(90,141),'fuengirola':(48,96),'benalmadena':(54,102),'malaga':(72,120),'sotogrande':(42,90)}
def pagina_zona(k,l):
    es=f'/zonas/{k}/'; url=r(es,l); d=H[url]; n=NOM[k]; z=ZT[k]; h,le,qs,fr,(pq,pa)=zona(k,l); t=TIT.get((k,l),sinm(d['title']))
    m=[(r('/',l),u('inicio',l)),(r('/zonas/',l),u('zonas',l)),(None,n)]; ks=list(dict.fromkeys(s for q in qs for s in q[0]))
    ci=''
    if 'n' in z:
        a,b_=z['f']; ci=(f'<section class="s a" data-z="dato"><div class="w cif" data-ap><b data-cu>{cifra(k,l)}</b><div><p>{e(fr)}</p><p class="nota">{e(t_("fu",l))}: <a href="{e(b_)}" target="_blank" rel="noopener">{e(a)}</a></p></div></div></section>')
    se=''.join(f'<li><a class="mn" href="{r(f"/sectores/{s}/",l)}">{mun(img(s),"(max-width:700px) 30vw, 12vw")}<h3>{e(nom(s,l))}</h3></a></li>' for s in z['sec'])
    qp=propias([q for b0 in d['b'] if b0['t']=='faq' for q in b0['q']],l); q=[qp[i] for i in QQ.get(k,()) if i<len(qp)]
    c=(cabeza(l,m,h,e(le),t,bdiag(l)+bwa(l,u('wa-hola',l)+n+'.'),mundo=mun('zone-'+k,'(max-width:899px) 72vw, 41vw',True))
       +quejas(l,qs,t_('dol',l))+ci
       +f'<section class="s" data-z="negocios"><div class="w">{cab(t_("neg",l,n),e(t_("neg-p",l)),True)}<ul class="mns pq" data-ap>{se}</ul></div></section>'
       +f'<section class="s n" data-z="mapa"><div class="w don"><div><h2>{e(pq)}</h2><p>{e(pa)}</p><div class="acc">{b(t_("cita",l),r("/contacto/",l)+"#cita","g","cta_reserva")}</div></div>{mapa(l,k,2)}</div></section>'
       +f'<section class="s m" data-z="servicios"><div class="w">{cab(t_("ser",l,n),e(t_("ser-p",l)),True)}<div data-ap>{pes([(s,rs(s,l),ns(s,l)) for f in FAM for s in f[2]])}</div></div></section>'
       +(faq(l,[(a,e(x)) for a,x in q]) if q else '')+cierre(l))
    sv={'@type':'Service','@id':DOM+url+'#service','name':t,'serviceType':[ns(s,l) for s in ks],'description':le,'url':DOM+url,'provider':{'@id':DOM+'/#org'},'areaServed':{'@type':'City' if k not in('puerto-banus','sotogrande') else 'Place','name':n}}
    ti=tit(t); return pagina(es,l,ti,le,c,ld=grafo(url,l,ti,le,m,[sv,ld_faq([(pq,pa)]+q)]),cine=TRAMO[k])
def indice(l):
    es='/zonas/'; url=r(es,l); m=[(r('/',l),u('inicio',l)),(None,u('zonas',l))]; t,d=t_('i-t',l),t_('i-d',l)
    zs=''.join(f'<li><a class="mn" href="{r(f"/zonas/{k}/",l)}">{mun("zone-"+k,"(max-width:700px) 44vw, 24vw")}<h3>{e(n)}</h3><p>{e(zona(k,l)[0])}</p></a></li>' for k,n in ZONAS)
    c=(cabeza(l,m,t_('i-h',l),e(t_('i-l',l)),t_('i-e',l),bdiag(l))
       +f'<section class="s n map1" data-z="mapa"><div class="w" data-ap>{mapa(l,"marbella",True)}</div></section>'
       +f'<section class="s" data-z="zonas"><div class="w">{cab(t_("i-z",l),e(t_("i-zp",l)),True)}<ul class="mns tr" data-ap>{zs}</ul></div></section>'+cierre(l))
    li={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'url':DOM+r(f'/zonas/{k}/',l)} for i,(k,n) in enumerate(ZONAS)]}
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,[li],tipo='CollectionPage'),cine=(108,141))
