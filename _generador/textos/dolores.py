"""Cinco dolores por sector. Cada uno: servicios recomendados + {idioma: (lo que dice el cliente, titular, primer paso)}."""
DOL={
'villas':[
 (('web','integraciones','seo'),{
  'es':('Dependo de Booking y Airbnb','Tu propia puerta de entrada','Una web a la altura de la casa, con fechas al día y reserva directa conectada a tu calendario. El portal te sigue trayendo gente; quien ya te conoce vuelve a ti.'),
  'en':('I depend on Booking and Airbnb','A front door of your own','A website that does the house justice, with live dates and direct booking linked to your calendar. The portals keep bringing people in; those who know you come back to you.'),
  'de':('Ich bin von Booking und Airbnb abhängig','Eine eigene Eingangstür','Eine Website, die dem Haus gerecht wird, mit aktuellen Terminen und Direktbuchung, verbunden mit Ihrem Kalender. Die Portale bringen weiter Gäste; wer Sie kennt, bucht wieder bei Ihnen.'),
  'nl':('Ik ben afhankelijk van Booking en Airbnb','Een eigen voordeur','Een website die het huis recht doet, met actuele data en directe boeking, gekoppeld aan je agenda. De platforms blijven gasten brengen; wie je kent, boekt weer bij jou.'),
  'fr':('Je dépends de Booking et d’Airbnb','Votre propre porte d’entrée','Un site à la hauteur de la maison, avec des dates à jour et la réservation directe reliée à votre calendrier. Les portails amènent toujours du monde ; ceux qui vous connaissent reviennent chez vous.')}),
 (('asistentes','integraciones','voz'),{
  'es':('Los huéspedes preguntan lo mismo a cualquier hora','Un asistente que conoce la casa','Código de entrada, piscina, parking, dónde cenar cerca. Responde por WhatsApp en el idioma del huésped y te avisa solo cuando hace falta una persona.'),
  'en':('Guests ask the same things at all hours','An assistant that knows the house','Entry code, pool, parking, where to eat nearby. It replies on WhatsApp in the guest’s language and only alerts you when a person is needed.'),
  'de':('Gäste fragen rund um die Uhr dasselbe','Ein Assistent, der das Haus kennt','Türcode, Pool, Parkplatz, Restaurants in der Nähe. Er antwortet per WhatsApp in der Sprache des Gastes und meldet sich nur, wenn ein Mensch gebraucht wird.'),
  'nl':('Gasten vragen op elk uur hetzelfde','Een assistent die het huis kent','Toegangscode, zwembad, parkeren, waar je kunt eten. Hij antwoordt via WhatsApp in de taal van de gast en waarschuwt je alleen als er een mens nodig is.'),
  'fr':('Les voyageurs demandent la même chose à toute heure','Un assistant qui connaît la maison','Code d’entrée, piscine, parking, où dîner à côté. Il répond sur WhatsApp dans la langue du voyageur et ne vous prévient que si une personne est nécessaire.')}),
 (('publicidad','web','video'),{
  'es':('En temporada baja el calendario se vacía','Motivos para venir en noviembre','Golf, teletrabajo o estancias largas: anuncios por país e idioma que llevan a una página con esa propuesta y miden cada solicitud.'),
  'en':('The calendar empties in low season','Reasons to come in November','Golf, remote work or long stays: ads by country and language that lead to a page with that exact offer and measure every request.'),
  'de':('In der Nebensaison bleibt der Kalender leer','Gründe, im November zu kommen','Golf, Homeoffice am Meer oder Langzeitaufenthalte: Anzeigen je Land und Sprache, die auf eine Seite mit genau diesem Angebot führen und jede Anfrage messen.'),
  'nl':('In het laagseizoen loopt de kalender leeg','Redenen om in november te komen','Golf, werken op afstand of een lang verblijf: advertenties per land en taal naar een pagina met precies dat aanbod, met elke aanvraag gemeten.'),
  'fr':('En basse saison, le calendrier se vide','Des raisons de venir en novembre','Golf, télétravail ou longs séjours : des annonces par pays et par langue vers une page dédiée à cette offre, avec chaque demande mesurée.')}),
 (('video','redes','web'),{
  'es':('Las fotos no transmiten lo que es la villa','Que se sienta antes de llegar','Recorrido por estancias, luz de última hora y piezas para Instagram y para la web, siempre a partir de tu material real.'),
  'en':('The photos don’t do the villa justice','Let them feel it before they arrive','A room-by-room tour, late light, and pieces for Instagram and the website, always starting from your real footage.'),
  'de':('Die Fotos zeigen nicht, was die Villa ausmacht','Spürbar, bevor man ankommt','Rundgang durch die Räume, Abendlicht und Formate für Instagram und Website, immer auf Basis Ihres echten Materials.'),
  'nl':('De foto’s laten niet zien wat de villa is','Voelbaar vóór aankomst','Een rondgang per kamer, laat licht en beelden voor Instagram en de website, altijd op basis van je eigen materiaal.'),
  'fr':('Les photos ne rendent pas justice à la villa','La ressentir avant d’arriver','Une visite pièce par pièce, la lumière du soir et des formats pour Instagram et le site, toujours à partir de vos images réelles.')}),
 (('integraciones','apps','auditoria'),{
  'es':('Hago a mano los informes para cada propietario','El informe, hecho solo','Conectamos reservas, limpieza y gastos para que cada propietario reciba su resumen sin que nadie copie datos.'),
  'en':('I put together every owner’s report by hand','The report that writes itself','We connect bookings, cleaning and expenses so each owner gets a summary without anyone copying data.'),
  'de':('Ich erstelle jeden Eigentümerbericht von Hand','Der Bericht, der sich selbst erstellt','Wir verbinden Buchungen, Reinigung und Ausgaben, damit jeder Eigentümer seine Übersicht erhält, ohne dass jemand Daten abtippt.'),
  'nl':('Ik maak elk eigenaarsrapport met de hand','Het rapport dat zichzelf maakt','We koppelen boekingen, schoonmaak en kosten, zodat elke eigenaar een overzicht krijgt zonder dat iemand gegevens overtypt.'),
  'fr':('Je fais à la main le rapport de chaque propriétaire','Le rapport qui se fait tout seul','Nous relions réservations, ménage et dépenses pour que chaque propriétaire reçoive son résumé sans ressaisie.')}),
],
'inmo':[
 (('asistentes','integraciones','publicidad'),{
  'es':('Me llegan contactos que no son compradores','Primero, las preguntas que importan','Presupuesto, zona, plazo y financiación recogidos antes de que tu agente coja el teléfono. La primera llamada empieza con la ficha hecha.'),
  'en':('I get enquiries from people who aren’t buyers','The questions that matter, first','Budget, area, timing and financing collected before your agent picks up the phone. The first call starts with the file already filled in.'),
  'de':('Viele Anfragen kommen nicht von echten Käufern','Zuerst die Fragen, die zählen','Budget, Lage, Zeitplan und Finanzierung sind erfasst, bevor Ihr Makler zum Hörer greift. Das erste Gespräch beginnt mit fertigem Profil.'),
  'nl':('Ik krijg aanvragen van mensen die geen koper zijn','Eerst de vragen die ertoe doen','Budget, gebied, termijn en financiering verzameld voordat je makelaar belt. Het eerste gesprek begint met een ingevuld profiel.'),
  'fr':('Je reçois des contacts qui ne sont pas acheteurs','D’abord les questions qui comptent','Budget, secteur, délai et financement recueillis avant que votre agent ne décroche. Le premier appel commence avec une fiche complète.')}),
 (('web','seo','integraciones'),{
  'es':('Los portales se quedan la marca y el contacto','Tu cartera, en tu casa','Fichas cuidadas, buscador rápido y versiones por idioma, para que el comprador vuelva a ti y no al portal.'),
  'en':('The portals keep the brand and the contact','Your portfolio, under your own roof','Beautiful property pages, fast search and proper language versions, so buyers come back to you and not to the portal.'),
  'de':('Die Portale behalten Marke und Kontakt','Ihr Portfolio unter eigenem Dach','Hochwertige Exposés, schnelle Suche und echte Sprachversionen, damit Käufer zu Ihnen zurückkehren und nicht zum Portal.'),
  'nl':('De portals houden het merk en het contact','Jouw aanbod onder eigen dak','Verzorgde woningpagina’s, snel zoeken en echte taalversies, zodat kopers bij jou terugkomen en niet bij het portal.'),
  'fr':('Les portails gardent la marque et le contact','Votre portefeuille, chez vous','Des fiches soignées, une recherche rapide et de vraies versions par langue, pour que l’acheteur revienne vers vous et non vers le portail.')}),
 (('web','publicidad','asistentes'),{
  'es':('No llego a los compradores extranjeros','Hablarles en su idioma, de verdad','Páginas, anuncios y respuestas en inglés, alemán, neerlandés o francés, escritos para cada mercado y no traducidos palabra por palabra.'),
  'en':('I’m not reaching overseas buyers','Speak their language, properly','Pages, ads and replies in English, German, Dutch or French, written for each market rather than translated word for word.'),
  'de':('Internationale Käufer erreiche ich kaum','Wirklich ihre Sprache sprechen','Seiten, Anzeigen und Antworten auf Englisch, Deutsch, Niederländisch oder Französisch, für jeden Markt geschrieben statt Wort für Wort übersetzt.'),
  'nl':('Buitenlandse kopers bereik ik nauwelijks','Echt hun taal spreken','Pagina’s, advertenties en antwoorden in het Engels, Duits, Nederlands of Frans, geschreven per markt en niet woord voor woord vertaald.'),
  'fr':('Je n’atteins pas les acheteurs étrangers','Parler vraiment leur langue','Pages, annonces et réponses en anglais, allemand, néerlandais ou français, écrites pour chaque marché et non traduites mot à mot.')}),
 (('apps','video','integraciones'),{
  'es':('Cada inmueble tarda días en publicarse','De la visita a la publicación, sin atasco','Una herramienta propia prepara la descripción, ordena las fotos y saca las piezas para redes a partir de la ficha. Tu equipo revisa y publica.'),
  'en':('Every property takes days to go live','From viewing to published, no bottleneck','Your own tool drafts the description, sorts the photos and prepares the social pieces from the property file. Your team reviews and publishes.'),
  'de':('Jedes Objekt braucht Tage bis zur Veröffentlichung','Von der Besichtigung online, ohne Stau','Ein eigenes Werkzeug entwirft den Text, sortiert die Fotos und erstellt Social-Media-Beiträge aus dem Objektblatt. Ihr Team prüft und veröffentlicht.'),
  'nl':('Elke woning staat pas na dagen online','Van bezichtiging naar online, zonder file','Een eigen tool schrijft de omschrijving, ordent de foto’s en maakt social posts op basis van het dossier. Je team controleert en publiceert.'),
  'fr':('Chaque bien met des jours à être publié','De la visite à la publication, sans bouchon','Votre propre outil prépare la description, trie les photos et crée les contenus pour les réseaux à partir de la fiche. Votre équipe relit et publie.')}),
 (('redes','web','video'),{
  'es':('El propietario le da la exclusiva a otra agencia','Una marca que gana la captación','Identidad, dossier y vídeos que explican cómo trabajas. La exclusiva se empieza a ganar antes de la visita.'),
  'en':('Owners give the exclusive to another agency','A brand that wins instructions','Identity, brochure and videos that show how you work. The exclusive starts being won before the visit.'),
  'de':('Eigentümer geben den Alleinauftrag anderen','Eine Marke, die Aufträge gewinnt','Auftritt, Mappe und Videos, die zeigen, wie Sie arbeiten. Der Alleinauftrag beginnt vor dem ersten Termin.'),
  'nl':('De eigenaar kiest een ander kantoor','Een merk dat opdrachten wint','Huisstijl, brochure en video’s die laten zien hoe je werkt. De exclusieve opdracht begint vóór het bezoek.'),
  'fr':('Le propriétaire confie l’exclusivité à une autre agence','Une marque qui décroche le mandat','Identité, dossier et vidéos qui expliquent votre façon de travailler. L’exclusivité se gagne avant la visite.')}),
],
'clinicas':[
 (('voz','asistentes','integraciones'),{
  'es':('El teléfono suena mientras atendemos','Una recepción que no se satura','Un asistente de voz coge la llamada, responde lo habitual y propone cita según tu agenda. Lo clínico pasa siempre a tu equipo.'),
  'en':('The phone rings while we are with patients','A reception that never gets swamped','A voice assistant takes the call, answers the usual questions and offers an appointment from your diary. Anything clinical always goes to your team.'),
  'de':('Das Telefon klingelt während der Behandlung','Ein Empfang, der nicht überläuft','Ein Sprachassistent nimmt ab, beantwortet Übliches und schlägt Termine aus Ihrem Kalender vor. Medizinische Fragen gehen immer an Ihr Team.'),
  'nl':('De telefoon gaat terwijl we behandelen','Een receptie die niet vastloopt','Een spraakassistent neemt op, beantwoordt de gewone vragen en stelt een afspraak voor uit je agenda. Alles wat medisch is, gaat altijd naar je team.'),
  'fr':('Le téléphone sonne pendant les soins','Un accueil qui ne déborde plus','Un assistant vocal décroche, répond aux questions courantes et propose un rendez-vous selon votre agenda. Le médical revient toujours à votre équipe.')}),
 (('integraciones','asistentes','apps'),{
  'es':('Piden cita y luego no vienen','Menos huecos en la agenda','Recordatorio y confirmación por WhatsApp, y una lista de espera que avisa cuando se libera una hora.'),
  'en':('People book and then don’t turn up','Fewer gaps in the diary','A WhatsApp reminder and confirmation, plus a waiting list that gets a message when a slot opens up.'),
  'de':('Termine werden gebucht und nicht wahrgenommen','Weniger Lücken im Kalender','Erinnerung und Bestätigung per WhatsApp, dazu eine Warteliste, die benachrichtigt wird, sobald ein Termin frei ist.'),
  'nl':('Mensen maken een afspraak en komen niet','Minder gaten in de agenda','Een herinnering en bevestiging via WhatsApp, plus een wachtlijst die bericht krijgt als er een plek vrijkomt.'),
  'fr':('Ils prennent rendez-vous puis ne viennent pas','Moins de trous dans l’agenda','Rappel et confirmation par WhatsApp, et une liste d’attente prévenue dès qu’un créneau se libère.')}),
 (('publicidad','web','seo'),{
  'es':('Quiero anunciarme sin meterme en un lío','Publicidad sanitaria con cuidado','Mensajes informativos, sin promesas de resultado, y páginas que ayudan a entender cada tratamiento. La validación sanitaria y legal final es tuya.'),
  'en':('I want to advertise without getting into trouble','Healthcare advertising, handled with care','Informative messages with no promised results, and pages that help people understand each treatment. Final medical and legal sign-off stays with you.'),
  'de':('Ich will werben, ohne Ärger zu riskieren','Gesundheitswerbung mit Sorgfalt','Sachliche Botschaften ohne Heilversprechen und Seiten, die jede Behandlung verständlich machen. Die medizinische und rechtliche Freigabe bleibt bei Ihnen.'),
  'nl':('Ik wil adverteren zonder problemen','Zorgreclame met zorg','Informatieve boodschappen zonder beloofde resultaten, en pagina’s die elke behandeling duidelijk maken. De medische en juridische goedkeuring blijft bij jou.'),
  'fr':('Je veux communiquer sans risquer d’ennuis','Une communication santé prudente','Des messages informatifs, sans promesse de résultat, et des pages qui aident à comprendre chaque soin. La validation médicale et juridique finale vous revient.')}),
 (('redes','web','video'),{
  'es':('Hay muchas clínicas y parecemos iguales','Que se note quién está detrás','El equipo, la forma de trabajar y las dudas reales de los pacientes, explicadas con calma en la web y en redes.'),
  'en':('There are lots of clinics and we all look alike','Show who is behind it','Your team, the way you work and patients’ real questions, explained calmly on the website and on social media.'),
  'de':('Es gibt viele Praxen und alle wirken gleich','Zeigen, wer dahintersteht','Ihr Team, Ihre Arbeitsweise und die echten Fragen der Patienten, in Ruhe erklärt auf der Website und in den sozialen Medien.'),
  'nl':('Er zijn veel klinieken en we lijken op elkaar','Laten zien wie erachter zit','Je team, je werkwijze en de echte vragen van patiënten, rustig uitgelegd op de website en op social media.'),
  'fr':('Il y a beaucoup de cliniques et nous nous ressemblons','Montrer qui est derrière','L’équipe, la façon de travailler et les vraies questions des patients, expliquées posément sur le site et les réseaux.')}),
 (('seo','web','auditoria'),{
  'es':('Me ven en Google Maps y eligen otra','Una ficha que resuelve dudas','Servicios bien descritos, fotos actuales, preguntas contestadas y una forma respetuosa de pedir opiniones a los pacientes.'),
  'en':('They see me on Google Maps and choose someone else','A profile that settles doubts','Services properly described, current photos, questions answered and a respectful way of asking patients for reviews.'),
  'de':('Man sieht mich in Google Maps und wählt andere','Ein Profil, das Fragen klärt','Gut beschriebene Leistungen, aktuelle Fotos, beantwortete Fragen und eine respektvolle Art, Patienten um Bewertungen zu bitten.'),
  'nl':('Ze zien me in Google Maps en kiezen een ander','Een profiel dat twijfel wegneemt','Goed beschreven behandelingen, actuele foto’s, beantwoorde vragen en een respectvolle manier om patiënten om een review te vragen.'),
  'fr':('On me voit sur Google Maps et on choisit un autre','Une fiche qui lève les doutes','Des soins bien décrits, des photos récentes, des questions traitées et une façon respectueuse de demander des avis.')}),
],
'rest':[
 (('voz','asistentes','integraciones'),{
  'es':('Llaman para reservar en pleno servicio','El teléfono contestado sin salir de sala','Un asistente toma la reserva, informa de horario, terraza o menú y la deja en tu libro. Las alergias las confirma siempre una persona.'),
  'en':('They call to book in the middle of service','The phone answered without leaving the floor','An assistant takes the booking, answers about opening hours, terrace or menu and puts it in your book. Allergies are always confirmed by a person.'),
  'de':('Reservierungsanrufe mitten im Service','Telefon beantwortet, ohne den Saal zu verlassen','Ein Assistent nimmt die Reservierung an, informiert über Öffnungszeiten, Terrasse oder Karte und trägt sie ein. Allergien bestätigt immer ein Mensch.'),
  'nl':('Ze bellen om te reserveren midden in de service','De telefoon beantwoord zonder de zaal te verlaten','Een assistent neemt de reservering aan, vertelt over openingstijden, terras of menu en zet het in je boek. Allergieën bevestigt altijd een mens.'),
  'fr':('On appelle pour réserver en plein service','Le téléphone décroché sans quitter la salle','Un assistant prend la réservation, renseigne sur les horaires, la terrasse ou le menu et l’inscrit dans votre cahier. Les allergies sont toujours confirmées par une personne.')}),
 (('publicidad','redes','web'),{
  'es':('En invierno las mesas se quedan vacías','Motivos para venir un martes de enero','Una propuesta concreta, un menú, un producto o una noche, anunciada a quien está a pocos kilómetros y con reserva en un toque.'),
  'en':('Tables sit empty in winter','Reasons to come on a Tuesday in January','One clear idea, a menu, an ingredient or an evening, advertised to people a few kilometres away, bookable in one tap.'),
  'de':('Im Winter bleiben die Tische leer','Gründe für einen Dienstag im Januar','Ein konkretes Angebot, ein Menü, ein Produkt oder ein Abend, beworben bei Menschen in der Nähe und mit einem Tipp reservierbar.'),
  'nl':('In de winter blijven de tafels leeg','Redenen om op een dinsdag in januari te komen','Eén duidelijk aanbod, een menu, een product of een avond, geadverteerd aan mensen in de buurt en met één tik te reserveren.'),
  'fr':('En hiver, les tables restent vides','Des raisons de venir un mardi de janvier','Une proposition précise, un menu, un produit ou une soirée, annoncée à ceux qui sont à quelques kilomètres, avec réservation en un geste.')}),
 (('seo','web','redes'),{
  'es':('El turista pasa por delante y no entra','Estar cuando decide dónde cenar','Perfil de Google con carta, fotos y horario al día, y una web que abre en segundos y en su idioma.'),
  'en':('Tourists walk past and don’t come in','Be there when they decide where to eat','A Google profile with menu, photos and opening hours up to date, and a website that opens in seconds in their language.'),
  'de':('Touristen gehen vorbei und kommen nicht herein','Da sein, wenn sie das Restaurant wählen','Google-Profil mit aktueller Karte, Fotos und Öffnungszeiten und eine Website, die in Sekunden und in ihrer Sprache lädt.'),
  'nl':('Toeristen lopen voorbij en komen niet binnen','Er zijn als ze kiezen waar ze eten','Een Google-profiel met actuele kaart, foto’s en openingstijden, en een website die in seconden opent, in hun taal.'),
  'fr':('Les touristes passent devant sans entrer','Être là quand ils choisissent où dîner','Une fiche Google avec carte, photos et horaires à jour, et un site qui s’ouvre en quelques secondes dans leur langue.')}),
 (('redes','video','publicidad'),{
  'es':('Subimos platos sin orden ni idea','Una línea visual que da hambre','Un calendario al mes, sesiones pensadas para varias semanas y reels con el ritmo de tu casa.'),
  'en':('We post dishes with no plan','A look that makes people hungry','A monthly calendar, shoots planned to cover several weeks and reels with the rhythm of your place.'),
  'de':('Wir posten Gerichte ohne Plan','Eine Bildsprache, die Appetit macht','Ein Monatsplan, Shootings für mehrere Wochen und Reels im Rhythmus Ihres Hauses.'),
  'nl':('We posten gerechten zonder plan','Een stijl die trek geeft','Een maandkalender, shoots voor meerdere weken en reels in het ritme van je zaak.'),
  'fr':('Nous publions des plats sans plan','Une ligne visuelle qui donne faim','Un calendrier par mois, des prises de vue pensées pour plusieurs semaines et des reels au rythme de la maison.')}),
 (('web','integraciones','asistentes'),{
  'es':('Las plataformas se llevan parte de cada reserva','Reserva directa, igual de fácil','Un motor de reservas en tu web y en tu Instagram, conectado a la sala, para que el cliente fiel no pase por un intermediario.'),
  'en':('Platforms take a cut of every booking','Direct booking, just as easy','A booking engine on your website and Instagram, connected to the floor plan, so regulars don’t have to go through a middleman.'),
  'de':('Plattformen verdienen an jeder Reservierung mit','Direkt reservieren, genauso einfach','Eine Reservierungsfunktion auf Website und Instagram, verbunden mit dem Saalplan, damit Stammgäste keinen Vermittler brauchen.'),
  'nl':('Platforms pakken een deel van elke reservering','Direct reserveren, net zo makkelijk','Een reserveersysteem op je website en Instagram, gekoppeld aan de zaal, zodat vaste gasten geen tussenpersoon nodig hebben.'),
  'fr':('Les plateformes prennent une part de chaque réservation','Réserver en direct, tout aussi simplement','Un module de réservation sur votre site et votre Instagram, relié à la salle, pour que les habitués n’aient pas d’intermédiaire.')}),
],
'reformas':[
 (('asistentes','web','apps'),{
  'es':('Pierdo tardes en presupuestos que no salen','Filtrar antes de visitar','Metros, zona, plazo, presupuesto aproximado y fotos, recogidos por un asistente o un formulario. Visitas las obras que encajan.'),
  'en':('I lose afternoons on quotes that go nowhere','Filter before you visit','Square metres, area, timing, rough budget and photos, collected by an assistant or a form. You visit the jobs that fit.'),
  'de':('Ich verliere Nachmittage mit Angeboten ohne Auftrag','Filtern vor dem Termin','Fläche, Ort, Zeitplan, ungefähres Budget und Fotos, erfasst von einem Assistenten oder Formular. Sie besuchen nur passende Projekte.'),
  'nl':('Ik verlies middagen aan offertes die niets worden','Filteren vóór het bezoek','Vierkante meters, plaats, termijn, globaal budget en foto’s, verzameld door een assistent of formulier. Je bezoekt de klussen die passen.'),
  'fr':('Je perds des après-midi en devis sans suite','Filtrer avant de se déplacer','Surface, secteur, délai, budget approximatif et photos, recueillis par un assistant ou un formulaire. Vous visitez les chantiers qui conviennent.')}),
 (('seo','publicidad','web'),{
  'es':('Vivo del boca a boca y hay meses flojos','Que te encuentre quien no te conoce','Una página por tipo de obra y por zona, un perfil de Google con trabajos reales y campañas cuando la agenda lo pide.'),
  'en':('I live off word of mouth and some months are slow','Be found by people who don’t know you','A page for each type of job and each area, a Google profile with real work and campaigns when the diary needs them.'),
  'de':('Ich lebe von Empfehlungen und manche Monate sind ruhig','Gefunden werden von denen, die Sie nicht kennen','Eine Seite je Leistung und Ort, ein Google-Profil mit echten Arbeiten und Kampagnen, wenn der Kalender es braucht.'),
  'nl':('Ik leef van mond-tot-mond en sommige maanden zijn stil','Gevonden worden door wie je niet kent','Een pagina per type klus en per plaats, een Google-profiel met echt werk en campagnes als de agenda erom vraagt.'),
  'fr':('Je vis du bouche-à-oreille et certains mois sont creux','Être trouvé par ceux qui ne vous connaissent pas','Une page par type de travaux et par secteur, une fiche Google avec de vrais chantiers et des campagnes quand l’agenda le demande.')}),
 (('redes','video','web'),{
  'es':('Hago buenas obras y nadie las ve','Cada obra, una carta de presentación','Tú haces fotos del antes, el durante y el después con el móvil; nosotros las convertimos en ficha de proyecto, reel y publicación.'),
  'en':('I do good work and nobody sees it','Every job, a calling card','You take before, during and after photos on your phone; we turn them into a project page, a reel and a post.'),
  'de':('Ich leiste gute Arbeit und niemand sieht sie','Jedes Projekt eine Visitenkarte','Sie fotografieren vorher, währenddessen und nachher mit dem Handy; wir machen daraus Projektseite, Reel und Beitrag.'),
  'nl':('Ik lever goed werk en niemand ziet het','Elke klus een visitekaartje','Jij maakt foto’s van voor, tijdens en na met je telefoon; wij maken er een projectpagina, reel en post van.'),
  'fr':('Je fais du bon travail et personne ne le voit','Chaque chantier, une carte de visite','Vous photographiez l’avant, le pendant et l’après avec votre téléphone ; nous en faisons une fiche projet, un reel et une publication.')}),
 (('integraciones','apps','asistentes'),{
  'es':('El cliente pregunta cada dos días cómo va la obra','Un parte de obra que se entiende','Avisos por fases, con fotos y próximos pasos, enviados desde la herramienta que ya usas.'),
  'en':('Clients ask how it’s going every other day','A progress update anyone can follow','Updates by phase, with photos and next steps, sent from the tool you already use.'),
  'de':('Kunden fragen alle zwei Tage nach dem Stand','Ein Baubericht, den jeder versteht','Meldungen je Phase, mit Fotos und nächsten Schritten, verschickt aus dem Werkzeug, das Sie schon nutzen.'),
  'nl':('De klant vraagt om de dag hoe het gaat','Een voortgangsbericht dat iedereen snapt','Updates per fase, met foto’s en volgende stappen, verstuurd vanuit de tool die je al gebruikt.'),
  'fr':('Le client demande tous les deux jours où en est le chantier','Un point de chantier que l’on comprend','Des nouvelles par étape, avec photos et suite prévue, envoyées depuis l’outil que vous utilisez déjà.')}),
 (('web','redes','video'),{
  'es':('Al cliente extranjero le cuesta fiarse','Confianza en su idioma','El proceso, las garantías y el presupuesto explicados en inglés o en alemán, con fotos de tus obras.'),
  'en':('Foreign clients find it hard to trust','Trust, in their language','Your process, guarantees and quotes explained in English or German, with photos of your own work.'),
  'de':('Ausländischen Kunden fällt Vertrauen schwer','Vertrauen in ihrer Sprache','Ablauf, Garantien und Angebot auf Deutsch oder Englisch erklärt, mit Fotos Ihrer eigenen Projekte.'),
  'nl':('Buitenlandse klanten durven niet goed','Vertrouwen in hun taal','Je werkwijze, garanties en offerte uitgelegd in het Engels of Nederlands, met foto’s van je eigen werk.'),
  'fr':('Le client étranger a du mal à faire confiance','La confiance, dans sa langue','Votre méthode, vos garanties et votre devis expliqués en anglais ou en français, avec des photos de vos chantiers.')}),
],
'solar':[
 (('web','apps','publicidad'),{
  'es':('Muchos piden precio y pocos firman','Explicar el ahorro antes de la visita','Una calculadora orientativa en tu web que pregunta consumo y tejado y deja claro qué está incluido y qué no.'),
  'en':('Lots ask for a price, few sign','Explain the savings before the visit','An indicative calculator on your website that asks about usage and roof, and makes it clear what is and isn’t included.'),
  'de':('Viele fragen nach dem Preis, wenige unterschreiben','Die Ersparnis vor dem Termin erklären','Ein Orientierungsrechner auf Ihrer Website, der Verbrauch und Dach abfragt und klar zeigt, was enthalten ist und was nicht.'),
  'nl':('Velen vragen een prijs, weinigen tekenen','De besparing uitleggen vóór het bezoek','Een indicatieve calculator op je website die naar verbruik en dak vraagt en duidelijk maakt wat er wel en niet bij zit.'),
  'fr':('Beaucoup demandent un prix, peu signent','Expliquer les économies avant la visite','Un calculateur indicatif sur votre site, qui interroge la consommation et le toit et dit clairement ce qui est inclus ou non.')}),
 (('publicidad','web','integraciones'),{
  'es':('Los contactos que compro no son buenos','Tus propios contactos','Campañas por municipio y tipo de vivienda hacia una página tuya. Sabes cuánto cuesta cada visita técnica, no solo cada clic.'),
  'en':('The leads I buy are poor','Leads of your own','Campaigns by town and type of home leading to your own page. You know what each site visit costs, not just each click.'),
  'de':('Die gekauften Kontakte taugen nichts','Eigene Kontakte','Kampagnen je Ort und Haustyp auf Ihre eigene Seite. Sie wissen, was ein Vor-Ort-Termin kostet, nicht nur ein Klick.'),
  'nl':('De leads die ik koop zijn slecht','Je eigen leads','Campagnes per gemeente en type woning naar je eigen pagina. Je weet wat elk technisch bezoek kost, niet alleen elke klik.'),
  'fr':('Les contacts que j’achète ne valent rien','Vos propres contacts','Des campagnes par commune et par type de logement vers votre page. Vous savez combien coûte chaque visite technique, pas seulement chaque clic.')}),
 (('video','redes','web'),{
  'es':('La gente no entiende la parte técnica','Verlo es entenderlo','Vídeos cortos y piezas visuales que explican inversor, batería y compensación con palabras de la calle.'),
  'en':('People don’t follow the technical side','Seeing is understanding','Short videos and visuals that explain inverters, batteries and feed-in in everyday words.'),
  'de':('Die Technik versteht kaum jemand','Sehen heißt verstehen','Kurze Videos und Grafiken, die Wechselrichter, Speicher und Einspeisung in einfachen Worten erklären.'),
  'nl':('Mensen snappen het technische deel niet','Zien is begrijpen','Korte video’s en beelden die omvormer, batterij en teruglevering in gewone taal uitleggen.'),
  'fr':('Les gens ne comprennent pas la partie technique','Voir, c’est comprendre','De courtes vidéos et des visuels qui expliquent onduleur, batterie et revente avec des mots simples.')}),
 (('asistentes','voz','integraciones'),{
  'es':('Después de instalar, el teléfono no para','Una posventa ordenada','Un asistente resuelve dudas de la app, la factura o el mantenimiento y abre una incidencia cuando toca.'),
  'en':('After installation the phone never stops','After-sales under control','An assistant answers questions about the app, the bill or maintenance, and opens a ticket when needed.'),
  'de':('Nach der Montage klingelt ständig das Telefon','Ein geordneter Kundendienst','Ein Assistent beantwortet Fragen zu App, Rechnung oder Wartung und eröffnet bei Bedarf einen Vorgang.'),
  'nl':('Na de installatie staat de telefoon niet stil','Nazorg op orde','Een assistent beantwoordt vragen over de app, de factuur of het onderhoud en opent een melding als dat nodig is.'),
  'fr':('Après l’installation, le téléphone n’arrête pas','Un après-vente organisé','Un assistant répond sur l’appli, la facture ou l’entretien et ouvre un ticket quand il le faut.')}),
 (('integraciones','asistentes','formacion'),{
  'es':('Nadie hace seguimiento de los presupuestos','Que ningún presupuesto se enfríe','Recordatorios automáticos y avisos al comercial en el momento adecuado, desde tu CRM.'),
  'en':('Nobody follows up on the quotes','No quote left to go cold','Automatic reminders and a nudge to the salesperson at the right time, from your CRM.'),
  'de':('Niemand fasst bei Angeboten nach','Kein Angebot wird kalt','Automatische Erinnerungen und Hinweise an den Vertrieb im richtigen Moment, direkt aus Ihrem CRM.'),
  'nl':('Niemand volgt de offertes op','Geen offerte die koud wordt','Automatische herinneringen en een seintje aan de verkoper op het juiste moment, vanuit je CRM.'),
  'fr':('Personne ne relance les devis','Aucun devis ne refroidit','Des rappels automatiques et une alerte au commercial au bon moment, depuis votre CRM.')}),
],
'consul':[
 (('web','redes','seo'),{
  'es':('Todo me llega por recomendación','Que la recomendación encuentre algo a tu altura','Una web que confirma en un minuto lo que les han contado de ti: enfoque, método y cómo empezar.'),
  'en':('Everything comes to me by referral','Let the referral land well','A website that confirms in one minute what they were told about you: your approach, your method and how to start.'),
  'de':('Alles kommt über Empfehlungen','Damit die Empfehlung gut ankommt','Eine Website, die in einer Minute bestätigt, was man über Sie erzählt hat: Ansatz, Methode und wie es losgeht.'),
  'nl':('Alles komt via aanbeveling','Zodat de aanbeveling goed landt','Een website die in één minuut bevestigt wat ze over je hoorden: aanpak, methode en hoe te beginnen.'),
  'fr':('Tout m’arrive par recommandation','Que la recommandation trouve un écho','Un site qui confirme en une minute ce qu’on leur a dit de vous : approche, méthode et comment commencer.')}),
 (('redes','web','video'),{
  'es':('Me cuesta explicar lo que hago','Una frase que se recuerda','Trabajamos el mensaje antes que el diseño: a quién ayudas, con qué problema y qué cambia después.'),
  'en':('I struggle to explain what I do','One sentence people remember','We work on the message before the design: who you help, with what problem and what changes afterwards.'),
  'de':('Ich kann schwer erklären, was ich tue','Ein Satz, der hängen bleibt','Wir arbeiten an der Botschaft vor dem Design: wem Sie helfen, bei welchem Problem und was sich danach ändert.'),
  'nl':('Ik vind het lastig uit te leggen wat ik doe','Eén zin die blijft hangen','We werken aan de boodschap vóór het ontwerp: wie je helpt, met welk probleem en wat er daarna verandert.'),
  'fr':('J’ai du mal à expliquer ce que je fais','Une phrase dont on se souvient','Nous travaillons le message avant le design : qui vous aidez, sur quel problème et ce qui change ensuite.')}),
 (('integraciones','asistentes','web'),{
  'es':('Regalo horas en primeras llamadas','Llegar a la llamada con el contexto hecho','Un cuestionario breve, la agenda conectada y un resumen preparado antes de hablar.'),
  'en':('I give away hours in first calls','Start the call with the context done','A short questionnaire, a connected calendar and a summary ready before you speak.'),
  'de':('Ich verschenke Stunden in Erstgesprächen','Ins Gespräch mit fertigem Kontext','Ein kurzer Fragebogen, ein verbundener Kalender und eine Zusammenfassung, bevor Sie sprechen.'),
  'nl':('Ik geef uren weg in eerste gesprekken','Het gesprek in met de context klaar','Een korte vragenlijst, een gekoppelde agenda en een samenvatting voordat je praat.'),
  'fr':('J’offre des heures en premiers appels','Arriver à l’appel avec le contexte prêt','Un court questionnaire, un agenda relié et un résumé préparé avant de parler.')}),
 (('video','redes','formacion'),{
  'es':('No tengo tiempo de crear contenido','Tu criterio, sin vivir pegado a la cámara','Grabas tus ideas una vez; las convertimos en vídeos, artículos y publicaciones con tu voz y con tu revisión.'),
  'en':('I have no time to create content','Your thinking, without living on camera','You record your ideas once; we turn them into videos, articles and posts in your voice, with your sign-off.'),
  'de':('Mir fehlt die Zeit für Inhalte','Ihr Fachwissen, ohne Dauerdreh','Sie nehmen Ihre Ideen einmal auf; wir machen daraus Videos, Artikel und Beiträge in Ihrem Ton und mit Ihrer Freigabe.'),
  'nl':('Ik heb geen tijd om content te maken','Jouw visie, zonder steeds voor de camera','Je neemt je ideeën één keer op; wij maken er video’s, artikelen en posts van, in jouw stem en met jouw akkoord.'),
  'fr':('Je n’ai pas le temps de créer du contenu','Votre expertise, sans vivre face caméra','Vous enregistrez vos idées une fois ; nous en faisons vidéos, articles et publications, avec votre ton et votre validation.')}),
 (('apps','formacion','integraciones'),{
  'es':('Quiero usar la IA sin perder rigor','IA con tus reglas','Un asistente que trabaja con tus documentos y límites claros, y formación para que tu equipo sepa cuándo no usarla.'),
  'en':('I want to use AI without losing rigour','AI on your terms','An assistant that works with your documents and clear limits, plus training so your team knows when not to use it.'),
  'de':('Ich will KI nutzen, ohne an Sorgfalt zu verlieren','KI nach Ihren Regeln','Ein Assistent, der mit Ihren Dokumenten und klaren Grenzen arbeitet, und Schulung, damit Ihr Team weiß, wann er nicht passt.'),
  'nl':('Ik wil AI gebruiken zonder in te leveren op kwaliteit','AI volgens jouw regels','Een assistent die met je documenten en duidelijke grenzen werkt, plus training zodat je team weet wanneer je hem niet gebruikt.'),
  'fr':('Je veux utiliser l’IA sans perdre en rigueur','L’IA selon vos règles','Un assistant qui travaille avec vos documents et des limites claires, et une formation pour que votre équipe sache quand s’en passer.')}),
],
}
