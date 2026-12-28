"""Vídeos, Prueba un asistente y Guía gratuita."""
from base import *
import base
from media_txt import M,VT
from videos_sub import S as DICE
import subtitulos
from paginas import camino
from sectores import tarjetas
import herr
V=json.load(open(AQUI+'/contenido/videos.json',encoding='utf-8')); G=json.load(open(AQUI+'/contenido/guia.json',encoding='utf-8'))
for q in V: V[q].update(tema=VT[q][0],sv=VT[q][1],k=(VT[q]+('',))[2])
for q in V:   # cada vídeo tiene su página: Google solo enseña un vídeo si es lo principal de la página
    V[q]['r']=f'/videos/{V[q]["u"]["es"]}/'; ALT[V[q]['r']]={l:('' if l=='es' else '/'+l)+f'/videos/{V[q]["u"][l]}/' for l in IDI}; ESDE.update({p:V[q]['r'] for p in ALT[V[q]['r']].values()})
NOM={'es':'Español','en':'English','de':'Deutsch','nl':'Nederlands','fr':'Français'}
TEMAS=(('ia','v-ia1','asistentes'),('web','v-web','web'),('marca','v-marca','estrella'),('clientes','v-clientes','publicidad'))
PLAY='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.1v13.8L19 12z"/></svg>'
def m_(k,l): return M[k][ix(l)]
def js_paginas(): return f'<script defer src="/js/paginas.js?v={base.V}.1"></script>'
def num(l,t,n): return m_(t,l).replace('{n}',str(n))
def dura(s): return f'{s//60}:{s%60:02d}'
def orden(l):
    'primero los que hablan en el idioma de la página (o en inglés); luego, los más cortos de cada tema se van alternando'
    a='es' if l=='es' else 'en'; ini={'es':['13','07','09','25','14','08','06','23'],'en':['11','04','05','22','28','03','15','02','24','27','12','31','30','19','26','16','20','29','17','01','21','10']}
    return ini[a]+ini['en' if a=='es' else 'es']
def frases(k,l): return [[x[0],x[2+('es','en','de','nl','fr').index(l)]] for x in DICE[k]]
def poster(k,ya=False): return f'<picture><source type="image/avif" srcset="/assets/v3/vid/{k}.avif"><img src="/assets/v3/vid/{k}.webp" width="600" height="1067" alt="" {"" if ya else "loading=lazy "}decoding="async"></picture>'
def ficha(k,l,at='',dentro=''): return f'<li class="vc"{at}><a data-3d="6" href="{r(V[k]["r"],l)}"{dentro}>{poster(k)}<span class="vc-t"><span class="vc-d">{V[k]["l"].upper()} · {dura(V[k]["s"])}</span><span class="vc-p">{PLAY}</span><b>{e(V[k]["t"][l])}</b></span></a></li>'
def tema_(k,l): return m_(dict((a,b) for a,b,_ in TEMAS)[V[k]['tema']],l)
def sigue(k,l): return [ns(V[k]['sv'],l),rs(V[k]['sv'],l)] if V[k]['sv'] else [u('sobre',l),r('/sobre-nosotros/',l)]
SUBIDO='2026-12-02T00:00:00+01:00'
CSSV='<style>.vp h1{--fg:clamp(2.1rem,1.45rem + 2.5vw,4.3rem);--fm:clamp(1.25rem,1rem + 1.1vw,2rem);--fs:clamp(1.75rem,1.2rem + 2.2vw,3.3rem)}.vp-g{display:grid;grid-template-columns:minmax(0,1fr);gap:1.3rem}.vp-v{--al:min(54vh,36rem);--al:min(54svh,36rem)}.vp-v .sv{height:var(--al);width:calc(var(--al)*.5625);margin-inline:auto;overflow:hidden;border-radius:var(--r-g);background:var(--esp-n);box-shadow:0 50px 90px -45px rgba(74,50,38,.8)}.vp-v video{display:block;width:100%;height:100%}.vp-v video::cue{background:rgba(20,12,8,.86);color:#fff;font:600 1em var(--f-x)}.vp-t .vd{margin-top:1.5rem;padding:1.35rem 1.4rem 1.2rem}.vp-t .h3{font-size:clamp(1.2rem,1.1rem + .4vw,1.45rem);line-height:1.2}.vp-t .vt{margin:.7rem -.7rem 0}.vp-t .vd p{margin-top:.6rem}.vp-t .acc{margin-top:1.5rem}.vp-t .acc p{flex-basis:100%}@media(max-width:899px){.ph.vp{padding-top:98px}.vp .ph-t{padding-top:.4rem}.vp .ph-t .eb{display:none}.vp-g{gap:1.1rem}.vp .mig{margin-bottom:.4rem}.vp .mig li:last-child{display:none}.vp-t .en1{margin-top:.4rem}}.vp-t small{display:block;margin-top:.2rem;font:500 .94rem/1.4 var(--f-x);letter-spacing:0;color:var(--tx-2)}@media(min-width:700px){.vp~.s .vg{grid-template-columns:repeat(4,minmax(0,1fr))}}@media(min-width:900px){.vp-t .vd{padding:1.6rem 1.8rem 1.4rem}.vp-g{grid-template:"h v" auto "t v" 1fr/minmax(0,1fr) auto;column-gap:clamp(2.5rem,6vw,6rem)}.vp-h{grid-area:h}.vp-t{grid-area:t}.vp-v{grid-area:v;--al:min(100vh - 11rem,42rem);--al:min(100svh - 11rem,42rem)}.vp-v .sv{position:sticky;top:6.5rem}}</style>'
def video(k,l):
    'la página de un vídeo: el vídeo a la vista nada más entrar, su texto y por dónde seguir'
    v=V[k]; es=v['r']; url=r(es,l); h=v['t'][l]; m=camino(l,('/videos/',u('videos',l)),(None,h)); t=tit(f'{h} ({m_("v-mini",l)})'); d=f'{v["p"][l]} {num(l,"v-txt",v["s"])}'; d=d if len(d)<=160 else v['p'][l]
    su=f'/assets/videos/subs/{k}-{l}.vtt?v={base.V}'; suyo=v['l']==l; F_=DICE[k]; n=ix(l)
    rep=(f'<div class="vp-v"><div class="sv"><video controls playsinline preload="metadata" data-k="{k}" data-i="{v["l"]}" data-sub="{l}|{NOM[l]}|{su}|{int(suyo)}" poster="/assets/v3/vid/{k}.webp" width="720" height="1280" aria-label="{e(h)}"><source src="/assets/videos/v{k}.mp4" type="video/mp4"><track kind="{"captions" if suyo else "subtitles"}" srclang="{l}" label="{NOM[l]}" src="{su}" default></video></div></div>')
    dice=''.join(f'<li><button type="button" data-t="{x[0]}"><i>{dura(int(x[0]))}</i><span>{e(x[2+n])}</span></button></li>' for x in F_)
    pide=f'<div class="acc"><p>{e(m_("v-kp",l))}</p>{b(m_("v-kw",l).replace("{k}",v["k"]),wa(m_("v-wa",l).replace("{t}",h).replace("{k}",v["k"])),"g",ext=True,flecha=False)}</div>' if v['k'] else ''
    sg=sigue(k,l); seg=f'<div class="vd"><h2 class="h3">{e(m_("v-rel",l))}</h2>{f"<p>{e(SERV[v['sv']][2][n])}</p>" if v["sv"] else ""}<p>{enl(*sg)}</p></div>'; tr='' if suyo else f'<small>{e(m_("v-de-"+v["l"],l))}</small>'
    c=(f'<section class="ph sin vp" data-z="cabeza"><div class="w">{migas(l,m)}<div class="vp-g"><div class="ph-t vp-h"><p class="eb">{e(tema_(k,l))} · {v["l"].upper()} · {dura(v["s"])}</p><h1>{e(h)}</h1></div>{rep}'
       f'<div class="vp-t"><p class="en1">{e(v["p"][l])}</p><div class="vd"><h2 class="h3">{e(m_("v-dice",l))}{tr}</h2><ol class="vt">{dice}</ol></div>{pide}{seg}<div class="acc">{bdiag(l)}</div><p class="av-ia">{e(m_("v-ia",l))}</p></div></div></div></section>')
    T=[x for x in orden(l) if V[x]['tema']==v['tema']]; i=T.index(k); mas=[T[(i+j)%len(T)] for j in range(1,min(5,len(T)))]
    c+=f'<section class="s a" data-z="galeria"><div class="w">{cab(m_("v-otros",l))}<ul class="vg">{"".join(ficha(x,l) for x in mas)}</ul><p class="vm">{b(num(l,"v-mas",len(V)),r("/videos/",l),"g")}</p></div></section>'+cierre(l,m_('v-c',l),m_('v-cp',l))
    mini,mp4=f'{DOM}/assets/videos/v{k}.jpg',f'{DOM}/assets/videos/v{k}.mp4'
    ld={'@type':'VideoObject','@id':DOM+url+'#video','name':h,'description':v['p'][l],'thumbnailUrl':[mini],'contentUrl':mp4,'uploadDate':SUBIDO,'duration':f'PT{v["s"]}S','width':720,'height':1280,'inLanguage':v['l'],'transcript':' '.join(x[2+IDI.index(v['l'])] for x in F_),'url':DOM+url,'mainEntityOfPage':{'@id':DOM+url+'#page'},'publisher':{'@id':DOM+'/#org'}}
    VIDEOS[url]=dict(mini=mini,mp4=mp4,t=h,p=v['p'][l],s=v['s'],f=SUBIDO)
    g=grafo(url,l,t,d,m,[ld]); g['@graph'][0]['mainEntity']={'@id':DOM+url+'#video'}
    return pagina(es,l,t,d,c,ld=g,css=CSSV,js=f'<script defer src="/js/video.js?v={base.V}"></script>',cine=(108,141))
def videos(l):
    if l=='es': subtitulos.escribe()
    es='/videos/'; url=r(es,l); m=camino(l,(None,u('videos',l))); t,d=tit(m_('v-t',l)),m_('v-d',l); O=orden(l)
    bola=(f'<div class="bv"><button class="bv-b" type="button" data-vid="{O[0]}" aria-label="{e(m_("v-ver",l))}: {e(V[O[0]]["t"][l])}"><span class="bv-c"><video data-v="/assets/v3/vid/hola.mp4?v={base.V}" poster="/assets/v3/vid/hola.webp" width="600" height="600" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></span>{esf("astro","(max-width:899px) 78vw, 40vw",True)}<span class="bv-p">{PLAY}</span></button>'
          '<ul class="bv-t">'+''.join(f'<li><button type="button" data-ir="{k}">{esfp(ic)}<span>{e(m_(n,l))}</span></button></li>' for k,n,ic in TEMAS)+'</ul></div>')
    cab_=cabeza(l,m,m_('v-h',l),e(m_('v-l',l)),acc=f'<button class="b" type="button" data-vid="{O[0]}">{e(m_("v-ver",l))}{F}</button>'+bdiag(l,cls='g'),mundo=bola,extra=f'<p class="av-ia">{e(m_("v-ia",l))}</p>')
    fil=lambda n,xs:f'<fieldset class="vf"><legend>{e(m_("v-tema" if n=="tema" else "v-idi",l))}</legend>'+''.join(f'<label class="op"><input type="radio" name="{n}" value="{k}"{" checked" if not k else ""}><span>{e(x)}</span></label>' for k,x in xs)+'</fieldset>'
    tar=''.join(ficha(k,l,f' data-tema="{V[k]["tema"]}" data-idi="{V[k]["l"]}"{" data-mas" if n>11 else ""}',f' data-vid="{k}"') for n,k in enumerate(O))
    gal=(f'<section class="s a" id="galeria" data-z="galeria"><div class="w">{cab(m_("v-g",l))}<form class="vfs" data-ap>{fil("tema",[("",m_("v-todos",l))]+[(k,m_(n,l)) for k,n,_ in TEMAS])}{fil("idi",[("",m_("v-todos",l)),("es",m_("v-es",l)),("en",m_("v-en",l))])}</form><p class="vcu" role="status" data-n="{e(m_("v-n",l))}" data-1="{e(m_("v-1",l))}" data-0="{e(m_("v-0",l))}"></p>'
         f'<ul class="vg">{tar}</ul><p class="vm"><button class="b g" type="button" data-todo>{e(num(l,"v-mas",len(O)))}</button></p></div></section>')
    # ventana del reproductor
    di=(f'<dialog class="vdl" aria-labelledby="vd-t"><div class="vdl-c"><div class="vdl-v"><div class="sv"><video controls playsinline preload="none" width="720" height="1280"></video></div></div><div class="vdl-t"><p class="eb" data-tm></p><h2 id="vd-t" tabindex="-1"></h2><p data-tx></p><h3>{e(m_("v-dice",l))}<small data-tr></small></h3><ol class="vt"></ol>'
        f'<div class="vdl-k" hidden><p>{e(m_("v-kp",l))}</p><a class="b g" data-kw target="_blank" rel="noopener" href="{e(wa(u("wa-hola",l)))}">WhatsApp</a></div><p class="vdl-r">{e(m_("v-rel",l))}: <a class="en" data-sv href="{rs("video",l)}"><span>{e(ns("video",l))}</span>{F}</a></p><p class="vdl-r"><a class="en" data-pg href="{r(V[O[0]]["r"],l)}"><span>{e(m_("v-pag",l))}</span>{F}</a></p>'
        f'<div class="vdl-n"><button class="b g peq" type="button" data-pa="-1">{e(m_("v-ant",l))}</button><button class="b peq" type="button" data-pa="1">{e(m_("v-sig",l))}</button></div></div><button class="vdl-x" type="button" aria-label="{e(m_("v-cerrar",l))}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div></dialog>')
    da={'v':{k:{'t':V[k]['t'][l],'p':V[k]['p'][l],'l':V[k]['l'],'m':tema_(k,l),'s':sigue(k,l),'u':r(V[k]['r'],l),'k':V[k]['k'],'c':frases(k,l)} for k in O},'n':NOM,'q':base.V,'de':{'en':m_('v-de-en',l),'es':m_('v-de-es',l)},'kw':m_('v-kw',l),'wa':m_('v-wa',l)}
    ld=[{'@type':'ItemList','name':m_('v-h',l),'numberOfItems':len(O),'itemListElement':[{'@type':'ListItem','position':n+1,'name':V[k]['t'][l],'url':DOM+r(V[k]['r'],l)} for n,k in enumerate(O)]}]
    ci=cierre(l,m_('v-c',l),m_('v-cp',l))
    c=cab_+gal+ci+di+f'<script type="application/json" id="d-vi">'+json.dumps(da,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>'
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,ld,tipo='CollectionPage'),js=js_paginas(),cine=(108,141))
# ---------- prueba un asistente ----------
WT=('main_label','start_chat','new_call','end_chat','collapse','connecting_status','chatting_status','input_placeholder_text_only','input_placeholder_new_conversation','user_ended_conversation','agent_ended_conversation','error_occurred','initiate_feedback','thanks_for_feedback','send_message','typing_indicator','thinking_status')
WX={'es':('Prueba nuestro asistente de IA','Empezar a chatear','Nuevo chat','Terminar chat','Cerrar','Conectando…','Chateando con LuXy · IA de LuXera Digital','Escribe tu pregunta…','Cuéntame qué negocio tienes…','Has terminado el chat','El asistente ha terminado el chat','Ha ocurrido un error','¿Qué te ha parecido?','¡Gracias por tu opinión!','Enviar','Escribiendo…','Pensando…'),
'en':('Try our AI assistant','Start chatting','New chat','End chat','Close','Connecting…','Chatting with LuXy · LuXera Digital’s AI','Type your question…','Tell me what business you have…','You ended the chat','The assistant ended the chat','Something went wrong','How was it?','Thanks for your feedback!','Send','Typing…','Thinking…'),
'de':('Testen Sie unseren KI-Assistenten','Chat starten','Neuer Chat','Chat beenden','Schließen','Verbindung wird aufgebaut …','Chat mit LuXy · KI von LuXera Digital','Schreiben Sie Ihre Frage …','Erzählen Sie mir von Ihrem Unternehmen …','Sie haben den Chat beendet','Der Assistent hat den Chat beendet','Es ist ein Fehler aufgetreten','Wie war es?','Danke für Ihre Rückmeldung!','Senden','Schreibt …','Denkt nach …'),
'nl':('Probeer onze AI-assistent','Begin met chatten','Nieuwe chat','Chat beëindigen','Sluiten','Verbinden…','Chat met LuXy · AI van LuXera Digital','Typ je vraag…','Vertel me wat voor bedrijf je hebt…','Je hebt de chat beëindigd','De assistent heeft de chat beëindigd','Er is iets misgegaan','Hoe vond je het?','Bedankt voor je mening!','Versturen','Typt…','Denkt na…'),
'fr':('Essayez notre assistant IA','Commencer à discuter','Nouveau chat','Terminer le chat','Fermer','Connexion…','Discussion avec LuXy · IA de LuXera Digital','Écrivez votre question…','Parlez-moi de votre entreprise…','Vous avez terminé le chat','L’assistant a terminé le chat','Une erreur est survenue','Qu’en avez-vous pensé ?','Merci pour votre avis !','Envoyer','Écrit…','Réfléchit…')}
# avisos pequeños de la ventana: en español los da el servicio (su idioma de base); en los otros cuatro los pone la página
WT2=('open_chat','expand','expand_widget','collapse_widget','copied','copy_id','reconnecting_status','queue_waiting_status','queue_waiting_status_short','queue_timed_out','input_label','request_follow_up_feedback','thanks_for_feedback_details','follow_up_feedback_placeholder','submit','go_back','copy','download','wrap','rich_content_unavailable','carousel_previous','carousel_next','new_message','new_messages')
WX2={'en':('Open chat','Open','Make window larger','Make window smaller','Copied!','Copy ID','Reconnecting…','All assistants are busy right now. We’ll connect you automatically as soon as one is free.','Waiting for a free assistant','All assistants are still busy. Please try again later.','Type your message','Tell us more','Your feedback helps us improve our service and support you better in future.','Tell us more about your experience…','Send','Go back','Copy','Download','Wrap lines','This content could not be displayed','Previous','Next','1 new message','{count} new messages'),
'de':('Chat öffnen','Öffnen','Fenster vergrößern','Fenster verkleinern','Kopiert!','ID kopieren','Verbindung wird wiederhergestellt …','Im Moment sind alle Assistenten beschäftigt. Wir verbinden Sie automatisch, sobald einer frei ist.','Warten auf einen freien Assistenten','Es sind noch alle Assistenten beschäftigt. Bitte versuchen Sie es später noch einmal.','Nachricht eingeben','Erzählen Sie uns mehr','Ihre Rückmeldung hilft uns, unseren Service zu verbessern und Sie künftig besser zu unterstützen.','Erzählen Sie uns mehr über Ihre Erfahrung …','Absenden','Zurück','Kopieren','Herunterladen','Zeilen umbrechen','Dieser Inhalt konnte nicht angezeigt werden','Zurück','Weiter','1 neue Nachricht','{count} neue Nachrichten'),
'nl':('Chat openen','Openen','Venster vergroten','Venster verkleinen','Gekopieerd!','ID kopiëren','Opnieuw verbinden…','Alle assistenten zijn op dit moment bezet. We verbinden je automatisch zodra er een vrij is.','Wachten op een vrije assistent','Alle assistenten zijn nog steeds bezet. Probeer het later opnieuw.','Typ je bericht','Vertel ons meer','Je mening helpt ons om onze service te verbeteren en je in de toekomst beter te helpen.','Vertel ons meer over je ervaring…','Versturen','Terug','Kopiëren','Downloaden','Regels afbreken','Deze inhoud kon niet worden getoond','Vorige','Volgende','1 nieuw bericht','{count} nieuwe berichten'),
'fr':('Ouvrir le chat','Ouvrir','Agrandir la fenêtre','Réduire la fenêtre','Copié\u00a0!','Copier l’ID','Reconnexion…','Tous les assistants sont occupés pour le moment. Nous vous connecterons automatiquement dès que l’un d’eux sera libre.','En attente d’un assistant libre','Tous les assistants sont encore occupés. Veuillez réessayer plus tard.','Écrivez votre message','Dites-nous-en plus','Votre avis nous aide à améliorer notre service et à mieux vous accompagner à l’avenir.','Parlez-nous davantage de votre expérience…','Envoyer','Retour','Copier','Télécharger','Retour à la ligne','Ce contenu n’a pas pu être affiché','Précédent','Suivant','1 nouveau message','{count} nouveaux messages')}
assert all(len(v)==len(WT2) for v in WX2.values())
def demo(l):
    es='/demo-asistente-ia/'; url=r(es,l); m=camino(l,('/servicios/',u('servicios',l)),('/servicios/'+SERV['asistentes'][0]+'/',ns('asistentes',l)),(None,u('demo',l))); t,d=tit(m_('d-t',l)),m_('d-d',l)
    caja=(f'<div class="dm" data-demo><button class="b" type="button" data-abre>{e(m_("d-b",l))}{F}</button><p class="dm-e" role="status"></p><p class="av-ia">{e(m_("d-av",l))}</p></div>')
    cab_=cabeza(l,m,m_('d-t',l),e(m_('d-l',l)),extra=caja,esfera=esf('demo','(max-width:899px) 72vw, 41vw',True))
    fr=''.join(f'<li><button type="button" class="dic" data-copia>{e(x)}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M9 9h10v11H9zM5 15V4h10"/></svg></button></li>' for x in m_('d-is',l))
    a=(f'<section class="s a" data-z="pistas"><div class="w col2"><div data-ap><h2>{e(m_("d-i",l))}</h2><p>{e(m_("d-ip",l))}</p><ul class="dis">{fr}</ul><p class="dm-c" role="status" data-ok="{e(m_("d-co",l))}"></p></div><div class="vd vb dil" data-ap><h3>{e(m_("d-n",l))}</h3>{lis([e(x) for x in m_("d-ns",l)],"no")}<p>{enl(m_("d-hum",l),wa(u("wa-hola",l)))}</p></div></div></section>')
    b_=(f'<section class="s m" data-z="tuyo"><div class="w"><div class="col2 tit"><div data-ap><h2>{e(m_("d-h",l))}</h2></div><div data-ap>{lis([e(x) for x in m_("d-hs",l)])}</div></div><h2 class="sub" data-ap>{e(m_("d-c",l))}</h2><div class="sab c4" data-ap>'
        +''.join(f'<div><h3>{e(x)}</h3><p>{e(y)}</p></div>' for x,y in m_('d-cs',l))+f'</div><div class="acc" data-ap>{b(ns("asistentes",l),rs("asistentes",l))}{b(m_("d-cal",l),r("/herramientas/clientes-perdidos/",l),"g")}</div></div></section>')
    q=[(x,e(y)) for x,y in m_('d-q',l)]
    da={'t':{**dict(zip(WT,WX[l])),**dict(zip(WT2,WX2.get(l,())))},'abriendo':m_('d-va',l),'ya':m_('d-ya',l),'fuera':m_('d-fb',l),'otra':m_('d-ot',l)}
    ld=[{'@type':'WebApplication','name':'LuXy · LuXera Digital','url':DOM+url,'description':d,'applicationCategory':'BusinessApplication','operatingSystem':'Web','isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'EUR'},'provider':{'@id':DOM+'/#org'}},ld_faq(q)]
    c=cab_+a+b_+faq(l,q)+cierre(l)+'<script type="application/json" id="d-de">'+json.dumps(da,ensure_ascii=False,separators=(',',':'))+'</script>'
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,ld),js=js_paginas(),cine=(12,60))
# ---------- guía ----------
PASO=((('visibilidad','/visibilidad-chatgpt-ia/'),),(('blog','/blog/aparecer-primero-google-maps-marbella/'),('serv','seo')),(('an','/analizar/'),('serv','web')),(('blog','/blog/mas-resenas-google/'),),(('blog','/blog/como-aparecer-en-chatgpt/'),('serv','redes')),(('herr','vis'),('serv','auditoria')))
ICO=('globo','cita','web','estrella','redes','auditoria')
def enlace(l,k,v):
    if k=='serv': return rs(v,l),ns(v,l)
    if k=='herr': return r(herr.HERR[v][0],l),herr.nh(v,l)
    if k=='blog': return r(v,l),H[r(v,l)]['h1'].replace("'",'’')
    return r(v,l),u('chatgpt',l) if k=='visibilidad' else u('cta',l)
def guia(l):
    es='/guia-gratis/'; url=r(es,l); g=G[l]; h1=H[url]['h1']; m=camino(l,(None,u('guia',l))); t,d=tit(m_('g-t',l)),m_('g-d',l); lim=lambda s:e(s.replace("'",'’'))
    pdf=f'<a class="b" href="{g["pdf"]}" download data-ev="guia_descarga">{e(m_("g-b",l))}{F}</a>'
    cab_=cabeza(l,m,h1,e(m_('g-l',l)),acc=pdf+b(m_('g-b2',l),'#pasos','g',flecha=False),esfera=esf('guia','(max-width:899px) 72vw, 41vw',True),extra=f'<p class="av-ia">{e(m_("g-n",l).replace("{k}",str(g["kb"])))}</p>')
    ind=''.join(f'<li><a href="#p{n}"><i>{n}</i>{lim(c[0])}</a></li>' for n,c in enumerate(g['caps'],1))
    cap=''
    for n,(c,p,i,h) in enumerate(zip(g['caps'],PASO,ICO,m_('g-hs',l)),1):
        cap+=(f'<article class="gc vd vb" id="p{n}" data-ap><header>{esfp(i)}<h2><small>{n}</small>{lim(c[0])}</h2></header>{lis([lim(x) for x in c[1]])}<div class="gc-h"><b>{e(m_("g-hoy",l))}</b><p>{e(h)}</p></div><p class="gc-l"><span>{e(m_("g-ver",l))}</span>'+''.join(enl(x,y) for y,x in (enlace(l,*z) for z in p))+'</p></article>')
    pas=f'<section class="s a" id="pasos" data-z="pasos"><div class="w gg"><nav class="gi" aria-label="{e(m_("g-ix",l))}"><p>{e(m_("g-ix",l))}</p><ol>{ind}</ol><a class="en" href="#lista"><span>{e(m_("g-li",l))}</span>{F}</a></nav><div class="gcs"><p class="gin">{lim(g["intro"])}</p>{cap}</div></div></section>'
    li=''.join(f'<li><label class="gk"><input type="checkbox" value="{n}"><span>{lim(x)}</span></label></li>' for n,x in enumerate(g['lista']))
    da={'h':m_('g-he',l),'wa':m_('g-wa',l),'wo':m_('g-wo',l),'fa':m_('g-fa',l),'ok':m_('g-ok',l)}
    lis_=(f'<section class="s n" id="lista" data-z="lista"><div class="w gl" data-guia><div class="gl-t">{cab(m_("g-li",l),e(m_("g-lp",l)))}<ul class="gks" data-ap>{li}</ul><p class="gl-o" role="status"></p><div class="acc"><a class="b" data-pide target="_blank" rel="noopener" href="{e(wa(m_("g-wa",l)))}">{e(m_("g-fa",l))}</a><button class="b g" type="button" data-cero hidden>{e(m_("g-re",l))}</button></div></div><div class="gl-a">{herr.astro(0,"0/10",m_("g-he",l),"guia")}</div></div></section>')
    art={'@type':'HowTo','name':h1.replace("'",'’'),'description':d,'inLanguage':l,'step':[{'@type':'HowToStep','position':n,'name':c[0].replace("'",'’'),'text':' '.join(c[1]).replace("'",'’'),'url':f'{DOM}{url}#p{n}'} for n,c in enumerate(g['caps'],1)],'author':{'@id':DOM+'/#org'}}
    c=cab_+pas+lis_+cierre(l,m_('g-c',l),m_('g-cp',l))+'<script type="application/json" id="d-gu">'+json.dumps(da,ensure_ascii=False,separators=(',',':'))+'</script>'
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,[art]),js=js_paginas(),cine=(66,126))
