# BASE · Instagram automático (notas para Claude)

> **Traspaso de Claude Duet (26/12/2026): leer `docs/TRASPASO_DUET.md` antes de seguir. Cuando sus pendientes estén cerrados, borrar esta línea y el archivo.**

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

## Cómo trabajar con Valentín (24/12, sus palabras)
«Si son cosas obvias que van a mejorar las cosas, vos no me tenés que preguntar, las tenés que hacer siempre solo.» Las mejoras claras de diseño, sonido, ritmo o
código se hacen y después se cuentan. Se sigue preguntando antes de: gastar plata o créditos, mandar mensajes a alguien, cambiar precios o condiciones y tocar cuentas o claves.

## PENDIENTE para el próximo chat (26/12)
1. **EN PAUSA (26/12): la verificación del negocio no se puede hacer por ahora. No volver a pedírsela ni insistir; retomar solo si Valentín lo pide.** **HECHO el 26/12 con su OK («vamos con la opción 1»):**
   el saludo, 3 de las 4 preguntas frecuentes (en Instagram) y 6 de las 7 palabras clave llevan el link basesuplementos.netlify.app/asesor (Mayorista no). Tope de esa página: 150 respuestas por día y 60 créditos por mes; después, textos fijos.
   Para editar esos textos en Meta: escribir sobre el renglón que cambia (completarlo de una sí se registra) y mirar el contador antes de «Guardar cambios».
   **26/12, 16:06: Valentín quiere que conteste DENTRO de Instagram y con un plan gratis.** Averiguado: ningún plan gratis de ManyChat ni SendPulse deja conectar un bot propio
   (en ManyChat hace falta Pro, US$39 por mes; en SendPulse el elemento «API Request» pide plan pago, desde US$12 por mes, con prueba de 7 días). InstantDM: los webhooks también son pagos.
   Sus planes gratis solo dan respuestas fijas, que BASE ya tiene con Meta: no crear cuentas ahí para eso. Si elige pagar SendPulse, conectar su «API Request» a `/api/asesor`. Nada creado ni contratado.
   Lo que quedó armado del pedido de revisión a Meta (BORRADOR, SIN ENVIAR): App «BASE publicador» (1443130477981895), navegador de la nube con el Facebook «Base Suplementos».
   Borrador: developers.facebook.com/apps/1443130477981895/app-review/submissions/?submission_id=1488910603403882 (permisos `instagram_manage_messages`, `instagram_manage_comments`, `instagram_basic`).
   Textos, respuestas, instrucciones para el revisor y guion del video: https://claude.ai/artifact/GdBuLwdqerVMNSHL9WHvJf. Una vez enviado no se puede editar ni cancelar.
   Por qué hace falta aunque el panel diga que se puede omitir: en la bandeja hay 6 chats y la API muestra 1 (el del evaluador); antes de cargarlo mostraba 0.
   Orden: (a) Valentín verifica el negocio (Centro de seguridad de Business Suite; papel a nombre del titular, dato sensible: lo carga él); (b) graba el video; (c) con su OK, aplicar
   `docs/meta/mensajes-borrados.patch` (`git apply`; borra lo guardado de un mensaje anulado y lo cuenta en la privacidad; 36 pruebas bien; publica la tienda, 15 créditos);
   (d) ícono `docs/meta/icono-app-1024.png` y plataforma «Sitio web» en Información básica (avisarle antes: ahí se puede ver la clave secreta); (e) pegar los textos;
   (f) con su OK, `instagram: activo` antes de enviar, o el revisor no recibe respuesta del asesor; (g) mostrarle todo y enviar solo con su OK final.
2. Cuando `chequeo.chats` de `/api/ig/conectar` pase de 1: probar, pedirle el OK, poner `instagram: activo` en `auto/asesor.json` y apagar ese mismo día las 9 automatizaciones de Meta.
3. Corregir lo que Valentín marque de sus pruebas del bot (`web/netlify/bot/instrucciones.md`, gratis).
   **26/12, 15:40:** sin tope de respuestas por chat ni por día (Valentín: «que no tenga un tope»); queda solo el tope mensual de créditos (120), para que no se pause la tienda. Audio e historias
   corregidos y probados en `/api/asesor` (`prueba` + `audio`, `foto` o `pieza`). **Confirmado por Valentín por Instagram el 26/12.** En `/api/asesor/resumen`, los `ig_audio_*` y `ig_historia_*` dicen qué pasó con cada uno.
4. **Los 23 videos de las 13:00 del 4 al 26/1 están REVISADOS (26/12), cuadro por cuadro y sin sonido.** Correcciones pasadas a main el 26/12 con el OK de Valentín («sí, está bien, dale»).
   Se rehicieron escenas de sueño, anabólico, fibra y pescado, rótulos de atún y whey, tapas de fibra, scoops y carne, y los textos de grasa y magnesio. Ninguna voz cambió. Las 23 voces se pasaron a texto y dicen lo del guion; el tono no lo escuchó nadie.
   Regla nueva: la tapa no puede mostrar una cuenta por la mitad (la de fibra decía «18 g» y la respuesta es 25).
5. Avisarle que «cómo comprar y envíos» sale los jueves 19:30.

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
