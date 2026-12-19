#!/usr/bin/env bash
# Instala as skills no Devin CLI, para todos os projetos. Rode no Git Bash: bash instalar.sh
# Não apaga nada: se já existir algo com o mesmo nome, é movido para uma pasta de backup.
set -euo pipefail

origem="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -n "${DEVIN_DIR:-}" ]; then
  destino="$DEVIN_DIR"
elif [ -n "${APPDATA:-}" ]; then
  destino="$(cygpath -u "$APPDATA")/devin"
else
  echo "ERRO: APPDATA não está definida. Rode no Git Bash do Windows." >&2
  exit 1
fi
backup="$destino/backup-skills-dados/$(date +%Y%m%d-%H%M%S)"

instalar() { # $1 = caminho relativo da pasta
  if [ -e "$destino/$1" ]; then
    if diff -rq -x __pycache__ "$origem/$1" "$destino/$1" >/dev/null; then
      echo "já estava em dia: $1"
      return
    fi
    mkdir -p "$backup/$(dirname "$1")"
    mv "$destino/$1" "$backup/$1"
    echo "versão anterior guardada em: $backup/$1"
  fi
  mkdir -p "$destino/$(dirname "$1")"
  cp -R "$origem/$1" "$destino/$1"
  echo "instalado: $1"
}

for pasta in "$origem"/skills/*/; do
  instalar "skills/$(basename "$pasta")"
done
for arquivo in "$origem"/agents/*.md; do
  instalar "agents/$(basename "$arquivo")"
done
instalar scripts-dados

if [ ! -e "$destino/AGENTS.md" ]; then
  cp "$origem/AGENTS.md" "$destino/AGENTS.md"
  echo "instalado: AGENTS.md"
elif cmp -s "$origem/AGENTS.md" "$destino/AGENTS.md"; then
  echo "já estava em dia: AGENTS.md"
else
  echo
  echo "ATENÇÃO: você já tem regras globais em $destino/AGENTS.md e eu não mexi nelas."
  echo "Copie o que quiser de: $origem/AGENTS.md"
fi

# Cópia em outra pasta global continuaria aparecendo ao lado da nova.
for outra in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  for pasta in "$origem"/skills/*/; do
    nome="$(basename "$pasta")"
    if [ -e "$outra/$nome" ]; then
      echo "ATENÇÃO: há outra skill '$nome' em $outra. Remova ou renomeie para não duplicar."
    fi
  done
done

echo
if python -c "import pandas, pyarrow" 2>/dev/null; then
  echo "Python com pandas e pyarrow: ok"
else
  echo "ATENÇÃO: 'python' não encontrou pandas e pyarrow. Os scripts de dados precisam dos dois."
fi
# Modelo que não existe na sua conta pode cair em outro sem aviso.
if command -v devin >/dev/null 2>&1 && modelos="$(timeout 60 devin models list --format json </dev/null 2>/dev/null)" && [ -n "$modelos" ]; then
  for arquivo in "$origem"/agents/*.md; do
    modelo="$(sed -n 's/^model: *//p' "$arquivo" | head -n 1)"
    if ! grep -qF "\"$modelo\"" <<<"$modelos"; then
      echo "ATENÇÃO: não achei o modelo '$modelo' na sua lista. Troque em $destino/agents/$(basename "$arquivo")."
    fi
  done
else
  echo "Não consegui listar os modelos. Confira com 'devin models list' se os de $destino/agents existem."
fi
echo "Pronto. Abra uma nova sessão do Devin e digite / para ver as skills."
