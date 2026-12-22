"""Portada."""
import json
from base import *
from portada_txt import P
# ancho de la palabra y de la línea más largas del titular, en veces el cuerpo de letra (Syne 800)
KH={'es':(11.3,14.1),'en':(9.2,11.2),'de':(13.5,13.5),'nl':(9.4,10.7),'fr':(12.2,13.95)}
OBJ_REC=('seo','web','asistentes','integraciones')
def selector(l,p):
    i=ix(l); usados=sorted({k for v in DOL.values() for s,_ in v for k in s},key=lambda k:list(SERV).index(k))
    J={'a':r('/analizar/',l),'w':p['sel-wa'],'v':{k:[ns(k,l),rs(k,l)] for k in usados},
       's':[{'k':k,'n':nc(k,l),'i':f'/assets/lx/{SECT[k][1]}-w.webp','d':[{'q':t[l][0],'h':t[l][1],'x':t[l][2],'v':list(s)} for s,t in DOL[k]]} for k in SECT]}
    k0=list(SECT)[0]; s0,t0=DOL[k0][0]
    o1=''.join(f'<label class="op"><input type="radio" name="sector" value="{n}"{" checked" if not n else ""}><span>{e(nc(k,l))}</span></label>' for n,k in enumerate(SECT))
    o2=''.join(f'<label class="op"><input type="radio" name="pasa" value="{n}"{" checked" if not n else ""}><span>{e(t[l][0])}</span></label>' for n,(s,t) in enumerate(DOL[k0]))
    return (f'<section class="s m" id="selector" data-z="selector"><div class="w">{cab(p["sel-h"],e(p["sel-p"]),True)}<div class="sel" data-ap><div class="sel-p vd"><fieldset><legend>{p["sel-1"]}</legend><div class="ops">{o1}</div></fieldset>'
      f'<fieldset><legend>{p["sel-2"]}</legend><div class="ops col" data-pasa>{o2}</div></fieldset></div><div class="sel-r"><img src="/assets/lx/{SECT[k0][1]}-w.webp" width="1200" height="900" alt="" loading="lazy" decoding="async"><div class="sel-t" aria-live="polite"><h3>{e(t0[l][1])}</h3><p data-x>{e(t0[l][2])}</p>'
      f'<ul>{chips([(rs(k,l),ns(k,l)) for k in s0])}</ul><div class="acc"><a class="b" data-ir data-ev="cta_diagnostico" href="{r("/analizar/",l)}?s={k0}&amp;d=0">{p["sel-b"]}{F}</a><a class="b g" data-wa target="_blank" rel="noopener" href="{e(wa(p["sel-wa"].replace("{s}",nc(k0,l)).replace("{d}",t0[l][0])))}">{u("wa",l)}</a></div></div></div></div>'
      f'<script type="application/json" id="d-sel">{json.dumps(J,ensure_ascii=False,separators=(",",":"))}</script></div></section>')
def familias(l,h,p,tag='h3'):
    i=ix(l); o=''
    for n,(t,d,ks) in enumerate(FAM):
        tj=''.join(f'<a class="tc vd" data-3d="6" href="{rs(k,l)}"><div class="tc-i">{obj(k)}</div><div class="tc-t"><h4>{e(ns(k,l))}</h4><p>{e(SERV[k][2][i])}</p><span class="en"><span>{u("ver",l)}</span>{F}</span></div></a>' for k in ks)
        o+=f'<div class="fam" data-ap><div class="fam-t"><h3>{e(t[i])}</h3><p>{e(d[i])}</p></div><div class="tcs desl">{tj}</div></div>'
    return f'<section class="s luz" id="servicios" data-z="servicios"><div class="w">{cab(h,e(p),True) if h else ""}{o}</div></section>'
def sectores7(l,h='',p='',cls='s n',tag='h3'):
    i=ix(l); c=''.join(f'<a class="sc" href="{rc(k,l)}">{im("/assets/lx/"+SECT[k][1]+".webp","","(max-width:700px) 92vw, 46vw")}<div><{tag}>{e(nc(k,l))}</{tag}><p>{e(SECT[k][3][i])}</p></div></a>' for k in SECT)
    return f'<section class="{cls}" data-z="sectores"><div class="w">{cab(h,e(p),True) if h else ""}<div class="scs" data-ap>{c}</div></div></section>'
def resenas(l,p,cls='s m m2'):
    c=''.join(f'<article class="re vd{" "+k if k else ""}"><p>{e(t)}</p><footer><b>{e(n)}</b>{e(s)}</footer></article>' for k,t,n,s in p['res'])
    no=f'<p class="nota" style="margin-top:1.4rem">{p["res-nota"]}</p>' if p['res-nota'] else ''
    return f'<section class="{cls}" data-z="resenas"><div class="w"><div class="cab" data-ap><h2>{e(p["res-h"])}</h2><p class="po-p">{ESTR}<a href="{RES_URL}" target="_blank" rel="noopener">{u("res-media",l)}</a></p></div><div class="res" data-ap>{c}</div>{no}</div></section>'
def metodo(l,p,cls='s',boton=True):
    gr=f' data-g="{e(p["met-g"])}"'
    f=''.join(f'<li class="fa{" pr" if not n else ""}"><h3{gr if not n else ""}>{e(t)}</h3><p>{e(d)}</p></li>' for n,(t,d) in enumerate(p['met']))
    bt=f'<div class="acc">{b(p["met-b"],r("/como-trabajamos/",l),"g")}{bdiag(l)}</div>' if boton else ''
    return f'<section class="{cls}" data-z="metodo"><div class="w">{cab(p["met-h"],e(p["met-p"]),True)}<ol class="fas" data-ap>{f}</ol>{bt}</div></section>'
def proyectos3(l,p):
    o=''
    for k,c,t,d,h,ht in p['pj']:
        o+=(f'<article class="pj" data-ap><a class="pj-m" href="{r("/proyectos/",l)}#{k}" tabindex="-1" aria-hidden="true">{im(f"/assets/lx/pj-{k}.webp","","(max-width:900px) 92vw, 56vw")}</a><div><p class="pj-c">{e(c)}</p><h3>{e(t)}</h3><p>{e(d)}</p>'
            f'<div class="acc">{b(ht,h,"g",ext=True) if h else ""}{enl(u("pj-ver",l),r("/proyectos/",l)+"#"+k)}</div></div></article>')
    return f'<section class="s m" data-z="proyectos"><div class="w">{cab(p["pj-h"],e(p["pj-p"]),True)}<div class="pjs">{o}</div><div class="acc" style="margin-top:3.4rem">{b(p["pj-b"],r("/proyectos/",l))}</div></div></section>'
def equipo(l,p,cls='s m'):
    ps=''.join(f'<p>{e(x)}</p>' for x in p['eq-p'])
    return f'<section class="{cls}" data-z="equipo"><div class="w eq"><figure class="eq-f" data-ap><img src="/assets/v3/maria.webp" width="540" height="675" alt="{e(p["eq-alt"])}" loading="lazy" decoding="async"></figure><div data-ap><h2>{e(p["eq-h"])}</h2>{ps}<div class="acc">{b(p["eq-b"],r("/sobre-nosotros/",l))}</div></div></div></section>'
def comparador(l,c):
    return (f'<section class="s m m2" data-z="comparador"><div class="w">{cab(c["h"],e(c["p"]),True)}<div class="cmp" data-ap><img src="/assets/v3/web-ahora.webp" width="1600" height="1000" alt="{e(c["ahora"])}" loading="lazy" decoding="async"><img class="an" src="/assets/v3/web-antes.webp" width="1600" height="1000" alt="{e(c["antes"])}" loading="lazy" decoding="async">'
      f'<input type="range" min="0" max="100" value="50" aria-label="{e(c["aria"])}"><i></i><b>{e(c["b1"])}</b><b>{e(c["b2"])}</b></div><p class="cmp-p">{e(c["n"])}</p></div></section>')
def portada(l):
    p=P[l]; h=p['h1']
    lin=''.join(f'<span class="l">{e(x)}{" " if n<len(h)-1 else ""}</span>' for n,x in enumerate(h))
    he=(f'<section class="po" data-z="portada"><div class="po-i">{escena(True)}<canvas aria-hidden="true"></canvas></div><div class="w"><h1 style="--k:{KH[l][0]};--kl:{KH[l][1]}"><span class="eb">{e(p["eb"])}</span> {lin}</h1><div class="po-f"><p>{e(p["p"])}</p><div class="acc">{bdiag(l)}<a class="b g" href="#selector">{e(p["b2"])}</a></div></div>'
        f'<p class="po-p">{ESTR}<a href="{RES_URL}" target="_blank" rel="noopener">{u("res-media",l)}</a></p></div></section>')
    re_=''.join(f'<section class="pn"><div class="pn-i">{obj(OBJ_REC[n],"(max-width:899px) 100vw, 62vw")}</div><div class="w pn-x"><h2>{e(t)}</h2><p>{e(d)}</p><ul>{chips([(rs(k,l),ns(k,l)) for k in ks])}</ul></div></section>' for n,(t,d,ks) in enumerate(p['rec']))
    c=he+f'<div class="rec" data-z="recorrido">{re_}</div>'+selector(l,p)+familias(l,p['serv-h'],p['serv-p'])+sectores7(l,p['sect-h'],p['sect-p'])+proyectos3(l,p)+resenas(l,p)+metodo(l,p)+equipo(l,p)+faq(l,p['faq'])+cierre(l)
    m='/assets/v3/portada-m'; d='/assets/v3/portada-d'
    pre=(f'<link rel="preload" as="image" type="image/avif" media="(max-width:899px)" imagesrcset="{m}-720.avif 720w, {m}.avif 1000w" imagesizes="100vw" fetchpriority="high"><link rel="preload" as="image" type="image/avif" media="(min-width:900px)" imagesrcset="{d}-1400.avif 1400w, {d}.avif 2000w" imagesizes="100vw" fetchpriority="high">')
    ld=grafo(r('/',l),l,p['title'],p['desc'],inicio=True,extra=[ld_faq(p['faq'])])
    return pagina('/',l,p['title'],p['desc'],c,ld=ld,pre=pre,js=f'<script defer src="/js/portada.js?v={V}"></script>')
