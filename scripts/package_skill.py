#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from skill_manifest import DIST, REPO


def resolve_path(raw_path: str) -> Path:
    candidate = Path(raw_path)
    if not candidate.is_absolute():
        candidate = (REPO / candidate).resolve()
    return candidate


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if path.is_file():
            yield path


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 scripts/package_skill.py skills/<skill-name>", file=sys.stderr)
        return 1

    skill_dir = resolve_path(argv[1])
    if not skill_dir.is_dir():
        print(f"Skill directory not found: {skill_dir}", file=sys.stderr)
        return 1

    skill_name = skill_dir.name
    out_dir = DIST / skill_name
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / "skill.zip"

    with ZipFile(zip_path, "w", compression=ZIP_DEFLATED) as archive:
        for file_path in iter_files(skill_dir):
            archive.write(file_path, arcname=file_path.relative_to(skill_dir))

    print(f"packaged {skill_name} -> {zip_path.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
