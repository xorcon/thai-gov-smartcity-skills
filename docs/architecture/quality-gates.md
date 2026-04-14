
# Quality Gates

## Portfolio-wide expectations
- gates should be binary-testable where possible
- unsupported legal, numeric, or baseline claims must become gap flags
- structural drafts must be explicitly labeled as non-final
- critical contradictions must be routed upstream rather than patched locally

## Notable gates
- `QG-SCP-01` uses the 3–10 discrete deliverables rule
- `QG-PRP-03` blocks invented budget, legal, and baseline assertions
- `QG-TOR-04` enforces deliverable -> acceptance -> payment linkage
- `QG-TOR-05` prevents legal verification claims without human confirmation
- `QG-CMP-03` forces upstream routing for critical contradictions
