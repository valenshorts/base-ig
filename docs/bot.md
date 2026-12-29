# BASE: bot de Instagram y asesor con IA (movido desde CLAUDE.md el 29/12/2026, sin cambios)

## Bot de respuestas de Instagram (24/12)
Hay DOS cosas distintas. Hoy contesta la 1; la 2 está conectada desde el 25/12, en modo prueba.

**1. Respuestas automáticas de Meta (PRENDIDAS desde el 24/12 con el OK de Valentín).** Saludo al primer mensaje, 4 preguntas frecuentes y
7 respuestas por palabra clave (9 automatizaciones en Business Suite → Bandeja de entrada → Automatizaciones, cuenta de BASE).
- Los textos salen de `auto/respuestas.py` (precios de `auto/catalogo.py`). Si cambia un precio: correr ese script y volver a pegar los que cambiaron.
- **Cómo entrar:** el navegador de la app de Claude ya tiene la sesión de Instagram de BASE; en business.facebook.com se entra con
  «Continuar con Instagram». En el Chrome personal de Valentín no hay ninguna sesión de BASE.
- **Mañas del editor:** guardar con un canal tildado PRENDE la automatización aunque diga «Off»; prenderla desde la lista NO le pone el canal (hay que
  entrar y tildar Instagram). El texto se escribe con el teclado (completar el campo de una no lo registra). En las palabras clave, esperar 2 segundos
  antes de cada Enter. La lista se actualiza recargando la página.
- El agente con IA de Meta no está habilitado para BASE (pide un mínimo de conversaciones por mes).

**2. Asesor con IA propio** (Valentín, 24/12: «que esté hecho con IA, que responda específicamente a las cosas que le pregunta la gente»). Vive en
`web/netlify/bot/` y se cuenta entero en `web/README.md`. Sabe precios, combos y envíos del catálogo, qué se publicó cada día (si preguntan «¿cuánto
valen los 4?» de una historia, mira cuál era), arma el link del pedido y le pasa a Valentín lo que no sabe.
- **Probarlo sin Instagram:** basesuplementos.netlify.app/asesor?prueba · tests: `node --test web/tests/*.test.mjs` (25).
- **Prender o apagar:** `auto/asesor.json` (`apagado`, `prueba` = le contesta solo a `probar_con`, `activo`). Se lee de `main` al momento, sin publicar la
  tienda. Pasarlo a `activo` necesita el OK de Valentín, y ese mismo día se apagan las 9 automatizaciones de Meta para que no contesten las dos.
- **Conexión con Instagram:** basesuplementos.netlify.app/conectar. `GET /api/ig/conectar` dice si está conectado.
  App de Meta «BASE publicador», panel developers.facebook.com, con el perfil de Facebook «Base Suplementos». Ya está cargado: configuración de inicio
  «BASE asesor de mensajes» (solo Instagram; perfil, mensajes y comentarios), dirección de vuelta, avisos de mensajes nuevos, privacidad y categoría.
  El 24/12 a las 23:24, con el OK de Valentín en el chat, se aceptaron los permisos y la app quedó PUBLICADA. Los comentarios que preguntan algo se contestan por privado (`auto/asesor.json`: comentarios `activo`).
  **CONECTADO el 25/12 a las 14:43** (`GET /api/ig/conectar` dice `conectado: true`). Valentín pegó la clave y Claude aceptó los permisos desde el navegador de la nube.
  Si hay que repetirlo: `/api/ig/entrar?solo`, y si la ventana de Meta sale oscura, agregarle `&display=popup` a la dirección. En la compu de Valentín Meta
  mostró «Feature Unavailable»; en la nube, con el Facebook «Base Suplementos», anda.
  **En prueba con @valentinwohl: anda por Instagram desde el 26/12** (es «Evaluador de Instagram» de la app, invitado y aceptado). Recibe dos respuestas porque también contestan
  las automáticas de Meta; a los clientes les llega solo la de Meta. **Los chats de clientes no los ve:** Meta exige acceso avanzado (revisión de la app + verificar el negocio).
  Cuántos chats deja leer se actualiza cada hora en `GET /api/ig/conectar` (`chequeo`).
- **Cómo habla:** `web/netlify/bot/instrucciones.md`. Se lee de `main` cada 5 minutos: cambiarlo NO publica la tienda ni gasta créditos. Después de tocarlo, probar la charla
  en `/asesor?prueba`. Un cambio en los `.mjs` sí publica (15 créditos).
- La clave secreta de la app no se copia ni se escribe en ningún lado.

**Publicar la tienda (`web/`) cuesta unos 15 créditos de Netlify de los 300 por mes, y si se acaban la tienda se pausa.** Juntar los cambios de `web/` en una
sola subida. Los cambios fuera de `web/` no publican nada (lo decide `web/tools/hace_falta_publicar.sh`). El 24/12 se usaron unos 100.

Este repo es público: nunca guardar acá mensajes ni datos de clientes.
