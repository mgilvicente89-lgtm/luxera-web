# Lo que leen los buscadores y las IA: sitemap.xml, robots.txt y llms.txt. Se rehacen con cada montaje completo.
from base import *
from seo_txt import DES
FUERA=set()   # páginas noindex: las apunta pagina()
def mapa_sitio(urls):
    'todas las páginas indexables, con la fecha del último cambio'
    o=sorted(urls,key=lambda x:(x!='/',bool(re.match(r'/(en|de|nl|fr|ru)/',x)),x))
    open(RAIZ+'/sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOM+x}</loc><lastmod>{FE[x][1]}</lastmod></url>\n' for x in o)+'</urlset>\n'); guarda_fechas(); return len(o)
BOTS=('GPTBot','OAI-SearchBot','ChatGPT-User','PerplexityBot','ClaudeBot','Claude-SearchBot','Google-Extended','Applebot-Extended','CCBot')
def robots():
    n='Disallow: /_generador/\nDisallow: /audit-api/\n'
    open(RAIZ+'/robots.txt','w',encoding='utf-8').write(f'User-agent: *\nAllow: /\n{n}\n# Buscadores y asistentes de IA: bienvenidos\n'+''.join(f'User-agent: {x}\n' for x in BOTS)+f'Allow: /\n{n}\nSitemap: {DOM}/sitemap.xml\n')
def llms():
    q=lambda p,l:DES.get(r(p,l)) or H[r(p,l)]['desc'] if r(p,l) in H else ''
    s=lambda l:''.join(f'- [{ns(k,l)}]({DOM+rs(k,l)}): {SERV[k][2][ix(l)]}\n' for f in FAM for k in f[2])
    c=lambda l:''.join(f'- [{nc(k,l)}]({DOM+rc(k,l)}): {SECT[k][3][ix(l)]}\n' for k in SECT)
    z=' · '.join(f'[{n}]({DOM}/zonas/{k}/)' for k,n in ZONAS)
    t=f'''# LuXera Digital

> Agencia de marketing, diseño web e inteligencia artificial en Marbella (Costa del Sol, España). Diseña webs, asistentes de IA para WhatsApp, web e Instagram, publicidad, redes sociales, SEO local y herramientas a medida, y lo conecta todo.

LuXera Digital, a marketing, web design and artificial intelligence agency in Marbella (Costa del Sol, Spain).

## Datos
- Web: {DOM}/
- Teléfono y WhatsApp: +34 711 29 71 28
- Email: info@luxera-digital.es
- Instagram: {IG}
- Idiomas en los que trabaja: español, inglés, alemán, neerlandés y francés
- Fundadora y directora creativa: María Gil
- Zona: Marbella y toda la Costa del Sol; también por videollamada
- Cómo se empieza: diagnóstico gratuito. El precio se da después, cerrado y por escrito. La web no publica tarifas.
- Compromiso: no promete posiciones en Google ni un número de clientes.

## Servicios
{s("es")}
## Sectores
{c("es")}- [Todos los sectores]({DOM}/sectores/)

## Zonas
- {z}

## Gratis y sin registro
- [Diagnóstico en diez preguntas]({DOM}/analizar/)
- [Prueba de visibilidad en ChatGPT e IA]({DOM}/herramientas/visibilidad-ia/)
- [Calculadora de clientes perdidos]({DOM}/herramientas/clientes-perdidos/)
- [Calculadora de tiempo con un asistente]({DOM}/herramientas/calculadora-asistente-ia/)
- [Configurador de proyecto]({DOM}/herramientas/configurador/)
- [Guía: aparecer en ChatGPT y Google Maps]({DOM}/guia-gratis/)
- [Prueba de un asistente con IA]({DOM}/demo-asistente-ia/)
- [Blog]({DOM}/blog/)

## Cómo trabaja
- [Método]({DOM}/como-trabajamos/) · [Proyectos]({DOM}/proyectos/) · [Sobre LuXera]({DOM}/sobre-nosotros/) · [Uso responsable de la IA]({DOM}/uso-responsable-ia/) · [Contacto]({DOM}/contacto/)

## Services in English
{s("en")}
## Sectors in English
{c("en")}
## Other languages
- [Deutsch]({DOM}/de/) · [Nederlands]({DOM}/nl/) · [Français]({DOM}/fr/) · [Русский]({DOM}/ru/)
'''
    open(RAIZ+'/llms.txt','w',encoding='utf-8').write(t)
