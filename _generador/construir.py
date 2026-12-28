#!/usr/bin/env python3
"""Genera la web. Uso: python3 construir.py [ruta ES, o principio de ruta acabado en *]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
import portada,analizar,contacto,orientador,servicios,sectores,zonas,paginas as pg,nosotros as no,herr,media,blog,legales,sueltas,rastreo
f=sys.argv[1] if len(sys.argv)>1 else ''
n=0
def pon(es,l,fn):
    global n
    if f and not(f==es or (f.endswith('*') and es.startswith(f[:-1]))): return
    escribe(r(es,l),fn(l)); n+=1
for l in IDI:
    pon('/',l,portada.portada)
    pon('/analizar/',l,analizar.diagnostico)
    pon('/contacto/',l,contacto.contacto)
    pon('/servicios/',l,servicios.indice)
    for k in SERV: pon('/servicios/'+SERV[k][0]+'/',l,lambda l,k=k:servicios.servicio(k,l))
    pon('/sectores/',l,sectores.indice)
    for k in SECT: pon('/sectores/'+SECT[k][0]+'/',l,lambda l,k=k:sectores.sector(k,l))
    for s in sectores.IMG: pon(f'/sectores/{s}/',l,lambda l,s=s:sectores.otro(s,l))
    pon('/zonas/',l,zonas.indice)
    for k,_ in ZONAS: pon(f'/zonas/{k}/',l,lambda l,k=k:zonas.pagina_zona(k,l))
    pon('/soluciones/',l,pg.soluciones)
    for s in pg.SOL: pon(f'/soluciones/{s}/',l,lambda l,s=s:pg.solucion(s,l))
    pon('/agencia-ia-marbella/',l,pg.agencia)
    pon('/visibilidad-chatgpt-ia/',l,pg.visibilidad)
    pon('/ia-en-luxera/',l,pg.ia_luxera)
    pon('/uso-responsable-ia/',l,pg.responsable)
    pon('/como-trabajamos/',l,pg.metodo)
    pon('/planes/',l,pg.planes)
    pon('/sobre-nosotros/',l,no.sobre)
    pon('/proyectos/',l,no.proyectos)
    pon('/herramientas/',l,herr.indice)
    for k in herr.ORD: pon(herr.HERR[k][0],l,lambda l,k=k:herr.herramienta(k,l))
    for s in pg.EX: pon(f'/servicios/{s}/',l,lambda l,s=s:pg.extra(s,l))
    pon('/videos/',l,media.videos)
    for k in media.V: pon(media.V[k]['r'],l,lambda l,k=k:media.video(k,l))
    pon('/demo-asistente-ia/',l,media.demo)
    pon('/guia-gratis/',l,media.guia)
    pon('/blog/',l,blog.indice)
    for s in blog.POST: pon(blog.ruta(s),l,lambda l,s=s:blog.post(s,l))
    orientador.datos(l)
def suelta(es,fn):
    global n
    if f and not(f==es or (f.endswith('*') and es.startswith(f[:-1]))): return
    escribe(es,fn()); n+=1
for es in legales.ORDEN: suelta(es,lambda es=es:legales.legal(es))
suelta('/404.html',sueltas.e404)
suelta('/ru/',sueltas.ruso)
if not f: print(rastreo.mapa_sitio(TODAS),'en el mapa del sitio'); rastreo.robots(); rastreo.llms()
print(n,'páginas')
