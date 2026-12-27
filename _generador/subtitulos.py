"""Subtítulos de los vídeos: una sola vez y en el idioma de la página (assets/videos/subs/NN-LL.vtt).
En el idioma hablado, frases cortas con el momento de cada palabra; en los demás, la traducción repartida en el tiempo de cada frase."""
import difflib
from base import *
from videos_sub import S as DICE
VOZ=json.load(open(AQUI+'/contenido/voz.json',encoding='utf-8')); HAB={k:v['l'] for k,v in json.load(open(AQUI+'/contenido/videos.json',encoding='utf-8')).items()}; HAB['miami']='es'
LEN=('es','en','de','nl','fr'); ANTES=set('y e o u pero que para con sin de del en por a al como si cuando and or but that which to for with without of in by when und oder aber dass die der das den um zu mit ohne für von in als wenn en of maar dat die om te met zonder voor van in als et ou mais que qui pour avec sans de des du dans par à au comme quand'.split())
NOTRAS=ANTES|set('un una unos unas la el los las lo muy más tan este esta su sus tu tus mi mis entre no es the an very more your our my this not is are be ein eine einen einer einem der die das dem sehr mehr ihr ihre ihren ihrem unser unsere nicht ist een het de heel meer je ons onze niet is le les très plus votre vos notre nos ne n’est est tienes hay tiene ya have has hat haben hebben'.split())  # detrás de estas no se corta
pal=lambda t:re.sub(r'[^a-z0-9áéíóúñü]','',t.lower())
def tiempos(k):
    'de cada frase, cuándo empieza y cuándo acaba, según la voz'
    h=LEN.index(HAB[k])+2; F=DICE[k]; W=[(pal(a),b,c) for a,b,c in VOZ[k]['w']]; f=VOZ[k]['f']; T=[(i,pal(w)) for i,x in enumerate(F) for w in x[h].split() if pal(w)]
    m=difflib.SequenceMatcher(None,[a for a,_,_ in W],[w for _,w in T],autojunk=False); R=[[None,None] for _ in F]
    for a,b,n in m.get_matching_blocks():
        for j in range(n):
            i=T[b+j][0]; R[i][0]=min(R[i][0] if R[i][0] is not None else 9e9,W[a+j][1]/f); R[i][1]=max(R[i][1] or 0,W[a+j][2]/f)
    return [(r[0] if r[0] is not None else x[0],r[1] if r[1] else x[1]) for r,x in zip(R,F)]
def parte(t,tope,l):
    'trozos de hasta «tope» letras, cortando donde se respira'
    if l=='fr': t=re.sub(r' (?=[?!:;»])','\u00a0',t).replace('« ','«\u00a0')
    w=t.split(' '); n=len(w); mejor=[(0,-1)]+[(9e9,-1)]*n
    for j in range(1,n+1):
        fin=w[j-1][-1:]; c=0 if j==n or fin in '.?!:…' else 2 if fin in ',;' else 5 if pal(w[j]) in ANTES and pal(w[j-1]) not in NOTRAS else 13 if pal(w[j-1]) in NOTRAS else 8
        for i in range(max(0,j-14),j):
            s=len(' '.join(w[i:j]))
            if s>tope and j-i>1: continue
            v=mejor[i][0]+c+3+(6 if s<14 and n>4 else 0)+(s/tope)**2*2
            if v<mejor[j][0]: mejor[j]=(v,i)
    r=[]; j=n
    while j>0: i=mejor[j][1]; r.append(' '.join(w[i:j])); j=i
    return r[::-1]
def cues(k,l):
    'lista de [de, a, texto, momentos de cada palabra o None]'
    z=VOZ[k]; f=z['f']; ti=tiempos(k); i=LEN.index(l)+2; C=[]
    if l==HAB[k] and z['s'] is not None: C=[[a/f,b/f,t,[x/f for x in p] if p else None] for a,b,t,p in z['s']]
    elif l==HAB[k]:
        W=[(pal(a),b/f,c/f) for a,b,c in z['w']]; j=0
        for x in DICE[k]:
            for t in parte(x[i],38,l):
                p=[]
                for q in t.split(' '):
                    s=next((v for v in range(j,min(j+4,len(W))) if W[v][0]==pal(q)),None)
                    if s is None: p.append(p[-1] if p else W[min(j,len(W)-1)][1])
                    else: p.append(W[s][1]); j=s+1
                C.append([p[0],W[j-1][2],t,p])
    else:
        for (a,b),x in zip(ti,DICE[k]):
            q=parte(x[i],38 if k=="miami" else 58,l); L=[len(t)+6 for t in q]; s=sum(L); y=a
            for t,n in zip(q,L): C.append([y,y+(b-a)*n/s,t,None]); y+=(b-a)*n/s
    # sin parpadeos: cada uno aguanta hasta el siguiente si el hueco es corto; si va justo para leerlo, usa el silencio de los lados
    tope=z['w'][-1][2]/f+1.2
    for n,c in enumerate(C):
        sig=C[n+1][0] if n+1<len(C) else tope; ant=C[n-1][1] if n else 0; falta=len(c[2])/19-(c[1]-c[0])
        if c[3] is None and falta>0: c[0]=max(ant,c[0]-min(.3,falta/3))
        c[1]=sig if sig-c[1]<.55 else min(sig-.08,c[1]+(.55 if c[3] is None else .25)); c[0]=max(0,c[0])
    return C
h_=lambda s:f'00:{int(s)//60:02d}:{s%60:06.3f}'
def escribe():
    os.makedirs(RAIZ+'/assets/videos/subs',exist_ok=True)
    for k in DICE:
        z=VOZ[k]; fin=z['fin'][0]/z['f'] if z['fin'] else 9e9
        for l in IDI:
            o=['WEBVTT']
            for a,b,t,p in cues(k,l):
                x=t if not p else ' '.join((w if n==0 else f'<{h_(max(p[n],a+.001))}>{w}') for n,w in enumerate(t.split(' ')))
                o.append(f'{h_(a)} --> {h_(b)}'+(' line:78%' if a>=fin-.4 else '')+'\n'+x)
            open(f'{RAIZ}/assets/videos/subs/{k}-{l}.vtt','w',encoding='utf-8').write('\n\n'.join(o)+'\n')
if __name__=='__main__':
    import sys
    for k in sys.argv[1:]:
        for l in IDI: print(k,l,' · '.join(f'{a:.1f}-{b:.1f} {t}' for a,b,t,_ in cues(k,l)))
