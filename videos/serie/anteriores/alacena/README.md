# Serie 3D · capítulo 1: «La alacena» (con la voz de Valentín, 22/12)
Formato aprobado por Valentín el 22/12 («están buenísimos»). Siempre con su voz clonada, NUNCA balbuceo.
1. Guion en `guion.json` → al subirlo, el workflow `voz_serie` deja `voz.mp3` y `voz.json` (no paga dos veces el mismo guion).
2. `npm i three`; `videos/fonts/*.ttf` en `a/fonts/`, las 3 fotos de creatina de `kit/assets` en `a/`, `mkdir fr3`;
   `sfx/grillos.wav` = `earshot make "crickets at night" -o sfx/grillos.wav --mono`.
3. `python3 tiempos.py` (corta la voz, empareja el volumen de cada frase, escribe `t.json`) → `python3 son_final.py` (mezcla).
4. `python3 -m http.server 8123` + `python3 shot.py hoja 0 5 10` para mirar cuadros; `python3 shot.py film 0 900` filma. Unir con ffmpeg a 30 fps y -14 LUFS.

**Voz, error que no se repite (22/12, lo marcó Valentín):** los tiempos por palabra de ElevenLabs v4 vienen corridos hasta 0,17 s.
Cortar siempre en el silencio real entre frases (ya lo hace `tiempos.py`), nunca con esos tiempos. A la voz: solo volumen, sin eco ni saturación,
y ningún efecto agudo encima. Antes de mostrar, comparar cada frase con `voz.mp3` (tiene que dar 97 % o más).
