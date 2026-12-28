"""Portada."""
import json
from base import *
from portada_txt import P
from proyectos import PIE_V
# ancho de la línea más larga del titular, en veces el cuerpo de letra (Syne 800)
def linea(t): return sum(ANCHO.get(c,310) for c in t)/1000-.035*len(t)
ESF_REC=('seo','web','asistentes','integraciones')
TIPO_FL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'
def n_(k,l): return f' data-n="{e(u(k,l))}"'
def selector(l,p):
    i=ix(l); usados=sorted({k for v in DOL.values() for s,_ in v for k in s},key=lambda k:list(SERV).index(k))
    J={'a':r('/analizar/',l),'w':p['sel-wa'],'v':{k:[ns(k,l),rs(k,l)] for k in usados},
       's':[{'k':k,'n':nc(k,l),'i':SECT[k][1],'d':[{'q':t[l][0],'h':t[l][1],'x':t[l][2],'v':list(s)} for s,t in DOL[k]]} for k in SECT]}
    k0=list(SECT)[0]; s0,t0=DOL[k0][0]
    o1=''.join(f'<label class="op"><input type="radio" name="sector" value="{n}"{" checked" if not n else ""}><span>{e(nc(k,l))}</span></label>' for n,k in enumerate(SECT))
    o2=''.join(f'<label class="op"><input type="radio" name="pasa" value="{n}"{" checked" if not n else ""}><span>{e(t[l][0])}</span></label>' for n,(s,t) in enumerate(DOL[k0]))
    return (f'<section class="s m" id="selector" data-z="selector" data-f="50"{n_("n-sel",l)}><div class="w">{cab(p["sel-h"],e(p["sel-p"]),True)}<div class="sel" data-ap><div class="sel-p vd"><fieldset><legend>{p["sel-1"]}</legend><div class="ops">{o1}</div></fieldset>'
      f'<fieldset><legend>{p["sel-2"]}</legend><div class="ops col" data-pasa>{o2}</div></fieldset></div><div class="sel-r cielo"><div class="sel-m">{mun(SECT[k0][1],"(max-width:979px) 74vw, 30vw")}</div><div class="sel-t" aria-live="polite"><h3>{e(t0[l][1])}</h3><p data-x>{e(t0[l][2])}</p>'
      f'<ul>{chips([(rs(k,l),ns(k,l)) for k in s0])}</ul><div class="acc"><a class="b" data-ir data-ev="cta_diagnostico" href="{r("/analizar/",l)}?s={k0}&amp;d=0">{p["sel-b"]}{F}</a><a class="b g" data-wa target="_blank" rel="noopener" href="{e(wa(p["sel-wa"].replace("{s}",nc(k0,l)).replace("{d}",t0[l][0])))}">{u("wa",l)}</a></div></div></div></div>'
      f'<script type="application/json" id="d-sel">{json.dumps(J,ensure_ascii=False,separators=(",",":"))}</script></div></section>')
def familias(l,h,p,tag='h3'):
    i=ix(l); o=''; a,b_=('h3','h4') if h else ('h2','h3')
    for n,(t,d,ks) in enumerate(FAM):
        tj=''.join(f'<a class="tc vd" data-3d="6" href="{rs(k,l)}"><div class="tc-i cielo">{esf(k)}</div><div class="tc-t"><{b_}>{e(ns(k,l))}</{b_}><p>{e(SERV[k][2][i])}</p><span class="en"><span>{u("ver",l)}</span>{F}</span></div></a>' for k in ks)
        o+=f'<div class="fam" data-ap><div class="fam-t"><{a}>{e(t[i])}</{a}><p>{e(d[i])}</p></div><div class="tcs desl">{tj}</div></div>'
    return f'<section class="s" id="servicios" data-z="servicios"><div class="w">{cab(h,e(p),True) if h else ""}{o}</div></section>'
def escena(l,modo,ide,z,f,n,eb,h,p,items,ver,tag='h3'):
    'items: (grupo, enlace, imagen, nombre, frase)'
    li=''.join(f'<li data-k="{e(g)}"><a href="{a}">{img}<b>{e(t)}</b><span>{e(d)}</span></a></li>' for g,a,img,t,d in items)
    fl=lambda d,k,c:f'<button type="button" class="ob-b" data-d="{d}" aria-label="{e(u(k,l))}">{TIPO_FL%c}</button>'
    pr=items[0]
    sol=f'<div class="ob-s" aria-hidden="true">{esf("equis","20vw")}</div>' if modo=='orbita' else ''
    an='<svg class="ob-r" aria-hidden="true" preserveAspectRatio="none"><ellipse/><ellipse/></svg>' if modo=='orbita' else ''
    return (f'<section class="ob" id="{ide}" data-z="{z}" data-modo="{modo}" data-f="{f}"{n}><div class="ob-e">{an}{sol}<div class="w ob-w"><div class="ob-h">{f"<p class=eb>{e(eb)}</p>" if eb else ""}<h2>{e(h)}</h2><p>{e(p)}</p></div>'
      f'<div class="ob-f" hidden>{"<p class=ob-k></p>" if modo=="orbita" else ""}<h3></h3><p class="ob-d"></p><div class="acc"><a class="b" href="{pr[1]}">{e(ver)}{F}</a>{fl(-1,"ant","M19 12H5M11 6l-6 6 6 6")}{fl(1,"sig","M5 12h14M13 6l6 6-6 6")}<span class="ob-n"></span></div></div>'
      f'<ul class="ob-l">{li}</ul></div></div></section>')
def orbita(l,p):
    i=ix(l); it=[(t[i],rs(k,l),esf(k,'(max-width:900px) 70vw, 40vw'),ns(k,l),SERV[k][2][i]) for t,_,ks in FAM for k in ks]
    return escena(l,'orbita','servicios','servicios','62,88',n_('servicios',l),u('uni',l),p['serv-h'],p['serv-p'],it,u('ver',l))
def viaje(l,p):
    i=ix(l); it=[('',rc(k,l),mun(SECT[k][1],'(max-width:900px) 100vw, 44vw'),nc(k,l),SECT[k][3][i]) for k in SECT]
    return escena(l,'viaje','sectores','sectores','90,106',n_('sectores',l),'',p['sect-h'],p['sect-p'],it,u('ver-sector',l))
def sectores7(l,h='',p='',cls='s n',tag='h3',ks=None):
    'los mundos de sector, quietos: para las páginas interiores'
    i=ix(l); c=''.join(f'<li><a class="mn" href="{rc(k,l)}">{mun(SECT[k][1],"(max-width:700px) 44vw, 20vw")}<{tag}>{e(nc(k,l))}</{tag}><p>{e(SECT[k][3][i])}</p></a></li>' for k in ks or SECT)
    return f'<section class="{cls}" data-z="sectores"><div class="w">{cab(h,e(p),True) if h else ""}<ul class="mns" data-ap>{c}</ul></div></section>'
def resenas(l,p,cls='s m m2'):
    c=''.join(f'<article class="re vd{" "+k if k else ""}"><p>{e(t)}</p><footer><b>{e(n)}</b>{e(s)}</footer></article>' for k,t,n,s in p['res'])
    no=f'<p class="nota" style="margin-top:1.4rem">{p["res-nota"]}</p>' if p['res-nota'] else ''
    return f'<section class="{cls}" data-z="resenas" data-f="106,119"{n_("n-res",l)}><div class="w"><div class="cab" data-ap><h2>{e(p["res-h"])}</h2><p class="po-p">{ESTR}<a href="{RES_URL}" target="_blank" rel="noopener">{u("res-media",l)}</a></p></div><div class="res" data-ap>{c}</div>{no}</div></section>'
def metodo(l,p,cls='s',boton=True):
    gr=f' data-g="{e(p["met-g"])}"'
    f=''.join(f'<li class="fa{" pr" if not n else ""}"><h3{gr if not n else ""}>{e(t)}</h3><p>{e(d)}</p></li>' for n,(t,d) in enumerate(p['met']))
    bt=f'<div class="acc">{b(p["met-b"],r("/como-trabajamos/",l),"g")}{bdiag(l)}</div>' if boton else ''
    return f'<section class="{cls}" data-z="metodo" data-f="124"{n_("metodo",l)}><div class="w">{cab(p["met-h"],e(p["met-p"]),True)}<ol class="fas" data-ap>{f}</ol>{bt}</div></section>'
def trabajos(l,p):
    'móviles en fila, cada uno con su vídeo en marcha: lo primero que se ve después del titular'
    o=''
    for k,v,n,t in p['pj']:
        w,h=PIE_V[v]; m=f'width="{w}" height="{h}"'
        o+=(f'<li class="tj"><div class="tel"><img src="/assets/lx/{v}.webp" {m} alt="" loading="lazy" decoding="async"><video data-v="/assets/lx/{v}.mp4" {m} muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>'
            f'<h3><a href="{r("/proyectos/",l)}#{k}">{e(n)} <span>{e(t)}{F}</span></a></h3></li>')
    return (f'<section class="s a tjx" id="trabajos" data-z="proyectos" data-f="5,10"{n_("proyectos",l)}><div class="w tjw">{cab(p["pj-h"],e(p["pj-p"]))}<ul class="tjs" data-ap>{o}</ul>'
            f'<div class="acc" data-ap>{b(p["pj-b"],r("/proyectos/",l))}<button type="button" class="tj-b" data-t="{e(u("vids",l))}" hidden></button></div></div></section>')
def equipo(l,p,cls='s m'):
    ps=''.join(f'<p>{e(x)}</p>' for x in p['eq-p'])
    return f'<section class="{cls}" data-z="equipo" data-f="130"{n_("n-eq",l)}><div class="w eq"><figure class="eq-f" data-ap><picture><source type="image/avif" srcset="/assets/v3/maria-560.avif 560w,/assets/v3/maria-1080.avif 1080w" sizes="(max-width:899px) 86vw,(max-width:1439px) 34vw,480px"><img src="/assets/v3/maria.webp" width="1080" height="1350" alt="{e(p["eq-alt"])}" loading="lazy" decoding="async"></picture></figure><div data-ap><h2>{e(p["eq-h"])}</h2>{ps}<div class="acc">{b(p["eq-b"],r("/sobre-nosotros/",l))}</div></div></div></section>'
def comparador(l,c):
    return (f'<section class="s m m2" data-z="comparador"><div class="w">{cab(c["h"],e(c["p"]),True)}<div class="cmp" data-ap><img src="/assets/v3/web-ahora.webp" width="1600" height="1000" alt="{e(c["ahora"])}" loading="lazy" decoding="async"><img class="cmp-a" src="/assets/v3/web-antes.webp" width="1600" height="1000" alt="{e(c["antes"])}" loading="lazy" decoding="async">'
      f'<input type="range" min="0" max="100" value="50" aria-label="{e(c["aria"])}"><i></i><b>{e(c["b1"])}</b><b>{e(c["b2"])}</b></div><p class="cmp-p">{e(c["n"])}</p></div></section>')
def portada(l):
    p=P[l]; h=p['h1']
    lin=''.join(f'<span class="l" style="--k:{linea(x)+.1:.2f}">{e(x)}{" " if n<len(h)-1 else ""}</span>' for n,x in enumerate(h))
    he=(f'<section class="po" data-z="portada" data-f="0,5"{n_("inicio",l)}><div class="w"><h1 class="dt"><span class="eb">{e(p["eb"])}</span> {lin}</h1><div class="po-f"><p>{e(p["p"])}</p><div class="acc">{bdiag(l)}<a class="b g" href="#selector">{e(p["b2"])}</a></div></div>'
        f'<div class="po-b"><p class="po-p">{ESTR}<a href="{RES_URL}" target="_blank" rel="noopener">{u("res-media",l)}</a></p><a class="po-u" href="#trabajos">{e(u("uni-e",l))}<i aria-hidden="true"></i></a></div></div></section>')
    re_=''.join(f'<section class="pn"><div class="w"><div class="pn-x"><h2>{e(t)}</h2><p>{e(d)}</p>{pes([(k,rs(k,l),ns(k,l)) for k in ks])}</div><div class="pn-e" data-lente=".7">{esf(ESF_REC[n],"(max-width:899px) 80vw, 46vw")}</div></div></section>' for n,(t,d,ks) in enumerate(p['rec']))
    fq=faq(l,p['faq']).replace('data-z="faq"',f'data-z="faq" data-f="134"{n_("n-faq",l)}',1); ci=cierre(l).replace('data-z="cierre"',f'data-z="cierre"{n_("n-fin",l)}',1)
    c=he+trabajos(l,p)+f'<div class="rec" id="recorrido" data-z="recorrido" data-f="10,45"{n_("n-dol",l)}>{re_}</div>'+selector(l,p)+orbita(l,p)+viaje(l,p)+resenas(l,p)+metodo(l,p)+equipo(l,p)+fq+ci
    ld=grafo(r('/',l),l,p['title'],p['desc'],inicio=True,extra=[ld_faq(p['faq'])])
    return pagina('/',l,p['title'],p['desc'],c,ld=ld,js=f'<script defer src="/js/orbita.js?v={V}"></script>',cine=(0,141)).replace('<body',f'<body data-rail="{e(u("n-rail",l))}"',1)
