#!/usr/bin/env python3
"""Genera la web. Uso: python3 construir.py [filtro de ruta ES]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
import portada
f=sys.argv[1] if len(sys.argv)>1 else ''
n=0
def pon(es,l,h):
    global n
    if f and f!=es: return
    escribe(r(es,l),h); n+=1
for l in IDI: pon('/',l,portada.portada(l))
print(n,'páginas')
