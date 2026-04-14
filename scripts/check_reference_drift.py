#!/usr/bin/env python3
from pathlib import Path
import hashlib, sys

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

def sha(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()

errors = []
for skill, refs in MAP.items():
    for ref in refs:
        src = SHARED_REFS / ref
        dst = SKILLS / skill / 'references' / ref
        if not dst.exists():
            errors.append(f'missing copy: {skill}/references/{ref}')
            continue
        if sha(src) != sha(dst):
            errors.append(f'drift: {skill}/references/{ref}')
    protocol_dst = SKILLS / skill / 'references' / 'upstream-return-protocol.md'
    if not protocol_dst.exists():
        errors.append(f'missing protocol copy: {skill}/references/upstream-return-protocol.md')
    elif sha(SHARED_PROTOCOLS / 'upstream-return-protocol.md') != sha(protocol_dst):
        errors.append(f'drift: {skill}/references/upstream-return-protocol.md')

if errors:
    print('
'.join(errors))
    sys.exit(1)
print('no reference drift detected')
