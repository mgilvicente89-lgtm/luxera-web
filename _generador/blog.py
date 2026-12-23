"""Blog: portada con filtros y artículos con índice, resumen, pasos y texto para copiar."""
from base import *
import base,datetime,math
from blog_txt import BT,BM,BC,BP
from blog_tit import TI,DE_,H1_
from paginas import camino
from sectores import tarjetas
from media import js_paginas
import herr
from analizar_txt import A as AN
POST=sorted((k.split('/')[2] for k in H if k.startswith('/blog/') and k!='/blog/'),key=lambda s:(H[f'/blog/{s}/']['fecha'],s),reverse=True)
TEM=(('buscar','seo'),('ia','asistentes'),('web','web'),('clientes','cita'))
MES={'es':'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre','en':'January February March April May June July August September October November December','de':'Januar Februar März April Mai Juni Juli August September Oktober November Dezember','nl':'januari februari maart april mei juni juli augustus september oktober november december','fr':'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'}
HERR_={'an':'/analizar/'}
def b_(k,l): return BT[k][ix(l)]
def ruta(s): return f'/blog/{s}/'
def cuando(s): return H[ruta(s)]['fecha']
def sale(s): return cuando(s)<=str(HOY)
def dia(f,l):
    a,m,d=(int(x) for x in f.split('-')); n=MES[l].split()[m-1]
    return {'es':f'{d} de {n} de {a}','en':f'{d} {n} {a}','de':f'{d}. {n} {a}','nl':f'{d} {n} {a}','fr':f'{"1er" if d==1 else d} {n} {a}'}[l]
AB={'es':('«','»'),'en':('“','”'),'de':('„','“'),'nl':('‘','’'),'fr':('« ',' »')}
def lim(t,l):
    'comillas y apóstrofos tipográficos de cada idioma'
    a,z=AB[l]; t=re.sub(r'"([^"]+)"',lambda m:a+m[1]+z,t); return t.replace("'",'’')
def dato(s,l): return H[r(ruta(s),l)]
def h1(s,l): return H1_.get((s,l)) or lim(dato(s,l)['h1'],l)
def desc(s,l): return DE_.get((s,l)) or lim(dato(s,l)['desc'],l)
def bloques(s,l):
    'texto heredado, con las frases que prometían de más ya cambiadas'
    B=[[t,x if isinstance(x,str) else list(x)] for t,x in next(b for b in dato(s,l)['b'] if b['t']=='post')['b']]
    for q,i,tx in BC:
        if q==s and i!='q1': B[i][1]=tx[ix(l)]
    return [[t,lim(x,l) if isinstance(x,str) else [lim(y,l) for y in x]] for t,x in B]
def dudas(s,l):
    Q=[list(q) for q in next(b for b in dato(s,l)['b'] if b['t']=='faq')['q']]
    for q,i,tx in BC:
        if q==s and i=='q1': Q[1][1]=tx[ix(l)]
    return [(lim(a,l),lim(c,l)) for a,c in Q]
def minutos(s,l):
    n=sum(len((x if isinstance(x,str) else ' '.join(x)).split()) for _,x in bloques(s,l))+sum(len(z.split()) for z in BP[s]['s'][ix(l)])+len((BP[s]['k'][ix(l)]+BP[s]['x'][ix(l)][1]).split())+sum(len((a+c).split()) for a,c in dudas(s,l))
    return max(2,math.ceil(n/210)),n
def bola(s,sizes,ya=False):
    v=BM[s][1]; return mun(v[2:],sizes,ya) if v.startswith('m:') else esf(v,sizes,ya)
def fecha_(s,l,ya=False):
    f=cuando(s); return f'<time datetime="{f}"{"" if ya or sale(s) else f" data-pub={f} hidden"}>{dia(f,l)}</time>'
def meta(s,l,ya=False): return f'<p class="bl-m"><span>{e(b_("t-"+BM[s][0],l))}</span>{fecha_(s,l,ya)}<span>{e(b_("min",l).replace("{n}",str(minutos(s,l)[0])))}</span></p>'
SV_={'buscar':'seo','ia':'asistentes','web':'web','clientes':'publicidad'}   # tema -> servicio, para el tema que aún no tiene artículos publicados
def vacio(l): return ''.join(f'<div class="bl-0 vd" data-cero="{k}" hidden><p>{e(b_("cero",l))}</p>{enl(ns(SV_[k],l),rs(SV_[k],l))}</div>' for k,_ in TEM if not any(sale(s) and BM[s][0]==k for s in POST))
def ficha(s,l,tag='h3',grande_=False):
    'la del hueco grande también va en la lista, escondida con la marca 9: paginas.js la enseña cuando otro ocupa su sitio'
    f='9' if grande_ else cuando(s); return f'<li class="bl-c" data-tema="{BM[s][0]}"{"" if sale(s) and not grande_ else f" data-pub={f} hidden"}><a class="tc vd" data-3d="6" href="{r(ruta(s),l)}"><div class="tc-i cielo">{bola(s,"(max-width:699px) 84vw, 27vw")}</div><div class="tc-t">{meta(s,l)}<{tag}>{e(h1(s,l))}</{tag}><p>{e(desc(s,l))}</p></div></a></li>'
def grande(s,l):
    'el hueco grande de arriba, para el artículo más reciente'
    return f'<a class="bl-d vd vb" data-3d="3" data-tema="{BM[s][0]}" href="{r(ruta(s),l)}"><div class="bl-dt">{meta(s,l,True)}<h2>{e(h1(s,l))}</h2><p>{e(BP[s]["k"][ix(l)])}</p><span class="en"><span>{e(b_("leer",l))}</span>{F}</span></div><div class="bl-di">{bola(s,"(max-width:899px) 74vw, 34vw",True)}</div></a>'
def indice(l):
    es='/blog/'; url=r(es,l); m=camino(l,(None,u('blog',l))); d0=H[url]; t,d=lim(d0['title'],l),lim(d0['desc'],l); ya=[s for s in POST if sale(s)]; g=ya[0]
    orb=f'<div class="bv bl-o"><div data-lente=".7">{esf("pluma","(max-width:899px) 78vw, 40vw",True)}</div><ul class="bv-t">'+''.join(f'<li><button type="button" data-ir="{k}">{esfp(ic)}<span>{e(b_("t-"+k,l))}</span></button></li>' for k,ic in TEM)+'</ul></div>'
    c=cabeza(l,m,b_('b-h',l),e(b_('b-l',l)),acc=b(b_('leer',l),r(ruta(g),l))+bdiag(l,cls='g'),mundo=orb)
    f=f'<form class="vfs bl-f" data-ap><fieldset class="vf"><legend>{e(b_("b-g",l))}</legend>'+''.join(f'<label class="op"><input type="radio" name="tema" value="{k}"{" checked" if not k else ""}><span>{e(b_("t-"+(k or "todo"),l))}</span></label>' for k in ('',)+tuple(k for k,_ in TEM))+'</fieldset></form>'
    # los que faltan por salir esperan en <template>, que el navegador no pinta ni descarga; paginas.js pone el que toca al llegar su fecha
    dest=grande(g,l)+''.join(f'<template data-gr="{cuando(s)}">{grande(s,l)}</template>' for s in POST if not sale(s))
    c+=(f'<section class="s a" id="articulos" data-z="articulos"><div class="w" data-blog>{f}<p class="vcu" role="status" data-n="{e(b_("n",l))}" data-1="{e(b_("n1",l))}"></p>{vacio(l)}{dest}<ul class="tcs bl-g">'+''.join(ficha(s,l,grande_=s==g) for s in POST)+'</ul></div></section>')
    c+=cierre(l)
    ld=[{'@type':'Blog','@id':DOM+url+'#blog','name':t.split(' | ')[0],'url':DOM+url,'inLanguage':l,'publisher':{'@id':DOM+'/#org'},'blogPost':[{'@type':'BlogPosting','headline':h1(s,l),'url':DOM+r(ruta(s),l),'datePublished':cuando(s)} for s in ya]}]
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,ld,tipo='CollectionPage'),js=js_paginas(),cine=(100,141))
# enlaces dentro del texto: último párrafo que cita una herramienta gratuita
SUELTO={'whatsapp-ia-clinicas-esteticas':'ahorro','marketing-inmobiliario-compradores-internacionales':'an','captar-clientes-alemanes-britanicos-franceses':'intl','que-procesos-automatizar-con-ia':'ahorro'}
def util(k,l):
    if k=='an': return r('/analizar/',l),u('cta',l),'equis',AN['desc'][ix(l)]
    q=herr.HERR[k]; return r(q[0],l),herr.nh(k,l),q[1],herr.dh(k,l)
def otros(s):
    'tres artículos ya publicados: primero los del mismo tema'
    O=[p for p in POST if p!=s and sale(p)]; return sorted(O,key=lambda p:(BM[p][0]!=BM[s][0],POST.index(p)))[:3]
def post(s,l):
    es=ruta(s); url=r(es,l); i=ix(l); P_=BP[s]; m=camino(l,('/blog/',u('blog',l)),(None,h1(s,l))); d=desc(s,l); t=tit(TI.get((s,l)) or h1(s,l)); B=bloques(s,l); q=dudas(s,l); mi,np=minutos(s,l)
    c=cabeza(l,m,h1(s,l),e(d),extra=meta(s,l),**{'mundo' if BM[s][1].startswith('m:') else 'esfera':bola(s,'(max-width:899px) 72vw, 38vw',True)}).replace('class="ph con','class="ph con pos',1)
    ix_=[]; o=''
    for n,(tg,x) in enumerate(B):
        if tg=='h2': ix_.append((f's{len(ix_)+1}',x)); o+=f'<h2 id="s{len(ix_)}">{e(x)}</h2>'
        elif tg=='ul': o+=lis([re.sub(r'^([^:]{3,42}):',r'<b>\1:</b>',e(y)) if all(':' in z for z in x) else e(y) for y in x])
        elif n==len(B)-1 and s in SUELTO: o+=f'<p><a href="{util(SUELTO[s],l)[0]}">{e(x)}</a></p>'
        else: o+=f'<p{" class=en1" if n==0 else ""}>{e(x)}</p>'
    ix_+=[('pasos',b_('pasos',l)),('copiar',P_['x'][i][0])]
    nav=f'<nav class="gi" aria-label="{e(b_("indice",l))}"><p>{e(b_("indice",l))}</p><ol>'+''.join(f'<li><a href="#{a}"><i>{n}</i>{e(x)}</a></li>' for n,(a,x) in enumerate(ix_,1))+'</ol></nav>'
    c+=(f'<section class="s m" data-z="articulo"><div class="w gg bl">{nav}<article class="tx bl-tx"><div class="bl-k"><p class="eb">{e(b_("corto",l))}</p><p>{e(P_["k"][i])}</p></div>{o}</article></div></section>')
    xt,xx=P_['x'][i]; may=bool(re.search(r'\b[A-ZÁÉÍÓÚÑÄÖÜÊÉ]{4,}\b',re.sub(r'\b(DE|EN|FR|WhatsApp)\b','',xx)))
    c+=(f'<section class="s a" data-z="hazlo"><div class="w bl-h"><div class="vd vb" id="pasos" data-ap><h2>{e(b_("pasos",l))}</h2><ol class="bl-p">{"".join(f"<li>{e(x)}</li>" for x in P_["s"][i])}</ol></div>'
        f'<div class="vd vb bl-x" id="copiar" data-ap><p class="eb">{e(b_("copia",l))}</p><h2>{e(xt)}</h2><pre id="tx"{" class=cod" if xx.startswith("<") else ""}>{e(xx)}</pre>{f"<p class=nota>{e(b_("mayus",l))}</p>" if may else ""}<div class="acc"><button class="b" type="button" data-copia="#tx">{e(b_("cop",l))}</button><p class="dm-c" role="status" data-ok="{e(DC[i])}"></p></div></div></div></section>')
    hu,hn,he_,hd=util(BM[s][2],l); sv=[a['u'].strip('/').split('/')[-1] for a in next(b for b in dato(s,'es')['b'] if b['t']=='rel')['a']]; ks=[SERV_DE[z] for z in sv]
    c+=(f'<section class="s m m2" data-z="sigue"><div class="w bl-s"><a class="vd bl-u" data-3d="5" href="{hu}" data-ap><div class="cielo">{esf(he_,"(max-width:899px) 60vw, 20vw")}</div><div><p class="eb">{e(b_("her",l))}</p><h2>{e(hn)}</h2><p>{e(lim(hd,l))}</p><p class="nota">{e(b_("herp",l))}</p><span class="en"><span>{e(b_("abre",l))}</span>{F}</span></div></a>'
        f'<div data-ap><h2 class="i">{e(b_("serv",l))}</h2><ul class="dls ic">'+''.join(f'<li class="dl">{esfp(k)}<h3><a href="{rs(k,l)}">{e(ns(k,l))}</a></h3><p>{e(SERV[k][2][i])}</p></li>' for k in ks)+'</ul></div></div></section>')
    c+=faq(l,[(a,e(x)) for a,x in q])
    c+=f'<section class="s a" data-z="mas"><div class="w">{cab(b_("mas",l))}<ul class="tcs">{"".join(ficha(p,l) for p in otros(s))}</ul><p class="bl-t">{enl(b_("todos",l),r("/blog/",l))}</p></div></section>'
    c+=cierre(l)
    ld=[{'@type':'BlogPosting','@id':DOM+url+'#articulo','headline':h1(s,l)[:110],'description':d,'inLanguage':l,'datePublished':cuando(s),'dateModified':max(str(HOY),cuando(s)),'wordCount':np,'articleSection':b_('t-'+BM[s][0],l),'mainEntityOfPage':{'@id':DOM+url+'#page'},'author':{'@id':DOM+'/#org'},'publisher':{'@id':DOM+'/#org'},'image':DOM+OG_(s)}]
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,ld),js=js_paginas(),cine=BM[s][3],og=OG_(s),og_tipo='article')
DC=('Copiado. Pégalo donde quieras.','Copied. Paste it wherever you like.','Kopiert. Fügen Sie den Text ein, wo Sie möchten.','Gekopieerd. Plak de tekst waar je wilt.','Copié. Collez le texte où vous voulez.')
def OG_(s): p=f'/assets/og/{BM[s][1].replace("m:","")}.jpg'; return p if existe(p) else '/assets/og/luxera-digital.jpg'
