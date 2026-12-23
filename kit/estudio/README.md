# Feed 3D (posteos de las 13:00 y 19:30, historias de las 15:00 y 18:00)

Reemplaza a las plantillas de emojis de `auto/piezas.py`, que quedan solo como respaldo: si a una pieza le falta la escena, sale la vieja y el día no queda vacío.

| Qué | Dónde |
|---|---|
| Objetos, personajes, luces y cámara (Blender) | `base3d.py`, `personajes.py`, `objetos.py` |
| Escenas (una función = una foto) | `escenas.py` → fotos listas en `kit/banco3d/` |
| Tipografía y composición sobre la escena | `kit/feed.py` |
| Carruseles e historias (textos de las placas) | `auto/piezas3d.py` |
| Qué sale cada día, fechas especiales, textos del posteo | `auto/feed3d.py` |
| Porciones y gramos leídos de las etiquetas, precio por toma | `auto/etiquetas.py` |

## Cómo se renderiza
Al subir un cambio en `kit/estudio/**`, el workflow **estudio** renderiza en 14 máquinas SOLO las escenas nuevas o cambiadas y las guarda en `kit/banco3d` (no publica nada).
Prueba rápida: `python kit/estudio/escenas.py nombre --pct 45 --muestras 20 --sal /tmp/prueba` (necesita `pip install bpy`). `--lista` muestra todas.
`BASE_OSCURO=1` renderiza los sets lima y hueso en gris/negro.

## Sumar un tema educativo
1. Escenas en `escenas.py` (portada con `mascara=True` si las letras pasan por detrás del objeto).
2. Función con las placas en `auto/piezas3d.py` y su entrada en `EDUCA` de `auto/feed3d.py` (la clave es el `id` de `auto/banco.py`).
3. `python auto/piezas3d.py /tmp/x nombre` y mirar TODAS las placas a tamaño real.
4. `python scripts/revisar.py queue/AAAA-MM-DD` tiene que dar ✅ (los títulos no se pueden pisar, los precios tienen que existir).

## Reglas
- Una idea por placa y el dato **a la vista y a escala** (30 scoops son 30 scoops; 1 unidad de Blender = 5 cm).
- El producto es siempre la foto real, sin tocar la etiqueta. Las 4 de `kit/assets/hd/` son la misma foto con más resolución.
- Precios y cuentas salen de `catalogo.py` + `etiquetas.py`: nunca se dibujan en la escena.
- Mayoristas: sin precios, mínimos, descuentos, márgenes, stock ni plazos. La foto de la whey Gold no se usa (en el combo va un shaker).
- Magnesio y omega 3: por cápsula y con el aviso de comparar mg o EPA + DHA; no todas las etiquetas dicen lo mismo.
- Fechas en las que no va lo de siempre (Navidad, 31/12, 1/1): `FECHAS` en `auto/feed3d.py`.

## Rehacer días ya armados
`python auto/rehacer_feed.py` cambia los dos posteos y las historias de las 15:00 y 18:00 de los días que ya están en la cola. No toca el reel, las piezas de la serie ni lo que ya salió, y si un día no pasa la revisión lo deja como estaba.
