#!/usr/bin/env bash
# Copies shared/locales.md into every skill's references/ folder,
# so each skill stays self-contained when installed on its own.
set -euo pipefail
cd "$(dirname "$0")/.."
for dir in skills/*/; do
  mkdir -p "${dir}references"
  cp shared/locales.md "${dir}references/locales.md"
  echo "synced ${dir}references/locales.md"
done
