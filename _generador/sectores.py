"""Páginas de sector: las siete principales, el índice y las demás."""
from base import *
from serv_sect import SS
from sect_txt import X,CH,FU,HER
from proyectos import proy,visual
from portada_txt import P
from otros_sect import OT,situaciones
from hoy import HOY_T
L={
'dol':('¿Te suena alguna?','Does any of this sound familiar?','Kommt Ihnen das bekannt vor?','Herken je er een?','Cela vous dit quelque chose ?'),
'dol-p':('Son situaciones típicas de este sector, y por dónde se empieza a arreglarlas.','These are situations typical of this sector, and where to start fixing them.','Typische Situationen dieser Branche, und womit man anfängt, sie zu lösen.','Situaties die typisch zijn voor deze sector, en waar je begint om ze op te lossen.','Des situations typiques de ce secteur, et par où commencer pour les régler.'),
'ch':('Son las {h} y alguien te escribe','It’s {h} and someone writes to you','Es ist {h} Uhr, und jemand schreibt Ihnen','Het is {h} uur en iemand stuurt je een bericht','Il est {h} et quelqu’un vous écrit'),
'ch-o':('Escribe en {x}. El asistente contesta en el mismo idioma, pregunta lo que falta y te deja el resumen en español.','The message is in {x}. The assistant replies in the same language, asks for what’s missing and leaves you the summary in English.','Die Nachricht ist auf {x}. Der Assistent antwortet in derselben Sprache, fragt nach, was fehlt, und schickt Ihnen die Zusammenfassung auf Deutsch.','Het bericht is in het {x}. De assistent antwoordt in dezelfde taal, vraagt wat er ontbreekt en stuurt jou de samenvatting in het Nederlands.','Le message est en {x}. L’assistant répond dans la même langue, demande ce qui manque et vous laisse le résumé en français.'),
'ch-m':('El asistente contesta al momento, pregunta lo que falta y te deja el resumen hecho.','The assistant replies straight away, asks for what’s missing and leaves you the summary.','Der Assistent antwortet sofort, fragt nach, was fehlt, und schickt Ihnen die Zusammenfassung.','De assistent antwoordt meteen, vraagt wat er ontbreekt en stuurt jou de samenvatting.','L’assistant répond aussitôt, demande ce qui manque et vous laisse le résumé.'),
'ch-a':('Lo que te llega a ti','What reaches you','Das kommt bei Ihnen an','Dit krijg jij binnen','Ce que vous recevez'),
'ch-n':('Conversación de ejemplo, escrita por nosotros. El asistente siempre se presenta como virtual y pasa a una persona lo que no le toca.','Sample conversation, written by us. The assistant always says it’s virtual and passes on whatever isn’t its job.','Beispielgespräch, von uns geschrieben. Der Assistent stellt sich immer als virtuell vor und gibt weiter, was nicht seine Aufgabe ist.','Voorbeeldgesprek, door ons geschreven. De assistent zegt altijd dat hij virtueel is en geeft door wat niet zijn taak is.','Conversation d’exemple, écrite par nous. L’assistant se présente toujours comme virtuel et transmet ce qui ne relève pas de lui.'),
'ch-b':('Probar un asistente','Try an assistant','Einen Assistenten testen','Een assistent proberen','Essayer un assistant'),
'yo':('Cliente','Client','Kunde','Klant','Client'),'as':('Asistente','Assistant','Assistent','Assistent','Assistant'),
'emp':('Por dónde empezaríamos','Where we’d start','Womit wir anfangen würden','Waar wij zouden beginnen','Par où nous commencerions'),
'emp-p':('Tres servicios que suelen encajar primero. Se confirma en el diagnóstico, con tu web delante.','Three services that usually come first. The audit confirms it, with your website in front of us.','Drei Leistungen, die meist zuerst passen. Bestätigt wird das in der Analyse, mit Ihrer Website vor Augen.','Drie diensten die meestal het eerst passen. De analyse bevestigt dat, met jouw site erbij.','Trois services qui conviennent souvent en premier. Le diagnostic le confirme, votre site sous les yeux.'),
'des':('Lo que puede venir después','What can come later','Was danach kommen kann','Wat daarna kan komen','Ce qui peut venir ensuite'),
'sab':('Lo que conviene saber en tu sector','Worth knowing in your sector','Gut zu wissen in Ihrer Branche','Goed om te weten in jouw sector','Bon à savoir dans votre secteur'),
'sab-n':('Consultado en diciembre de 2026. Es información general, no asesoramiento legal.','Checked in December 2026. General information, not legal advice.','Stand Dezember 2026. Allgemeine Informationen, keine Rechtsberatung.','Gecontroleerd in december 2026. Algemene informatie, geen juridisch advies.','Vérifié en décembre 2026. Information générale, pas un conseil juridique.'),
'fu':('Fuentes','Sources','Quellen','Bronnen','Sources'),
'pru':('Ya hemos trabajado en esto','We’ve worked on this before','Daran haben wir schon gearbeitet','Hier hebben we al aan gewerkt','Nous avons déjà travaillé là-dessus'),
'her':('Negocios parecidos','Similar businesses','Ähnliche Betriebe','Vergelijkbare bedrijven','Activités proches'),
'zon':('Dónde trabajamos','Where we work','Wo wir arbeiten','Waar we werken','Où nous travaillons'),
'i-t':('Marketing e IA por sectores en la Costa del Sol | LuXera Digital','Marketing and AI by sector, Costa del Sol | LuXera Digital','Marketing und KI nach Branchen, Marbella | LuXera Digital','Marketing en AI per sector, Marbella | LuXera Digital','Marketing et IA par secteur à Marbella | LuXera Digital'),
'i-d':('Villas, inmobiliarias, clínicas, restaurantes, reformas, energía solar y consultores: qué frena a cada negocio y por dónde empezar. Diagnóstico gratuito.','Villas, estate agents, clinics, restaurants, renovations, solar and consultants: what holds each business back and where to start. Free audit.','Villen, Makler, Kliniken, Restaurants, Renovierung, Solar und Beratung: was jeden Betrieb bremst und womit man beginnt. Kostenlose Analyse.','Villa’s, makelaars, klinieken, restaurants, renovatie, zonne-energie en adviseurs: wat elk bedrijf tegenhoudt en waar je begint. Gratis analyse.','Villas, agences immobilières, cliniques, restaurants, rénovation, solaire et conseil : ce qui freine chaque activité et par où commencer. Diagnostic gratuit.'),
'i-h':('Una villa no se vende como una clínica','You don’t sell a villa like a clinic','Eine Villa verkauft man nicht wie eine Klinik','Een villa verkoop je niet zoals een kliniek','Une villa ne se vend pas comme une clinique'),
'i-l':('Cada negocio de la Costa del Sol tiene sus temporadas, sus normas y sus preguntas repetidas. Elige el tuyo y verás qué lo frena y por dónde empezar.','Every business on the Costa del Sol has its own seasons, rules and repeated questions. Choose yours to see what holds it back and where to start.','Jeder Betrieb an der Costa del Sol hat eigene Saisons, Regeln und wiederkehrende Fragen. Wählen Sie Ihren und sehen Sie, was ihn bremst und womit man beginnt.','Elk bedrijf aan de Costa del Sol heeft eigen seizoenen, regels en vaste vragen. Kies het jouwe en zie wat het tegenhoudt en waar je begint.','Chaque activité de la Costa del Sol a ses saisons, ses règles et ses questions récurrentes. Choisissez la vôtre et voyez ce qui la freine et par où commencer.'),
'i-m':('Y también','And also','Und außerdem','En ook','Et aussi'),
'i-mp':('Si no encuentras el tuyo, escríbenos igual: lo que hacemos se adapta a casi cualquier negocio con clientes.','If you can’t find yours, write to us anyway: what we do suits almost any business with clients.','Wenn Ihre Branche fehlt, schreiben Sie uns trotzdem: Unsere Arbeit passt zu fast jedem Betrieb mit Kunden.','Staat jouw sector er niet bij? Schrijf ons toch: wat we doen past bij bijna elk bedrijf met klanten.','Si le vôtre n’y figure pas, écrivez-nous quand même : notre travail s’adapte à presque toute activité qui a des clients.'),
}
def t_(k,l): return L[k][ix(l)]
LN={'es':dict(es='español',en='inglés',de='alemán',nl='neerlandés',fr='francés'),'en':dict(es='Spanish',en='English',de='German',nl='Dutch',fr='French'),'de':dict(es='Spanisch',en='Englisch',de='Deutsch',nl='Niederländisch',fr='Französisch'),'nl':dict(es='Spaans',en='Engels',de='Duits',nl='Nederlands',fr='Frans'),'fr':dict(es='espagnol',en='anglais',de='allemand',nl='néerlandais',fr='français')}
TOP={'villas':('web','asistentes','integraciones'),'inmo':('web','asistentes','publicidad'),'clinicas':('asistentes','web','seo'),'rest':('asistentes','redes','web'),'reformas':('web','redes','asistentes'),'solar':('web','asistentes','publicidad'),'consul':('web','redes','video')}
PRU={'solar':[('sys','pjv-sys4'),('panueva','pjv-pa1')],'rest':[('r404',None)]}
# reseñas reales de Google que se enseñan en cada sector (posición en la lista de la portada)
RES={'villas':(0,1),'inmo':(1,2),'clinicas':(2,3),'reformas':(3,4),'consul':(4,0)}
def comi(l): return ('«','»') if l=='es' else ('“','”') if l in('en','nl') else ('„','“') if l=='de' else ('« ',' »')
def quejas(l,xs,p=''):
    'lo que se oye en el negocio, la respuesta y los servicios que la hacen posible'
    ab,ce=comi(l)
    f=''.join(f'<li class="do vd" data-ap><h3>{ab}{e(q)}{ce}</h3><div><p class="q">{e(h)}</p><p>{e(p)}</p><ul class="chs">{chips([(rs(s,l),ns(s,l)) for s in ks])}</ul></div></li>' for ks,q,h,p in xs)
    return f'<section class="s m" data-z="dolores"><div class="w">{cab(t_("dol",l),e(p or t_("dol-p",l)),True)}<ul class="dos-l">{f}</ul></div></section>'
def dolores(l,k): return quejas(l,[(ks,*tx[l]) for ks,tx in DOL[k]])
def hora(h,l):
    H_,M=h.split(':')
    if l=='en': n=int(H_); return f'{n-12 if n>12 else n}:{M} pm' if n>=12 else f'{n}:{M} am'
    return {'es':h,'de':h,'nl':h,'fr':f'{H_} h {M}'}[l]
def charla(l,k):
    li,h,ms=CH[k]; x=X[k][l]; tx=t_('ch-m',l) if li==l else t_('ch-o',l).format(x=LN[l][li])
    bu=''.join(f'<p class="{"yo" if i%2==0 else "as"}" lang="{li}" data-ap style="--i:{4+i*7}"><span class="oculto" lang="{l}">{e(t_("yo" if i%2==0 else "as",l))}: </span>{e(m)}</p>' for i,m in enumerate(ms))
    return (f'<section class="s a" data-z="ejemplo"><div class="w cha-g"><div data-ap><h2>{e(t_("ch",l).format(h=hora(h,l)))}</h2><p class="g1">{e(tx)}</p><div class="cha-a"><b>{e(t_("ch-a",l))}</b><p>{e(x["av"])}</p></div><div class="acc">{b(t_("ch-b",l),r("/demo-asistente-ia/",l),"g")}</div><p class="nota">{e(t_("ch-n",l))}</p></div>'
            f'<figure class="cha vd vb"><div class="cha-c">{esfp("asistentes")}<b>{e(t_("as",l))}</b><span>{h} · {li.upper()}</span></div>{bu}</figure></div></section>')
def tarjetas(l,ks,tx): return '<div class="tcs" data-ap>'+''.join(f'<a class="tc vd" data-3d="6" href="{rs(s,l)}"><div class="tc-i cielo">{esf(s)}</div><div class="tc-t"><h3>{e(ns(s,l))}</h3><p>{e(tx(s))}</p><span class="en"><span>{u("ver",l)}</span>{F}</span></div></a>' for s in ks)+'</div>'
def filas(l,ks,tx): return '<ul class="dls ic" data-ap>'+''.join(f'<li class="dl">{esfp(s)}<h3><a href="{rs(s,l)}">{e(ns(s,l))}</a></h3><p>{e(tx(s))}</p></li>' for s in ks)+'</ul>'
def empezar(l,k):
    tx=lambda s:SS[s][k][ix(l)]
    return f'<section class="s n" data-z="servicios"><div class="w">{cab(t_("emp",l),e(t_("emp-p",l)),True)}{tarjetas(l,TOP[k],tx)}<h2 class="sub" data-ap>{e(t_("des",l))}</h2>{filas(l,[s for f in FAM for s in f[2] if s not in TOP[k]],tx)}</div></section>'
def prueba(l,k):
    if k in PRU:
        Q=proy(l); o=''
        for pj,v in PRU[k]:
            x=Q[pj]; pv=dict(x['v']).get(v,'')
            o+=f'<article class="pj" data-ap>{visual(pj,v,pv,alt=x["t"])}<div><p class="pj-c">{e(x["cat"])}</p><h3>{e(x["t"].replace(" · ",chr(160)+"· "))}</h3><p>{e(x["d"])}</p>{f"<p class=nota>{e(pv)}.</p>" if pv else ""}<div class="acc">{enl(u("pj-ver",l),r("/proyectos/",l)+"#"+pj)}</div></div></article>'
        return f'<section class="s m" data-z="prueba"><div class="w">{cab(t_("pru",l))}<div class="pjs">{o}</div></div></section>'
    p=P[l]; c=''.join(f'<article class="re vd md"><p>{e(t)}</p><footer><b>{e(n)}</b>{e(s)}</footer></article>' for _,t,n,s in (p['res'][i] for i in RES[k]))
    return f'<section class="s m" data-z="resenas"><div class="w"><div class="cab" data-ap><h2>{e(p["res-h"])}</h2><p class="po-p">{ESTR}<a href="{RES_URL}" target="_blank" rel="noopener">{u("res-media",l)}</a></p></div><div class="res" data-ap>{c}</div></div></section>'
def saber(l,k):
    x=X[k][l]
    if 'sab' not in x: return ''
    fu=' · '.join(f'<a href="{e(h)}" target="_blank" rel="noopener">{e(a[0 if l=="es" else 1])}</a>' for a,h in FU[k])
    return f'<section class="s m m2" data-z="saber"><div class="w">{cab(t_("sab",l))}<div class="sab">'+''.join(f'<article data-ap><h3>{e(a)}</h3><p>{e(c)}</p></article>' for a,c in x['sab'])+f'</div><p class="nota fue">{e(t_("fu",l))}: {fu}. {e(t_("sab-n",l))}</p></div></section>'
# ---------- los demás sectores ----------
MAIN={v[0]:k for k,v in SECT.items()}
IMG={'academias-formacion':'sx-acad','beach-clubs-ocio':'sec-beach','cafeterias-beach-bars':'sx-cafe','catering-chefs-privados':'sx-chef','family-offices-inversores':'sx-fam','gimnasios-entrenadores':'sx-gym','fotografos-productoras':'sx-foto','peluquerias-barberias':'sx-pelu','tiendas-comercio-local':'sx-shop','clubes-golf':'sec-golf','bodas-eventos':'sec-boda','hoteles-apartamentos':'sx-hotel','gestion-propiedades':'sx-gest','interiorismo-arquitectura':'sec-inter','colegios-internacionales':'sx-cole','abogados-asesores':'sec-abog','alquiler-coches-lujo':'sec-coche','fisioterapia':'sx-fisio','agencias-viajes-experiencias':'sx-viaje','joyerias-moda':'sx-joya','clubes-deportivos-padel':'sx-padel','startups-tecnologicas':'sx-tech','veterinarias':'sx-vet','wellness-spas-retiros':'sec-well','yates-charter-nautico':'sec-yate','clinicas-dentales':'sx-dent'}
GRU=(('villas-alquiler-vacacional','hoteles-apartamentos','gestion-propiedades','agencias-viajes-experiencias','yates-charter-nautico'),('alquiler-coches-lujo','yates-charter-nautico','clubes-golf','beach-clubs-ocio','hoteles-apartamentos'),
     ('clinicas-esteticas','clinicas-dentales','fisioterapia','wellness-spas-retiros','veterinarias'),('peluquerias-barberias','gimnasios-entrenadores','wellness-spas-retiros','clinicas-esteticas','tiendas-comercio-local'),
     ('restaurantes','cafeterias-beach-bars','beach-clubs-ocio','catering-chefs-privados','bodas-eventos'),('inmobiliarias','constructoras-reformas','interiorismo-arquitectura','energia-solar','gestion-propiedades'),
     ('abogados-asesores','family-offices-inversores','consultores-premium','startups-tecnologicas','inmobiliarias'),('academias-formacion','colegios-internacionales','clubes-deportivos-padel','gimnasios-entrenadores'),('tiendas-comercio-local','joyerias-moda','fotografos-productoras','cafeterias-beach-bars'))
ORD=list(dict.fromkeys(s for g in GRU for s in g if s in IMG))+[s for s in IMG if not any(s in g for g in GRU)]
def par(s):
    o=[]
    for g in GRU:
        if s in g: o+=[x for x in g if x!=s and x not in o]
    return o[:5]
def img(s): return SECT[MAIN[s]][1] if s in MAIN else IMG[s]
def nom(s,l): return nc(MAIN[s],l) if s in MAIN else H[r(f'/sectores/{s}/',l)]['mig'][-1][1]
def cerca(l,hs):
    a=''.join(f'<li><a class="pe" href="{r(f"/sectores/{h}/",l)}">{mun(img(h),"52px")}{e(nom(h,l))}</a></li>' for h in hs); z=chips([(r(f'/zonas/{k}/',l),n) for k,n in ZONAS])
    return f'<section class="s n" data-z="relacionados"><div class="w col2 sinp" data-ap><div><h2>{e(t_("her",l))}</h2><ul class="pes">{a}</ul></div><div><h2>{e(t_("zon",l))}</h2><ul class="chs">{z}</ul></div></div></section>'
def ld_serv(url,h,d,ks,l,pub): return {'@type':'Service','@id':DOM+url+'#service','name':h,'serviceType':[ns(s,l) for s in ks],'description':d,'url':DOM+url,'provider':{'@id':DOM+'/#org'},'areaServed':{'@type':'AdministrativeArea','name':'Costa del Sol'},'audience':{'@type':'BusinessAudience','audienceType':pub}}
CINE={'villas':(102,141),'inmo':(72,120),'clinicas':(18,66),'rest':(108,141),'reformas':(84,132),'solar':(96,141),'consul':(30,78)}
def sector(k,l):
    x=X[k][l]; es='/sectores/'+SECT[k][0]+'/'; url=rc(k,l); m=[(r('/',l),u('inicio',l)),(r('/sectores/',l),u('sectores',l)),(None,nc(k,l))]
    c=(cabeza(l,m,x['h'],e(x['l']),'',bdiag(l,q='?s='+k)+bwa(l,u('wa-hola',l)+nc(k,l)+'.'),mundo=mun(SECT[k][1],'(max-width:899px) 72vw, 41vw',True))
       +dolores(l,k)+charla(l,k)+empezar(l,k)+prueba(l,k)+saber(l,k)+faq(l,[(a,e(t)) for a,t in x['q']])+cerca(l,HER[k])+cierre(l,q='?s='+k))
    return pagina(es,l,x['t'],x['d'],c,ld=grafo(url,l,x['t'],x['d'],m,[ld_serv(url,x['h'],x['d'],TOP[k],l,nc(k,l)),ld_faq(x['q'])]),cine=CINE[k])
def otro(s,l):
    es=f'/sectores/{s}/'; url=r(es,l); d=H[url]; n=nom(s,l); m=[(r('/',l),u('inicio',l)),(r('/sectores/',l),u('sectores',l)),(None,n)]
    t=tit(d['title']); acc=bdiag(l)+bwa(l,u('wa-hola',l)+n+'.'); mu=mun(IMG[s],'(max-width:899px) 72vw, 41vw',True); k=list(IMG).index(s)%5; ci=((54,96),(12,60),(100,141),(72,112),(42,90))[k]
    if s in OT:
        h,qs,tip=situaciones(s,l); ks=[]
        for q in qs: ks+=[x for x in q[0] if x not in ks]
        c=(cabeza(l,m,h,e(d['lead']),sinm(d['title']),acc,mundo=mu)+quejas(l,qs)
           +f'<section class="s a" data-z="hoy"><div class="w hoy"><p class="eb">{e(HOY_T[ix(l)])}</p><h2 data-ap>{e(tip)}</h2><div class="acc" data-ap>{bdiag(l)}</div></div></section>'
           +f'<section class="s n" data-z="servicios"><div class="w">{cab(t_("emp",l),e(t_("emp-p",l)),True)}{tarjetas(l,ks[:3],lambda x:SERV[x][2][ix(l)])}</div></section>'+cerca(l,par(s))+cierre(l)); q=[]
    else:
        B={b['t']:b for b in d['b']}; co=B['cols']['c']; ks=[SERV_DE[enes(a['u'])] for a in B['rel']['a'] if enes(a['u']) in SERV_DE]; q=propias(B['faq']['q'],l); h=d['h1']
        c=(cabeza(l,m,h,e(d['lead']),'',acc,mundo=mu)
           +f'<section class="s a" data-z="problema"><div class="w prb"><h2 class="i" data-ap>{e(B["int"]["p"])}</h2><div class="vd vb" data-ap><h3>{e(co[0]["h"])}</h3>{lis([e(x) for x in co[0]["l"]],"no")}</div></div></section>'
           +f'<section class="s m" data-z="servicios"><div class="w">{cab(co[1]["h"])}<ul class="lis d2" data-ap>{"".join(f"<li>{e(x)}</li>" for x in co[1]["l"])}</ul><h2 class="sub" data-ap>{e(t_("emp",l))}</h2>{tarjetas(l,ks[:3],lambda x:SERV[x][2][ix(l)])}</div></section>'
           +f'<section class="s n" data-z="ejemplo"><div class="w">{cab(co[2]["h"])}<ol class="fas" data-ap>{"".join(f"<li class=fa><h3>{e(x)}</h3></li>" for x in co[2]["o"])}</ol></div></section>'
           +(faq(l,[(a,e(z)) for a,z in q]) if q else '')+cerca(l,par(s))+cierre(l))
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_serv(url,h,d['desc'],ks,l,n)]+([ld_faq(q)] if q else [])),cine=ci)
def indice(l):
    from portada import sectores7
    es='/sectores/'; url=r(es,l); m=[(r('/',l),u('inicio',l)),(None,u('sectores',l))]; t,d=t_('i-t',l),t_('i-d',l)
    tri='<span class="tri">'+''.join(f'<i>{mun(SECT[k][1],"(max-width:899px) 44vw, 24vw",True)}</i>' for k in('villas','rest','solar'))+'</span>'
    ot=''.join(f'<li><a class="mn" href="{r(f"/sectores/{s}/",l)}">{mun(IMG[s],"(max-width:700px) 30vw, 12vw")}<h3>{e(nom(s,l))}</h3></a></li>' for s in ORD)
    c=(cabeza(l,m,t_('i-h',l),e(t_('i-l',l)),'',bdiag(l),mundo=tri)+sectores7(l,None,'','s n','h2',None)
       +f'<section class="s" data-z="otros"><div class="w">{cab(t_("i-m",l),e(t_("i-mp",l)),True)}<ul class="mns pq" data-ap>{ot}</ul></div></section>'+cierre(l))
    li={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'name':nom(s,l),'url':DOM+r(f'/sectores/{s}/',l)} for i,s in enumerate(list(MAIN)+list(IMG))]}
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,[li],tipo='CollectionPage'),cine=(54,120))
