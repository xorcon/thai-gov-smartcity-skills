
# Codex Implementation Brief

## Goal
Implement the next refinement pass without changing portfolio intent, authority ownership, or Thai public-sector guardrails.

## Source of truth
Start from repository source, not from stale review bundles.
Read in this order:
1. `README.md`
2. `DESIGN-DECISIONS.md`
3. `SOURCE-MANIFEST.md`
4. `REVIEW-RECONCILIATION-NOTE.md`
5. `docs/architecture/*.md`
6. all five `skills/*/SKILL.md`
7. `shared/references/` and `shared/protocols/`

## Must preserve
- proposal writer owns authoritative KPI table
- normalizer owns brand-lock detection and vendor-neutral transformation
- TOR drafter must not re-normalize raw vendor language
- compliance checker is terminal gate and routes critical contradictions upstream
- outputs are drafting/review support only
- do not invent legal citations, procurement thresholds, budgets, baseline statistics, or authority chains

## Priority tasks
1. keep shared references and per-skill copies synchronized
2. preserve structural draft boundaries in TOR drafter
3. preserve upstream iteration ceiling and human hold behavior
4. keep compliance checker routing to scoper for scope inflation / misclassification
5. validate all skills locally before packaging

## Deliverables
- updated source files only where needed
- no broad rewrite for style alone
- packaged `skill.zip` files only after validation passes
