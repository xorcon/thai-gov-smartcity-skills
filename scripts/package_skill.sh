#!/usr/bin/env bash
set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage: bash scripts/package_skill.sh skills/<skill-name>"
  exit 1
fi

SKILL_PATH="$1"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

python3 "$REPO_ROOT/scripts/sync_shared_refs.py"
bash "$REPO_ROOT/scripts/validate_skill.sh" "$SKILL_PATH"
python3 "$REPO_ROOT/scripts/package_skill.py" "$SKILL_PATH"
