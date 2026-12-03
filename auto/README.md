# Generador automático de contenido (sin Claude)

Desde el 02/12/2026 el contenido diario de BASE **se genera solo** con Python en GitHub Actions
(workflow `generar`, 06:23 · 14:23 · 22:43 hora Argentina). Siempre deja armados los próximos 3 días en `queue/`.

- `banco.py`: temas educativos con datos y fuentes verificadas (24 al 02/12). Para sumar uno, copiá un tema y completá todos los campos.
- `catalogo.py`: productos, precios (iguales a `kit/README.md`), combos, mayoristas y «confianza».
- `piezas.py`: plantillas (Design System de `kit/lib.py`) y guion del reel (`videos/`).
- `generar.py`: elige qué sale cada día (calendario de la estrategia del 17/11), renderiza, arma la cola y corre `scripts/revisar.py`.
  Si la revisión falla, prueba con otro tema; si igual falla, ese día no se carga y el workflow queda en rojo (GitHub avisa por mail).
- `usados.json`: qué tema salió cada día (un tema no se repite antes de 30 días).

Nunca pisa un día que ya tiene `plan.json`: si querés publicar algo hecho a mano, cargalo en `queue/AAAA-MM-DD/` y el generador lo respeta.
El reel sale con la voz de Valentín si el secreto `ELEVENLABS_API_KEY` está cargado (workflow `voz`); si no, sale con música y sin voz.

Probar en local: `python auto/generar.py --fecha 2026-12-10 --sin-reel` (después borrá `queue/2026-12-10` si no lo querés publicar).

Revisión permanente: en cada corrida, los días automáticos ya armados que todavía no empezaron a publicarse se vuelven a pasar por
`scripts/revisar.py`; si no pasan (por ejemplo, cambiaron precios en `kit/README.md`), se rehacen solos.

Respaldo de horarios: los cron de GitHub a veces no corren (el 03/12 «generar» no corrió ninguna de sus 3 veces). Por eso
`publicar` (que dispara cron-job.org 7 veces por día) revisa al final que existan los próximos 3 días y, si falta alguno, lanza `generar`.
