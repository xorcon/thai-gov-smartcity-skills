#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$REPO_ROOT/scripts/sync_shared_refs.py"
for d in "$REPO_ROOT"/skills/*; do
  [ -d "$d" ] || continue
  rel="${d#$REPO_ROOT/}"
  bash "$REPO_ROOT/scripts/validate_skill.sh" "$rel"
done

echo "all skills validated"
