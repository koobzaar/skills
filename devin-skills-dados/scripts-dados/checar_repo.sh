#!/usr/bin/env bash
# Procura dado e credencial no repositório atual e no histórico. Só lê, e mostra apenas nomes de arquivo e commits.
# Uso: bash checar_repo.sh   (na raiz do repositório)
# Código de saída: 0 nada encontrado, 1 há o que conferir, 2 erro.
set -uo pipefail

cd "$(git rev-parse --show-toplevel 2>/dev/null)" 2>/dev/null && git rev-parse --verify -q HEAD >/dev/null || {
  echo "ERRO: rode dentro de um repositório Git com pelo menos um commit." >&2
  exit 2
}

dados='\.(parquet|csv|tsv|xlsx?|xlsm|pkl|pickle|feather|db|sqlite3?|duckdb)$|(^|/)\.env(\.[^/]*)?$|\.(pem|key|pfx)$'
aspas="[\"']"
credencial="(password|passwd|senha|secret|token|api_?key|access_key)[a-z_]*${aspas}?[[:space:]]*[:=][[:space:]]*${aspas}[^\"']{6,}|AKIA[0-9A-Z]{16}"
achou=0

mostrar() { # $1 = título, $2 = resultado
  echo "== $1"
  if [ -n "$2" ]; then
    achou=1
    head -n 40 <<<"$2"
    total=$(wc -l <<<"$2")
    [ "$total" -gt 40 ] && echo "... e mais $((total - 40))"
  else
    echo "nada encontrado"
  fi
  echo
}

g() { git -c core.quotePath=false "$@"; }

mostrar "Arquivos de dados ou segredo versionados hoje" \
  "$(g ls-files | grep -iE "$dados")"
mostrar "Arquivos de dados ou segredo em qualquer ponto do histórico" \
  "$(g log --all -m --pretty=format: --name-only --diff-filter=AR | sort -u | grep -iE "$dados")"
mostrar "Possível credencial nos arquivos atuais" \
  "$(g grep -lIiE -e "$credencial")"
mostrar "Possível credencial no histórico (commit, data e arquivos)" \
  "$(g log --all --format='%h %ad' --date=short --name-only -i -E -G"$credencial" | sed '/^$/d')"
mostrar "Notebooks com saída salva, que pode conter dado real" \
  "$(g grep -lE -e '"output_type"' -- '*.ipynb')"

exit "$achou"
