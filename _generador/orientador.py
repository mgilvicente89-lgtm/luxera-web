"""Datos del orientador automático: un archivo por idioma en /js/datos/."""
import unicodedata
from base import *
from orientador_txt import O,INI,G,KS,KC
from hoy import HAZ,HOY_T
def nor(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ß','ss')); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'\s+',' ',re.sub(r'[^a-z0-9/ -]+',' ',re.sub("[’']",' ',s))).strip()
def ks(t,i): return [('~' if x.strip()[0]=='~' else '')+nor(x)+(' ' if x.strip()[-1]=='.' else '') for x in t[i].split(',') if x.strip()]   # ~ = palabra poco precisa, pesa menos; punto al final = la frase solo vale entera («van mij», no «van mijn»)
ENL={'demo':'/demo-asistente-ia/','planes':'/planes/','metodo':'/como-trabajamos/','contacto':'/contacto/','priv':'/privacidad/','proyectos':'/proyectos/','guia':'/guia-gratis/','blog':'/blog/','herramientas':'/herramientas/'}
def datos(l):
    i=ix(l)
    d={'t':{k:v[i] for k,v in O.items()},'hoy':HOY_T[i],'ini':list(INI),'u':{'diag':r('/analizar/',l),'cita':r('/contacto/',l)+'#cita'},
       'l':{k:[u(k,l),r(p,l) if p in ALT else p] for k,p in ENL.items()},
       'g':{k:{'n':n[i] if n else '','k':ks(w,i),'a':a[i],'l':list(x)} for k,(n,w,a,x) in G.items()},
       's':{k:{'n':ns(k,l),'k':ks(KS[k],i),'a':SERV[k][2][i],'y':HAZ[k][i],'u':rs(k,l)} for k in SERV},
       'c':{k:{'n':nc(k,l),'k':ks(KC[k],i),'u':rc(k,l),'d':[[t[l][0],t[l][1],t[l][2],s[0]] for s,t in DOL[k]]} for k in SECT}}
    p=RAIZ+f'/js/datos/{l}.js'; os.makedirs(os.path.dirname(p),exist_ok=True)
    j=json.dumps(d,ensure_ascii=False,separators=(',',':'))
    if l=='fr': j=re.sub(r'« ','«\u00a0',re.sub(r' ([:;?!»])','\u00a0\\1',j))
    open(p,'w',encoding='utf-8').write('/* Textos del orientador. Se generan con _generador/construir.py */\nwindow.LXD='+j+';\n')
