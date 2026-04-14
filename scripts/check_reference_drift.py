#!/usr/bin/env python3
from pathlib import Path
import hashlib
import sys

from skill_manifest import PROTOCOL_FILES, REFERENCE_MAP, SHARED_PROTOCOLS, SHARED_REFS, SKILLS


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


errors: list[str] = []
for skill, refs in REFERENCE_MAP.items():
    for ref in refs:
        src = SHARED_REFS / ref
        dst = SKILLS / skill / "references" / ref
        if not dst.exists():
            errors.append(f"missing copy: {skill}/references/{ref}")
            continue
        if sha(src) != sha(dst):
            errors.append(f"drift: {skill}/references/{ref}")
    for protocol in PROTOCOL_FILES:
        protocol_src = SHARED_PROTOCOLS / protocol
        protocol_dst = SKILLS / skill / "references" / protocol
        if not protocol_dst.exists():
            errors.append(f"missing protocol copy: {skill}/references/{protocol}")
        elif sha(protocol_src) != sha(protocol_dst):
            errors.append(f"drift: {skill}/references/{protocol}")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("no reference drift detected")
