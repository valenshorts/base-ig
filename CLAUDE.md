# BASE · Instagram automático (notas para Claude)

## Estado y traspaso (24/12/2026, revisión con Opus 5.6). Leer esto primero
- **El contenido sale solo, sin Claude:** `generar` arma los próximos 3 días, `voz` le pone la voz de Valentín al reel y
  `publicar` sube cada pieza a su hora (la dispara cron-job.org). El 21/12 salieron las 7 piezas en horario.
- **Reel de las 20:30 = SERIE 3D con personajes (desde el 22/12, Valentín: «todos los días de esta manera»).** Todo en `videos/serie/README.md`. **Hay capítulos hasta el 14/01/2027.**
  Desde el 24/12 el cierre dura 2,5 s y engancha con el principio (OK de Valentín), y cada capítulo se renderiza en su propia máquina.
  Lo primero de cada chat de BASE: mirar cuántos capítulos quedan en `videos/serie/calendario.json` y escribir la tanda que sigue si quedan menos de 3.
  Si se terminan, la serie se repite sola cada 17 días: el reel animado viejo no vuelve (solo sale si falla el render).
- **Los dos posteos y las historias comunes = FEED 3D (activo desde el 24/12, OK de Valentín: «dale, hacé todo»).** Todo en `kit/estudio/README.md`.
  Los 34 temas educativos, los productos, combos, comparaciones, mayoristas y confianza tienen escena propia. Un tema nuevo necesita la suya (si no, sale la plantilla vieja).
  Historias de 11:00 y 21:30: hasta el 31/12 van los duelos y capturas de la serie; desde el 01/01 se alternan con la pregunta del día y el cierre en 3D (eran 11 piezas y se repetían cada 5 días).
  Reglas que cambió en el manual: fondos enteros en lima y en hueso, sin emojis en las placas, margen de 72 px. Las plantillas viejas (`auto/piezas.py`) quedan solo de respaldo.
- `docs/tarea_diaria.md` es SOLO respaldo manual. El sorteo de creatinas (14 al 28/11) ya terminó: ignorar esa sección.
- **Banco de temas:** `auto/banco.py` tiene 34. Con 31 o más no se repite ninguno antes de un mes: si se sacan temas, no bajar de ahí.
- **Al sumar un tema:** dato con fuente oficial verificada, nada de 📅 ni 📆 (se ven como «July 17»), y mirar el post Y el reel
  (`python videos/hacer_reel.py guion.json --preview carpeta`): `revisar.py` mide los posts pero no ve textos pisados en el reel.
  La base del número (`num[2]`) entra en 2 líneas cortas; la unidad ya se achica sola para entrar en una.
- **PENDIENTE (Valentín, 22/12): hacerse un TikTok de BASE Suplementos** y subir ahí la serie 3D. Recordárselo hasta que esté.
- Las dos rutinas viejas de Claude (16:31 y 21:13) las apagó Valentín el 22/12. Las reemplaza `generar`.
- Ventas, clientes y CRM: planilla «📊 BASE Suplementos - Gestión» (Google Sheets). Precios: `kit/README.md`.

Reglas, marca y estilo: skill `base-suplementos` y `README.md`. Reels: `videos/` (motor `hacer_reel.py`).

## Herramientas nuevas (15/12, Valentín las sumó a su Claude)
Skills `earshot`, `gsap` y `hyperframes` (si no aparecen en la lista de skills del chat, están en
github.com/Leonxlnx/earshot, greensock/gsap-skills y heygen-com/hyperframes).
- **earshot** (sonido): los reels ya usan efectos reales de Mixkit (`videos/sfx/`, `videos/audio.py`). Usar earshot
  para escuchar y medir el audio del reel antes de publicar (sync con los cortes al beat, volumen, clics) y para
  fabricar el efecto que falte (`earshot make "…"`). Instalar: `pip install --break-system-packages
  "earshot @ git+https://github.com/Leonxlnx/earshot"`. Openverse (efectos con licencia libre) anda en GitHub Actions;
  en la nube de Claude suele estar bloqueado. Nada de canciones con derechos.
- **gsap / hyperframes**: disponibles para animaciones nuevas en reels (texto que entra letra por letra, rebotes).
  No cambiar el motor de reels ni el estilo aprobado («dopamínico») sin el OK de Valentín.
- **rea-video** (skill): desarma un reel de referencia toma por toma (qué es filmado/IA/código, textos, sonido, ritmo)
  y arma el plan para replicarlo. Usarla cuando Valentín pase un reel de otra marca para copiar la técnica.

## Cómo trabajar con Valentín (24/12, sus palabras)
«Si son cosas obvias que van a mejorar las cosas, vos no me tenés que preguntar, las tenés que hacer siempre solo.» Las mejoras claras de diseño, sonido, ritmo o
código se hacen y después se cuentan. Se sigue preguntando antes de: gastar plata o créditos, mandar mensajes a alguien, cambiar precios o condiciones y tocar cuentas o claves.

## Bot de respuestas de Instagram (24/12)
- **Los textos están en `auto/respuestas.py`** (precios tomados de `auto/catalogo.py`). Si cambia un precio: correr ese script y
  volver a pegar en Business Suite los textos que cambiaron.
- **Qué hay cargado en Meta Business Suite** (Bandeja de entrada → Automatizaciones, cuenta de BASE): saludo al primer mensaje,
  4 preguntas frecuentes en Instagram y 7 respuestas por palabra clave. Se cargó todo APAGADO: se prende con el OK de Valentín.
- **Cómo entrar:** el navegador de la app de Claude ya tiene la sesión de Instagram de BASE. En business.facebook.com se entra con
  «Continuar con Instagram». En el Chrome personal de Valentín no hay ninguna sesión de BASE.
- **Mañas del editor de Meta:** guardar con un canal tildado PRENDE la automatización aunque diga «Off»; para cargar sin prender, dejar
  los dos canales sin tildar. El texto hay que escribirlo con el teclado (completar el campo de una no lo registra). En las palabras
  clave, esperar 2 segundos antes de cada Enter. La lista se actualiza recargando la página.
- **El agente con IA de Meta no está habilitado para BASE:** pide un mínimo de conversaciones por mes y el enlace oficial manda a la
  lista de espera. Volver a probar cuando haya más mensajes.
- **Lo que sigue, si hace falta:** un bot propio en `web/netlify/functions` con la API oficial de mensajes, que sepa a qué historia
  responde la persona y sume precios del catálogo.
- Este repo es público: nunca guardar acá mensajes ni datos de clientes.
