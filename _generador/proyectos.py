"""Proyectos: textos que la web ya tenía en cada idioma, sin las cifras pendientes de confirmar."""
from bs4 import BeautifulSoup as _B
from base import *
_C={}
# cifras que María aún no ha confirmado: se dicen sin número
SIN={'Más de 100 publicaciones con línea visual propia':'Publicaciones con una línea visual propia','More than 100 posts with their own visual style':'Posts with a visual style of their own','Über 100 Beiträge mit eigener Bildsprache':'Beiträge mit eigener Bildsprache','Meer dan 100 posts met een eigen beeldstijl':'Posts met een eigen beeldstijl','Plus de 100 publications avec une identité visuelle propre':'Des publications à l’identité visuelle propre',
 'Antes y después: una instalación completa en 2 días':'Antes y después de una instalación, sobre el mismo tejado','Before and after: a full installation in 2 days':'Before and after an installation, on the same roof','Vorher und nachher: eine komplette Installation in 2 Tagen':'Vorher und nachher: eine Installation auf demselben Dach','Voor en na: een complete installatie in 2 dagen':'Voor en na een installatie, op hetzelfde dak','Avant et après : une installation complète en 2 jours':'Avant et après une installation, sur le même toit'}
# la web nueva de Pulso Arguto (diciembre de 2026): se cuenta solo lo que se ve en pulsoarguto.com. La anterior, en 3D, se queda, y se dice que es la anterior
NUEVA={
'es':{'cat':'Web en tres idiomas · Catálogo','t':'Pulso Arguto · Web nueva','d':'La web nueva de una plataforma de energía para España y Portugal. Al bajar, una casa pasa de las ocho de la mañana a las once de la noche y se entiende qué hace cada equipo a cada hora. Después, el catálogo entero, con fotos y fichas oficiales.',
 'li':['Una escena que avanza con el scroll: un día en una casa con su propia energía','Catálogo con buscador, filtros, comparador y fichas técnicas en PDF','Paneles que se giran en 3D y una moto que cambia de acabado','Versiones en español, inglés y portugués'],
 'v':[('pjv-pa1','Al bajar pasa el día, de las 8:00 a las 23:00'),('pjv-pa2','La página cambia de color con cada acabado')]},
'en':{'cat':'Website in three languages · Catalogue','t':'Pulso Arguto · New website','d':'The new website of an energy platform for Spain and Portugal. As you scroll, a house goes from eight in the morning to eleven at night, and you see what each piece of equipment does at each hour. Then comes the full catalogue, with official photos and data sheets.',
 'li':['A scene that moves with the scroll: a day in a house running on its own energy','Catalogue with search, filters, comparison and PDF data sheets','Panels you can turn in 3D and a motorbike that changes finish','Spanish, English and Portuguese versions'],
 'v':[('pjv-pa1','As you scroll the day goes by, from 8:00 to 23:00'),('pjv-pa2','The page changes colour with every finish')]},
'de':{'cat':'Website in drei Sprachen · Katalog','t':'Pulso Arguto · Neue Website','d':'Die neue Website einer Energieplattform für Spanien und Portugal. Beim Scrollen vergeht in einem Haus ein Tag, von acht Uhr morgens bis elf Uhr abends, und man versteht, was jedes Gerät zu welcher Stunde tut. Danach folgt der ganze Katalog mit offiziellen Fotos und Datenblättern.',
 'li':['Eine Szene, die dem Scrollen folgt: ein Tag in einem Haus mit eigener Energie','Katalog mit Suche, Filtern, Vergleich und Datenblättern als PDF','Module, die sich in 3D drehen lassen, und ein Motorrad in wechselnden Farben','Versionen auf Spanisch, Englisch und Portugiesisch'],
 'v':[('pjv-pa1','Beim Scrollen vergeht der Tag, von 8:00 bis 23:00 Uhr'),('pjv-pa2','Die Seite wechselt mit jeder Ausführung die Farbe')]},
'nl':{'cat':'Website in drie talen · Catalogus','t':'Pulso Arguto · Nieuwe website','d':'De nieuwe website van een energieplatform voor Spanje en Portugal. Tijdens het scrollen gaat een huis van acht uur ’s ochtends naar elf uur ’s avonds en zie je wat elk apparaat op elk moment doet. Daarna volgt de hele catalogus, met officiële foto’s en productbladen.',
 'li':['Een scène die meebeweegt met het scrollen: een dag in een huis met eigen energie','Catalogus met zoekfunctie, filters, vergelijking en productbladen in pdf','Panelen die je in 3D kunt draaien en een motor die van kleur wisselt','Versies in het Spaans, Engels en Portugees'],
 'v':[('pjv-pa1','Tijdens het scrollen verstrijkt de dag, van 8:00 tot 23:00'),('pjv-pa2','De pagina wisselt bij elke uitvoering van kleur')]},
'fr':{'cat':'Site en trois langues · Catalogue','t':'Pulso Arguto · Nouveau site','d':'Le nouveau site d’une plateforme d’énergie pour l’Espagne et le Portugal. En descendant, une maison passe de huit heures du matin à onze heures du soir et l’on comprend ce que fait chaque équipement à chaque heure. Vient ensuite le catalogue complet, avec photos et fiches officielles.',
 'li':['Une scène qui avance avec le défilement : une journée dans une maison qui produit son énergie','Catalogue avec recherche, filtres, comparateur et fiches techniques en PDF','Des panneaux à faire tourner en 3D et une moto qui change de finition','Versions en espagnol, anglais et portugais'],
 'v':[('pjv-pa1','En descendant, la journée passe, de 8 h à 23 h'),('pjv-pa2','La page change de couleur à chaque finition')]}}
ANTES={
'es':('Pulso Arguto · Web anterior, en 3D','La versión anterior de su web: tres idiomas y escenas 3D que explicaban cómo fluye la energía del sol al enchufe, y la presentación de su marca de movilidad eléctrica.'),
'en':('Pulso Arguto · Previous website, in 3D','The previous version of their website: three languages and 3D scenes that explained how energy flows from the sun to the socket, plus the launch of their electric mobility brand.'),
'de':('Pulso Arguto · Vorherige Website, in 3D','Die vorherige Version ihrer Website: drei Sprachen und 3D-Szenen, die erklärten, wie die Energie von der Sonne bis zur Steckdose fließt, dazu die Vorstellung ihrer Marke für Elektromobilität.'),
'nl':('Pulso Arguto · Vorige website, in 3D','De vorige versie van hun website: drie talen en 3D-scènes die uitlegden hoe energie van de zon naar het stopcontact stroomt, en de presentatie van hun merk voor elektrische mobiliteit.'),
'fr':('Pulso Arguto · Site précédent, en 3D','La version précédente de leur site : trois langues et des scènes 3D qui expliquaient comment l’énergie circule du soleil à la prise, et la présentation de leur marque de mobilité électrique.')}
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
    o['paweb'].update(t=ANTES[l][0],d=ANTES[l][1]); o={'panueva':NUEVA[l],**o}
    _C[l]=o; return o
PIE_V={'pjv-pa1':(480,970),'pjv-pa2':(480,970),'pjv-scroll':(400,808),'pjv-bike':(400,808),'pjv-stand':(400,808),'pjv-alma':(400,756),'pjv-lia':(400,808),'pjv-antes':(400,808),'pjv-sys1':(400,652),'pjv-sys2':(400,482),'pjv-sys3':(400,586),'pjv-sys4':(400,586)}
def movil(v,pie=''):
    'vídeo de pantalla de móvil: carga al acercarse y se puede parar'
    w,h=PIE_V[v]
    return f'<div class="tel"><video data-v="/assets/lx/{v}.mp4" poster="/assets/lx/{v}.jpg" width="{w}" height="{h}" muted loop playsinline preload="none"{f" aria-label={chr(34)}{e(pie)}{chr(34)}" if pie else ""}></video></div>'
IMG={'sys':'/assets/v3/pj-sys.webp','e404':'/assets/v3/pj-e404.webp'} # las dos láminas con erratas, recompuestas
def foto(k): return IMG.get(k,f'/assets/lx/pj-{k}.webp')
def visual(k,v=None,pie='',alt='',sizes='(max-width:900px) 92vw, 56vw'):
    return f'<div class="pj-w{" con" if v else ""}"><div class="pj-m">{im(foto(k),alt,sizes)}</div>{movil(v,pie) if v else ""}</div>'
