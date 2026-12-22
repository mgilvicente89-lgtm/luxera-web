/* LuXera Digital — ajustes editables. Este archivo NO está minificado: edítalo y súbelo solo.
   Aquí nunca se ponen claves privadas (API keys). Los IDs de medición son públicos. */
window.LUXERA_CONFIG = {
  // Función del analizador (p. ej. "/audit-api/audit"). Vacío = modo demo con datos de ejemplo, claramente señalado.
  auditEndpoint: "",
  // Endpoint que recibe el formulario de contacto (Formspree o propio). Vacío = el resumen se abre en WhatsApp.
  formEndpoint: "",
  /* ---- MEDICIÓN (todo se carga SOLO si la persona acepta cookies) ----
     Usa GA4 directo (ga4) O Google Tag Manager (gtm), no los dos a la vez. */
  ga4: "G-TCGWCRH262",
  gtm: "",
  adsId: "",
  adsLeadLabel: "",
  metaPixel: "1635506351087665",   // Píxel de Meta de LuXera Digital
  clarity: "zjt2xekpbk",           // Microsoft Clarity
  /* ---- HUBSPOT: los formularios crean o actualizan el contacto (no son datos secretos) ---- */
  // ¿Enviar los formularios a HubSpot? false = nada sale de la web: el mensaje lo envía la propia persona por WhatsApp o email.
  // Ponlo en true solo cuando María lo confirme y la política de privacidad nombre a HubSpot.
  enviarACRM: false,
  hubspotPortalId: "248137470",
  hubspotFormGuid: "7d948155-d5c6-4344-815e-cc0ddee276ca",
  // Analizador: clave gratuita de Google PageSpeed (opcional)
  pagespeedKey: "",
  // Reservas: enlace de HubSpot Meetings (Ventas > Reuniones > enlace de programación). Vacío = el bloque de reservas no se muestra.
  meetingsUrl: "",
  // Asistente de IA de demostración (ElevenLabs)
  elevenAgentId: "agent_4801m8gdbx0tfm6s8n4c71sp592n"
};
