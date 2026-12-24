"""Guarda en assets/v3/uni las fotos que saca estaciones.js: python3 estaciones.py <carpeta con los PNG>
Ordenador: 2560 y 1600 de ancho en AVIF, y 1600 en WebP para navegadores antiguos. Móvil: 1080 en AVIF; la de entrada, también en 800. Necesita Pillow con AVIF."""
import glob,os,re,sys
from PIL import Image
S=sys.argv[1]; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','assets','v3','uni')
for f in sorted(glob.glob(os.path.join(S,'[dm]-*.png'))):
    t,k=re.search(r'([dm])-(\d+)\.png$',f).groups(); k=int(k); i=Image.open(f).convert('RGB'); q=62 if k else 56; n=os.path.join(O,f'{t}-{k:03d}')   # la de entrada tiene más detalle y pesaría de más
    if t=='m':
        assert i.size==(1080,2160),f; i.save(n+'.avif',quality=q-2,speed=4)
        if not k: i.resize((800,1600),Image.LANCZOS).save(n+'-800.avif',quality=q,speed=4)
        continue
    assert i.size==(2560,1440),f; j=i.resize((1600,900),Image.LANCZOS)
    i.save(n+'.avif',quality=q,speed=4); j.save(n+'-1600.avif',quality=q+2,speed=4); j.save(n+'.webp',quality=78,method=6)
print('listo')
