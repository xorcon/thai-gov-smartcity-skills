#!/usr/bin/env python3
from pathlib import Path
import shutil

REPO = Path(__file__).resolve().parents[1]
SHARED_REFS = REPO / 'shared' / 'references'
SHARED_PROTOCOLS = REPO / 'shared' / 'protocols'
SKILLS = REPO / 'skills'

MAP = {
    'smart-city-project-scoper': ['smart-city-project-taxonomy.md', 'kpi-taxonomy.md', 'gap-flag-format.md'],
    'government-proposal-writer': ['thai-proposal-template.md', 'kpi-taxonomy.md', 'regulatory-index.md', 'gap-flag-format.md'],
    'technical-specification-normalizer': ['neutrality-rules.md', 'red-flag-library.md', 'smart-city-project-taxonomy.md', 'regulatory-index.md', 'gap-flag-format.md'],
    'tor-sow-drafter': ['thai-tor-template.md', 'kpi-taxonomy.md', 'regulatory-index.md', 'procurement-pathway-matrix.md', 'gap-flag-format.md', 'neutrality-rules.md'],
    'procurement-compliance-checker': ['regulatory-index.md', 'red-flag-library.md', 'procurement-pathway-matrix.md', 'gap-flag-format.md', 'kpi-taxonomy.md', 'neutrality-rules.md'],
}

for skill, refs in MAP.items():
    target = SKILLS / skill / 'references'
    target.mkdir(parents=True, exist_ok=True)
    for ref in refs:
        shutil.copy2(SHARED_REFS / ref, target / ref)
    shutil.copy2(SHARED_PROTOCOLS / 'upstream-return-protocol.md', target / 'upstream-return-protocol.md')
    print(f'synced {skill}')
