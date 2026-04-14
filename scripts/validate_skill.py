#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

from skill_manifest import PROTOCOL_FILES, REFERENCE_MAP, REPO, SKILLS

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FRONTMATTER_LINE_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.+?)\s*$")
RELATIVE_PATH_RE = re.compile(r"(?:references|tests|agents|assets)/[A-Za-z0-9._/-]+")


def resolve_skill_path(raw_path: str) -> Path:
    candidate = Path(raw_path)
    if not candidate.is_absolute():
        candidate = (REPO / candidate).resolve()
    return candidate


def parse_frontmatter(skill_md: Path) -> tuple[dict[str, str], str]:
    text = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("SKILL.md must start with YAML frontmatter delimited by ---")

    frontmatter: dict[str, str] = {}
    for line in match.group(1).splitlines():
        field = FRONTMATTER_LINE_RE.match(line)
        if not field:
            raise ValueError(f"Unsupported frontmatter line: {line}")
        key, value = field.groups()
        frontmatter[key] = value.strip().strip("'\"")
    return frontmatter, text


def collect_referenced_paths(text: str) -> set[str]:
    return set(RELATIVE_PATH_RE.findall(text))


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []

    if not skill_dir.exists():
        return [f"Skill directory not found: {skill_dir}"]
    if not skill_dir.is_dir():
        return [f"Skill path is not a directory: {skill_dir}"]
    if skill_dir.parent != SKILLS:
        errors.append(f"Skill directory must live under {SKILLS}")

    skill_name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    agent_yaml = skill_dir / "agents" / "openai.yaml"
    references_dir = skill_dir / "references"

    if not skill_md.is_file():
        errors.append("Missing SKILL.md")
    if not agent_yaml.is_file():
        errors.append("Missing agents/openai.yaml")
    if not references_dir.is_dir():
        errors.append("Missing references/")

    frontmatter: dict[str, str] = {}
    text = ""
    if skill_md.is_file():
        try:
            frontmatter, text = parse_frontmatter(skill_md)
        except ValueError as exc:
            errors.append(str(exc))

    for field in ("name", "description"):
        value = frontmatter.get(field)
        if not value:
            errors.append(f"Missing frontmatter field: {field}")
            continue
        if value != value.lower():
            errors.append(f"Frontmatter field must be lowercase: {field}")

    if frontmatter.get("name") and frontmatter["name"] != skill_name:
        errors.append(
            f"Frontmatter name does not match folder name: {frontmatter['name']} != {skill_name}"
        )

    for relative_path in sorted(collect_referenced_paths(text)):
        if not (skill_dir / relative_path).exists():
            errors.append(f"Referenced file is missing: {relative_path}")

    required_refs = REFERENCE_MAP.get(skill_name)
    if required_refs is None:
        errors.append(f"Skill is not registered in scripts/skill_manifest.py: {skill_name}")
    else:
        for ref_name in required_refs:
            if not (references_dir / ref_name).is_file():
                errors.append(f"Missing required reference: references/{ref_name}")

    for protocol_name in PROTOCOL_FILES:
        if not (references_dir / protocol_name).is_file():
            errors.append(f"Missing required reference: references/{protocol_name}")

    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 scripts/validate_skill.py skills/<skill-name>", file=sys.stderr)
        return 1

    skill_dir = resolve_skill_path(argv[1])
    errors = validate_skill(skill_dir)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print(f"validated {skill_dir.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
