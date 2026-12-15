# BASE · Instagram automático (notas para Claude)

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

## PRIMERO EN EL PRÓXIMO CHAT (pedido de Valentín, 15/12)
Antes de hacer nada, decirle qué se puede mejorar en el PRÓXIMO reel con earshot, gsap, hyperframes y rea-video:
propuestas concretas para el reel que sigue, no genéricas. Cuando las haya visto, borrar esta sección.
