#!/usr/bin/env python3
"""Lee la web anterior (carpeta con los HTML originales) y guarda su contenido en contenido/heredado.json.
Se ejecuta UNA vez: a partir de ahí el contenido vive en el JSON y en textos/. Uso: extraer.py <carpeta>"""
import sys,os,re,json,glob,collections
from bs4 import BeautifulSoup,NavigableString,Tag
R=sys.argv[1]; AQUI=os.path.dirname(os.path.abspath(__file__))
OK={'a','b','strong','em','i','br','time','small','span'}
def limpio(e):
    'HTML interior solo con marcas de texto'
    o=''
    for c in e.children:
        if isinstance(c,NavigableString): o+=str(c).replace('&','&amp;').replace('<','&lt;') if type(c) is NavigableString else ''; continue
        if c.name in('svg','script','style','img'): continue
        i=limpio(c)
        if c.name=='a': o+=f'<a href="{c.get("href","")}">{i}</a>'
        elif c.name in('b','strong','em','small'): o+=f'<{c.name}>{i}</{c.name}>'
        elif c.name=='time': o+=f'<time datetime="{c.get("datetime","")}">{i}</time>'
        elif c.name=='br': o+='<br>'
        else: o+=i
    return re.sub(r'\s+',' ',o)
def L(e): return limpio(e).strip() if e else ''
def T(e): return re.sub(r'\s+',' ',e.get_text(' ')).strip() if e else ''
def items(u): return [L(x) for x in u.find_all('li',recursive=False)]
def enlaces(d,sel='a'):
    r=[]
    for a in d.find_all('a'):
        b=a.find('b'); p=a.find('p'); r.append({'u':a.get('href'),'n':T(b) if b else re.sub(r'\s*→$','',T(a)),'p':L(p) if p else ''})
    return r
def columna(d):
    h=d.find(['h2','h3']); c={'h':T(h)}
    u=d.find(['ul','ol'])
    if d.find('div',class_='sx-sv'): c['rel']=enlaces(d.find('div',class_='sx-sv'))
    elif d.find('div',class_='ag-chat'):
        c['chat']=[['u' if 'ag-m-u' in p.get('class',[]) else 'a',L(p)] for p in d.find_all('p',class_='ag-m')]; c['nota']=T(d.find('p',class_='ag-note'))
    elif u: c['o' if u.name=='ol' else 'l']=items(u)
    ps=[L(p) for p in d.find_all('p',recursive=False)]
    if ps and 'chat' not in c: c['p']=ps
    return c
def bloques(cont,B,pag):
    h=None
    def pon(t,**k):
        nonlocal h
        k['t']=t
        if h: k['h']=h; h=None
        B.append(k)
    for e in cont.children:
        if not isinstance(e,Tag): continue
        c=e.get('class',[])
        if e.name in('script','style'): continue
        if e.name=='div' and ('w' in c or 'lx-w' in c) : bloques(e,B,pag); continue
        if e.name in('h2',) : 
            if h: B.append({'t':'h','h':h})
            h=T(e); continue
        if e.name=='p' and 'intro' in c: pon('int',p=L(e))
        elif e.name=='div' and 'three' in c: pon('cols',c=[columna(x) for x in e.find_all('div',recursive=False)])
        elif e.name=='div' and ('np-two' in c or 'ag-vs' in c): pon('cols',c=[columna(x) for x in e.find_all('div',recursive=False)])
        elif e.name=='div' and ('np-light' in c or 'np-dark' in c): pon('cols',c=[columna(e)])
        elif e.name=='ol' and 'np-steps' in c:
            r=[]
            for li in e.find_all('li',recursive=False):
                for n in li.find_all('span',class_='np-n'): n.decompose()
                b=li.find(['b','h3']); r.append([T(b) if b else '', L(li.find('p')) if li.find('p') else L(li)])
            pon('fases',f=r)
        elif e.name=='div' and ('rel' in c or 'np-sols' in c): pon('rel',a=enlaces(e))
        elif e.name=='div' and 'lx-chips-w' in c: pon('chips',k=T(e.find('p')),a=enlaces(e))
        elif e.name=='details' and ('f' in c or 'faq' in c):
            s=e.find('summary'); q=T(s); s.extract(); a=' '.join(L(p) for p in e.find_all('p')) or L(e)
            if B and B[-1]['t']=='faq' and not h: B[-1]['q'].append([q,a])
            else: pon('faq',q=[[q,a]])
        elif e.name=='article' and 'post' in c: pon('post',b=[('p' if x.name=='p' else x.name, items(x) if x.name in('ul','ol') else L(x)) for x in e.children if isinstance(x,Tag)])
        elif e.name=='div' and 'ag-secs' in c: pon('cards',a=enlaces(e))
        elif e.name=='div' and 'ag-data' in c: pon('datos',d=[[T(x.find('b')),T(x.find('p')),T(x.find('small'))] for x in e.find_all('div',recursive=False)])
        elif e.name=='p' and 'ag-rel' in c: pon('links',a=enlaces(e))
        elif e.name=='div' and 'np-get' in c: pon('defs',d=[[T(x.find(['b','h3'])),L(x.find('p'))] for x in e.find_all('div',recursive=False)])
        elif e.name=='p' and 'lx-tk-r' in c:
            it=[T(e.find('b')),T(e.find('span'))]
            if B and B[-1]['t']=='tec': B[-1]['d'].append(it)
            else: pon('tec',d=[it])
        elif e.name=='section': bloques(e,B,pag)
        elif e.name=='p' : pon('p',p=L(e))
        elif e.name in('ul','ol'): pon('lista',o=e.name=='ol',l=items(e))
        elif e.name=='h3': pon('h3',x=T(e))
        else:
            for x in e.find_all(True):
                for k in('style','loading','decoding'): x.attrs.pop(k,None)
            pon('html',x=re.sub(r'\n\s*','\n',str(e)))
    if h: B.append({'t':'h','h':h})
P={}; raros=collections.Counter()
for f in sorted(glob.glob(R+'/**/*.html',recursive=True)):
    r='/'+os.path.relpath(f,R).replace('index.html',''); b=BeautifulSoup(open(f,encoding='utf-8').read(),'lxml')
    if not b.body: continue
    m=b.find('main'); g=lambda n:(b.find('meta',{'name':n}) or {}).get('content','')
    d={'lang':b.html.get('lang','es'),'cl':' '.join(b.body.get('class',[])),'title':T(b.title),'desc':g('description'),'robots':g('robots'),
       'alt':{x['hreflang']:x['href'].replace('https://luxera-digital.es','') for x in b.find_all('link',rel='alternate') if x.get('hreflang')}}
    og=b.find('meta',{'property':'og:image'}); d['og']=og['content'] if og else ''
    if m:
        d['mig']=[[a.get('href') if (a:=li.find('a')) else '',T(li)] for li in m.select('nav.crumb li')]
        he=m.find('section',class_='hero')
        if he:
            d['h1']=T(he.find('h1')); e=he.find('p',class_='eyebrow'); d['eb']=T(e); l=he.find('p',class_='lead') or he.find('p',class_='sub'); d['lead']=L(l)
            i=he.find('img'); d['img']=[i.get('src',''),i.get('alt','')] if i and i.find_parent('figure') else None
            t=he.find('time'); d['fecha']=t.get('datetime') if t else ''
        B=[]
        for s in m.find_all('section',recursive=False):
            if 'hero' in s.get('class',[]) or 'band' in s.get('class',[]): continue
            bloques(s,B,r)
        if not m.find('section'): d['doc']=re.sub(r'\n\s*','\n',''.join(str(x) for x in m.children))
        d['b']=B
        for x in B:
            if x['t']=='html': raros[(x['x'][:x['x'].find('>')+1][:70])]+=1
    P[r]=d
os.makedirs(AQUI+'/contenido',exist_ok=True); json.dump(P,open(AQUI+'/contenido/heredado.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(P),'páginas',os.path.getsize(AQUI+'/contenido/heredado.json')//1024,'KB')
C=collections.Counter(x['t'] for d in P.values() for x in d.get('b',[])); print(dict(C))
for k,v in raros.most_common(40): print(v,k)
