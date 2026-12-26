# Web de BASE (basesuplementos.netlify.app)

- `public/index.html`: la tienda. `public/pago.html`: resultado del pago.
- `netlify/functions/crear-pago.mjs`: arma el pago de Mercado Pago (Checkout Pro). Cobra el precio de
  de lista (`precio_normal`; combos = precio combo ÷ 0,9 redondeado a …900); el 10% OFF es solo por WhatsApp; el navegador solo manda ids y cantidades.
- `netlify/functions/mp-webhook.mjs`: aviso de Mercado Pago; deja cada pago en los logs de la función.
- `netlify/functions/ig.mjs`: link de la bio `/ig` (cuenta clics y lleva a la web con `utm_source=instagram`).
- `netlify/functions/clics.mjs`: `/clics` muestra los clics de la bio por día.
- `tools/extraer_catalogo.py`: corre en cada deploy y genera `catalogo.json` desde `index.html`.

- `public/fotos/`: las fotos de los productos, en archivos aparte (la tienda abre en menos de 1 segundo en el celu; con
  las fotos adentro de la página pesaba 5 MB y tardaba 6). Para sumar o cambiar una: `python3 tools/foto.py foto.png "clave"`.

## Asesor con IA (contesta Instagram y el chat de prueba `/asesor`)
- `netlify/bot/instrucciones.md`: **cómo habla y qué puede decir.** Se edita como cualquier texto. Desde el 26/12 el bot lo lee de `main`
  cada 5 minutos: **cambiarlo no publica la tienda ni gasta créditos.** Los precios nunca se
  escriben a mano: `{{68}}` es el precio del producto 68 y `{{combo-star}}` el del combo.
- `netlify/bot/cerebro.mjs`: contesta con Claude (AI Gateway de Netlify, sin claves; unos 0,1 créditos por respuesta) y
  revisa cada respuesta antes de mandarla: no sale ningún precio, link ni descuento que no esté en el catálogo.
- `netlify/bot/pedido.mjs`: las sumas y el link del pedido (`/p/68x2-61b` abre la tienda con el carrito cargado).
- `netlify/bot/piezas.mjs`: qué historia o posteo contesta la persona y qué productos se veían (sale de `queue/…/estado.json`).
- `netlify/bot/atender.mjs`: cuándo contesta en Instagram. Si Valentín escribe a mano, el bot se calla 20 minutos en ese chat.
  Si la IA falla, prueba dos veces más en los minutos siguientes antes de mandar la respuesta fija (`respaldo.mjs`).
- `netlify/bot/avisos.mjs` + `/avisos`: notificación al celu de Valentín cuando el bot lo necesita, y un recordatorio a las 2 horas
  si no contestó. Se activa entrando desde el celu por `/conectar`.
- `netlify/bot/comentarios.mjs`: si alguien comenta que quiere comprar (precio, «lo quiero», envíos), le escribe por privado y en público le
  avisa. Prendido con el OK de Valentín (24/12). Un chiste o «¿cuántos gramos tiene?» no se contestan. Hasta dos privados por persona por día y
  40 en total. Si la persona contesta ese privado, el asesor sigue la charla aunque los demás chats estén en prueba.
- Mientras sigan prendidas las respuestas automáticas de Meta: el saludo automático no cuenta como respuesta (el asesor habla igual); las de palabra
  clave sí, salvo con los usuarios de `probar_con`.
- **Prender, apagar o probar sin publicar:** `auto/asesor.json` del repo (`apagado`, `prueba` o `activo`, y los topes).
- `/api/asesor/resumen`: cuántas consultas por día y de qué tema. Nunca se guarda lo que escribe la gente.
- **Conectar Instagram:** `/conectar`. La primera vez pide la clave secreta de la app de Meta «BASE publicador» (Meta la exige para dar una conexión
  que no vence): la pega Valentín, se comprueba con Meta y queda en Netlify Blobs. Después, un botón lleva al permiso (configuración 1175780945421624)
  y la conexión se guarda sola (`functions/ig-entrar.mjs`). Solo acepta @basesuplementos.ar. Ninguna clave se muestra, ni va al repo ni a un chat.
  `GET /api/ig/conectar` dice si está la clave, si está conectado y cuántos chats y comentarios deja leer Meta (cantidades, nunca de quién).
- Los avisos de Meta (`/api/ig`) se atienden solo si traen su firma.
- Pruebas: `node --test tests/*.test.mjs`.

## Netlify
Sitio vinculado a este repo con **base directory `web`**. Solo publica cuando lo que hay en `web/` es distinto de lo que está en
vivo (`tools/hace_falta_publicar.sh` compara contra `/version.txt`).
**Cuidar los créditos:** el plan gratis trae 300 por mes para todo y cada publicación gasta 15. Si se acaban, Netlify pausa la
tienda. Juntar los cambios y publicar una sola vez. La IA tiene tope propio (`tope_creditos_mes`).
Variables de entorno (Project configuration → Environment variables):
- `MP_ACCESS_TOKEN`: Access Token de la app «BASE web» de Mercado Pago. Hoy tiene el de **prueba**.
- `MP_MODO`: sin cargar = modo prueba (el pago online solo se ve entrando con `?prueba-mp`).
  Para salir a producción: cambiar `MP_ACCESS_TOKEN` por el de producción y crear `MP_MODO=produccion`.
Nunca pegar la clave en el código ni en un chat.

## Cambiar la tienda
Editar `public/index.html` (productos, precios, textos) y pushear a `main`: Netlify publica solo y
los precios de Mercado Pago se actualizan con el mismo deploy.
