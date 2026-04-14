#!/usr/bin/env bash
set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage: bash scripts/package_skill.sh skills/<skill-name>"
  exit 1
fi

SKILL_PATH="$1"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PACKAGE_SCRIPT="/home/oai/skills/skill-creator/scripts/package_skill.py"
SKILL_NAME="$(basename "$SKILL_PATH")"
OUT_DIR="$REPO_ROOT/dist/$SKILL_NAME"

python "$REPO_ROOT/scripts/sync_shared_refs.py"
bash "$REPO_ROOT/scripts/validate_skill.sh" "$SKILL_PATH"
mkdir -p "$OUT_DIR"
PYTHONPATH="/home/oai/skills/skill-creator/scripts" python "$PACKAGE_SCRIPT" "$REPO_ROOT/$SKILL_PATH" "$OUT_DIR"

echo "packaged $SKILL_NAME -> $OUT_DIR/skill.zip"
