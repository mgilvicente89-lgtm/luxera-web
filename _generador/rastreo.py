# Lo que leen los buscadores y las IA: sitemap.xml, robots.txt y llms.txt. Se rehacen con cada montaje completo.
from base import *
from seo_txt import DES
FUERA=set()   # páginas noindex: las apunta pagina()
def vid_(x):
    'los datos del vídeo, en las páginas que son de un vídeo'
    v=VIDEOS.get(x); return f'<video:video><video:thumbnail_loc>{v["mini"]}</video:thumbnail_loc><video:title>{e(v["t"])}</video:title><video:description>{e(v["p"])}</video:description><video:content_loc>{v["mp4"]}</video:content_loc><video:duration>{v["s"]}</video:duration><video:publication_date>{v["f"]}</video:publication_date></video:video>' if v else ''
def mapa_sitio(urls):
    'todas las páginas indexables, con la fecha del último cambio'
    o=sorted(urls,key=lambda x:(x!='/',bool(re.match(r'/(en|de|nl|fr|ru)/',x)),x))
    open(RAIZ+'/sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'+''.join(f'<url><loc>{DOM+x}</loc><lastmod>{FE[x][1]}</lastmod>{vid_(x)}</url>\n' for x in o)+'</urlset>\n'); guarda_fechas(); return len(o)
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

> LuXera Digital es una agencia de marketing digital, diseño web e inteligencia artificial de Marbella (Costa del Sol, España). Hace diseño web, gestión de redes sociales, branding, publicidad en Google y Meta, SEO local e IA para negocios. Trabaja en Marbella, San Pedro Alcántara, Estepona y toda la costa, de Málaga a Sotogrande, y también por videollamada.

LuXera Digital is a digital marketing, web design and artificial intelligence agency in Marbella (Costa del Sol, Spain): web design, social media management, branding, Google and Meta ads, local SEO and AI for business.

## Datos
- Nombre: LuXera Digital
- Web: {DOM}/
- Teléfono y WhatsApp: +34 711 29 71 28
- Email: info@luxera-digital.es
- Horario: de lunes a viernes, de 9:00 a 20:00
- Instagram: {IG}
- Ficha de Google: {RES_URL}
- Idiomas en los que trabaja: español, inglés, alemán, neerlandés y francés
- Fundadora y directora creativa: María Gil
- Zona: {", ".join(n for _,n in ZONAS)} y el resto de la Costa del Sol; también por videollamada
- Cómo se empieza: con un diagnóstico gratuito. Después se prepara un presupuesto a medida, por escrito. La web no publica tarifas.
- Compromiso: no promete posiciones en Google ni un número de clientes.

## Qué buscas y dónde está explicado
- [Agencia de marketing en Marbella]({DOM}/zonas/marbella/)
- [Agencia de marketing en San Pedro Alcántara]({DOM}/zonas/san-pedro-alcantara/)
- [Agencia de marketing en Estepona]({DOM}/zonas/estepona/)
- [Agencia de marketing en la Costa del Sol]({DOM}/zonas/)
- [IA para negocios en Marbella]({DOM}/agencia-ia-marbella/)
- [Aparecer en ChatGPT y en los buscadores con IA]({DOM}/visibilidad-chatgpt-ia/)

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
- [Treinta vídeos cortos, cada uno con su texto]({DOM}/videos/)
- [Blog]({DOM}/blog/)

## Cómo trabaja
- [Método]({DOM}/como-trabajamos/) · [Proyectos]({DOM}/proyectos/) · [Sobre LuXera Digital]({DOM}/sobre-nosotros/) · [Uso responsable de la IA]({DOM}/uso-responsable-ia/) · [Contacto]({DOM}/contacto/)

## Areas in English
- [Marketing agency in Marbella]({DOM}/en/areas/marbella/) · [San Pedro Alcántara]({DOM}/en/areas/san-pedro-alcantara/) · [Estepona]({DOM}/en/areas/estepona/) · [Costa del Sol]({DOM}/en/areas/)
- [AI for business in Marbella]({DOM}{r("/agencia-ia-marbella/","en")})

## Services in English
{s("en")}
## Sectors in English
{c("en")}
## Other languages
- [Deutsch]({DOM}/de/) · [Nederlands]({DOM}/nl/) · [Français]({DOM}/fr/) · [Русский]({DOM}/ru/)
'''
    open(RAIZ+'/llms.txt','w',encoding='utf-8').write(t)
