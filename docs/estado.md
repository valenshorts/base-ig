# BASE: estado y cómo funciona cada pieza (movido desde CLAUDE.md el 29/12/2026, sin cambios)

## Estado y traspaso (24/12/2026, revisión con Opus 5.6). Leer esto primero
- **El contenido sale solo, sin Claude:** `generar` arma los próximos 3 días, `voz` le pone la voz de Valentín al reel y
  `publicar` sube cada pieza a su hora (la dispara cron-job.org). El 21/12 salieron las 7 piezas en horario.
- **Reel de las 20:30 = SERIE 3D con personajes (desde el 22/12, Valentín: «todos los días de esta manera»).** Todo en `videos/serie/README.md`. **Hay capítulos hasta el 28/01/2027.**
  Desde el 24/12 el cierre dura 2,5 s y engancha con el principio (OK de Valentín), y cada capítulo se renderiza en su propia máquina.
  Lo primero de cada chat de BASE: mirar cuántos capítulos quedan en `videos/serie/calendario.json` y escribir la tanda que sigue si quedan menos de 3.
  Si se terminan, la serie se repite sola cada 17 días: el reel animado viejo no vuelve (solo sale si falla el render).
- **Video de las 13:00 = EL DATO A ESCALA (desde el 25/12, OK de Valentín: «arrancá por el segundo video»).** Todo en `videos/corto/README.md`. Un dato del banco en unos
  11 segundos, con objetos 3D que caen, se cuentan y se pesan, y su voz. Hay uno para cada tema: la vuelta dura 33 días y después se repite sola, sin gastar voz.
  Reemplaza al carrusel, que se sigue armando de respaldo por si un día falta el video. El tema de cada día lo manda `videos/corto/calendario.json`.
- **TODOS los videos salen con miniatura propia (Valentín, 25/12).** El de las 13:00 trae la suya (`post1_1.jpg`) y el de las 20:30 usa `reel_tapa.jpg`, que se hace con `videos/serie/tapa.py`.
  Van a Instagram solas (`portada` en `plan.json`). **TikTok:** Valentín sube siempre desde la compu; darle el video CON su tapa para «Editar portada» → «Subir portada». Un formato nuevo de video no se publica sin su tapa.
- **El posteo de las 19:30 y las historias comunes = FEED 3D (activo desde el 24/12, OK de Valentín: «dale, hacé todo»).** Todo en `kit/estudio/README.md`.
  «Cómo comprar, envíos y marcas» (CONFIANZA) va los jueves a las 19:30.
  Los 34 temas educativos, los productos, combos, comparaciones, mayoristas y confianza tienen escena propia. Un tema nuevo necesita la suya (si no, sale la plantilla vieja).
  Historias de 11:00 y 21:30: hasta el 31/12 van los duelos y capturas de la serie; desde el 01/01 se alternan con la pregunta del día y el cierre en 3D (eran 11 piezas y se repetían cada 5 días).
  Reglas que cambió en el manual: fondos enteros en lima y en hueso, sin emojis en las placas, margen de 72 px. Las plantillas viejas (`auto/piezas.py`) quedan solo de respaldo.
- **Facebook (Valentín, 26/12: «todas las cosas que se suben a Instagram, a Facebook también»).** `scripts/facebook.py` corre en `publicar` después de Instagram y sube lo mismo a la página de BASE
  (posteos, videos con su tapa e historias); el estado queda en `estado_fb.json`. **ANDANDO desde el 29/12 a las 00:34** (secreto `FB_TOKEN` cargado por Valentín, sin vencimiento; probado con el reel y una historia). Probar la conexión de las dos redes sin publicar: `publicar` con `verificar=true` y `dry_run=false`. Si «link en la bio» aparece en el texto, en Facebook sale la dirección de la web.
- `docs/tarea_diaria.md` es SOLO respaldo manual. El sorteo de creatinas (14 al 28/11) ya terminó: ignorar esa sección.
- **Banco de temas:** `auto/banco.py` tiene 34. Con 31 o más no se repite ninguno antes de un mes: si se sacan temas, no bajar de ahí. Un tema nuevo necesita también su video (`videos/corto`).
- **Al sumar un tema:** dato con fuente oficial verificada, nada de 📅 ni 📆 (se ven como «July 17»), y mirar el post Y el reel
  (`python videos/hacer_reel.py guion.json --preview carpeta`): `revisar.py` mide los posts pero no ve textos pisados en el reel.
  La base del número (`num[2]`) entra en 2 líneas cortas; la unidad ya se achica sola para entrar en una.
- **TikTok de BASE: creado el 26/12, tiktok.com/@base.suplementos** (sesión en el Chrome del perfil de BASE; con foto y descripción). Todavía sin videos.
  La cuenta quedó con región Panamá, donde se registró. TikTok solo deja pasarla a Argentina después de usarla ahí al menos 60 días (Ajustes → Región de la cuenta).
  Valentín vuelve a Argentina cerca del 2/1/2027. Propuesta (a confirmar con él): no subir nada a esta y crear una nueva allá; antes, cambiarle el usuario a esta para liberar @base.suplementos.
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

