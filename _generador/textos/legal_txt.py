# Textos legales. Borrador: lo que va entre [CORCHETES] lo completa María y lo revisa un profesional jurídico.
# Cada bloque: ('h',título) · ('p',html) · ('ul',[html]) · ('t',[cabeceras],[filas]) · ('ck',) estado y botón de cookies
# Fecha de cada página: se cambia solo la de la que cambie
FECHA={'/aviso-legal/':'23 de diciembre de 2026','/privacidad/':'26 de diciembre de 2026','/cookies/':'24 de diciembre de 2026'}
P=lambda t:f'<mark class="lg-fal">[{t}]</mark>'
MAIL='<a href="mailto:info@luxera-digital.es">info@luxera-digital.es</a>'
AEPD='<a href="https://www.aepd.es" rel="noopener" target="_blank">www.aepd.es</a>'
TITULAR=f'María Gil Vicente, con NIF {P("NIF")} y domicilio en {P("DIRECCIÓN POSTAL COMPLETA")}'

AVISO=[
('h','Titular del sitio web'),
('p',f'En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de que la titular de luxera-digital.es es {TITULAR}. {P("DATOS DE INSCRIPCIÓN EN EL REGISTRO MERCANTIL, solo si procede")}'),
('p',f'Nombre comercial: LuXera Digital. Correo electrónico: {MAIL}. Teléfono y WhatsApp: <a href="tel:+34711297128">+34 711 29 71 28</a>.'),
('h','Objeto y condiciones de uso'),
('p','Este sitio web presenta los servicios de LuXera Digital: diseño web, marketing digital, contenido, publicidad y soluciones de inteligencia artificial para empresas. El acceso es gratuito y supone la aceptación de este aviso. Quien lo usa se compromete a hacerlo de forma lícita y a no realizar acciones que puedan dañarlo o impedir su funcionamiento.'),
('h','Servicios y presupuestos'),
('p','Los contenidos del sitio son informativos y no constituyen una oferta vinculante. Cada proyecto se presupuesta a medida después de un diagnóstico inicial gratuito. El importe, el alcance y las condiciones se fijan por escrito en la propuesta, y el contrato solo existe cuando el cliente la acepta.'),
('p','La inversión publicitaria en plataformas de terceros (Meta, Google u otras) no está incluida, salvo que la propuesta indique lo contrario.'),
('h','Diagnóstico, calculadoras y orientador'),
('p','El diagnóstico gratuito, las calculadoras y el orientador de esta web dan una orientación a partir de lo que tú respondes. No revisan tu web de forma automática ni sustituyen un estudio completo. Las cifras que muestran son estimaciones hechas con tus propios datos.'),
('h','Propiedad intelectual e industrial'),
('p','Los textos, diseños, imágenes, vídeos, logotipos, la marca LuXera Digital y el código de este sitio pertenecen a su titular o se utilizan con la debida autorización, y están protegidos por la normativa de propiedad intelectual e industrial. No se pueden reproducir, distribuir ni transformar sin autorización expresa y por escrito.'),
('p',f'Los nombres y logotipos de los proyectos que se muestran pertenecen a sus titulares. Las imágenes y los vídeos en los que aparecen terceras personas se publican con su consentimiento {P("CONFIRMAR los permisos de personas y negocios")}. Si eres una de ellas y quieres que se retire un contenido, escribe a {MAIL} y lo retiraremos sin demora.'),
('h','Contenido creado con inteligencia artificial'),
('p','Parte de las imágenes, animaciones y vídeos de este sitio se ha creado o editado con herramientas de inteligencia artificial. Los vídeos con el avatar de la fundadora están generados con IA y se identifican como tales. Las imágenes ilustrativas no representan resultados reales de clientes. Más detalle en <a href="/uso-responsable-ia/">Uso responsable de la IA</a>.'),
('h','Enlaces y servicios de terceros'),
('p','El sitio puede enlazar a plataformas de terceros, como WhatsApp, Instagram, Google o ElevenLabs. LuXera Digital no controla sus contenidos ni sus políticas y no responde de ellos.'),
('h','Responsabilidad'),
('p','La información se ofrece con carácter general y no es una promesa de resultados. No garantizamos posiciones en buscadores, apariciones en asistentes de IA ni resultados comerciales concretos, porque dependen de factores ajenos a nuestro control. Tampoco garantizamos que el sitio esté siempre disponible o libre de errores, aunque los corregiremos con la mayor rapidez posible.'),
('h','Protección de datos y cookies'),
('p','El tratamiento de datos personales se explica en la <a href="/privacidad/">Política de privacidad</a>, y lo que se guarda en tu navegador, en la <a href="/cookies/">Política de cookies</a>.'),
('h','Legislación aplicable y jurisdicción'),
('p',f'Este aviso se rige por la legislación española. Si eres consumidor, serán competentes los juzgados y tribunales que determine la normativa de protección de consumidores. En los demás casos, las partes se someten a los juzgados y tribunales de {P("CIUDAD, por ejemplo Marbella o Málaga")}, con renuncia a cualquier otro fuero que pudiera corresponderles.'),
]

PRIVACIDAD=[
('h','Responsable del tratamiento'),
('p',f'{TITULAR}. Contacto para asuntos de privacidad: {MAIL}.'),
('h','Qué datos tratamos, para qué y con qué base'),
('ul',[
 '<b>Contacto y petición de llamada.</b> Tu nombre, tu teléfono o WhatsApp, tu negocio o web si lo indicas, el tema y tu mensaje. Si pides una llamada, también el día, la franja y el medio que prefieres. Sirven para responderte, confirmar la cita y preparar una propuesta. Base: las medidas previas a un contrato que tú nos pides (art. 6.1.b del RGPD) y tu consentimiento (art. 6.1.a).',
 '<b>Diagnóstico gratuito, calculadoras y orientador.</b> Se calculan en tu navegador y no nos envían nada. Si decides mandarnos el resultado, nos llega el mensaje que tú envías con tus respuestas. Base: las medidas previas a un contrato que tú nos pides.',
 f'<b>Newsletter.</b> Tu email, para enviarte la newsletter. Base: tu consentimiento. Puedes darte de baja cuando quieras escribiendo a {MAIL}.',
 f'<b>Prueba del asistente con IA.</b> Solo si la abres. Lo que escribes lo procesa y lo guarda ElevenLabs, y LuXera Digital puede leer la conversación. El nombre y el email son opcionales. Base: tu consentimiento. Conservamos la conversación 90 días; después se borra automáticamente.',
 '<b>Mensajes por WhatsApp, Instagram, teléfono o correo.</b> Lo que nos cuentas, para atenderte. Base: tu consentimiento y, si procede, las medidas previas a un contrato.',
 '<b>Analítica y publicidad.</b> Solo si las aceptas: las páginas que ves, los clics, el tipo de dispositivo y grabaciones de cómo se usa la web. Sirven para mejorarla y medir nuestros anuncios. Base: tu consentimiento. El detalle está en la <a href="/cookies/">Política de cookies</a>.',
 '<b>Datos técnicos.</b> La dirección IP, que el proveedor de alojamiento registra por seguridad. Base: el interés legítimo en mantener la web segura (art. 6.1.f).',
]),
('p','Los formularios de esta web no guardan nada. Preparan un mensaje que se abre en tu WhatsApp o en tu correo, y es ese envío, que haces tú, el que nos lo hace llegar. Los campos opcionales pueden dejarse en blanco. No tomamos decisiones automatizadas con efectos jurídicos sobre ti.'),
('h','Quién más puede tratarlos'),
('p','No vendemos tus datos. Los tratan, solo para prestar cada servicio, estos proveedores:'),
('t',['Proveedor','Para qué','Cuándo'],[
 ['GitHub (GitHub Pages)','Alojar la web. Registra la dirección IP por seguridad.','Siempre'],
 ['WhatsApp (Meta)','Mensajería','Cuando nos escribes'],
 [P('PROVEEDOR DE CORREO'),'Correo electrónico','Cuando nos escribes por email'],
 ['Google Analytics','Medir las visitas','Solo si aceptas'],
 ['Microsoft Clarity','Ver cómo se usa la web, con mapas de clics y grabaciones de sesión','Solo si aceptas'],
 ['Meta (píxel)','Medir nuestros anuncios','Solo si aceptas'],
 ['ElevenLabs','Prueba del asistente con IA','Solo si la abres'],
 [P('OTROS ENCARGADOS, por ejemplo CRM o Google Workspace, si se usan'),'Gestionar solicitudes','—'],
]),
('p','También podremos comunicar datos a las autoridades cuando una ley lo exija.'),
('h','Transferencias internacionales'),
('p',f'Varios de estos proveedores pueden tratar datos fuera del Espacio Económico Europeo, por ejemplo en Estados Unidos. En ese caso se apoyan en las garantías que ofrece cada uno conforme al RGPD, como el Marco de Privacidad de Datos UE-EE. UU. o las cláusulas contractuales tipo {P("CONFIRMAR con cada proveedor")}.'),
('h','Cuánto tiempo los conservamos'),
('p',f'El necesario para atender tu solicitud. Si no llegamos a trabajar juntos, un máximo de {P("CONFIRMAR, por ejemplo 12 meses")}. Si hay contrato, hasta que termine y después, bloqueados, durante los plazos legales de prescripción de responsabilidades. Las conversaciones con el asistente de prueba, 90 días. Los datos de analítica, {P("CONFIRMAR el plazo configurado en Google Analytics")}.'),
('h','Tus derechos'),
('p',f'Puedes pedir acceso a tus datos, corregirlos, suprimirlos, oponerte a su uso, limitarlo o pedir su portabilidad, y retirar tu consentimiento en cualquier momento. Escribe a {MAIL} e indica el derecho que ejerces. Si crees que no lo hemos respetado, puedes reclamar ante la Agencia Española de Protección de Datos ({AEPD}).'),
('h','Menores'),
('p','Este sitio se dirige a empresas y profesionales, no a menores de 14 años. Si detectamos datos de un menor sin autorización de sus tutores, los eliminaremos.'),
('h','Seguridad'),
('p','Aplicamos medidas técnicas y organizativas razonables para proteger tus datos. Los vídeos y las tipografías de esta web se sirven desde el propio sitio, sin cargar contenido de terceros.'),
('h','Cambios en esta política'),
('p','Podemos actualizar esta política por cambios legales o del servicio. La fecha de la última actualización figura arriba.'),
]

COOKIES=[
('h','Tu elección'),
('ck',),
('h','Lo imprescindible, siempre activo'),
('p','No son cookies: son notas que se quedan en tu navegador y que no salen de él.'),
('t',['Nombre','Para qué','Cuánto dura'],[
 ['luxera-consent','Recuerda si has aceptado o rechazado','24 meses. Después te volvemos a preguntar'],
 ['luxera-guia','Recuerda los puntos que marcas en la lista de la guía. Solo si marcas alguno','Hasta que la vacíes o borres los datos del navegador'],
]),
('h','Analítica y publicidad, solo si aceptas'),
('p','Hasta que aceptas, no se carga nada de esto.'),
('t',['Cookie','De quién es y para qué','Cuánto dura'],[
 ['_ga y _ga_TCGWCRH262','Google Analytics. Distinguen visitas y sesiones','2 años'],
 ['_clck','Microsoft Clarity. Reconoce el navegador en las siguientes visitas','1 año'],
 ['_clsk','Microsoft Clarity. Une las páginas de una misma visita','1 día'],
 ['CLID, MUID, MR, SM y ANONCHK','Microsoft, en sus propios dominios. Identifican el navegador',f'Hasta 1 año {P("CONFIRMAR")}'],
 ['_fbp','Meta. Identifica el navegador para medir anuncios','90 días'],
 ['_fbc','Meta. Guarda el clic del anuncio, solo si llegas desde uno','90 días'],
]),
('h','Prueba del asistente, solo si la abres'),
('p',f'La <a href="/demo-asistente-ia/">prueba del asistente con IA</a> carga un servicio de ElevenLabs cuando pulsas el botón, y no antes. Ese servicio puede guardar datos en tu navegador para mantener la conversación {P("CONFIRMAR con ElevenLabs")}.'),
('h','Cómo cambiar de idea'),
('p','Usa el botón de esta página o el enlace «Configurar cookies» del pie. Si rechazas después de haber aceptado, borramos las cookies de analítica y publicidad guardadas por esta web y la página se recarga sin ellas. También puedes borrar los datos del sitio en tu navegador. Rechazar no limita nada de lo que puedes hacer aquí.'),
('h','Más información'),
('p',f'El responsable es el titular que figura en el <a href="/aviso-legal/">Aviso legal</a>. Para dudas, escribe a {MAIL}. Puedes reclamar ante la Agencia Española de Protección de Datos ({AEPD}).'),
]

# ruta: (título, h1, entrada, descripción, esfera, tramo de película, bloques)
LEG={
'/aviso-legal/':('Aviso legal | LuXera Digital','Aviso legal','Quién está detrás de luxera-digital.es y en qué condiciones se usa.','Titular de luxera-digital.es, condiciones de uso, propiedad intelectual y responsabilidad.','balanza',(60,84),AVISO),
'/privacidad/':('Política de privacidad | LuXera Digital','Política de privacidad','Qué datos nos llegan, para qué los usamos y cómo pedir que los borremos.','Qué datos personales trata LuXera Digital, para qué, durante cuánto tiempo y cómo ejercer tus derechos.','escudo',(24,48),PRIVACIDAD),
'/cookies/':('Política de cookies | LuXera Digital','Política de cookies','Qué se guarda en tu navegador, para qué sirve y cómo cambiar tu elección.','Qué cookies usa luxera-digital.es, cuánto duran y cómo aceptar, rechazar o cambiar tu elección.','galleta',(100,126),COOKIES),
}

IDIOMAS={'en':('In English','The full text is in Spanish and is the version that applies.'),
'de':('Auf Deutsch','Der vollständige Text ist auf Spanisch und maßgeblich.'),
'nl':('In het Nederlands','De volledige tekst is in het Spaans en is bindend.'),
'fr':('En français','Le texte complet est en espagnol et fait foi.')}

RES={
'/aviso-legal/':{
'en':['LuXera Digital is a marketing, web and AI agency in Marbella, Spain. The owner’s details are in section 1.','The content of this website is for information. Every project is quoted in writing after a free diagnosis, and nothing is agreed until you accept the quote.','Some images and videos are made with AI. Videos with the founder’s avatar are labelled as such.','We do not promise positions in search engines or AI assistants, or business results.','Spanish law applies.'],
'de':['LuXera Digital ist eine Agentur für Marketing, Web und KI in Marbella, Spanien. Die Angaben zur Inhaberschaft stehen in Abschnitt 1.','Die Inhalte dieser Website dienen der Information. Jedes Projekt wird nach einer kostenlosen Analyse schriftlich angeboten. Vereinbart ist es erst, wenn Sie das Angebot annehmen.','Einige Bilder und Videos sind mit KI erstellt. Videos mit dem Avatar der Gründerin sind gekennzeichnet.','Wir versprechen keine Platzierungen in Suchmaschinen oder KI-Assistenten und keine Geschäftsergebnisse.','Es gilt spanisches Recht.'],
'nl':['LuXera Digital is een bureau voor marketing, websites en AI in Marbella, Spanje. De gegevens van de eigenaar staan in punt 1.','De inhoud van deze website is informatief. Voor elk project krijg je na een gratis analyse een schriftelijke offerte. Er is pas een overeenkomst als je die accepteert.','Sommige beelden en video’s zijn met AI gemaakt. Bij video’s met de avatar van de oprichter staat dat erbij.','We beloven geen posities in zoekmachines of AI-assistenten en geen zakelijke resultaten.','Het Spaanse recht is van toepassing.'],
'fr':['LuXera Digital est une agence de marketing, de sites web et d’IA à Marbella, en Espagne. Les coordonnées du titulaire figurent au point 1.','Le contenu de ce site est informatif. Chaque projet fait l’objet d’un devis écrit après un diagnostic gratuit, et rien n’est conclu tant que vous ne l’avez pas accepté.','Certaines images et vidéos sont créées avec l’IA. Les vidéos avec l’avatar de la fondatrice sont signalées.','Nous ne promettons ni positions dans les moteurs de recherche ou les assistants d’IA, ni résultats commerciaux.','Le droit espagnol s’applique.']},
'/privacidad/':{
'en':['The forms on this website store nothing. They prepare a message and you send it yourself by WhatsApp or email.','The free check and the calculators run in your browser. Nothing reaches us unless you send it.','Analytics (Google and Microsoft Clarity) and advertising (Meta) only start if you accept them.','If you open the assistant demo, ElevenLabs processes and stores the conversation, and we can read it. Your name and email are optional. The conversation is deleted automatically after 90 days.','You can ask to see, correct or delete your data, or withdraw your consent, at info@luxera-digital.es. You can also complain to the Spanish data protection authority (aepd.es).'],
'de':['Die Formulare dieser Website speichern nichts. Sie bereiten eine Nachricht vor, die Sie selbst per WhatsApp oder E-Mail senden.','Die kostenlose Analyse und die Rechner laufen in Ihrem Browser. Bei uns kommt nur an, was Sie uns schicken.','Analyse (Google und Microsoft Clarity) und Werbung (Meta) starten nur, wenn Sie zustimmen.','Wenn Sie den Assistenten testen, verarbeitet und speichert ElevenLabs das Gespräch, und wir können es lesen. Name und E-Mail sind freiwillig. Nach 90 Tagen wird das Gespräch automatisch gelöscht.','Unter info@luxera-digital.es können Sie Auskunft, Berichtigung oder Löschung verlangen oder Ihre Einwilligung widerrufen. Sie können sich auch bei der spanischen Datenschutzbehörde beschweren (aepd.es).'],
'nl':['De formulieren op deze website slaan niets op. Ze maken een bericht klaar dat je zelf verstuurt via WhatsApp of e-mail.','De gratis analyse en de rekentools werken in je browser. Wij krijgen alleen wat je zelf stuurt.','Analyse (Google en Microsoft Clarity) en advertenties (Meta) starten pas als je ze accepteert.','Open je de demo van de assistent, dan verwerkt en bewaart ElevenLabs het gesprek en kunnen wij het lezen. Naam en e-mail zijn optioneel. Na 90 dagen wordt het gesprek automatisch verwijderd.','Via info@luxera-digital.es kun je je gegevens inzien, laten corrigeren of verwijderen, of je toestemming intrekken. Je kunt ook een klacht indienen bij de Spaanse privacytoezichthouder (aepd.es).'],
'fr':['Les formulaires de ce site n’enregistrent rien. Ils préparent un message que vous envoyez vous-même par WhatsApp ou par email.','Le diagnostic gratuit et les calculateurs fonctionnent dans votre navigateur. Rien ne nous parvient si vous ne l’envoyez pas.','La mesure d’audience (Google et Microsoft Clarity) et la publicité (Meta) ne démarrent que si vous les acceptez.','Si vous ouvrez la démo de l’assistant, ElevenLabs traite et conserve la conversation, et nous pouvons la lire. Votre nom et votre email sont facultatifs. La conversation est supprimée automatiquement au bout de 90 jours.','Vous pouvez consulter, corriger ou faire supprimer vos données, ou retirer votre consentement, en écrivant à info@luxera-digital.es. Vous pouvez aussi saisir l’autorité espagnole de protection des données (aepd.es).']},
'/cookies/':{
'en':['Always on: your cookie choice (24 months), the points you tick in the guide checklist, and a note that you have already seen the home page intro. None of it leaves your browser.','Only if you accept: Google Analytics (_ga, 2 years), Microsoft Clarity (_clck, 1 year; _clsk, 1 day) and Meta (_fbp and _fbc, 90 days).','The assistant demo loads ElevenLabs only when you press its button.','You can change your choice at any time with the button on this page or in the footer. Rejecting limits nothing.'],
'de':['Immer aktiv: Ihre Cookie-Auswahl (24 Monate), die abgehakten Punkte der Checkliste im Leitfaden und ein Vermerk, dass Sie das Intro der Startseite schon gesehen haben. Nichts davon verlässt Ihren Browser.','Nur mit Ihrer Zustimmung: Google Analytics (_ga, 2 Jahre), Microsoft Clarity (_clck, 1 Jahr; _clsk, 1 Tag) und Meta (_fbp und _fbc, 90 Tage).','Die Demo des Assistenten lädt ElevenLabs erst, wenn Sie auf die Schaltfläche klicken.','Sie können Ihre Auswahl jederzeit mit der Schaltfläche auf dieser Seite oder im Fußbereich ändern. Eine Ablehnung schränkt nichts ein.'],
'nl':['Altijd actief: je cookiekeuze (24 maanden), de punten die je afvinkt in de checklist van de gids en een notitie dat je de intro van de homepage al hebt gezien. Niets daarvan verlaat je browser.','Alleen als je accepteert: Google Analytics (_ga, 2 jaar), Microsoft Clarity (_clck, 1 jaar; _clsk, 1 dag) en Meta (_fbp en _fbc, 90 dagen).','De demo van de assistent laadt ElevenLabs pas als je op de knop drukt.','Je kunt je keuze altijd wijzigen met de knop op deze pagina of onderaan de site. Weigeren beperkt niets.'],
'fr':['Toujours actifs : votre choix sur les cookies (24 mois), les points cochés dans la liste du guide et une note indiquant que vous avez déjà vu l’introduction de l’accueil. Rien de tout cela ne quitte votre navigateur.','Seulement si vous acceptez : Google Analytics (_ga, 2 ans), Microsoft Clarity (_clck, 1 an ; _clsk, 1 jour) et Meta (_fbp et _fbc, 90 jours).','La démo de l’assistant ne charge ElevenLabs que lorsque vous appuyez sur son bouton.','Vous pouvez changer d’avis à tout moment avec le bouton de cette page ou du pied de page. Refuser ne limite rien.']},
}
CORTO={
'/aviso-legal/':['Presupuestamos cada proyecto por escrito, después de un diagnóstico gratuito.','No prometemos posiciones ni resultados.','Los vídeos con avatar de IA van identificados.'],
'/privacidad/':['Los formularios no guardan nada: el mensaje lo envías tú.','La analítica y la publicidad solo se activan si las aceptas.','Puedes pedir que borremos tus datos cuando quieras.'],
'/cookies/':['Sin tu permiso no se carga ninguna cookie de analítica ni de publicidad.','Rechazar está a la misma distancia que aceptar.','Puedes cambiar de idea aquí mismo.'],
}
CK={'si':'Has aceptado la analítica y la publicidad.','no':'Has rechazado la analítica y la publicidad. Solo queda lo imprescindible.','nada':'Todavía no has elegido, así que no hay nada activado.','bot':'Cambiar mi elección','elige':'Elegir ahora'}
