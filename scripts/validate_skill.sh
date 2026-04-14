#!/usr/bin/env bash
set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage: bash scripts/validate_skill.sh skills/<skill-name>"
  exit 1
fi

SKILL_PATH="$1"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$REPO_ROOT/$SKILL_PATH" ]; then
  echo "Skill directory not found: $SKILL_PATH"
  exit 1
fi

python3 "$REPO_ROOT/scripts/validate_skill.py" "$SKILL_PATH"
