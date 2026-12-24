# BASE · Instagram automático (notas para Claude)

## Estado y traspaso (22/12/2026, revisión con Opus 5.6). Leer esto primero
- **El contenido sale solo, sin Claude:** `generar` arma los próximos 3 días, `voz` le pone la voz de Valentín al reel y
  `publicar` sube cada pieza a su hora (la dispara cron-job.org). El 21/12 salieron las 7 piezas en horario.
- **Reel de las 20:30 = SERIE 3D con personajes (desde el 22/12, Valentín: «todos los días de esta manera»).** Todo en `videos/serie/README.md`.
  Lo primero de cada chat de BASE: mirar cuántos capítulos quedan en `videos/serie/calendario.json` y escribir la tanda que sigue si quedan menos de 3.
- **Posteos de 13:00 y 19:30 e historias de 15:00 y 18:00 = FEED 3D (rama `feed-3d`, 23/12).** Todo en `kit/estudio/README.md`. Valentín pidió «cosas mucho mejores» porque los
  carruseles seguían con las plantillas de emojis del 2/12. Cambia tres reglas del manual (fondos lima y hueso enteros, sin emojis, escenas en Blender): va a `main` SOLO con su OK. Para prenderlo:
  unir la rama, `python auto/rehacer_feed.py` (rehace los días ya armados) y subir. Faltan escenas de unos 30 temas educativos; hasta que estén, esos días sale la plantilla vieja.
- `docs/tarea_diaria.md` es SOLO respaldo manual. El sorteo de creatinas (14 al 28/11) ya terminó: ignorar esa sección.
- **Banco de temas:** `auto/banco.py` tiene 32 (el 22/12 se sumaron 8: quedaban 3 sin usar y desde el 29/12 se repetían antes de
  los 30 días). Con 32 no se repite ninguno antes de un mes. Si se sacan temas, no bajar de 31.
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

## PRIMERO EN EL PRÓXIMO CHAT (pedido de Valentín, 15/12)
Antes de hacer nada, decirle qué se puede mejorar en el PRÓXIMO reel con earshot, gsap, hyperframes y rea-video:
propuestas concretas para el reel que sigue, no genéricas. Cuando las haya visto, borrar esta sección.
