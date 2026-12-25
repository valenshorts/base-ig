# Cortos de las 13:00: «el dato a escala» (desde el 25/12/2026, OK de Valentín)
Un dato de `auto/banco.py` contado en 10 a 12 segundos con objetos 3D que pesan, a escala, y la voz de Valentín. Reemplaza al carrusel de las 13:00.

**Sale solo** (workflow `corto`): elige el tema de cada día, le pone voz, lo renderiza en muchas máquinas a la vez, lo arma y lo deja en `queue/` con su tapa.
- `calendario.json` = fecha → tema. Los días que faltan se completan solos con el tema que hace más que no sale (nunca antes de 30 días).
- **Hay un video para cada tema del banco: la vuelta dura 33 días.** Un tema nuevo necesita guion y escena, si no nunca le toca.
- Si el video de un día no está, sale el carrusel de siempre (`generar` lo sigue armando de respaldo). El lugar nunca queda vacío.
- El tema del día del feed (pregunta de la historia de las 11:00, etc.) sale de este calendario.
- «Cómo comprar, envíos, marcas» (CONFIANZA) pasó a los jueves a las 19:30.
- Los mp4 no van al repo: están en Releases → «cortos», con cada toma limpia (sin textos) para poder cambiar rótulos o sonido sin renderizar otra vez.

## Archivos
| | |
|---|---|
| `guiones/<id>.json` | frases, títulos, rótulos y en qué momento entra cada uno |
| `temas.py` | las escenas: una función por toma, `@toma('<id>', 1)`. Separar los bloques con dos líneas en blanco |
| `motor.py` | física, cámara, luces, personajes. Cambiar `VERSION` obliga a renderizar TODO de nuevo |
| `montaje.py` / `sonido.py` | rótulos y cabecera / efectos y base. Cambiarlos rearma todos, sin renderizar |
| `hacer.py` / `diario.py` | a mano / lo que corre el workflow |
| `voces/` | la voz ya pagada (150 créditos de ElevenLabs por video, una sola vez: si no cambia el texto, no se vuelve a pagar) |
| `listos/` | tapa, texto y huellas de lo que ya está hecho |

## La fórmula
1. **Toma 1 (3 a 5 s):** la pregunta. El primer cuadro ya está lleno. Las cosas caen o se cuentan mientras se pregunta y la respuesta pega justo cuando se dice.
2. **Toma 2 (2 a 4 s):** el dato que da vuelta la cosa, con otro fondo.
3. **Cierre (2,5 s justos):** «Mandáselo al que…» y el avión de papel tapa la pantalla con el color de la toma 1: vuelve a empezar sin corte.
   `cierre` según el fondo de la toma 1: lima → `creatina`, `pre` o `magnesio` · hueso → `proteina` · negro → `shaker`. Que no repita el fondo de la toma 2.
- Una cantidad se ve, no se lee: cubos de 1 g, terrones de 4 g, balanza que marca, columnas a escala. Lo que se compara está a escala de verdad.
- Frases cortas, de vos, números en letras (los lee la voz). Fuente siempre, en `fuente`. Salud: solo las frases permitidas.
- El tercio de abajo queda libre: lo tapan los textos de Instagram.

## Sumar un tema
1. Que esté en `auto/banco.py` con su fuente. Copiar un guion y dos tomas que se parezcan.
2. Mirarlo gratis (sin voz): `python videos/corto/motor.py <id> 1 --sal /tmp/x --pct 28 --muestras 4 --hoja 7` y lo mismo con la toma 2; después
   `python videos/corto/hacer.py hoja <id> --cuadros /tmp/x --sal /tmp/hoja.jpg` y MIRAR la hoja (pide `pip install bpy==5.3.1` con Python 3.13).
3. Subirlo a la rama `corto/<id>` (o `corto/<a>+<b>`, `corto/faltan` = los que nunca se hicieron, `corto/todos`): produce solo eso y no publica nada. Mirar el mp4 en Releases.
4. Pasar a main también `voces/` y `listos/` de la rama, así no se renderiza ni se paga dos veces.

Tiempos en el guion: `ya`, un número, `f1` (empieza la frase 1), `fin0` (termina la 0), `p1.3` (palabra 3 de la frase 1), con `+.2` o `-.1`.
Rótulos: `tit` (líneas, `[así]` va en caja, `sinc` = cuándo entra cada una) · `nota` · `dato` + `det` pegados a un `ancla` que marca la escena.

En las escenas (x derecha, y fondo, z arriba): `t.cae` `t.pop` `t.salta` `t.mueve` `t.desde` `t.vive` `t.gira` `t.crece` `t.ver` `t.ancla`,
`t.lluvia` (física real; `corral` para que nada se vaya de cuadro), `t.cuenta` (número que sube), `t.f[k]['s'|'e'|'w']` (cuándo se dice cada frase y cada palabra),
`t.pal` (las palabras de la primera frase), `apoya` (posa algo en el piso), `Actor` (personaje: `pose`, `mira`, `parpadea`, `agarra`),
`balanza_viva` `balanza_dos` `reloj_vivo` `semana` `escalones` `chorro` `hilo` `llena` `salpica`. Los objetos son los de `kit/estudio`.

## Cosas que ya fallaron
- `use_persistent_data` en Cycles: algún cuadro perdía una luz. Está apagado, y además `limpias` reemplaza el cuadro que salta.
- Producto con foto real (`producto(...)`): necesita `kit/assets` en el checkout del paso `render`.
- Un objeto que espera arriba se ve si cae de menos de 11.
- La física tiene que dar igual en todas las máquinas: nada al azar que no salga de `random` (ya tiene semilla).
