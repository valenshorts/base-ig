# BASE · lo único que hay que leer al arrancar

Tienda de suplementos de Valentín (@basesuplementos.ar). El contenido de Instagram y Facebook **sale solo, sin Claude**: `generar` arma 3 días,
`voz` pone la voz y `publicar` sube cada pieza a su hora. Marca, reglas y estilo: skill `base-suplementos`. Precios: `kit/README.md`.

## Leer SOLO lo que toque
| Tarea | Archivo |
|---|---|
| Qué sale a cada hora, Facebook, TikTok, miniaturas, banco de temas, earshot/gsap/rea-video | `docs/estado.md` |
| Retomar algo que quedó abierto | `docs/pendientes.md` |
| Respuestas automáticas, asesor con IA, conexión con Meta | `docs/bot.md` y `web/README.md` |
| Serie 3D de las 20:30 | `videos/serie/README.md` |
| Render 3D con placa gratis (Colab), sin probar todavía en BASE | https://github.com/valenshorts/shorts-ia/blob/main/gpu/README.md |
| Video de las 13:00 | `videos/corto/README.md` |
| Posteo de las 19:30 e historias | `kit/estudio/README.md` |
| Decisiones que dejó Duet (hasta que se cierren) | `docs/TRASPASO_DUET.md` |
| Armar contenido a mano, solo de respaldo | `docs/tarea_diaria.md` |
| Algo que no está en ningún lado | buscar con grep en `kit/historial.md` |

## Al empezar un chat de contenido
Mirar cuántos capítulos quedan en `videos/serie/calendario.json` (al 24/12 había hasta el 28/01/2027) y escribir la tanda que sigue si quedan menos de 3.

## Reglas que no se rompen
- Todo video sale con miniatura propia. Un formato nuevo lo ve Valentín antes de publicar.
- No cambiar el motor de reels ni el estilo aprobado sin su OK. Datos con fuente oficial verificada; no inventar cifras ni precios.
- No bajar de 31 temas en `auto/banco.py`. Nada de 📅 ni 📆. Nada de Nutristock.
- **Publicar `web/` cuesta unos 15 créditos de Netlify de los 300 por mes, y si se acaban la tienda se pausa:** juntar los cambios en una sola subida. Lo de afuera de `web/` no publica nada.
- Pasar el asesor a `activo` necesita su OK, y ese mismo día se apagan las 9 automatizaciones de Meta.
- La verificación del negocio en Meta está EN PAUSA: no volver a pedírsela.
- Este repo es público: nunca guardar mensajes ni datos de clientes, ni claves.

## Para gastar poco
- **Modelos (Valentín, 29/12):** lo simple va a los que gastan menos. Buscar o leer muchos archivos: agente `Explore` (Haiku). Pasos mecánicos ya decididos: agente `mecanico` (Sonnet).
  Guiones, diseño, código difícil y decisiones: Opus. Para algo de uno o dos comandos no abrir un agente: arrancarlo cuesta más que hacerlo.
- Un chat por tarea. Al terminar, anotar lo que quedó abierto en `docs/pendientes.md`, no acá.
- Este archivo se carga entero en cada chat: mantenerlo corto. Los detalles van en `docs/`.
- Lo mecánico y repetido va en un script o en GitHub, no a mano. No mirar cuadros si la revisión automática dio OK.

## Cómo trabajar con Valentín (24/12, sus palabras)
«Si son cosas obvias que van a mejorar las cosas, vos no me tenés que preguntar, las tenés que hacer siempre solo.» Las mejoras claras de diseño, sonido, ritmo o
código se hacen y después se cuentan. Se sigue preguntando antes de: gastar plata o créditos, mandar mensajes a alguien, cambiar precios o condiciones y tocar cuentas o claves.
