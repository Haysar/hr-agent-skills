#!/usr/bin/env bash
# Copies shared reference files into skills, so each skill stays
# self-contained when installed on its own.
#   shared/locales.md          -> every skill
#   shared/natural-writing.md  -> every skill whose SKILL.md mentions references/natural-writing.md
set -euo pipefail
cd "$(dirname "$0")/.."
for dir in skills/*/; do
  mkdir -p "${dir}references"
  cp shared/locales.md "${dir}references/locales.md"
  echo "synced ${dir}references/locales.md"
  if grep -q "references/natural-writing.md" "${dir}SKILL.md"; then
    cp shared/natural-writing.md "${dir}references/natural-writing.md"
    echo "synced ${dir}references/natural-writing.md"
  fi
done
