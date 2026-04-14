#!/usr/bin/env python3
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SHARED_REFS = REPO / "shared" / "references"
SHARED_PROTOCOLS = REPO / "shared" / "protocols"
SKILLS = REPO / "skills"
DIST = REPO / "dist"

REFERENCE_MAP = {
    "smart-city-project-scoper": [
        "smart-city-project-taxonomy.md",
        "kpi-taxonomy.md",
        "regulatory-index.md",
        "gap-flag-format.md",
    ],
    "government-proposal-writer": [
        "thai-proposal-template.md",
        "kpi-taxonomy.md",
        "regulatory-index.md",
        "gap-flag-format.md",
    ],
    "technical-specification-normalizer": [
        "neutrality-rules.md",
        "red-flag-library.md",
        "smart-city-project-taxonomy.md",
        "regulatory-index.md",
        "gap-flag-format.md",
    ],
    "tor-sow-drafter": [
        "thai-tor-template.md",
        "kpi-taxonomy.md",
        "regulatory-index.md",
        "procurement-pathway-matrix.md",
        "gap-flag-format.md",
        "neutrality-rules.md",
    ],
    "procurement-compliance-checker": [
        "regulatory-index.md",
        "red-flag-library.md",
        "procurement-pathway-matrix.md",
        "gap-flag-format.md",
        "kpi-taxonomy.md",
        "neutrality-rules.md",
    ],
}

PROTOCOL_FILES = ("upstream-return-protocol.md",)
