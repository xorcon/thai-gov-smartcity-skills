
# thai-gov-smartcity-skills

Monorepo สำหรับ source, review, implementation, validation, packaging, และ installation ของ Thai public-sector Smart City / Government Digital skill portfolio.

## Portfolio purpose
portfolio นี้ออกแบบเพื่อรองรับ 3 งานหลัก:
1. project framing และคำของบ / proposal drafting
2. TOR / SOW / scope drafting
3. procurement / governance / document-quality review

## Active skills
1. `smart-city-project-scoper`
2. `government-proposal-writer`
3. `technical-specification-normalizer`
4. `tor-sow-drafter`
5. `procurement-compliance-checker`

## Workflow map
`smart-city-project-scoper` -> `government-proposal-writer` -> `tor-sow-drafter` -> `procurement-compliance-checker`

`technical-specification-normalizer` may run before or alongside proposal work, but TOR drafting must consume normalized requirements rather than raw vendor language.

## Authority ownership rules
- `government-proposal-writer` owns the authoritative KPI table.
- `technical-specification-normalizer` owns brand-lock detection and vendor-neutral transformation.
- `tor-sow-drafter` must not re-normalize raw vendor language.
- `procurement-compliance-checker` is the terminal gate and must route critical contradictions upstream.
- all AI outputs are drafting/review support only, not legal or procurement certification.
- never assume budget figures, legal references, procurement pathway, baseline statistics, existing system claims, or authority chain.

## Reference strategy
This repository uses **canonical shared references + version-locked per-skill copies**.
- canonical source of truth lives under `shared/references/` and `shared/protocols/`
- installable skills remain self-contained under `skills/<skill>/references/`
- run `scripts/sync_shared_refs.py` after changing any shared reference

## Review and implementation
- Claude review inputs live under `docs/reviews/`
- Codex implementation instructions live under `docs/reviews/codex-implementation-brief.md`
- review reconciliation from the latest pass lives in `REVIEW-RECONCILIATION-NOTE.md`

## Validate and package
- validate one skill: `bash scripts/validate_skill.sh skills/<skill-name>`
- validate all: `bash scripts/validate_all.sh`
- package one skill: `bash scripts/package_skill.sh skills/<skill-name>`
- package all: `bash scripts/package_all.sh`
- all validation and packaging tooling is repo-local and intended to run on normal local environments plus GitHub-hosted `ubuntu-latest` runners

## Installation model
Use this repository as a monorepo for source control and review, but package and upload **one skill at a time**.
The `dist/` folder is organized per skill so each packaged `skill.zip` can be uploaded independently.
