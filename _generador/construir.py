#!/usr/bin/env python3
"""Genera la web. Uso: python3 construir.py [ruta ES, o principio de ruta acabado en *]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
import portada,analizar,contacto,orientador,servicios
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
    orientador.datos(l)
print(n,'páginas')
