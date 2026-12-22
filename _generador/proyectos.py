"""Proyectos: textos que la web ya tenía en cada idioma, sin las cifras pendientes de confirmar."""
from bs4 import BeautifulSoup as _B
from base import *
_C={}
# cifras que María aún no ha confirmado: se dicen sin número
SIN={'Más de 100 publicaciones con línea visual propia':'Publicaciones con una línea visual propia','More than 100 posts with their own visual style':'Posts with a visual style of their own','Über 100 Beiträge mit eigener Bildsprache':'Beiträge mit eigener Bildsprache','Meer dan 100 posts met een eigen beeldstijl':'Posts met een eigen beeldstijl','Plus de 100 publications avec une identité visuelle propre':'Des publications à l’identité visuelle propre',
 'Antes y después: una instalación completa en 2 días':'Antes y después de una instalación, sobre el mismo tejado','Before and after: a full installation in 2 days':'Before and after an installation, on the same roof','Vorher und nachher: eine komplette Installation in 2 Tagen':'Vorher und nachher: eine Installation auf demselben Dach','Voor en na: een complete installatie in 2 dagen':'Voor en na een installatie, op hetzelfde dak','Avant et après : une installation complète en 2 jours':'Avant et après une installation, sur le même toit'}
def proy(l):
    'id -> cat, t (título), d (texto), li (qué hicimos), v ([(clave de vídeo, pie)])'
    if l in _C: return _C[l]
    o={}
    for b_ in H[r('/proyectos/',l)]['b']:
        a=_B(b_.get('x') or '','lxml').find('article')
        if not a: continue
        tx=lambda n:n.get_text(' ',strip=True)
        c=a.find(class_='pj-c'); v=[]
        for f in a.find_all('figure',class_='pj-ph'):
            fc=f.find('figcaption'); fc.find('small').extract() if fc.find('small') else None
            v.append((f.find('video')['src'].split('/')[-1][:-4],SIN.get(tx(fc),tx(fc))))
        o[a['id']]={'cat':tx(c),'t':tx(a.find('h2')),'d':tx(c.find_next('p')),'li':[SIN.get(tx(x),tx(x)) for x in a.find_all('li')],'v':v}
    _C[l]=o; return o
PIE_V={'pjv-scroll':(400,808),'pjv-bike':(400,808),'pjv-stand':(400,808),'pjv-alma':(400,756),'pjv-lia':(400,756),'pjv-sys1':(400,652),'pjv-sys2':(400,482),'pjv-sys3':(400,586),'pjv-sys4':(400,586)}
def movil(v,pie=''):
    'vídeo de pantalla de móvil: carga al acercarse y se puede parar'
    w,h=PIE_V[v]
    return f'<div class="tel"><video data-v="/assets/lx/{v}.mp4" poster="/assets/lx/{v}.jpg" width="{w}" height="{h}" muted loop playsinline preload="none"{f" aria-label={chr(34)}{e(pie)}{chr(34)}" if pie else ""}></video></div>'
IMG={'sys':'/assets/v3/pj-sys.webp','e404':'/assets/v3/pj-e404.webp'} # las dos láminas con erratas, recompuestas
def foto(k): return IMG.get(k,f'/assets/lx/pj-{k}.webp')
def visual(k,v=None,pie='',alt='',sizes='(max-width:900px) 92vw, 56vw'):
    return f'<div class="pj-w{" con" if v else ""}"><div class="pj-m">{im(foto(k),alt,sizes)}</div>{movil(v,pie) if v else ""}</div>'
