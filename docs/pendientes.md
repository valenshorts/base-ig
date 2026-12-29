# BASE: pendientes (movido desde CLAUDE.md el 29/12/2026, sin cambios)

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

