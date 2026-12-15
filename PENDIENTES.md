# PENDIENTES · luxera-digital.es

Estado: **Hecho** · **Bloqueado** (falta un dato o una decisión de María) · **[POR CONFIRMAR]**.
Última revisión: 2026-12-15. Próxima: antes del 2027-01-15, o con el próximo cambio de la web.

---

## Prioridad alta (legal y honestidad)

| # | Pendiente | Dónde | Estado |
|---|---|---|---|
| 1 | Las páginas legales están publicadas como **borrador**, con corchetes sin rellenar: titular o razón social, NIF, dirección postal, registro mercantil, juzgados competentes, proveedor de correo, otros encargados del tratamiento y plazo de conservación. | `aviso-legal/`, `privacidad/`, `cookies/` | Bloqueado: faltan los datos del titular y una revisión jurídica |
| 2 | La **política de cookies dice que no hay analítica ni marketing activos**, pero `config.js` activa GA4, el píxel de Meta y Microsoft Clarity (tras el consentimiento). Hay que describirlos en la política. | `cookies/`, `config.js` | [POR CONFIRMAR] qué herramientas se mantienen |
| 3 | Los formularios **envían datos a HubSpot (CRM)**. HubSpot no aparece en la política de privacidad. Según las reglas del mantenimiento, ningún dato debe ir a un CRM sin la confirmación de María. | `config.js`, `newsletter.js`, `guide.js`, `script.js`, `privacidad/` | [POR CONFIRMAR] mantener HubSpot y añadirlo a la política, o vaciar los IDs |
| 4 | La política de privacidad dice que el alojamiento es Hetzner; el repositorio indica GitHub Pages. | `privacidad/` | [POR CONFIRMAR] |
| 5 | **Reseñas de la portada** (7 con nombre y apellidos, en los 5 idiomas): confirmar que son reseñas reales de Google, de clientes reales, y que ninguna la firma una persona del equipo ni de su entorno cercano. Detalle en el informe de la revisión. **15-12-2026:** María confirma que la autora de la reseña «IA en la empresa» es clienta, pero también tiene una relación con LuXera que Google y la normativa de consumo consideran conflicto de interés (detalle en el informe de la sesión). **Riesgo:** mostrarla sin indicar esa relación puede considerarse reseña engañosa. Opciones: retirarla de la web, o mantenerla indicando la relación. **Hecho 15-12-2026:** retirada también «Marketing digital» (relación familiar), en los 5 idiomas; sigue en Google. Quedan 5 reseñas en la web, pendientes de confirmar que son de clientes sin relación con LuXera. **Hecho 15-12-2026:** retirada de la web en los 5 idiomas (ver CHANGELOG). Sigue en Google: solo su autora puede quitarla. | `index.html` y portadas `en/de/fr/nl` | 2 retiradas (web) · siguen en Google · 5 restantes [POR CONFIRMAR] |
| 6 | **Proyectos con nombre de cliente** (Pulso Arguto, Sol y Solar, Retiro 404, Eventos 404): confirmar permiso del cliente para publicarlos y la cifra «Más de 100 publicaciones». | `proyectos/` y equivalentes en 4 idiomas; portada | [POR CONFIRMAR] |
| 7 | **Formación en Miami** (certificado de participación, One Day Marketing, 18-11-2026, fotos y vídeo): confirmar que se puede publicar tal cual y que aparecer en las fotos está autorizado por las personas que salen. | `sobre-nosotros/` y equivalentes | [POR CONFIRMAR] |

## Mensaje y servicios

| # | Pendiente | Estado |
|---|---|---|
| 8 | El claim **«Donde las marcas se vuelven excepcionales» no aparece en ninguna página**. Lo más parecido: «marcas que entienden el valor de ser excepcionales» (Sobre nosotros). Decidir dónde va y su traducción a los 4 idiomas. | [POR CONFIRMAR] (cambio de marca) |
| 9 | Los servicios de la web van **más allá de la lista confirmada** (marketing digital, contenido para redes, vídeo con IA, branding, webs y ChatGPT Ads). También se ofrecen: asistentes de IA para WhatsApp, asistente de voz, apps y desarrollo a medida, tiendas online, formación en IA, auditoría y mantenimiento, CRM, reputación digital, optimización de conversión, conserjería IA para hospitality, SEO local, Google, Meta y Microsoft Ads. No se ha quitado nada. | [POR CONFIRMAR] qué servicios se mantienen |
| 10 | **ChatGPT Ads**: el texto ofrece estrategia, audiencias, campañas, creatividades, configuración y optimización «cuando exista acceso autorizado», y afirma que llegó a España a finales de agosto de 2026 (estado verificado el 20-10-2026). Confirmar que refleja lo que se ofrece de verdad y si LuXera tiene acceso. | [POR CONFIRMAR] |
| 11 | La marca se escribe «LuXera Digital» en la web; en el encargo, «LUXERA DIGITAL». | [POR CONFIRMAR] grafía oficial |

## Redes y perfiles

| # | Pendiente | Estado |
|---|---|---|
| 12 | Instagram: los 522 enlaces apuntan a `instagram.com/luxera.digital.marketing`. No hay ningún enlace a @luxeraatelier. | Hecho (correcto) |
| 13 | **No hay ningún enlace al perfil de Sortlist.** Falta la URL del perfil y decidir dónde va (pie de página, Sobre nosotros). | Bloqueado: falta la URL |
| 14 | Facebook enlaza a `facebook.com/1381480851716640`. Confirmar que es la página de LuXera Digital. | [POR CONFIRMAR] |
| 15 | Metricool: solo aparece como herramienta en el listado de tecnología. Dónde se publican sus contenidos y si la web debe enlazar algún recurso nuevo. | [POR CONFIRMAR] |

## Idiomas y SEO

| # | Pendiente | Estado |
|---|---|---|
| 16 | **Textos en español dentro de la versión neerlandesa**: `nl/sectoren/wellness-spas-retreats/` (título, H1, descripción y og:title), `nl/diensten/website-audit-onderhoud/` (título, H1 y og:title), `nl/tools/projectplanner/` y `nl/tools/verloren-klanten-calculator/` (título y og:title). | Pendiente de aprobar la traducción al neerlandés |
| 17 | `/ru/` tiene solo la portada, con el menú en inglés, y está en el sitemap y en hreflang. Decidir si se completa, se deja así o se retira. | [POR CONFIRMAR] |
| 18 | Las páginas legales solo existen en español; las versiones en otros idiomas enlazan a ellas. | [POR CONFIRMAR] si hace falta traducirlas |
| 19 | 284 títulos de más de 65 caracteres y 82 meta descripciones fuera de 70–170 caracteres (Google los recorta en los resultados). No es un error, es una mejora. | Opcional |
| 20 | Efecto de vista previa al pasar el ratón (`.fx-peek`): en `/privacidad/` (escritorio) provoca 28 px de scroll horizontal. Es solo estético. | Opcional (cambio de diseño, necesita visto bueno) |

## Configuración heredada del encargo

| # | Pendiente | Estado |
|---|---|---|
| 21 | Paleta, tipografías y estructura de la web: no están documentadas como decisión de marca. En el código: Playfair Display y Montserrat (servidas desde el propio sitio) y tonos marrón/marfil. | [POR CONFIRMAR] |
| 22 | El repositorio es público y la raíz se publica tal cual: estos `.md` serían visibles en la web si llegan a la rama publicada. | [POR CONFIRMAR] (ver DECISIONS.md) |

## Comprobado y correcto el 2026-12-15

- Enlaces internos y recursos: 0 rotos en 535 páginas (HTML, CSS, JS, sitemap, llms.txt).
- Imágenes: todas tienen texto alternativo.
- Todas las páginas tienen `<title>`, meta descripción, canónica, `viewport` y `lang` correcto.
- Navegador (18 páginas clave, móvil y escritorio): 0 errores de consola, 0 respuestas 4xx,
  sin scroll horizontal en móvil.
- Seguridad: sin claves, tokens ni contraseñas en el código ni en el historial de git. Solo
  aparecen el email y el teléfono corporativos.
- Formularios con datos personales (contacto, diagnóstico, guía, newsletter): tienen casilla
  obligatoria de privacidad con enlace a la política. Los de las herramientas no piden datos personales.
- Textos de garantías: prudentes («no garantizamos resultados», «sin titulación oficial»).
- Datos estadísticos citados (padrón de Marbella, INE) llevan su fuente.
