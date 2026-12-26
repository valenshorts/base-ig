#!/usr/bin/env bash
# Netlify pregunta con esto si hace falta publicar: 0 = no (no gasta créditos), distinto de 0 = sí.
# Compara contra el commit que está EN VIVO (cada publicación lo deja en /version.txt), no contra $CACHED_COMMIT_REF:
# cuando Netlify no encuentra su caché, ese valor es el mismo commit nuevo, así que cancelaba siempre. Entre principios
# de diciembre y el 24/12/2026 ningún cambio de la tienda se publicaba.
# Esto no necesita publicarse: el asesor lee instrucciones.md directo de main, y lo demás no sale en la tienda.
NO=(':!netlify/bot/instrucciones.md' ':!netlify/bot/instrucciones.json' ':!README.md' ':!tests')
antes() { git diff --quiet "$CACHED_COMMIT_REF" "$COMMIT_REF" -- . "${NO[@]}"; exit $?; }
[ "$CONTEXT" = production ] || antes
t=$(mktemp)
codigo=$(curl -sS -m 15 -o "$t" -w '%{http_code}' "${VERSION_EN_VIVO:-https://basesuplementos.netlify.app/version.txt}" 2>/dev/null)
[ "$codigo" = 404 ] && { echo "Todavía no hay versión anotada: publico"; exit 1; }
vivo=$(tr -dc '0-9a-f' < "$t")
[ ${#vivo} -eq 40 ] || { echo "No pude leer la versión en vivo ($codigo)"; antes; }
git cat-file -e "$vivo^{commit}" 2>/dev/null || git fetch -q --depth=1 origin "$vivo" 2>/dev/null || { echo "No encuentro $vivo"; antes; }
echo "En vivo: $vivo. Nuevo: $COMMIT_REF"
git diff --quiet "$vivo" "$COMMIT_REF" -- . "${NO[@]}"
