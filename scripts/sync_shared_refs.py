#!/usr/bin/env python3
import shutil

from skill_manifest import PROTOCOL_FILES, REFERENCE_MAP, SHARED_PROTOCOLS, SHARED_REFS, SKILLS

for skill, refs in REFERENCE_MAP.items():
    target = SKILLS / skill / "references"
    target.mkdir(parents=True, exist_ok=True)
    for ref in refs:
        shutil.copy2(SHARED_REFS / ref, target / ref)
    for protocol in PROTOCOL_FILES:
        shutil.copy2(SHARED_PROTOCOLS / protocol, target / protocol)
    print(f"synced {skill}")
