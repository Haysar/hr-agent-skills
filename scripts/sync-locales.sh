#!/usr/bin/env bash
# Kept for compatibility. Syncs all shared files (locales and natural writing).
exec "$(dirname "$0")/sync-shared.sh" "$@"
