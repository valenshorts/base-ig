# «La alacena» (prueba 22/12, SIN publicar: espera el OK de Valentín)
Corto 3D con three.js: una creatina abandonada en la alacena. No reemplaza al motor de reels.
1. `npm i three`; copiar `videos/fonts/*.ttf` a `a/fonts/` y las 3 fotos de creatina de `kit/assets` a `a/`; `mkdir fr`.
2. `python3 -m http.server 8123` y `python3 shot.py hoja 0 5 10` (cuadros sueltos) o `python3 shot.py film 0 816`.
3. `sfx/grillos.wav`: `earshot make "crickets at night" -o sfx/grillos.wav --mono`. Después `python3 son.py` y unir con ffmpeg (30 fps, -14 LUFS).
Guion y tiempos: `C` y `FRASES` en `main.js` (los mismos tiempos van en `son.py`). Con voz de Valentín: reemplazar `frase(...)`.
