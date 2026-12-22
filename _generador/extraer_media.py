"""Saca una sola vez los textos de los vídeos y de la guía en PDF a dos archivos de datos.
   Uso: python3 _generador/extraer_media.py   (necesita bs4, ffprobe y pdftotext)"""
import json,os,re,subprocess,sys
from bs4 import BeautifulSoup as BS
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQUI)
from base import H,IDI,r,RAIZ

# ---------- vídeos ----------
V={}
for l in IDI:
    s=BS(H[r('/videos/',l)]['b'][0]['x'],'lxml')
    for b in s.select('button[data-vid]'):
        k=re.search(r'v(\d\d)\.jpg',b.img['src']).group(1); f=f'{RAIZ}/assets/videos/v{k}.mp4'
        if not os.path.exists(f): continue
        v=V.setdefault(k,{'t':{},'p':{}})
        v['t'][l]=b.b.get_text(strip=True); v['p'][l]=b.select('.lx-vd-tx span')[-1].get_text(strip=True)
        if l=='es': v['l']='es' if 'español' in b.em.get_text() else 'en'
        if l=='es': v['s']=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout))
for k in('22','26'): V[k]['l']='en' # la web los marcaba en español, pero hablan en inglés
json.dump(V,open(AQUI+'/contenido/videos.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(V),'vídeos')

# ---------- guía ----------
PDF={'es':'guia-aparecer-en-chatgpt-google-maps','en':'guide-appear-in-chatgpt-google-maps','de':'leitfaden-chatgpt-google-maps','nl':'gids-chatgpt-google-maps','fr':'guide-chatgpt-google-maps'}
G={}
for l,n in PDF.items():
    t=subprocess.run(['pdftotext','-layout',f'{RAIZ}/assets/guias/{n}.pdf','-'],capture_output=True,text=True).stdout
    caps=[]; lista=[]; intro=[]; modo='ini'
    for ln in t.replace('\f','\n').split('\n'):
        x=ln.strip()
        if x.startswith('LuXera Digital ·'): continue
        m=re.match(r'^(\d)\.\s+(.+)$',x)
        if m and modo!='lista': caps.append([m.group(2),[]]); modo='cap'; continue
        if re.match(r'^(Checklist|Check-?liste?|Liste de contrôle)\b',x,re.I): modo='lista'; continue
        if not x:
            if modo=='lista' and lista: modo='fin'
            continue
        if modo=='cap':
            if x.startswith('•'): caps[-1][1].append(x.lstrip('• ').strip())
            elif caps[-1][1]: caps[-1][1][-1]+=' '+x
        elif modo=='lista': lista.append(x)
        elif modo=='ini': intro.append(x)
    # la introducción es el último párrafo antes del capítulo 1
    par=t.split('1. ')[0].strip().split('\n\n')[-1]
    G[l]={'pdf':f'/assets/guias/{n}.pdf','kb':os.path.getsize(f'{RAIZ}/assets/guias/{n}.pdf')//1024,'intro':re.sub(r'\s+',' ',par).strip(),'caps':caps,'lista':lista}
json.dump(G,open(AQUI+'/contenido/guia.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
for l in G: print(l,[len(c[1]) for c in G[l]['caps']],len(G[l]['lista']),G[l]['kb'],'KB',G[l]['intro'][:80])
