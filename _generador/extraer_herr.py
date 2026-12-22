"""Saca de las herramientas antiguas sus textos en los 5 idiomas a contenido/herramientas.json.
Uso: python3 extraer_herr.py <carpeta con la web anterior>. Solo hace falta ejecutarlo una vez."""
import sys,os,re,json
from bs4 import BeautifulSoup as BS
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import H,r,IDI,AQUI
R=sys.argv[1]; tx=lambda n:' '.join(n.get_text(' ',strip=True).split()).replace("'",'’'); ap=lambda o:[ap(x) for x in o] if isinstance(o,list) else o.replace("'",'’') if isinstance(o,str) else o
def pag(es,l):
    p=r(es,l); return H[p],BS(open(R+p+'index.html',encoding='utf-8').read(),'lxml'),open(R+p+'index.html',encoding='utf-8').read()
def conf(h):
    i=h.index('(function(){var C={"')+len('(function(){var C='); return json.JSONDecoder().raw_decode(h[i:])[0]
def cab(d): return {'h1':d['h1'].replace("'",'’'),'l':d['lead'].replace("'",'’')}
def preguntas(s,ide):
    return [[tx(BS(re.sub(r'<span>.*?</span>','',str(f.legend),count=1,flags=re.S),'lxml')),[tx(o) for o in f.select('.ir-o label')]] for f in s.select(f'#{ide} fieldset')]
O={}
for l in IDI:
    o=O[l]={}
    d,s,h=pag('/herramientas/calculadora-asistente-ia/',l); b=s.select_one('#lxCalc'); o['ahorro']=cab(d)|{'in':[tx(x.find('span')) for x in b.select('label')],'out':[tx(x.span) for x in b.select('.lx-cl-r')],'d':b['data-days'],'n':[ap(x['p']) for x in d['b'] if x['t']=='p']}
    d,s,h=pag('/herramientas/clientes-perdidos/',l); b=s.select_one('#lxLost'); o['perdidos']=cab(d)|{'in':[tx(x.find('span')) for x in b.select('label')],'out':[tx(x.span) for x in b.select('.lx-cl-r')],'n':[ap(x['p']) for x in d['b'] if x['t']=='p']}
    d,s,h=pag('/herramientas/configurador/',l); b=s.select_one('#lxCfg'); m=json.loads(b['data-map']); o['config']=cab(d)|{'q':[[re.sub(r'^\d\.\s*','',tx(f.legend)),[tx(x) for x in f.select('label')]] for f in b.select('fieldset')],'r':{k:ap(v['r']) for k,v in m.items()},'h':ap(b['data-planh']),'p':ap(b['data-planp']),'env':ap(b['data-send']),'wa':ap(b['data-wa'])}
    d,s,h=pag('/herramientas/preparacion-internacional/',l); c=conf(h); q=preguntas(s,'irForm'); o['intl']=cab(d)|{'pais':q[0],'q':q[1:],'rec':ap(c['recs']),'niv':ap(c['levels']),'wa':ap(c['wat']),'k':tx(s.select_one('#irOut .ir-k')),'nota':tx(s.select_one('#irOut .ir-note')),'pr':tx(s.select_one('#irOut h2')),'cta':tx(s.select_one('#irOut .ir-wa')),'otra':tx(s.select_one('#irRedo'))}
    d,s,h=pag('/herramientas/posicionamiento-marca/',l); c=conf(h); o['marca']=cab(d)|{'q':preguntas(s,'bpForm'),'rec':ap(c['recs']),'ar':ap(c['areas']),'niv':ap(c['levels']),'wa':ap(c['wat']),'k':tx(s.select_one('#bpOut .ir-k')),'nota':tx(s.select_one('#bpOut .ir-note')),'ah':tx(s.select('#bpOut h2')[0]),'pr':tx(s.select('#bpOut h2')[1])}
    d,s,h=pag('/herramientas/visibilidad-ia/',l); c=conf(h); f=[x for x in d['b'] if x['t']=='fases'][0]; o['vis']=cab(d)|{'fh':ap(f['h']),'f':[ap(x[1]) for x in f['f']],'in':[tx(x.span) for x in s.select('#avForm label')],'b':tx(s.select_one('#avForm button')),'qt':ap(c['qt']),'st':ap(c['st']),'abrir':ap(c['open']),'met':ap(c['method']),'wa':ap(c['wa']),'op':ap(c['opp']),'comp':tx(s.select_one('#avStep .av-c span')),'compp':ap(s.select_one('#avComp')['placeholder']),'ver':tx(s.select_one('#avRes')),'k':tx(s.select_one('#avOut .ir-k')),'num':tx(s.select_one('#avOut .av-big span')),'sin':tx(s.select('#avOut h2')[0]),'oph':tx(s.select('#avOut h2')[1]),'cta':tx(s.select_one('#avOut .ir-wa')),'otra':tx(s.select_one('#avRedo'))}
    d=H[r('/herramientas/',l)]; b=BS(d['b'][0]['x'],'lxml'); o['ind']=cab(d)|{'c':{x['href']:[tx(x.b),tx(x.span)] for x in b.select('a')}}
json.dump(O,open(AQUI+'/contenido/herramientas.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print({l:{k:len(json.dumps(v)) for k,v in O[l].items()} for l in O})
