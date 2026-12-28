"""Soluciones, páginas de IA, método, planes y los cuatro servicios adicionales."""
from base import *
from bs4 import BeautifulSoup as BS
from paginas_txt import TP,AR,PREG,EXH
from servicios import pasos,t_ as ts
from sectores import img,nom,comi,tarjetas,ld_serv,t_ as tc
from proyectos import proy,visual
def x_(k,l): return TP[k][ix(l)]
def a_(k,l): return AR[k][ix(l)]
def par2(k,l): return x_(k,l).split('|',1)
def bq(p,t,n=0): return [b for b in H[p]['b'] if b['t']==t][n]
def frase1(p):
    'separa la primera frase, que hace de titular, del resto'
    m=re.match(r'(.+?[.?!:])\s+(?=[A-ZÁÉÍÓÚÄÖÜ¿À«])(.+)$',p,flags=re.S)
    a,c=(m.group(1),m.group(2)) if m else (p,'')
    if len(a)>95 and ': ' in a: a,z=a.split(': ',1); a+=':'; c=(z[0].upper()+z[1:]+' '+c).strip()
    return a,c
def camino(l,*ms): return [(r('/',l),u('inicio',l))]+[(r(p,l),t) for p,t in ms[:-1]]+[(None,ms[-1][1])]
def grupo(ks,ya=True): return '<span class="tri">'+''.join(f'<i>{esf(k,"(max-width:899px) 44vw, 24vw",ya)}</i>' for k in ks)+'</span>'
def sistema(ks): return '<span class="cua"><b>'+esf('equis','(max-width:899px) 30vw, 14vw',True)+'</b>'+''.join(f'<i>{esf(k,"(max-width:899px) 32vw, 17vw",True)}</i>' for k in ks)+'</span>'
def cuatro(l,ks,h,p=''):
    c=tarjetas(l,ks,lambda k:SERV[k][2][ix(l)]).replace('class="tcs"','class="tcs desl c4"',1)
    return f'<section class="s m" data-z="servicios"><div class="w">{cab(h,e(p))}{c}</div></section>'
def tecno(l,d,p): return f'<section class="s" id="herramientas" data-z="tecnologia"><div class="w fqg">{cab(x_("tec-h",l),e(p))}<div class="fqs" data-ap>'+''.join(f'<details class="fq"><summary>{e(a)}</summary><div><ul class="chs">{"".join(f"<li class=chip>{e(z)}</li>" for z in c.split(" · "))}</ul></div></details>' for a,c in d)+'</div></div></section>'
def abre(l,p,der='',ancho=False):
    'primera frase en grande sobre el fondo y, al lado, una lámina de cristal'
    a,c=frase1(p); iz=f'<div data-ap><h2 class="i{" lar" if len(a)>62 else ""}">{e(a)}</h2>{f"<p class=g1>{e(c)}</p>" if c else ""}</div>'
    return f'<section class="s a" data-z="problema"><div class="w prb">{iz}{f"<div class={chr(34)}vd vb{chr(34)} data-ap>{der}</div>" if der else ""}</div></section>'
# ---------- soluciones ----------
SOL={'atraer-clientes':(('seo','publicidad','web','asistentes'),('reformas',1),('clinicas',4),('rest',2),('solar',1),(90,126)),
     'marca-premium':(('marca','web','video','redes'),('inmo',4),('villas',3),('clinicas',3),('reformas',2),(100,141)),
     'reservas-y-ventas':(('web','asistentes','publicidad','tienda'),('villas',0),('rest',4),('clinicas',1),('solar',0),(54,100)),
     'automatizar-con-ia':(('asistentes','voz','apps','formacion'),('clinicas',0),('villas',4),('reformas',3),('inmo',3),(18,60)),
     'clientes-internacionales':(('web','seo','publicidad','asistentes'),('inmo',2),('reformas',4),('villas',2),('rest',2),(54,96))}
def nsol(s,l): return next(a['n'] for a in bq(r('/soluciones/',l),'rel')['a'] if enes(a['u'])==s)
def rsol(s,l): return r(f'/soluciones/{s}/',l)
def solucion(s,l):
    es=f'/soluciones/{s}/'; url=r(es,l); d=H[url]; ks=SOL[s][0]; ab,ce=comi(l); m=camino(l,('/soluciones/',u('soluciones',l)),(None,nsol(s,l)))
    co=bq(url,'cols')['c']; pq,mi=co[0],co[1]; q=propias(bq(url,'faq')['q'],l)
    vo=''
    for k,n in SOL[s][1:5]:
        sv,tx=DOL[k][n]; qq,h,p=tx[l]
        vo+=f'<li class="dl">{mun(SECT[k][1],"104px")}<h3><a href="{rc(k,l)}">{ab}{e(qq)}{ce}</a></h3><p><b class="t">{e(nc(k,l))}.</b> {e(p)}</p></li>'
    ot=pes([(SOL[o][0][0],rsol(o,l),nsol(o,l)) for o in SOL if o!=s])
    c=(cabeza(l,m,d['h1'],e(d['lead']),x_('sol',l),bdiag(l)+bwa(l,u('wa-hola',l)+nsol(s,l)+'.'),mundo=sistema(ks))
       +abre(l,bq(url,'int')['p'],f'<h3>{e(pq["h"])}</h3>{lis([e(z) for z in pq["l"]])}')
       +f'<section class="s n" data-z="sectores"><div class="w">{cab(x_("sol-sect",l),e(x_("sol-sect-p",l)),True)}<ul class="dls ic" data-ap>{vo}</ul></div></section>'
       +cuatro(l,ks,bq(url,'rel')['h'])
       +f'<section class="s" data-z="pasos"><div class="w">{cab(bq(url,"fases")["h"])}{pasos(l,[(b_,"") for _,b_ in bq(url,"fases")["f"]])}<h2 class="sub" data-ap>{e(mi["h"])}</h2><ul class="lis d2" data-ap>{"".join(f"<li>{e(z)}</li>" for z in mi["l"])}</ul></div></section>'
       +faq(l,[(a,e(z)) for a,z in q])
       +f'<section class="s a" data-z="otras"><div class="w"><div class="sol1" data-ap><h2>{e(x_("sol-otras",l))}</h2>{ot}</div></div></section>'+cierre(l))
    t=tit(d['title'])
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_serv(url,d['h1'],d['desc'],ks,l,', '.join(nc(k,l) for k,_ in SOL[s][1:5])),ld_faq(q)]),cine=SOL[s][5])
def soluciones(l):
    es='/soluciones/'; url=r(es,l); d=H[url]; m=camino(l,(None,u('soluciones',l))); t,ds=tit(x_('si-t',l)),x_('si-d',l)
    f=''.join(f'<li data-ap><a class="sol vd vb" data-3d="4" href="{rsol(s,l)}"><span class="sol-e">{"".join(esfp(k) for k in v[0])}</span><span class="sol-t"><span class="h">{e(nsol(s,l))}</span><span>{e(H[rsol(s,l)]["lead"])}</span></span><span class="en"><span>{e(x_("sol-ver",l))}</span>{F}</span></a></li>' for s,v in SOL.items())
    c=(cabeza(l,m,d['h1'],e(d['lead']),'',bdiag(l)+f'<button type="button" class="b g" data-ori>{u("ori",l)}</button>',mundo=grupo(('publicidad','asistentes','globo')))
       +f'<section class="s a" data-z="soluciones"><div class="w">{cab(x_("si-h",l),e(x_("si-p",l)),True)}<ul class="sols">{f}</ul></div></section>'+cierre(l))
    li={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':n+1,'name':nsol(s,l),'url':DOM+rsol(s,l)} for n,s in enumerate(SOL)]}
    return pagina(es,l,t,ds,c,ld=grafo(url,l,t,ds,m,[li],tipo='CollectionPage'),cine=(60,112))
# ---------- agencia de IA ----------
def charla4(l,co):
    ms=''
    for i,(q,tx) in enumerate(co['chat']):
        tx=re.sub(r'^\d\d:\d\d · ','',tx); ms+=f'<p class="{"yo" if q=="u" else "as"}" lang="de" data-ap style="--i:{4+i*7}"><span class="oculto" lang="{l}">{e(tc("yo" if q=="u" else "as",l))}: </span>{e(tx)}</p>'
    return f'<figure class="cha vd vb"><div class="cha-c">{esfp("asistentes")}<b>{e(tc("as",l))}</b><span>23:47 · DE</span></div>{ms}<figcaption class="nota">{e(x_("ej",l))}</figcaption></figure>'
def agencia(l):
    es='/agencia-ia-marbella/'; url=r(es,l); d=H[url]; m=camino(l,(None,u('agencia-ia',l))); t=tit(d['title']); i=bq(url,'int'); q=bq(url,'faq')['q']
    ci=''.join(f'<li data-ap><b>{e(a)}</b><p>{e(b_)}</p><p class="nota">{e(x_("cif-fu",l))}: {e(f_)}.</p></li>' for a,b_,f_ in bq(url,'datos')['d'])
    ca=bq(url,'cards'); fi=''.join(f'<li class="dl">{mun(img(enes(a["u"])),"104px")}<h3><a href="{a["u"]}">{e(a["n"])}</a></h3><p>{e(a["p"])}</p></li>' for a in ca['a'])
    df=bq(url,'cols',0); g=bq(url,'cols',1)['c']; fs=bq(url,'fases')
    dif=''.join(f'<div class="vd"><span class="dif-e">{esf(k,"9rem")}</span><h3>{e(z["h"])}</h3>{lis([e(y) for y in z["l"]],cl)}</div>' for k,cl,z in(('cristal','no',df['c'][0]),('asistentes','',df['c'][1])))
    f0=[(a.split(': ',1)[0],a.split(': ',1)[1][0].upper()+a.split(': ',1)[1][1:]) if ': ' in a else (a,'') for _,a in fs['f']]
    c=(cabeza(l,m,d['h1'],e(d['lead']),'',bdiag(l)+b(u('demo',l),r('/demo-asistente-ia/',l),'g'),esfera=esf('asistentes','(max-width:899px) 72vw, 41vw',True))
       +f'<section class="s a" data-z="cifras"><div class="w">{cab(i["h"],e(i["p"]),True)}<ul class="cifs">{ci}</ul></div></section>'
       +f'<section class="s n" data-z="sectores"><div class="w">{cab(ca["h"])}<ul class="dls ic" data-ap>{fi}</ul><div class="acc">{enl(u("todos-sect",l),r("/sectores/",l))}</div></div></section>'
       +f'<section class="s m" data-z="diferencia"><div class="w">{cab(df["h"])}<div class="col2 dif" data-ap>{dif}</div></div></section>'
       +f'<section class="s a" data-z="ejemplo"><div class="w cha-g"><div data-ap><h2>{e(g[0]["h"])}</h2><h3 class="g2">{e(g[1]["h"])}</h3>{lis([e(y) for y in g[1]["l"]])}<div class="acc">{b(u("demo",l),r("/demo-asistente-ia/",l),"g")}</div></div>{charla4(l,g[0])}</div></section>'
       +f'<section class="s m m2" data-z="pasos"><div class="w">{cab(fs["h"])}{pasos(l,f0)}</div></section>'
       +cuatro(l,('asistentes','voz','apps','formacion'),x_('ag-serv',l),x_('ag-serv-p',l)).replace('class="s m"','class="s"',1)
       +tecno(l,bq(url,'tec')['d'],bq(url,'p')['p'])
       +faq(l,[(a,e(z)) for a,z in q],p=enl(u('ia-resp',l),r('/uso-responsable-ia/',l)))+cierre(l))
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_serv(url,d['h1'],d['desc'],('asistentes','voz','apps','formacion'),l,', '.join(a['n'] for a in ca['a'])),ld_faq(q)]),cine=(12,66))
# ---------- visibilidad en ChatGPT ----------
def visibilidad(l):
    es='/visibilidad-chatgpt-ia/'; url=r(es,l); d=H[url]; m=camino(l,(None,u('chatgpt',l))); t=tit(d['title']); q=bq(url,'faq')['q']; df=bq(url,'defs'); co=bq(url,'cols')['c']; fs=bq(url,'fases')
    ds=[list(z) for z in df['d']]; ds[1][1]=a_('vi-d1',l); ds[3][1]=a_('vi-d3',l)
    op=''.join(f'<label class="op"><input type="radio" name="quien" value="{k}"{" checked" if k=="clinicas" else ""} data-q="{e(PREG[k][ix(l)])}"><span>{e(nc(k,l))}</span></label>' for k in SECT)
    hu=f'<ol class="hue" aria-hidden="true">{"<li><i></i><i></i></li>"*3}</ol>'; ht=r('/herramientas/visibilidad-ia/',l)
    fg=(f'<figure class="cha vd vb"><div class="cha-c">{esfp("equis")}<b>{e(x_("vi-h",l))}</b></div><p class="yo" data-pregunta aria-live="polite">{e(PREG["clinicas"][ix(l)])}</p><div class="as"><p>{e(x_("vi-a",l))}</p>{hu}<p class="hue-q">{e(x_("vi-q",l))}</p></div></figure>')
    c=(cabeza(l,m,a_('vi-h1',l),e(d['lead']),'',b(x_('vi-b',l),ht)+bdiag(l,cls='g'),esfera=esf('seo','(max-width:899px) 72vw, 41vw',True))
       +f'<section class="s a" data-z="prueba"><div class="w cha-g"><div data-ap><h2>{e(x_("vi-h",l))}</h2><fieldset class="qs"><legend class="oculto">{e(u("sectores",l))}</legend><div class="ops">{op}</div></fieldset><p class="g1">{e(x_("vi-n",l))}</p><div class="acc">{b(x_("vi-b",l),ht)}</div></div>{fg}</div></section>'
       +f'<section class="s m" data-z="saber"><div class="w">{cab(df["h"],e(bq(url,"int")["p"]),True)}<div class="sab c4">'+''.join(f'<article data-ap><h3>{e(a)}</h3><p>{e(z)}</p></article>' for a,z in ds)+'</div></div></section>'
       +f'<section class="s n" data-z="hacemos"><div class="w">{cab(co[0]["h"])}<ul class="lis d2" data-ap>{"".join(f"<li>{e(z)}</li>" for z in co[0]["l"])}</ul><h2 class="sub" data-ap>{e(fs["h"])}</h2>{pasos(l,[(z,"") for _,z in fs["f"]])}</div></section>'
       +f'<section class="s a" data-z="honesto"><div class="w hoy"><p class="eb">{e(co[1]["h"])}</p><h2{" class=lar" if len(frase1(co[1]["p"][0])[0])>95 else ""} data-ap>{e(frase1(co[1]["p"][0])[0])}</h2><p class="g1" data-ap>{e(frase1(co[1]["p"][0])[1])}</p></div></section>'
       +faq(l,[(a,e(z)) for a,z in q])
       +f'<section class="s m m2" data-z="relacionados"><div class="w vel"><div data-ap><h2>{e(u("relac",l))}</h2></div><div>{pes([("seo",rs("seo",l),ns("seo",l)),("guia",r("/guia-gratis/",l),u("guia",l)),("asistentes",r("/agencia-ia-marbella/",l),u("agencia-ia",l))])}</div></div></section>'+cierre(l))
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_serv(url,a_('vi-h1',l),d['desc'],('seo',),l,', '.join(nc(k,l) for k in SECT)),ld_faq(q)]),cine=(66,108),js=f'<script defer src="/js/paginas.js?v={V}"></script>')
# ---------- la IA en LuXera Digital ----------
def ia_luxera(l):
    es='/ia-en-luxera/'; url=r(es,l); m=camino(l,(None,u('ia-lux',l))); t,ds=tit(x_('lx-t',l)),x_('lx-d',l); ap=bq(url,'cols')['c'][0]; L_=proy(l)['lia']
    lk={1:r('/analizar/',l),3:r('/demo-asistente-ia/',l),4:r('/herramientas/',l),5:r('/videos/',l)}; ek=('estrella','equis','demo','calculo','video','globo'); ca=''
    for n in range(1,7):
        a,p=par2(f'lx-{n}',l)
        acc=enl(x_('lx-b',l),lk[n]) if n in lk else f'<button type="button" class="en" data-ori><span>{e(x_("lx-b",l))}</span>{F}</button>' if n==2 else '<ul class="chs">'+''.join(f'<li><a class="chip" href="{r("/",k)}" lang="{k}" hreflang="{k}">{k.upper()}</a></li>' for k in IDI)+'</ul>'
        ca+=f'<article class="tc vd" data-3d="6"><div class="tc-i cielo">{esf(ek[n-1])}</div><div class="tc-t"><h3>{e(a)}</h3><p>{e(p)}</p><div class="tc-a">{acc}</div></div></article>'
    c=(cabeza(l,m,x_('lx-h',l),e(x_('lx-l',l)),'',bdiag(l)+b(u('demo',l),r('/demo-asistente-ia/',l),'g'),esfera=esf('equis','(max-width:899px) 72vw, 41vw',True))
       +f'<section class="s" data-z="piezas"><div class="w"><h2 class="oculto">{e(u("probar",l) if "probar" in U else x_("lx-b",l))}</h2><div class="tcs" data-ap>{ca}</div></div></section>'
       +f'<section class="s m" data-z="lia"><div class="w demo2"><div data-ap><h2>{e(x_("lx-ho",l))}</h2><p class="g1">{e(L_["d"])}</p>{lis([e(z) for z in L_["li"]],"g3")}<div class="acc">{b(ns("apps",l),rs("apps",l))}{enl(u("pj-ver",l),r("/proyectos/",l)+"#lia")}</div></div>{visual("lia","pjv-lia",dict(L_["v"]).get("pjv-lia",""),alt=L_["t"],sizes="(max-width:900px) 92vw, 46vw")}</div></section>'
       +f'<section class="s a" data-z="aprendido"><div class="w">{cab(x_("lx-ap",l))}<ul class="ent c2" data-ap>{"".join(f"<li class={chr(34)}vd vb{chr(34)}><h3>{e(z)}</h3></li>" for z in ap["l"])}</ul></div></section>'
       +f'<section class="s n" data-z="relacionados"><div class="w vel"><div data-ap><h2>{e(u("ia-resp",l))}</h2><p>{e(H[r("/uso-responsable-ia/",l)]["desc"])}</p></div><div class="acc">{b(u("leer",l),r("/uso-responsable-ia/",l))}{b(x_("tec-h",l),r("/agencia-ia-marbella/",l)+"#herramientas","g")}</div></div></section>'+cierre(l))
    return pagina(es,l,t,ds,c,ld=grafo(url,l,t,ds,m),cine=(12,84))
def responsable(l):
    es='/uso-responsable-ia/'; url=r(es,l); d=H[url]; m=camino(l,(None,u('ia-resp',l))); t=tit(d['title']); df=bq(url,'defs'); q=bq(url,'faq')['q']
    ps=[list(z) for z in df['d']]; ps[0][1]=a_('us-1',l); N=BS(bq(url,'html')['x'],'lxml'); nh=N.h3.get_text(' ',strip=True); np=N.p.get_text(' ',strip=True)
    ek=('equis','asistentes','escudo','estrella','auditoria','cita')
    c=(cabeza(l,m,d['h1'],e(d['lead']),'',bdiag(l),esfera=esf('escudo','(max-width:899px) 72vw, 41vw',True))
       +abre(l,bq(url,'int')['p'],f'<h3>{e(nh)}</h3><p>{e(np)}</p>')
       +f'<section class="s" data-z="principios"><div class="w">{cab(df["h"])}<ul class="dls ic" data-ap>{"".join(f"<li class=dl>{esfp(k)}<h3>{e(a)}</h3><p>{e(z)}</p></li>" for k,(a,z) in zip(ek,ps))}</ul></div></section>'
       +faq(l,[(a,e(z)) for a,z in q]).replace('class="s"','class="s m"',1)
       +f'<section class="s n" data-z="relacionados"><div class="w vel"><div data-ap><h2>{e(x_("lx-h",l))}</h2></div><div class="acc">{b(u("ia-lux",l),r("/ia-en-luxera/",l))}{b(x_("tec-h",l),r("/agencia-ia-marbella/",l)+"#herramientas","g")}</div></div></section>'+cierre(l))
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_faq(q)]),cine=(24,60))
# ---------- método ----------
def metodo(l):
    es='/como-trabajamos/'; url=r(es,l); d=H[url]; m=camino(l,(None,u('metodo',l))); t=tit(d['title']); fs=bq(url,'fases'); df=bq(url,'defs'); tu,co=bq(url,'cols')['c']; q=[list(z) for z in bq(url,'faq')['q']]; q[2][1]=a_('me-peq',l)
    N=BS(bq(url,'html')['x'],'lxml'); nh=N.h3.get_text(' ',strip=True); np=N.p.get_text(' ',strip=True); cm=list(co['l']); cm[5]=a_('me-ia',l); a,z=frase1(np)
    f=''.join(f'<li class="fa{" pr" if not n else ""}"><h3{f" data-g={chr(34)}{e(x_(chr(109)+chr(101)+chr(45)+chr(103),l))}{chr(34)}" if not n else ""}>{e(p)}</h3><p>{e(y)}</p></li>' for n,(p,y) in enumerate(fs['f']))
    ek=('web','seo','publicidad','redes','asistentes','estrella'); ruta=[rs(k,l) for k in ek[:5]]+[rs('redes',l)]
    c=(cabeza(l,m,a_('me-h',l),e(d['lead']),'',bdiag(l)+b(x_('me-pl',l),r('/planes/',l),'g'),esfera=esf('equis','(max-width:899px) 72vw, 41vw',True))
       +abre(l,bq(url,'int')['p'],f'<h3>{e(tu["h"])}</h3>{lis([e(y) for y in tu["l"]])}<p class="nota">{e(tu["p"][0])}</p>')
       +f'<section class="s m" data-z="fases"><div class="w">{cab(fs["h"])}<ol class="fas" data-ap>{f}</ol></div></section>'
       +f'<section class="s n" data-z="entregas"><div class="w">{cab(df["h"])}<ul class="dls ic" data-ap>{"".join(f"<li class=dl>{esfp(k)}<h3><a href={chr(34)}{h}{chr(34)}>{e(p)}</a></h3><p>{e(y)}</p></li>" for k,h,(p,y) in zip(ek,ruta,df["d"]))}</ul></div></section>'
       +f'<section class="s a" data-z="honesto"><div class="w hoy"><p class="eb">{e(nh)}</p><h2{" class=lar" if len(a)>95 else ""} data-ap>{e(a)}</h2><p class="g1" data-ap>{e(z)}</p></div></section>'
       +f'<section class="s m m2" data-z="compromisos"><div class="w">{cab(co["h"])}<ul class="lis d2" data-ap>{"".join(f"<li>{e(y)}</li>" for y in cm)}</ul></div></section>'
       +faq(l,[(p,e(y)) for p,y in q])+cierre(l))
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_faq(q)]),cine=(72,126))
# ---------- planes ----------
def planes(l):
    es='/planes/'; url=r(es,l); d=H[url]; m=camino(l,(None,u('planes',l))); t=tit(x_('pl-t',l)); q=x_('pl-q',l); o=''
    for n,(a,k) in enumerate(zip(BS(bq(url,'html')['x'],'lxml').find_all('article'),('seo','asistentes','video'))):
        nm=a.h2.get_text(' ',strip=True); f_=a.find(class_='pl-f'); bb=f_.b.extract().get_text(' ',strip=True); h3=[z.get_text(' ',strip=True) for z in a.find_all('h3')]; ul=[[e(y.get_text(' ',strip=True)) for y in z.find_all('li')] for z in a.find_all('ul')]
        me=''.join(f'<li>{e(y)}</li>' for y in a.find(class_='pl-k').get_text(' ',strip=True).split(' · ')); bt=a.find('a').get_text(' ',strip=True)
        o+=(f'<article class="pla vd vb" data-3d="5" data-ap><div class="pla-c">{esfp(k)}<span>{n+1:02d}</span></div><h2>{e(nm)}</h2><p class="pla-f"><b class="t">{e(bb)}</b> {e(f_.get_text(" ",strip=True))}</p><div><h3>{e(h3[0])}</h3>{lis(ul[0])}</div><div><h3>{e(h3[1])}</h3>{lis(ul[1])}</div><div><h3>{e(h3[2])}</h3><ul class="pla-m">{me}</ul></div>'
            f'<div class="acc">{bwa(l,u("wa-hola",l)+nm+".",bt,"" if n==1 else "g")}</div></article>')
    st=[par2(f'pl-{n}',l) for n in(1,2,3)]
    c=(cabeza(l,m,x_('pl-h',l),e(x_('pl-l',l)),'',bdiag(l),mundo=grupo(('seo','asistentes','video')))
       +f'<section class="s a pl" data-z="planes"><div class="w"><div class="plas">{o}</div><p class="g1" data-ap>{e(bq(url,"int")["p"])}</p></div></section>'
       +f'<section class="s m" data-z="precio"><div class="w">{cab(x_("pl-pr",l))}{pasos(l,st)}</div></section>'
       +faq(l,[(a,e(z)) for a,z in q],p=enl(u('metodo',l),r('/como-trabajamos/',l)))+cierre(l))
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_faq(q)]),cine=(84,130))
# ---------- los cuatro servicios adicionales: accesibles, fuera de menús y de Google hasta que María confirme ----------
EX={'conserjeria-ia-hospitality':('demo',('asistentes','voz','integraciones')),'crm-gestion-clientes':('integraciones',('integraciones','asistentes','voz')),'optimizacion-conversion':('auditoria',('web','auditoria','publicidad')),'reputacion-digital':('estrella',('seo','redes','asistentes'))}
def extra(s,l):
    es=f'/servicios/{s}/'; url=r(es,l); d=H[url]; ic,rel=EX[s]; h1=EXH[s][ix(l)] if l in('es','en') else d['h1']; t=tit(d['title']); hs=[BS(b_['x'],'lxml') for b_ in d['b'] if b_['t']=='html']; tx=lambda n:n.get_text(' ',strip=True)
    m=camino(l,('/servicios/',u('servicios',l)),(None,sinm(d['title']))); pa=re.sub(r'^[^:]*:\s*','',tx(hs[0].find_all('p')[1])); pq=tx(hs[0].strong).rstrip(':'); q=[(a,z) for a,z in propias(next(b_ for b_ in d['b'] if b_['t']=='faq')['q'],l)]
    li=lambda n,c='':lis([e(tx(y)) for y in hs[n].find_all('li')],c); pr=bq(url,'lista'); ps=[re.match(r'(.*?[a-zà-ÿ)])(?=[A-ZÀ-Þ])(.*)$',z).groups() for z in pr['l']]
    c=(cabeza(l,m,h1,e(d['lead']),'',bdiag(l)+bwa(l,u('wa-hola',l)+sinm(d['title'])+'.'),esfera=esf(ic,'(max-width:899px) 72vw, 41vw',True))
       +f'<section class="s a" data-z="problema"><div class="w prb"><h2 class="i" data-ap>{e(tx(hs[1].h2))}</h2><div class="vd vb" data-ap>{li(1,"no")}</div></div></section>'
       +f'<section class="s m" data-z="recibes"><div class="w">{cab(tx(hs[2].h2),e(tx(hs[0].p)),True)}<div class="col2" data-ap><div class="vd">{li(2)}</div><div class="vd"><h3>{e(tx(hs[3].h2))}</h3>{li(3)}<h3 style="margin-top:2rem">{e(pq)}</h3><p>{e(pa)}</p></div></div></div></section>'
       +f'<section class="s" data-z="pasos"><div class="w">{cab(pr["h"])}{pasos(l,ps)}</div></section>'
       +(faq(l,[(a,e(z)) for a,z in q]) if q else '')
       +f'<section class="s n" data-z="relacionados"><div class="w">{cab(u("relac",l))}{tarjetas(l,rel,lambda k:SERV[k][2][ix(l)])}</div></section>'+cierre(l))
    return pagina(es,l,t,d['desc'],c,ld=grafo(url,l,t,d['desc'],m,[ld_serv(url,h1,d['desc'],rel,l,pa)]+([ld_faq(q)] if q else [])),noindex=True,cine=(42,100))
