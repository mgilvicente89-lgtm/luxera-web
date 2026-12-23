"""Herramientas gratuitas: índice, dos calculadoras, dos pruebas, el configurador y la visibilidad en IA.
Todo se calcula en el navegador (js/herramientas.js). No se pide ni se guarda ningún dato."""
from base import *
from herr_txt import HT
from paginas import camino,grupo,x_
from sectores import tarjetas
from servicios import pasos
HJ=json.load(open(AQUI+'/contenido/herramientas.json',encoding='utf-8'))
def h_(k,l): return HT[k][ix(l)]
# clave: (ruta, esfera, tramo de la película)
HERR={'vis':('/herramientas/visibilidad-ia/','seo',(42,96)),'perdidos':('/herramientas/clientes-perdidos/','asistentes',(18,66)),'ahorro':('/herramientas/calculadora-asistente-ia/','calculo',(30,84)),
      'config':('/herramientas/configurador/','apps',(60,120)),'marca':('/herramientas/posicionamiento-marca/','estrella',(96,140)),'intl':('/herramientas/preparacion-internacional/','globo',(72,126))}
ORD=('vis','perdidos','ahorro','config','marca','intl')
def nh(k,l): return HJ[l]['ind']['c'][r(HERR[k][0],l)][0]
def dh(k,l): return HJ[l]['ind']['c'][r(HERR[k][0],l)][1]
def cifra(v,l,eur=False):
    s=f'{round(v):,}'; s=s.replace(',',{'en':',','fr':'\u202f'}.get(l,'.'))
    return s if not eur else {'en':'€'+s,'nl':'€\u00a0'+s}.get(l,s+'\u00a0€')
def astro(v,n,t,luna='equis',icono=''):
    'esfera de cristal que se llena de luz líquida: v de 0 a 1, n el número y t lo que significa'
    c=f'<b data-n>{n}</b><span data-t>{e(t)}</span>'; lg=max(3,len(n.replace('\u00a0',' ').replace('\u202f',' ')))
    ic=f'<span class="ast-i">{esf(icono,"(max-width:899px) 78vw, 40vw",True)}</span>' if icono else ''
    return (f'<div class="ast{" con-i" if icono else ""}" data-ast style="--v:{v:.3f};--n:{lg}">{ic}<div class="ast-o"><i>{esfp(luna)}</i></div><div class="ast-b" data-lente=".71"><div class="ast-c"><i class="ast-l"></i><i class="ast-s"></i></div>{esf("astro","(max-width:899px) 78vw, 40vw",True)}'
            f'<div class="ast-n">{c}</div><div class="ast-n os" aria-hidden="true">{c}</div><div class="ast-n et">{c}</div></div></div>')
def otras(l,k):
    xs=[(HERR[z][1],r(HERR[z][0],l),nh(z,l)) for z in ORD if z!=k]+[('demo',r('/demo-asistente-ia/',l),u('demo',l)),('guia',r('/guia-gratis/',l),u('guia',l))]
    return f'<section class="s a" data-z="mas"><div class="w"><div class="sol1" data-ap><h2>{e(h_("mas",l))}</h2>{pes(xs)}</div></div></section>'
def datos(d): return '<script type="application/json" id="d-he">'+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>'
def comun(l): return {k:h_(k,l) for k in('comenta','sig','varias','repetir','verpr','verplan','mirar','mirar-p')}|{'paso':A['paso'][ix(l)],'atras':A['atras'][ix(l)],'copiar':A['copiar'][ix(l)],'imprimir':A['imprimir'][ix(l)],'mail':A['c-mail'][ix(l)],'cita':A['c-cita'][ix(l)],'cita-u':r('/contacto/',l)+'#cita'}
from analizar_txt import A
def cierra(k,l,c,d,h1,extra=()):
    es,_,ci=HERR[k]; url=r(es,l); t,de=tit(h_(k+'-t',l)),h_(k+'-d',l); m=camino(l,('/herramientas/',u('herramientas',l)),(None,nh(k,l)))
    ap={'@type':'WebApplication','name':nh(k,l),'url':DOM+url,'description':de,'applicationCategory':'BusinessApplication','operatingSystem':'Web','inLanguage':l,'isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'EUR'},'provider':{'@id':DOM+'/#org'}}
    return pagina(es,l,t,de,c+otras(l,k)+cierre(l)+datos({'k':k}|d),ld=grafo(url,l,t,de,m,[ap,*extra]),cine=ci,js=f'<script defer src="/js/herramientas.js?v={V}"></script>')
def cab_h(k,l): return camino(l,('/herramientas/',u('herramientas',l)),(None,nh(k,l)))
# ---------- calculadoras ----------
CAL={'ahorro':([('q',1,200,1,20,5000),('m',1,20,1,4,240),('c',8,60,1,15,500),('p',20,90,5,60,100)],('asistentes','voz','apps')),
     'perdidos':([('q',20,3000,10,300,100000),('o',0,90,5,30,100),('l',0,100,5,40,100),('c',1,10,1,2,10),('v',10,5000,10,150,1000000)],('asistentes','voz','integraciones'))}
def calcula(k,x):
    if k=='ahorro': h=x['q']*30*x['m']/60*x['p']/100; g=h*x['c']; return x['p']/100,(h,g,g*12,h/8)
    p=x['q']*x['o']/100*x['l']/100; c=p*x['c']/10; g=c*x['v']; return 1-x['o']*x['l']/1e4,(p,c,g,g*12)
def calculadora(k,l):
    J=HJ[l][k]; cs,sv=CAL[k]; v,o=calcula(k,{c[0]:c[4] for c in cs}); h1=J['h1'] if k=='ahorro' else h_('perdidos-h',l); g=1 if k=='ahorro' else 2
    f=''.join(f'<div class="de"><label for="h-{n}" id="l-{n}">{e(t)}</label><input type="number" id="h-{n}" name="{n}" min="{a}" max="{mx}" step="any" value="{d}" inputmode="numeric" data-d="{d}">'
              f'<input type="range" aria-labelledby="l-{n}" data-de="{n}" min="{a}" max="{b_}" step="{s}" value="{d}" style="--p:{(d-a)/(b_-a)*100:.1f}%"></div>' for (n,a,b_,s,d,mx),t in zip(cs,J['in']))
    # orden de los resultados: (índice, euros, decimales)
    R_=[(0,0,0),(1,1,0),(2,1,0),(3,0,1)] if k=='ahorro' else [(0,0,0),(1,0,1),(2,1,0),(3,1,0)]
    dec=lambda x,d,eu:cifra(x,l,eu) if not d or x>=100 else f'{x:.1f}'.replace('.0','').replace('.','.' if l=='en' else ',')
    R=''.join(f'<li class="vd vb"><b data-r="{i}">{dec(o[i],d,eu)}</b><span>{e(J["out"][i])}</span></li>' for i,eu,d in R_ if i!=g)
    gl=h_(k+'-gl',l); pc=round((v if k=='ahorro' else 1-v)*100)
    c=(f'<section class="ph he" data-z="herramienta"><div class="w">{migas(l,cab_h(k,l))}<div class="he-g"><div class="he-t"><h1>{e(h1)}</h1><p class="en1">{e(J["l"])}</p></div>'
       f'<form class="vd vb he-f" data-calc="{k}" novalidate>{f}<p class="he-e">{e(h_("ejemplo",l))}</p><p class="he-s" aria-hidden="true"><span>{e(J["out"][g])}</span><b data-r="{g}">{cifra(o[g],l,True)}</b></p></form>'
       f'<div class="he-a">{astro(v,cifra(o[g],l,True),J["out"][g],HERR[k][1])}<p class="he-p"><b data-pc>{pc}&nbsp;%</b> {e(gl)}</p></div></div>'
       f'<div class="he-x"><ul class="he-r">{R}</ul><p class="oculto" role="status" data-voz></p><div class="acc">{bwa(l,h_(k+"-wa",l),h_("comenta",l),cls="")}<button type="button" class="b g" data-enlace>{e(h_("enlace",l))}</button></div><p class="nota">{e(h_("sin",l))}</p><noscript><p class="nota">{e(h_("nojs",l))}</p></noscript></div></div></section>'
       f'<section class="s m" data-z="como"><div class="w col2 sinp tit"><div data-ap><h2>{e(h_("como",l))}</h2><p class="g1">{e(h_(k+"-f",l))}</p><p>{e(h_(k+"-n",l))}</p></div><div data-ap><h2>{e(h_(k+"-q",l))}</h2>{lis([e(h_(f"{k}-{i}",l)) for i in(1,2,3)],"nu gr")}</div></div></section>'
       f'<section class="s" data-z="servicios"><div class="w">{cab(u("relac",l))}{tarjetas(l,sv,lambda s:SERV[s][2][ix(l)]).replace("tcs","tcs desl",1)}</div></section>')
    return cierra(k,l,c,{'g':g,'in':[c_[0] for c_ in cs],'R':[[i,eu,d] for i,eu,d in R_],'et':J['in'],'eo':J['out'],'wa':h_(k+'-wa',l)},h1)
# ---------- pruebas por pasos ----------
SEC7=('rest','inmo','clinicas','villas','tienda','consul','')
SRV={'web':'web','seo':'seo','redes':'redes','ads':'publicidad','asis':'asistentes','shop':'tienda','form':'formacion'}
INTL=('web','web','seo','asistentes','asistentes','publicidad','seo','auditoria')
MARC=('redes','redes','web','redes','video','web','web','web')
def entrada(k,l,h1,lead):
    ic=HERR[k][1]
    return (f'<section class="an he-q" data-z="herramienta"><div class="w">{migas(l,cab_h(k,l))}<div class="an-g"><div class="an-c"><h1>{e(h1)}</h1><p class="an-l">{e(lead)}</p>'
            f'<div class="acc"><button type="button" class="b" data-an hidden>{e(h_("empezar",l))}{F}</button></div><p class="nota">{e(A["sin"][ix(l)])}</p><noscript><p>{e(h_("nojs",l))}</p>{bwa(l,u("wa-diag",l),cls="")}</noscript></div>'
            f'{astro(.04,"","","equis",ic)}</div></div></section><section class="s n an-r" id="resultado" data-z="resultado" hidden><div class="w"></div></section>')
def acordeon(l,h,xs): return f'<section class="s m" data-z="preguntas"><div class="w fqg">{cab(h)}<div class="fqs" data-ap>{"".join(f"<details class=fq><summary>{e(a)}</summary><div>{c}</div></details>" for a,c in xs)}</div></div></section>'
def escala(l,o): return '<ol class="esc">'+''.join(f'<li>{e(z)}</li>' for z in o)+'</ol>'
def prueba8(k,l):
    J=HJ[l][k]; rec=list(J['rec']); sv=INTL if k=='intl' else MARC
    if k=='marca': rec[7]=h_('marca-r8',l)
    st=[{'p':J['pais'][0],'o':J['pais'][1],'m':1,'n':1}] if k=='intl' else []
    st+=[{'p':q[0],'o':q[1]} for q in J['q']]
    xs=[(J['ar'][i] if k=='marca' else q[0],(f'<p><b>{e(q[0])}</b></p>' if k=='marca' else '')+escala(l,q[1])+f'<p>{e(rec[i])}</p><p>{enl(ns(sv[i],l),rs(sv[i],l))}</p>') for i,q in enumerate(J['q'])]
    c=entrada(k,l,h_(k+'-h',l),J['l'].replace('8','9',1) if k=='intl' else J['l'])+acordeon(l,h_(k+'-q',l),xs)
    d={'st':st,'T':comun(l),'rec':rec,'niv':J['niv'],'cor':(40,75) if k=='intl' else (45,75),'kk':J['k'],'nota':J['nota'],'pr':J['pr'],'sv':[[ns(z,l),rs(z,l)] for z in sv],'wa':h_(k+'-wa',l)}
    if k=='marca': d|={'ar':J['ar'],'ah':J['ah']}
    return cierra(k,l,c,d,h_(k+'-h',l))
def configurador(l):
    J=HJ[l]['config']; st=[{'p':q[0],'o':q[1]}|({'m':1} if i else {}) for i,q in enumerate(J['q'])]
    st[2]['nada']=5; ks=list(SRV)
    xs=''.join(f'<li class="dl">{esfp(SRV[z])}<h3><a href="{rs(SRV[z],l)}">{e(ns(SRV[z],l))}</a></h3><p>{e(h_("ads-r",l) if z=="ads" else J["r"][z])}</p></li>' for z in ks)
    c=entrada('config',l,h_('config-h',l),J['l'])+f'<section class="s m" data-z="piezas"><div class="w">{cab(h_("config-q",l))}<ul class="dls ic" data-ap>{xs}</ul></div></section>'
    d={'st':st,'T':comun(l),'sv':{z:[ns(SRV[z],l),rs(SRV[z],l),h_('ads-r',l) if z=='ads' else J['r'][z],SRV[z]] for z in ks},'sec':[rc(z,l) if z in SECT else rs(z,l) if z else '' for z in SEC7],'h':J['h'],'hp':J['p'],'ho':h_('config-o',l),'srv':u('servicios',l),'ni':[h_(f'config-{i}',l) for i in(1,2,3)],'ver':h_('config-s',l),'wa':J['wa'],'eti':h_('config-m',l).split('|'),'env':J['env']}
    return cierra('config',l,c,d,h_('config-h',l))
# ---------- visibilidad en IA ----------
def visible(l):
    J=HJ[l]['vis']; ic=HERR['vis'][1]; na=('n','s','t','c')
    f=''.join(f'<label class="ca"><span>{e(t)}</span><input type="text" name="{n}" autocomplete="off"{" required" if n!="c" else ""}{" value=Marbella" if n=="t" else ""} maxlength="70"></label>' for n,t in zip(na,J['in']))
    c=(f'<section class="ph he" data-z="herramienta"><div class="w">{migas(l,cab_h("vis",l))}<div class="he-g vi"><div class="he-t"><h1>{e(J["h1"])}</h1><p class="en1">{e(h_("vis-l",l))}</p></div>'
       f'<form class="vd vb he-f fo" data-vis novalidate><div class="dos">{f}</div><div class="acc"><button class="b">{e(J["b"])}{F}</button></div><p class="av" role="status"></p><p class="nota">{e(h_("sin2",l))}</p><noscript><p class="nota">{e(h_("nojs",l))}</p></noscript></form>'
       f'<div class="he-a">{astro(0,"0","","equis",ic)}</div></div></div></section>'
       f'<section class="s n vi-r" id="resultado" data-z="resultado" hidden><div class="w"></div></section>'
       f'<section class="s m" data-z="como"><div class="w">{cab(J["fh"])}{pasos(l,[(z,"") for z in J["f"]])}</div></section>'
       f'<section class="s" data-z="oportunidades"><div class="w">{cab(J["oph"])}{lis([e(z) for z in J["op"]],"nu gr d2")}<div class="acc">{b(u("chatgpt",l),r("/visibilidad-chatgpt-ia/",l))}{b(u("guia",l),r("/guia-gratis/",l),"g")}</div></div></section>')
    qt=list(J['qt']); qt[0]=h_('vis-q1',l); qt[4]=h_('vis-q5',l)
    d={'T':comun(l),'qt':qt,'falta':h_('vis-f',l),'st':J['st'],'abrir':J['abrir'],'met':J['met'],'num':J['num'],'comp':J['comp'],'compp':J['compp'],'ver':J['ver'],'kk':J['k'],'sin':J['sin'],'oph':J['oph'],'op':J['op'],'que':h_('vis-que',l),'cero':h_('vis-0',l),'ok':h_('vis-ok',l),'wa':h_('vis-wa',l),'cta':h_('vis-cta',l),'eti':J['in']}
    return cierra('vis',l,c,d,J['h1'])
# ---------- índice ----------
def indice(l):
    es='/herramientas/'; url=r(es,l); t,d=tit(h_('t',l)),h_('d',l); m=camino(l,(None,u('herramientas',l)))
    xs=[(HERR[k][1],r(HERR[k][0],l),nh(k,l),dh(k,l)) for k in ORD]+[('demo',r('/demo-asistente-ia/',l),u('demo',l),HJ[l]['ind']['c'][r('/demo-asistente-ia/',l)][1]),('guia',r('/guia-gratis/',l),u('guia',l),h_('guia-p',l))]
    ta=''.join(f'<a class="tc vd" data-3d="6" href="{h}"><div class="tc-i cielo">{esf(k)}</div><div class="tc-t"><h2 class="h3">{e(n)}</h2><p>{e(p)}</p><span class="en"><span>{e(h_("abrir",l))}</span>{F}</span></div></a>' for k,h,n,p in xs)
    c=(cabeza(l,m,h_('h',l),e(h_('l',l)),'',bdiag(l),mundo=grupo(('calculo','seo','globo')))
       +f'<section class="s" data-z="lista"><div class="w"><div class="tcs c4" data-ap>{ta}</div></div></section>'
       +f'<section class="s a" data-z="diagnostico"><div class="w prb"><div data-ap><p class="eb">{e(h_("dest",l))}</p><h2>{e(A["h1"][ix(l)])}</h2></div><div class="vd vb" data-ap><p>{e(A["lead"][ix(l)])}</p><p class="nota">{e(A["sin"][ix(l)])}</p><div class="acc">{bdiag(l,h_("dest-b",l))}</div></div></div></section>'+cierre(l))
    li={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'url':DOM+h} for i,(_,h,n,_2) in enumerate(xs)]}
    return pagina(es,l,t,d,c,ld=grafo(url,l,t,d,m,[li],tipo='CollectionPage'),cine=(66,120))
def herramienta(k,l): return visible(l) if k=='vis' else configurador(l) if k=='config' else calculadora(k,l) if k in CAL else prueba8(k,l)
