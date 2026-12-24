#!/usr/bin/env bash
# Netlify pregunta con esto si hace falta publicar: 0 = no (no gasta créditos), distinto de 0 = sí.
# Compara contra el commit que está EN VIVO (cada publicación lo deja en /version.txt), no contra el último que Netlify
# construyó: el 24/12/2026 una vista previa del mismo commit hizo que la tienda no se publicara.
antes() { git diff --quiet "$CACHED_COMMIT_REF" "$COMMIT_REF" -- .; exit $?; }
[ "$CONTEXT" = production ] || antes
vivo=$(curl -fsS -m 15 "https://basesuplementos.netlify.app/version.txt" 2>/dev/null | tr -dc '0-9a-f')
[ ${#vivo} -eq 40 ] || antes
git cat-file -e "$vivo^{commit}" 2>/dev/null || git fetch -q --depth=1 origin "$vivo" 2>/dev/null || antes
git diff --quiet "$vivo" "$COMMIT_REF" -- .
