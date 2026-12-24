# Feed 3D (los dos posteos y las cuatro historias del día)

Reemplaza a las plantillas de emojis de `auto/piezas.py`, que quedan solo como respaldo: si a una pieza le falta la escena, sale la vieja y el día no queda vacío.

| Qué | Dónde |
|---|---|
| Objetos, personajes, luces y cámara (Blender) | `base3d.py`, `personajes.py`, `objetos.py`, `objetos2.py` (frutas, panes, pescados, botellas, balanzas, relojes, disfraces, íconos) |
| Escenas (una función = una foto) | `escenas.py` (productos, mayoristas, fechas) y `escenas_educa.py` (temas educativos) → fotos listas en `kit/banco3d/` |
| Tipografía y composición sobre la escena | `kit/feed.py` |
| Carruseles e historias (textos de las placas) | `auto/piezas3d.py` y `auto/educa3d.py` (30 temas educativos, pregunta del día y cierre) |
| Qué sale cada día, fechas especiales, textos del posteo | `auto/feed3d.py` |
| Porciones y gramos leídos de las etiquetas, precio por toma | `auto/etiquetas.py` |

## Cómo se renderiza
Al subir un cambio en `kit/estudio/**`, el workflow **estudio** renderiza en 14 máquinas SOLO las escenas nuevas o cambiadas y las guarda en `kit/banco3d` (no publica nada).
Prueba rápida: `python kit/estudio/escenas.py nombre --pct 45 --muestras 20 --sal /tmp/prueba` (necesita `pip install bpy`). `--lista` muestra todas.
`BASE_OSCURO=1` renderiza los sets lima y hueso en gris/negro.
Cambiar un objeto de `objetos.py` u `objetos2.py` no vuelve a renderizar nada: para que se note en una escena ya hecha hay que tocar también la función de esa escena.

## Sumar un tema educativo
Los 34 temas de `auto/banco.py` ya tienen el suyo. Para uno nuevo:
1. Dos o tres escenas en `escenas_educa.py`: portada (con `mascara=True` si las letras pasan por detrás del objeto), la respuesta a la vista y el dato para mandar. El set se arma al final con `_claro()` o `_oscuro()`.
2. En `auto/educa3d.py`: la ficha de la portada en `P` (la usa también la historia de las 11:00), una función con las placas y su entrada en `EDUCA2` (la clave es el `id` de `banco.py`). Las opciones van en el MISMO orden que en `banco.py`: el texto del posteo dice «La C».
3. `python auto/educa3d.py /tmp/x id-del-tema` y mirar TODAS las placas a tamaño real; `python auto/educa3d.py /tmp/x historias` para las historias.
4. `python scripts/revisar.py queue/AAAA-MM-DD` tiene que dar ✅ (los títulos no se pueden pisar, los precios tienen que existir).

Estructura: portada con la pregunta (que NO adelante la respuesta) → la respuesta a la vista → un dato que dé ganas de mandar → cierre: el avión (`c_mandar_*`) va con «Mandáselo…», el señalador (`c_guardar_*`) con «Guardalo…» y el grupo (`c_comentar`) con una pregunta. Dos placas seguidas nunca llevan el mismo fondo.
Cualquier objeto puede ser personaje: `cara3d()` y `brazos3d()` le ponen la misma cara de la serie (la papa, la birra, el salero, el terrón).

## Reglas
- Todo dato nuevo se verifica en una fuente oficial (OMS, OPS, EFSA, USDA, ISSN, NIH, NHS) y la fuente va escrita en la placa.
- Una idea por placa y el dato **a la vista y a escala** (30 scoops son 30 scoops; 1 unidad de Blender = 5 cm).
- El producto es siempre la foto real, sin tocar la etiqueta. Las 4 de `kit/assets/hd/` son la misma foto con más resolución.
- Precios y cuentas salen de `catalogo.py` + `etiquetas.py`: nunca se dibujan en la escena.
- Mayoristas: sin precios, mínimos, descuentos, márgenes, stock ni plazos. La foto de la whey Gold no se usa (en el combo va un shaker).
- Magnesio y omega 3: por cápsula y con el aviso de comparar mg o EPA + DHA; no todas las etiquetas dicen lo mismo.
- Fechas en las que no va lo de siempre (Navidad, 31/12, 1/1): `FECHAS` en `auto/feed3d.py`.

## Rehacer días ya armados
`python auto/rehacer_feed.py` cambia los dos posteos y las historias de los días que ya están en la cola. No toca el reel, las piezas de la serie ni lo que ya salió, y si un día no pasa la revisión lo deja como estaba.
