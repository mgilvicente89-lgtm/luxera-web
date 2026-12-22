# Pasa las imágenes para compartir a JPG progresivo: python3 compartir.py <carpeta con los PNG>
import sys,os
from PIL import Image
o=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','og'); n=t=0
for f in sorted(os.listdir(sys.argv[1])):
    if not f.endswith('.png'): continue
    s=os.path.join(o,('luxera-digital' if f=='equis.png' else f[:-4])+'.jpg'); Image.open(os.path.join(sys.argv[1],f)).convert('RGB').save(s,quality=80,progressive=True,optimize=True,subsampling='4:2:0'); n+=1; t+=os.path.getsize(s)
print(n,'imágenes,',t//1024,'KB')
