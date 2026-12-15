# DECISIONS · decisiones técnicas

Decisiones técnicas sobre la web y su mantenimiento. Cada una con fecha, contexto y motivo.
Las decisiones de marca, tono, diseño o contenido no van aquí: las toma María.

---

## Lo que ya estaba en el proyecto (encontrado el 2026-12-15, no decidido hoy)

- **Web estática** (HTML, CSS y JS sin framework ni paso de compilación). Dominio en `CNAME`
  y `.nojekyll`, lo que indica GitHub Pages. La política de privacidad dice «alojamiento:
  Hetzner». **[POR CONFIRMAR]** dónde está alojada realmente la web.
- **Idiomas**: español en la raíz; `/en/`, `/de/`, `/fr/` y `/nl/` con 106 páginas cada uno;
  `/ru/` con una sola página (la portada).
- **Ajustes editables en `config.js`** (no minificado). Solo contiene identificadores públicos:
  GA4, píxel de Meta, Microsoft Clarity, portal y formulario de HubSpot y agente de ElevenLabs.
  No contiene claves privadas, y así debe seguir.
- **Analítica y marketing** (GA4, Clarity, píxel de Meta) se cargan solo si la persona acepta
  las cookies (`consent-lite.js` y `script.js`).
- **Formularios** (contacto, diagnóstico, guía gratis, newsletter) envían los datos a HubSpot
  si `hubspotPortalId` y `hubspotFormGuid` están rellenos en `config.js`, y hoy lo están.
  El formulario de contacto, además, abre WhatsApp si `formEndpoint` está vacío.
- **`script.js` está minificado** (447 KB). Para cambiar textos que genera ese archivo,
  hay que editar con cuidado o pedir el código fuente original. **[POR CONFIRMAR]** si existe.

## 2026-12-15 · Revisión de mantenimiento

1. **No se modifica la web en esta revisión.** Todos los problemas encontrados tocan textos
   publicados, datos legales, clientes o la configuración del CRM, y las reglas del
   mantenimiento exigen la confirmación de María. Se documentan en `PENDIENTES.md`.
2. **No se desactiva el envío a HubSpot sin confirmación.** La regla es que ningún dato vaya a
   un CRM hasta que María lo confirme, pero la integración ya está activa en producción.
   Desactivarla por cuenta propia podría dejar de registrar contactos reales. Se pide la
   confirmación explícita (ver `PENDIENTES.md`).
3. **El repositorio es público** y la carpeta raíz se publica tal cual (`.nojekyll`).
   Si estos `.md` llegan a la rama publicada, cualquiera podrá leerlos en
   `luxera-digital.es/PENDIENTES.md`. Por eso no contienen nombres del equipo, datos personales
   ni valoraciones sobre personas. Recomendación: guardarlos en un repositorio privado o
   hacer el repositorio privado. **[POR CONFIRMAR]**.
4. **Método de revisión** (para repetirla igual cada mes):
   - Enlaces y recursos: script que recorre todas las páginas, respeta `<base href="/">`
     y comprueba que cada ruta interna existe en disco.
   - SEO: `<title>`, meta descripción, `lang`, canónica, `alt` en imágenes y número de `<h1>`.
   - Mezcla de idiomas: título, H1, descripción y `og:title` de las traducciones.
   - Navegador: Chromium con Playwright en iPhone 13 y en escritorio 1366 px, sirviendo la web
     en local. Se comprueban errores de consola, respuestas 4xx, imágenes rotas y scroll horizontal.
   - Seguridad: búsqueda de claves, tokens, contraseñas, emails y teléfonos en el código y en
     todo el historial de git.
