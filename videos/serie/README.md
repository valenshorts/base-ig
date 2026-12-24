# Serie 3D de BASE: un corto por día (aprobada por Valentín el 22/12/2026)
Personajes (creatina, whey, shaker, magnesio, pre-entreno, pan dulce, moho) con SU voz clonada. Nunca balbuceo.
**Por qué:** los reels de quiz hacían 17-109 vistas. Comparar vistas y compartidos de la serie contra eso.

**Sale solo:** `calendario.json` (fecha → capítulo) + workflow `serie` (voz → video → cola). Si un día no tiene capítulo, sale el reel automático.
**Para que no se corte hay que escribir capítulos:** sumar `capitulos/<id>.json` y su fecha en `calendario.json`. Tandas de 7.

## Escribir un capítulo (copiar uno que ya esté)
- 17-23 s, 7-9 frases cortas. La 1.ª es un reproche o una situación que el que mira ya vivió. Un giro en el medio. Cierre «Mandáselo al que…».
- Humor de situación, sin puteadas (es una tienda). Dato de salud solo con fuente (`fuente`) y claims permitidos. Precios de `kit/README.md`.
- `cara`: harto enojo desprecio feliz susto triste orgullo picaro serio asco dormido · `gesto`: quieto senala brazos encoge cintura saluda stop
- `cam`: cerca medio lejos lado bajo arriba dos comp · `mira`: cam der izq arriba abajo · `escenario`: alacena cocina navidad noche gimnasio
- `ev`/`ev2`: tapa entra arana mano manoadentro manoafuera luz oscuro golpe tiembla salta trombon · `pausa` antes de la frase · `quien: 2` = compañero
1. `cd videos/serie/motor && npm install` · `python3 videos/serie/hacer.py hoja <id> --fake` y MIRAR la hoja (no gasta voz).
2. Subirlo a una rama: el workflow genera voz y video. Mirar `listos/<id>_hoja.jpg` y chequear la voz. Recién ahí, a main.
- Los personajes no cambian de color entre capítulos: copiar `personaje` del último capítulo donde salió (creatina: `unpoquito`; whey: `nochebuena`).
- El shaker es alto: con frases de 3 renglones usar `cam: medio`, si no el texto pisa la tapa.
- `extras/`: primeras muestras (22/12).

## Historias e historietas (aprobadas por Valentín el 22/12)
Todo en `historias/piezas.json`: textos de cada **duelo** («respondé 1 o 2»), **captura** (video que pasa rápido) e **historieta** (4 cuadros), y qué sale cada día (`dias`).
- Reemplazan la historia de las 11:00, la de las 21:30 (hablaban del reel automático) y, dos veces por semana, el post de las 13:00. El de las 19:30 no: lo anuncia la historia de las 18:00.
- Desde el 01/01 las historias rotan solas (`rotar`), pero alternadas para que no se repitan cada 5 días: a las 11:00 va un duelo o captura los miércoles, los sábados y los días de historieta (el resto, la pregunta del día en 3D, que anuncia el posteo de las 13:00); a las 21:30, duelo un día sí y uno no. Las historietas NO se repiten: hay hasta el 05/01, sumar más con su fecha.
- Sumar una: texto en `piezas.json`, foto en `fotos.py` si hace falta, `python videos/serie/historias/hacer.py` y MIRARLA en `listas/`.
- La API no permite sticker de encuesta: siempre respuesta escrita.
