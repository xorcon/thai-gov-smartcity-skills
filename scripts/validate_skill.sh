#!/usr/bin/env bash
set -euo pipefail

if [ $# -ne 1 ]; then
  echo "Usage: bash scripts/validate_skill.sh skills/<skill-name>"
  exit 1
fi

SKILL_PATH="$1"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VALIDATOR="/home/oai/skills/skill-creator/scripts/quick_validate.py"

if [ ! -d "$REPO_ROOT/$SKILL_PATH" ]; then
  echo "Skill directory not found: $SKILL_PATH"
  exit 1
fi

python "$VALIDATOR" "$REPO_ROOT/$SKILL_PATH"
[ -f "$REPO_ROOT/$SKILL_PATH/agents/openai.yaml" ] || { echo "Missing agents/openai.yaml"; exit 1; }
[ -d "$REPO_ROOT/$SKILL_PATH/references" ] || { echo "Missing references/"; exit 1; }

echo "validated $SKILL_PATH"
