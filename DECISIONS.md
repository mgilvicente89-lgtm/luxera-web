# DECISIONS · decisiones técnicas

Decisiones técnicas sobre la web y su mantenimiento. Cada una con fecha, contexto y motivo.
Las decisiones de marca, tono, diseño o contenido las toma María.

---

## 2026-12-29 · Copias de seguridad por partes

123. **La copia nueva no repite el historial entero:** trae solo lo posterior al 26-12-2026, y para abrirlo hace falta el de la copia de esa fecha. Por eso se conservan las dos. Los archivos de más de 7 MB van en trozos, con una nota al lado que
     explica cómo unirlos. Antes de darla por buena se baja otra vez la web, se monta con lo bajado y se compara archivo por archivo con la publicada.

## 2026-12-29 · Material del taller, fuera de la web

122. **Lo que solo necesita el taller vive en `_generador/material/`,** no en `assets/`. Así todo lo que hay en `assets/` lo usa alguna página, menos 46 imágenes de `assets/lx/` que usan los vídeos. Antes de borrar un archivo se comprueba por
     su ruta completa y en el navegador: hay nombres que se montan con trozos en el código (`assets/v3/esf`, `mun`, `uni`, `vid`, `assets/videos/subs`) y no se encuentran buscando el texto.

## 2026-12-28 · SEO local y limpieza de marca

111. **Una página por servicio y una por localidad, cada una con su búsqueda.** El servicio responde a «servicio + Marbella» y la localidad a «agencia de marketing + lugar». Se enlazan entre sí y no repiten títulos ni preguntas. Solo hay página
     de una localidad si se puede decir algo propio de ella.
112. **Los datos completos del negocio van solo donde se busca el negocio:** portada, Contacto, Sobre LuXera Digital, índice de zonas y localidades. Las demás páginas apuntan a la misma ficha por su identificador. Salen de `PERFILES` y `HORAS`, en
     `_generador/base.py`: si cambia el horario o un perfil, se cambia ahí y en la ficha de Google a la vez.
113. **Ni valoraciones ni número de reseñas en los datos estructurados.** Google no enseña estrellas por las reseñas que una empresa marca sobre sí misma en su propia web.
114. **«Presupuesto a medida, por escrito» sustituye a «precio cerrado».** Regla de María. Vale para la web, el asistente y los textos para otros sitios.
115. **Los subtítulos no se corrigen.** Dicen lo que dice la voz, aunque sea «LuXera». Para que diga «LuXera Digital» hay que grabar otra vez.
116. **El asistente se cambia en una rama de prueba.** Se pasan las pruebas, se une y se repiten en el que ven las visitas. Sus instrucciones no se guardan en este repositorio, que es público.
117. **Antes de publicar, `6b4401e` queda como punto de vuelta.** Nada del encargo es irreversible: los tres archivos borrados siguen en el historial.
118. **Una página por vídeo, no más datos en la galería.** Google pide que el vídeo sea lo principal de su página. La galería deja de declarar los 30 vídeos y solo enlaza a sus páginas; así cada vídeo tiene una sola dirección por idioma.
119. **Las direcciones de los vídeos están guardadas** (`u` en `_generador/contenido/videos.json`). Si cambia el título de un vídeo, su dirección no cambia y no se pierde lo que Google ya conozca.
120. **El vídeo se enlaza sin número de versión** en su página, en los datos y en el mapa del sitio: los tres deben decir exactamente la misma dirección.
121. **`js/paginas.js` lleva versión propia** (12.1) y las páginas de vídeo usan `js/video.js`, para no cambiar la versión de las demás páginas.

## 2026-12-27 · Vídeos con la identidad de ahora, retratos y fechas del mapa

102. **Los vídeos se rehacen con un motor propio, no con un editor.** `_generador/videos/`: `recetas.js` dice qué sale en cada vídeo y cuándo, `motor.html` lo dibuja con las letras y el logo de la web, y `pinta.js` graba fotograma
    a fotograma con Chromium y ffmpeg. Si cambia el logo o un color, se cambia en un sitio y se vuelven a sacar los 31. Parte siempre de los originales, que se leen de la versión `38de3ce` de Git: así no se comprime dos veces ni se
    pierde el material. Uso: `node _generador/videos/pinta.js <carpeta> v14 v15 miami` (`--portada` para la imagen de portada, `--ver 0,20,45` para ver fotogramas sueltos). No lanzar a la vez dos trabajos con el
    mismo vídeo y la misma carpeta de salida: comparten los fotogramas.
103. **Solo cambian los grafismos.** De la imagen de María se usa el vídeo original tal cual, recortado o tapado por tarjetas donde había letras antiguas. Ni retoque, ni ampliación con IA, ni cambio de voz. El audio se copia sin
    volver a comprimir.
104. **Los subtítulos van dentro del vídeo, con el tiempo de cada palabra medido en el audio.** Los de Miami no: esa página ya tiene pistas en cinco idiomas y saldrían dos veces. (Cambiada el mismo día por la 108: María los quiere en el idioma de la página.)
105. **Los retratos son fotogramas de sus propios vídeos, recortados y sin retocar.** Es la misma persona en cuatro escenas, que es justo lo que se vende, y ya eran públicos. Llevan el rótulo «Con IA» y al pie se dice de dónde
    salen. No hay retratos de clientes ni de personas inventadas. Para una cara no se usa ningún ampliador.
106. **La fecha de cada página en el mapa del sitio sale de lo que se lee en ella.** El generador resume título, descripción, texto y enlaces del contenido; si el resumen cambia, la fecha pasa a ser la del día (`HOY` en `base.py`), y
    si no, se queda la que tenía. Se guarda en `_generador/contenido/fechas.json`. Un cambio de estilos o de la cabecera no cuenta. El punto de partida se sacó del historial publicado. Los artículos del blog usan la misma fecha.

107. **La portada de un vídeo no lleva nada encima.** El rótulo de la web va debajo. La portada se dibuja en un momento en el que el original no tenía subtítulo (lista `PO` en `recetas.js`), porque se saca sin el subtítulo nuevo y, si no,
108. **Los subtítulos ya no van dentro del vídeo: los pone la página, en su idioma, y solo hay uno.** Sustituye a la 104. Un archivo por vídeo e idioma en `assets/videos/subs/`, que sale de `_generador/subtitulos.py` con los tiempos de la voz (`_generador/contenido/voz.json`).
109. **La página dibuja el subtítulo encima del vídeo y la pista del navegador queda oculta.** Así se controla la letra, el sitio y que no quede debajo de los mandos. A pantalla completa se enciende la pista del navegador, porque ahí la página no puede dibujar. Nunca están las dos a la vez.
110. **Los vídeos de la web se dibujan con `pinta.js --sin`** (sin subtítulo dentro y con una base oscura donde estaba el antiguo). Los de redes sociales sí lo llevan dentro, porque allí no hay página que lo ponga.
    asomaría el antiguo.

## 2026-12-27 · Fotografía con IA

98. **La fotografía con IA va dentro del servicio de vídeo y avatares, no en una página nueva.** Es la misma forma de trabajar (material real del cliente, IA y revisión de una persona), la dirección que Google ya conoce no se
    toca y no hay dos páginas compitiendo por la misma búsqueda. Si algún día hay trabajos de clientes que enseñar, puede tener la suya.
99. **El antes y después sale de un vídeo propio, no de una imagen nueva.** Son dos fotogramas del vídeo 06, ampliados aquí con un modelo libre, sin servicios de pago, y alineados para que el frasco coincida a los dos lados de
    la línea. Si se cambian, las dos fotos tienen que medir lo mismo y tener el producto en el mismo sitio. Solo valen demostraciones propias o trabajos con permiso, y siempre dicho al pie.
100. **El comparador se arrastra desde cualquier punto y no secuestra el scroll.** Con el dedo solo responde cuando el gesto va de lado (5 puntos); hacia arriba o hacia abajo se mueve la página. Debajo hay un control
    deslizante de verdad para el teclado y los lectores de pantalla. Las imágenes llevan `pointer-events:none`: sin eso, el navegador intenta arrastrarlas como archivos y el ratón se queda parado. La primera vez que se ve, la línea
    baja sola hasta la mitad para enseñar que se mueve; con «menos movimiento» está quieta. Los rótulos van arriba: abajo, el botón flotante podía tapar «Con IA». La clase de la foto normal es `cmp-a`; `an` es de la página del diagnóstico y las dos chocaban.
101. **En las palabras del orientador, un punto al final quiere decir «solo la frase entera».** «van mij.» no salta con «van mijn», ni «una foto.» con «una fotógrafa». Las frases sin punto siguen valiendo como principio de palabra.

## 2026-12-26 · Copias de seguridad

96. **Una copia está terminada cuando se ha descargado y recuperado, no cuando se ha subido.** Se guarda por piezas de menos de 7 MB, el máximo que admite la subida: zip independientes para la web, y el historial
    como un solo archivo de Git (`git bundle create … --all`) cortado en trozos numerados, con una lista de huellas sha256 de todo. Después se baja cada archivo, se compara su huella, se monta la web y se clona el
    historial. No se copian conversaciones de visitantes, contraseñas ni direcciones firmadas.
97. **El generador necesita Python 3.12 o posterior, `beautifulsoup4` y `lxml`.** Con Python 3.11 falla. Se comprobó en entornos limpios al probar la copia: con 3.12 y 3.13 salen las 540 páginas idénticas.
    `Pillow` solo hace falta para `compartir.py` y `mundo/estaciones.py`.

## 2026-12-26 · Cambios en el asistente de prueba

90. **El asistente se cambia en una copia, se prueba ahí y después pasa a la web.** En ElevenLabs se abre una rama sin tráfico, se hacen los cambios, se pasan las pruebas de conversación y se leen todas
    las respuestas; el aprobado automático no basta. Antes de unirla a Main se compara la configuración entera, para que solo cambie lo aprobado. Sus instrucciones no se copian en este repositorio, que es público.
91. **El asistente de prueba no pide datos personales: da el WhatsApp y el correo.** Nadie recibe un aviso de lo que se escribe en el chat, así que un contacto que se deja ahí se pierde. Si algún día hace
    falta que los recoja, antes tiene que haber un aviso que funcione, un plazo de conservación y el visto bueno de María. Y nunca dice que el chat no guarda lo que se escribe, porque sí lo guarda.
92. **Las conversaciones del asistente se conservan 90 días.** Da tiempo a leerlas y no se guardan datos más de lo necesario. En ElevenLabs hacen falta tres cosas a la vez: los días, borrar el texto y borrar
    el audio; solo con los días, el texto podría quedarse. Ese ajuste no se guarda en una rama: hay que ponerlo en Main. Si se cambia el plazo, se cambia también en `legal_txt.py` (apartados 2 y 5 y los cuatro
    resúmenes), y se comprueba en la ficha de una conversación que la fecha de borrado es la que dice la web.
93. **El saludo del asistente está en ElevenLabs y la página solo dice el idioma.** Hay un saludo por idioma en la configuración del asistente, y la página le pasa el suyo (`override-language`, con el de `<html lang>`).
Desde fuera se puede cambiar el idioma y nada más. El de base es el español: si algo falla, saluda en español. Los avisos pequeños de la ventana los da ElevenLabs en español; en los otros cuatro idiomas los pone la
página (`WT2` y `WX2` en `_generador/media.py`). Al publicar va antes ElevenLabs y después la web; para volver atrás, al revés: si la página pide un idioma que el asistente no permite, el chat no arranca. No se ha
subido `V`: quien tenga guardado el programa anterior ve el saludo en español diez minutos como mucho, y así no cambian las otras 536 páginas.
94. **Lo que el asistente contesta con botones se prueba con conversaciones de verdad.** Las pruebas automáticas de ElevenLabs no enseñan los botones, así que no avisan si falta la frase. Para probar una copia sin
ponerla en marcha se pide a ElevenLabs una dirección firmada de esa rama y se abre en la ventana oficial, desde la página de la web, solo en el navegador de pruebas. Esa dirección es una credencial: no se guarda ni se
copia aquí. Como no hay un ajuste que obligue a escribir la frase, la regla va en las instrucciones generales y en el paso de la conversación donde salen los botones.
95. **El asistente dice de LuXera lo mismo que la web publicada, y nada más.** Para la zona, los proyectos y el contacto manda la web. Si cambian esas páginas, o la dirección de las cinco páginas de proyectos, hay
que cambiar también sus instrucciones. No nombra a ningún cliente: para eso está la página de proyectos, donde cada trabajo ya está revisado.

## 2026-12-25 · Trabajos de la portada

85. **El alto de los móviles sale del alto de la ventana** (`--al` en `.tjs`), para que el título, los móviles y los nombres quepan en una pantalla. Los pies tienen
    que caber en un renglón: si se cambia un texto de `pj` en `portada_txt.py`, que no pase de unas 28 letras.
86. **Los vídeos de la fila no se piden hasta que se ve el 40 % del móvil,** y se paran al salir. Hay un botón para todos, no uno por móvil: así no tapa lo que se
    enseña y cumple con poder parar lo que se mueve solo. Con «menos movimiento» o ahorro de datos no arrancan.
87. **Cada animación de `css/lx.css` lleva un nombre distinto.** Había tres llamadas `flota` y el navegador solo hace caso a la última: en pantallas anchas cambiaba
    las otras dos.
88. **Las grabaciones de una web o de una app se miran cuadro a cuadro antes de publicarlas.** No pueden enseñar cifras, nombres ni avisos internos. De la web de un cliente
    solo se describe lo que se ve funcionando en directo, sin datos que cambien, como el número de productos.
89. **El fundido entre páginas se activa en la cabecera de cada página y usa una animación propia.** Si la regla `@view-transition` llega con la hoja de estilos, el
    navegador puede decidir antes de leerla y no hacer el fundido. Y la animación que trae el navegador suma la luz de las dos páginas; como va dentro de su propia
    animación, `mix-blend-mode` no la quita. Por eso la página anterior se queda quieta y la nueva aparece encima (`pag-entra`).

## 2026-12-25 · Colores del asistente de prueba

84. **Los colores del chat se ponen en `css/lx.css`**, sobre la etiqueta `elevenlabs-convai`, y no en el agente. Así van con la web, se prueban antes de
    publicar y se deshacen con ella. Son las variables `--el-…` del programa de ElevenLabs: si cambian de nombre, el chat vuelve a blanco y negro, pero
    sigue funcionando.

## 2026-12-25 · Fondo: nitidez en equipos modestos

80. **Juntar cuadros en vez de dibujar más grande** (`junta` en `js/mundo.js`). Un equipo modesto dibuja la escena a la mitad de ancho y de
    alto. Cada cuadro se dibuja movido una fracción de punto y se suma a los anteriores en una imagen del tamaño del lienzo, que además
    sigue el vaivén de la cámara. Cuesta poco y recupera buena parte del detalle; subir la resolución costaría cuatro veces más.
81. **Cada cosa dice cuánto se mueve sola.** Va en el canal alfa de la escena: 0 quieta, 0,6 hilos de luz, 0,7 agua, 1 seda, chispas y motas. Lo
    que se mueve no se junta, o dejaría un rastro. La seda se probó a juntar y dejaba fantasmas: se descartó. Quien añada algo que se mueva tiene que marcarlo.
82. **El agua se dibuja como un plano de pantalla con profundidad exacta,** no como un suelo de 1.600 unidades. Con el suelo faltaba
    precisión y a ratos tapaba el pie de los cristales.
83. **La foto de la mujer no puede enseñar sus bordes.** Va pegada al borde de arriba del lienzo: mientras se la ve, el ratón baja la cámara
    pero no la sube (`mira`). A la izquierda, el pelo se deshace solo cuando su borde entra en pantalla (`z` en su sombreador).

## 2026-12-24 · Fondo nuevo: un mundo en 3D dibujado en directo

Sustituye a las decisiones de la película (48 a 66). Los fotogramas de `assets/v3/cine/` ya no los usa ninguna página.

67. **Sin fotogramas.** Cada fotograma obliga a bajar, abrir y pasar una imagen a la tarjeta gráfica mientras se baja, y entre
    uno y otro siempre hay un salto que disimular. Ahora el fondo es una escena en 3D (WebGL2, sin librerías) que se dibuja en
    cada cuadro en el punto exacto del recorrido. No hay nada que cambiar. La nitidez depende del equipo (ver 72 y 80).
68. **Un solo recorrido.** `k` va de 0 a 141: la mujer, la esfera con el cerebro, el mar, los cristales, el globo, las dunas, La Concha y la
    X. Un hilo de luz lo une todo. Cada página recorre un tramo (`data-r="desde,hasta"`); `data-m` es el del móvil cuando el texto
    taparía lo que en el ordenador se ve al lado (Contacto). Ninguna página con esfera grande empieza por la mujer.
69. **`js/mundo.js` es la fuente.** No sale de ningún compilador: se edita tal cual. `js/universo.js` lo maneja (scroll, cámara,
    calidad) y no sabe dibujar. Los colores ya llevan el tono de la web: no hay que volver a aclararlos.
70. **Tres maneras de verse** (`LXU.modo`): `completa`, el mundo en directo; `fotos`, 24 paradas del mismo mundo con acercamiento y
    fundido, para navegadores sin tarjeta gráfica; `fija`, una sola imagen, con «reducir movimiento», ahorro de datos o sin JavaScript.
71. **Las paradas salen del propio mundo.** `node _generador/mundo/estaciones.js` las dibuja y `estaciones.py` las guarda. Si cambia
    `js/mundo.js`, hay que volver a sacarlas. La lista `PARADAS` de `_generador/base.py` y `EST` de `js/universo.js` tienen que ser iguales.
72. **La calidad se mide antes de enseñarla (`calibra`).** Dibuja sin enseñarlas las escenas más pesadas del tramo, mide lo que tardan y
    elige entre seis niveles (`NIV`: resolución, reflejos y puntos de luz). Si ni el más bajo llega, se queda en `fotos`. Después, `ritmo` vigila: si la página va lenta baja
    hasta la mitad del coste; si no mejora, lo devuelve y tarda cada vez más en volver a probar.
73. **La rueda del ratón.** Cada muesca mueve la página a saltos de 100 puntos, y un fondo en 3D los enseña todos. Se suaviza con un
    muelle propio, solo con muescas de verdad (múltiplos de 120); el panel táctil, el teclado, la barra y los Mac siguen con lo suyo.
    La cámara lleva además su propia inercia, con un tope para no separarse del texto.
74. **El texto manda.** El mundo se aclara detrás de cada renglón (una máscara de 48 × 48 calculada con la posición real de las letras) y
    no detrás de todo. El texto pide un fondo con luminancia de al menos 0,231.
75. **La cabecera es opaca en todos los tamaños.** Desenfocar un fondo que cambia en cada cuadro cuesta más que dibujarlo.
76. **Medir la rueda y el paso de la página con la escala real de la pantalla** (`--force-device-scale-factor`). La que imita
    Playwright redondea el scroll a puntos enteros y enseña tirones que no existen.
77. **Un solo reloj (`LXturno`).** En cada cuadro van siempre en este orden: la página, las esferas y el fondo. Con un reloj por
    archivo, el reflejo del fondo iba un cuadro por detrás de cada esfera. Quien añada algo que se mueva con el scroll tiene que pedir turno ahí.
78. **La foto de entrada del móvil, en dos tamaños** (800 y 1080 de ancho). Es lo más grande que carga la portada: con la pequeña,
    en pantallas corrientes, aparece unas tres décimas antes en la prueba con mala cobertura. Las demás páginas empiezan por fotos más ligeras.
79. **En el móvil, las esferas caben entre el título y la ficha** (`encaja` en `js/orbita.js`). Se mide la ficha más alta de todas y, si la
    pantalla es baja, la órbita encoge. En pantallas de menos de 700, 600 y 520 puntos se quitan, por ese orden, el rótulo, la descripción y el subtítulo.

## 2026-12-23 · Película de fondo: fluidez

56. **Dos juegos de imágenes.** En marcha, `q` (640 × 1000, móvil) y `r` (1600 × 900, resto); al parar entra la grande (`p`, `o`
    o `g`) con un fundido de medio segundo. Pasar una grande a la tarjeta gráfica bloqueaba la página entre 20 y 45 ms en la prueba.
57. **Las imágenes se preparan en obreros** (Web Workers, dos o tres): bajar, abrir y pasar a puntos. A la tarjeta gráfica se
    le entregan puntos sueltos (`Uint8Array`), ocho veces más barato que entregar la imagen. Si el navegador falsea la lectura del
    lienzo (protección contra el rastreo), se detecta con un color de prueba y se sigue sin mapa de movimiento. Sin
    obreros, todo se hace en la página.
58. **Mapa de movimiento empaquetado:** movimiento en x, en y, y dos profundidades en los cuatro canales de una sola textura.
    Una lectura por punto en vez de cuatro.
59. **Regulador (`ritmo`).** En marcha empieza con la ampliación normal. Con tres tramos buenos entra poco a poco la fina, que es lo primero que
    se quita. Con dos tramos malos seguidos baja la resolución por la escalera `ESC` (1, 0,78, 0,61 y 0,47; la primera vez dos
    escalones, porque la pantalla redondea los tiempos y con uno puede no notarse). Si no mejora un 12 %, la devuelve, lo prueba
    otra vez más tarde y ya no insiste (ahorro de batería: 30 por segundo pase lo que pase). Con diez buenos, sube un escalón. En un equipo justo, la
    película, ya parada y nítida, descansa. No guarda nada en el navegador: la
    página de cookies enumera todo lo que se guarda.
60. **Orden de descarga según la red.** Se mide cada cuánto llega un archivo y cuánto tarda; con mala cobertura pide uno de cada
    cuatro u ocho, y por delante del punto en el que se va.
61. **Encima de la película, nada que obligue a recalcular.** En móvil y tableta, sin `backdrop-filter`. Las órbitas solo escriben
    `transform` y `opacity`; el orden y los rótulos, cuando cambian. Las animaciones continuas llevan la clase `pz` fuera de
    pantalla. La foto inicial se quita con `tapada` en `<html>`. Antes de poner una clase en `<html>`, buscar que no exista en
    `css/lx.css`: `lis` ya era la de las listas y llenó el pie de marcas.
62. **Cómo se mide.** Trabajo del hilo principal por cuadro con el procesador frenado cuatro veces, y consumo del proceso gráfico para
    comparar versiones. Los tiempos absolutos de aquí no valen: la gráfica la imita el procesador.
63. **La versión sencilla no es el recambio de un móvil lento.** Dibujar sin tarjeta gráfica le cuesta más. Solo se usa si no hay WebGL2 o si con la
    resolución más baja sigue atascado dos veces. Dibuja a 1,2 puntos por píxel en marcha y a 2 al parar, y pide y abre por delante las
    imágenes que faltan, igual que la completa.
64. **Pérdida de la tarjeta gráfica (`pierde`).** Con `webglcontextlost` se para el dibujo y se ve la foto. Con `webglcontextrestored` se monta
    otra vez la película; si en algo más de un segundo no llega, se prueba con un lienzo nuevo. A la cuarta pérdida casi seguida (menos de un
    minuto entre una y otra), versión sencilla. Desde la segunda guarda menos imágenes en la tarjeta gráfica, por si es falta de memoria.
65. **Dos resoluciones en el móvil (`densidad`, `descansa`).** En marcha, 2 puntos por píxel (máximo 1,6 millones); parada y con la imagen
    grande lista, hasta 3 (máximo 3,4 millones) y siempre con ampliación fina. Dejar 2 también al parar perdía el 42 % del detalle más fino en
    una pantalla triple. Cambiar de tamaño el lienzo cuesta unos 10 ms en un móvil lento: por eso se baja con `touchstart` y no con
    el primer `scroll`. Se comprueba con la misma escena parada en las dos versiones y todos los puntos de la pantalla.
66. **`IntersectionObserver` sin `rootBounds`.** Si la web se abre dentro de otra página, ese dato llega vacío y el programa se para. Para
    saber si el cierre ha pasado de media pantalla basta con `isIntersecting` y la posición del elemento.

## 2026-12-23 · Película de fondo: nitidez y movimiento

Sustituye a las decisiones 6 y 8. Las 7, 9, 31, 32 y 42 siguen igual.

48. **Se usan los 283 fotogramas y se enseña uno solo cada vez.** Antes se usaba uno de cada dos y entre ellos se
    mezclaban dos imágenes: a mitad de camino quedaba cerca de un tercio del detalle. Ahora cada fotograma se desplaza según el
    movimiento medido hasta el siguiente y el cambio es corto. Al parar, la película termina siempre en un fotograma entero.
49. **Tamaños.** `p` para el móvil (1152 × 1800, un recorte del 36 % del ancho), `o` para el resto (2560 × 1440) y
    `g` en 4K, solo en pantallas muy grandes y con el scroll parado. `p` se usa si la pantalla es más estrecha que
    7:10 y mide hasta 700 px de ancho; las tabletas usan `o`. Las dos cifras están en `base.py`, `css/lx.css` y
    `js/universo.js`: hay que cambiarlas en los tres. `o` y `p` se guardan en AVIF con calidad 46 (los fotogramas
    impares, 41) y `g` con calidad 44.
50. **El recorte del móvil sigue a la escena.** La tabla `FOCO` es la misma en `js/universo.js`, en `base.py` y en
    los fotogramas `p`. Si se cambia, hay que volver a generar los `p`.
51. **Dónde va la escena.** En el móvil ocupa el 76 % del alto y debajo está su reflejo: así se amplía un 27 % menos y
    se ve completa. En el resto empieza debajo de la barra de arriba, que antes tapaba parte de la imagen. Las
    cifras están en `ALTO`, `BARRA` y `SUBE` (`js/universo.js`) y en `.cine picture` y `.cine img` (`css/lx.css`).
    Lo que queda fuera del cuadro se rellena con la propia imagen reflejada y desenfocada.
52. **Pasos por una esfera de cristal.** El vídeo original fundía dos escenas en dos sitios (fotogramas 181 a 185 y
    229 a 235). Esos fotogramas ya no se usan: se abre una esfera y se entra por ella en la escena siguiente (`PASO`).
53. **La resolución solo baja si sirve de algo.** Un navegador con ahorro de batería dibuja a 30 por segundo aunque al
    equipo le sobre fuerza. Antes se tomaba por lentitud y la película perdía dos tercios de sus puntos. Ahora se
    prueba a bajarla una vez y, si no mejora, se devuelve.
54. **Detrás de las letras cambia la luz, no la nitidez.** El velo claro cubría la película entera de niebla. Ahora
    `js/universo.js` busca, renglón a renglón, dónde hay letras puestas sobre la película (`escritos()` y `letras()`).
    Ahí sube el tono de fondo y suaviza el contraste detrás de la letra pequeña; el dibujo y las líneas de luz siguen
    nítidos. La versión sencilla hace lo mismo con su lienzo. El velo de CSS se queda solo para la versión fija, algo
    más fuerte en ordenador. En `/analizar/` y en las pruebas se vuelve a mirar cada vez que cambia la pregunta.
55. **El arranque no para la página.** La tarjeta gráfica prepara los programas por su cuenta y se mira cada poco si ya
    están (`prepara()` y `monta()`). Mientras tanto se ve la primera imagen y van bajando los fotogramas. La versión
    sencilla solo vuelve a pintar si ha cambiado algo.

## 2026-12-23 · Titulares con dos tamaños y tono intermedio

39. **El corte de cada titular lo decide el generador.** `dos()`, en `_generador/base.py`, separa la parte grande de
    la pequeña por la puntuación y por el sentido. Donde no acierta, manda `_generador/contenido/titulares.json`:
    `"grande|pequeño"`, `""` para dejarlo entero en grande y `null` para dejarlo entero en mediano. El texto no se toca.
40. **La letra crece hasta donde cabe.** El tamaño sale de tres topes: el de la escala, el ancho del bloque partido
    por la palabra más larga (`--k`) y las líneas que se admiten (`--n`). Así ninguna palabra se parte.
41. **El tono se mide, no se elige a ojo.** Luminosidad media de la película: web anterior, 51 a 56; publicada, 76 a
    83; propuesta, 61 a 68. Está en `--dia`, `--ve` y los paneles `.s` de `css/lx.css`.
42. **`css/lx.css` y `js/universo.js` llevan la misma luz.** Si cambia `--dia` o el velo de `.cine::after`, hay que
    cambiar la matriz de `dia()`, la cadena `DIA` y el velo de `js/universo.js`. Si no, la película cambia de color
    al pasar de un modo a otro.
43. **Mapa de zonas.** `mapa.py` calcula lo que ocupa cada etiqueta. En el móvil centra la zona de la página y quita
    las vecinas que no caben enteras.
44. **El hueco grande del blog cambia solo.** Los artículos que faltan por salir van en `<template data-gr="fecha">`:
    el navegador no los pinta ni descarga sus imágenes. `js/paginas.js` pone el más reciente al llegar su fecha y
    devuelve el anterior a la lista, donde espera escondido con `data-pub="9"`. Funciona aunque el navegador tenga
    guardada la versión anterior de la página o del archivo, así que no hace falta subir `V`.
45. **Lo que aparece con JavaScript reserva su sitio.** `.acc>[data-an][hidden]` no se ve ni se puede pulsar, pero
    ocupa lo mismo. Así el texto no se mueve cuando el botón queda listo.
46. **Cada página legal lleva su fecha.** `FECHA`, en `_generador/textos/legal_txt.py`, tiene una por página: se cambia
    solo la de la que cambie.
47. **Los huecos legales usan una clase propia, `lg-fal`.** Antes usaban `ph`, que es la de las cabeceras de página, y
    heredaban su velo. Las clases nuevas de una plantilla llevan su prefijo para no chocar con las generales.

## 2026-12-23 · Imágenes para compartir

37. **Todo dentro del cuadrado central.** WhatsApp recorta la imagen de 1200 × 630 y enseña solo de x = 285 a 915.
    El dibujo ocupa como mucho 510 px de ancho y va centrado, y los fondos no tienen figuras partidas por ese borde.
    Lo hace `_generador/compartir.js`.
38. **Al cambiar las imágenes se sube `VOG`** en `_generador/base.py`. Añade `?v=…` a su dirección, para que las redes
    no enseñen la que tenían guardada. La luz de estas imágenes es la misma que `--dia`: si cambia, se rehacen.

## 2026-12-23 · Publicación

34. **Cómo se publica.** La rama de trabajo `claude/cool-edison-pecuj3` guarda la web, el generador y estos
    documentos. A `main` llega una copia sin `_generador/`, sin `.gitignore` y sin los `.md`, como un commit nuevo
    encima del anterior. Nunca se reescribe `main`.
    - Copia aparte: `git worktree add --detach <carpeta> origin/main`.
    - Dentro: `git read-tree -u --reset <commit aprobado>`, `git rm -r -f .gitignore *.md _generador`, commit y
      `git push origin HEAD:main`.
    - GitHub Pages tarda alrededor de un minuto. Después se compara cada página en directo con la copia.
35. **Para volver atrás** se publica encima el contenido de `2efaeec`, la web anterior. No hace falta borrar nada.
36. **Los cambios de contenido se hacen en la rama de trabajo**, con el generador, y se publican con el sí de María.
    En `main` no se edita a mano.

## 2026-12-23 · Colores claros

30. **Dos juegos de color en el mismo CSS.** De día, fondo claro y texto espresso: es el valor general. De noche,
    fondo espresso y texto marfil: solo en la cabecera, el cierre de cada página, el pie y dentro de los vídeos.
    Las piezas usan variables (`--fo`, `--tx`, `--vb`…), así que cambiar un tono se hace en un sitio.
31. **La luz se aplica al mostrar la película, no a los fotogramas.** Menos saturación, giro de tono hacia el
    rosado y una niebla clara. Es el mismo cálculo en los tres modos. Si María quiere otro tono, se cambia
    `--dia` en `css/lx.css` y su equivalente en `js/universo.js`, sin volver a crear 568 imágenes.
32. **«Anochece» con el scroll.** Al llegar al cierre, el programa de la película pasa de la luz de día a la de
    noche, y ahí se dibujan las estrellas y la X.
33. **Guiones en palabras largas.** En alemán y neerlandés, una lista de unas 70 palabras indica por dónde partirlas
    (`LARGAS` en `_generador/base.py`). Solo se parten si no caben en su línea.

## 2026-12-22 · Web nueva

### Cómo está hecha

1. **Sigue siendo una web estática**, sin servidor ni base de datos. Es rápida, gratuita de alojar y no hay nada
   que actualizar por seguridad.
2. **Las páginas las escribe un programa**, `_generador/`, en Python y sin conexión. Los textos están en
   `_generador/textos/`. Un cambio de menú o de pie se hace una vez y llega a las 540 páginas.
   - Todo: `python3 _generador/construir.py` (un segundo).
   - Una página: `python3 _generador/construir.py /contacto/`. Un grupo: `python3 _generador/construir.py '/blog/*'`.
   - Imágenes para compartir: `node _generador/compartir.js <carpeta>` y `python3 _generador/compartir.py <carpeta>`.
   - **No se editan los `.html` a mano**: la siguiente vez que se genere, el cambio se pierde.
3. **Un solo CSS** (`css/lx.css`) y JS pequeños por función en `js/`. Sin librerías externas.
4. **Alojamiento confirmado: GitHub Pages, rama `main`.** El 22-12-2026 los 553 archivos publicados eran
   idénticos a los de `main`.
5. **Al publicar suben solo los archivos de la web.** Todo lo que está en `main` se puede abrir en
   `luxera-digital.es`, así que `_generador/`, los `.md` y `.gitignore` se quedan en la rama de trabajo.

### La película del scroll

6. **142 fotogramas**, uno de cada dos de los 283 originales. El movimiento intermedio se calcula en la tarjeta
   gráfica con un mapa de movimiento. Resultado: más fluido y con menos peso. Los originales siguen en `assets/cine/`.
7. **4K, no 8K.** Los originales miden 1600 × 900. Se han ampliado a 3840 × 2160 con programas libres en local.
   En 8K pesarían el triple y ninguna pantalla habitual mostraría la diferencia.
8. **El 4K se carga solo cuando el scroll se detiene.** En movimiento se usa la versión de 1600 px. En móvil hay
   versiones verticales propias.
9. **Tres modos** (`window.LXU.modo`): `completa` (WebGL2, con profundidad y estrellas), `sencilla` (sin tarjeta
   gráfica) y `fija` (reducir movimiento, ahorro de datos o conexión 2G).
10. **Sin JavaScript** la web muestra todo el contenido sobre una imagen fija.
11. **Esferas** hechas en 3D con Blender, sin IA ni servicios de pago.

### Tipografía y lectura

12. **Syne e Inter, como estaban.** El CSS antiguo declaraba otras cinco familias; ya no se descargan.
13. **Los titulares en ruso usan Inter**, porque Syne no tiene alfabeto cirílico.
14. **Contraste medido sobre la película**, no sobre un color de fondo: detrás de cada texto hay un velo
    del color del fondo, calculado para el peor fotograma de su tramo.
15. **Palabras largas** (alemán y neerlandés): el generador ajusta el tamaño del titular para que quepan en móvil.
    En francés añade los espacios fijos antes de «: ; ? !».

### Datos y privacidad

16. **Nada sale de la web sin el gesto de la persona.** Con `enviarACRM: false` los formularios abren WhatsApp o el
    correo con el mensaje escrito. Con `true` van a HubSpot; antes hay que nombrarlo en la política de privacidad.
17. **Medición solo con permiso** (GA4, Clarity y píxel de Meta). El permiso se guarda en el navegador
    (`luxera-consent`), caduca a los 24 meses y se puede retirar: se borran las cookies de medición.
18. **ElevenLabs solo en la página de prueba del asistente** y tras pulsar el botón, con aviso previo.
19. **El orientador no es una IA**: elige entre respuestas preparadas dentro del navegador. No envía ni guarda nada.
20. **Eventos que se miden**: `click_whatsapp`, `click_phone`, `click_email`, `generate_lead`, `sign_up`,
    `cta_diagnostico`, `cta_reserva`, `diagnostico_inicio`, `diagnostico_paso`, `diagnostico_fin`, `selector`,
    `orientador`, `guia_descarga`, `herramienta_uso`, `demo_asistente`, `video_visto` y otros menores.
    En Meta: Lead, Contact y Subscribe.

### SEO

21. **No se promete posición.** Se trabaja lo que depende de la web: contenido propio, velocidad, enlaces internos,
    datos estructurados reales e idiomas bien enlazados.
22. **Sin estrellas propias en los datos estructurados** y con las preguntas frecuentes pensadas para personas:
    Google ya no muestra ni unas ni otras como resultado enriquecido.
23. **Fuera del mapa del sitio y con `noindex`**: páginas legales mientras sean borrador, 404 y cuatro servicios
    que no están entre los doce. Conservan su dirección para no romper enlaces.
24. **Artículos programados**: aparecen en las listas al llegar su fecha, sin publicar de nuevo. Quien tenga la
    dirección puede abrirlos antes.
25. **`sitemap.xml`, `robots.txt`, `llms.txt` y las imágenes para compartir** los escribe el generador.

### Página privada de María

26. **Vista previa, cambios, decisiones y panel** en una página privada de Claude, visible solo para su cuenta.
    Sus respuestas se guardan ahí, no en la web ni en este repositorio.
27. **El panel no lee Analytics ni HubSpot.** Las cifras las escribe María: conectarlos exigiría claves privadas
    que no pueden estar en una web pública.

## 2026-12-15 · Mantenimiento

28. **El repositorio es público.** Estos documentos no contienen nombres del equipo, datos personales ni
    valoraciones sobre personas.
29. **Método de revisión mensual:**
    - Enlaces y recursos: cada ruta interna existe en disco.
    - SEO: título, descripción, `lang`, canónica, `alt`, un solo `<h1>`, `hreflang` recíproco, JSON-LD válido.
    - Idiomas: que no se mezclen en título, H1, descripción ni `og:title`.
    - Navegador (Chromium): consola, respuestas 4xx, imágenes rotas y scroll horizontal, en móvil y escritorio.
    - Accesibilidad con axe y velocidad con Lighthouse en las plantillas principales.
    - Seguridad: claves, tokens, contraseñas, correos y teléfonos en el código y en el historial.
