
# Design Decisions

## D1 — Monorepo, not multi-repo
All five skills live in one repository so Claude and Codex can review portfolio architecture, authority ownership, and cross-skill dependencies together.

## D2 — One skill per installable package
Even though source lives in one repository, each skill must package independently as `skill.zip` for upload and installation.

## D3 — Canonical shared references with per-skill copies
The canonical source of truth lives under `shared/references/` and `shared/protocols/`.
Per-skill `references/` folders are version-locked copies used for packaging and installation simplicity.

## D4 — Terminal compliance gate
`procurement-compliance-checker` is the terminal gate. It must route critical contradictions upstream rather than patching around them locally.

## D5 — Authority ownership is intentional
KPI authority belongs to `government-proposal-writer`.
Brand-lock detection belongs to `technical-specification-normalizer`.
TOR drafting must consume approved scope and normalized requirements.

## D6 — Drafting support, not certification
All skills are drafting/review support only. None of them certifies legal validity or procurement compliance.
