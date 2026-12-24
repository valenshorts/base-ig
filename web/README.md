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
- `netlify/bot/instrucciones.md`: **cómo habla y qué puede decir.** Se edita como cualquier texto. Los precios nunca se
  escriben a mano: `{{68}}` es el precio del producto 68 y `{{combo-star}}` el del combo.
- `netlify/bot/cerebro.mjs`: contesta con Claude (AI Gateway de Netlify, sin claves; unos 0,1 créditos por respuesta) y
  revisa cada respuesta antes de mandarla: no sale ningún precio, link ni descuento que no esté en el catálogo.
- `netlify/bot/pedido.mjs`: las sumas y el link del pedido (`/p/68x2-61b` abre la tienda con el carrito cargado).
- `netlify/bot/atender.mjs`: cuándo contesta en Instagram. Si Valentín escribe a mano, el bot se calla 20 minutos en ese chat.
- `netlify/bot/respaldo.mjs`: la respuesta sin IA, por si la IA falla o se acaban los créditos.
- **Prender, apagar o probar sin publicar:** `auto/asesor.json` del repo (`apagado`, `prueba` o `activo`).
- `/api/asesor/resumen`: cuántas consultas por día y de qué tema. Nunca se guarda lo que escribe la gente.
- La clave de Instagram se carga una sola vez en `/conectar`, vive en Netlify Blobs y se renueva sola.
- Pruebas: `node --test tests/*.test.mjs`.

## Netlify
Sitio vinculado a este repo con **base directory `web`**. Solo publica cuando cambia algo de `web/`.
Variables de entorno (Project configuration → Environment variables):
- `MP_ACCESS_TOKEN`: Access Token de la app «BASE web» de Mercado Pago. Hoy tiene el de **prueba**.
- `MP_MODO`: sin cargar = modo prueba (el pago online solo se ve entrando con `?prueba-mp`).
  Para salir a producción: cambiar `MP_ACCESS_TOKEN` por el de producción y crear `MP_MODO=produccion`.
Nunca pegar la clave en el código ni en un chat.

## Cambiar la tienda
Editar `public/index.html` (productos, precios, textos) y pushear a `main`: Netlify publica solo y
los precios de Mercado Pago se actualizan con el mismo deploy.
