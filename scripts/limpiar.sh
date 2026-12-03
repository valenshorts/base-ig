#!/usr/bin/env bash
# Borra de queue/ los días de hace más de 10 días y reemplaza main por un único commit con el estado actual.
# Si mientras tanto alguien empujó a main, vuelve a empezar (hasta 3 veces) para no pisar nada.
set -euo pipefail
git config user.name "base-bot"
git config user.email "base-bot@users.noreply.github.com"
for intento in 1 2 3; do
  git fetch -q --depth 1 origin main
  git checkout -q -B trabajo origin/main
  BASE=$(git rev-parse HEAD)
  LIM=$(TZ=America/Argentina/Buenos_Aires date -d "-10 days" +%F)
  for d in queue/20*; do
    [ -d "$d" ] || continue
    f=$(basename "$d")
    if [[ "${f:0:10}" < "$LIM" ]]; then git rm -rq "$d"; echo "borrado $d"; fi
  done
  git checkout -q --orphan limpio
  git commit -qm "Limpieza $(TZ=America/Argentina/Buenos_Aires date +%F): historial aplastado, días anteriores al $LIM borrados (ver kit/historial.md)"
  if git push --force-with-lease=main:"$BASE" origin limpio:main; then
    echo "main limpio."
    break
  fi
  echo "main cambió mientras limpiaba; reintento."
  sleep 20
done
# ramas viejas de PR de contenido (post/AAAA-MM-DD): ya no se usan y guardan historial pesado
for r in $(git ls-remote --heads origin 'post/*' | awk '{print $2}' | sed 's#refs/heads/##'); do
  git push -q origin --delete "$r" && echo "rama $r borrada"
done
du -sh .git queue
