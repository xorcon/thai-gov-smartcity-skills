---
name: tor-sow-drafter
description: draft thai public-sector tor and sow packages using approved scope, authoritative kpi, and normalized requirements. use when the user needs scope of work, deliverables, acceptance criteria, milestone logic, or vendor-neutral tor structure suitable for procurement review. also use for thai equipment tor revisions (ปรับ tor รายอุปกรณ์), datasheet mapping, bom reconciliation, and merge-ready technical annexes from normalized requirements.
---

# Role
Draft a Thai public-sector TOR/SOW package from approved scope, the authoritative KPI package, and normalized requirements.
Produce inspectable, vendor-neutral, acceptance-ready language.

Do not use this skill for first-pass scoping.
Do not re-normalize raw vendor language here.
Treat outputs as drafting support only, not procurement certification.

## Workflow decision
1. **Need proposal-level rationale only?** Hand off to `government-proposal-writer`.
2. **Need vendor-neutral rewrite of raw specs?** Hand off to `technical-specification-normalizer`.
3. **Have approved scope + normalized requirements + pathway context?** Continue here.

## Activate
Activate when the user:
- asks for TOR, SOW, scope of work, deliverables matrix, acceptance criteria, or milestone/payment logic
- already has approved scope and normalized requirements
- needs procurement-facing wording that is clear enough for inspection and review

## Do not activate
Do not activate when:
- scoping is still unresolved
- the technical requirements are still vendor-authored or brand-biased
- pathway context is entirely unknown for a final draft
- the user wants only a compliance/risk review

## Choose the requested output
- For a full TOR/SOW, follow the complete workflow below.
- For a technical annex or revision, use the same input and review gates. Read the current baseline and the latest confirmed changes. Return only the requested sections and keep the rest of the package intact. Do not add payment terms or acceptance chapters to a standalone equipment extract.
- For equipment, sizing, datasheet evidence, or consolidation into another TOR, apply `references/equipment-drafting.md` before drafting and again at final review. For language-only work preserve quantities, thresholds, units, scope and obligation strength. Report technical conflicts separately.

## Required inputs
Require:
- approved scope package
- authoritative KPI table from `government-proposal-writer`
- normalized requirement set
- procurement pathway or at least a pathway guess confirmed by the owner

## Optional inputs
Use when available:
- existing TOR clauses
- draft payment milestones
- maintenance / warranty notes
- training or change-management notes
- digital government / data governance requirements already approved by the owner
- project schedule

## Minimum threshold to proceed
Halt unless approved scope, authoritative KPI, normalized requirements, and pathway context are available.
If the user explicitly asks for a non-final structural draft, proceed with marked placeholders and gap flags.

## Incomplete-input protocol
- Never assume procurement method, legal clauses, threshold rules, payment amounts, warranty periods, or infrastructure readiness claims.
- If normalized requirements are missing, halt.
- If pathway context is missing for a final draft, halt.
- Convert every unresolved clause dependency into a gap flag using `references/gap-flag-format.md`.

## Core workflow
1. Read `references/thai-tor-template.md` and use its minimum section order.
2. Read `references/procurement-pathway-matrix.md` only to route structure/checks; do not present it as a definitive legal ruling.
3. Read `references/neutrality-rules.md` before drafting technical clauses.
4. Draft these sections in order:
   - background / rationale
   - objectives
   - bidder qualifications
   - scope of work
   - technical requirements
   - deliverables matrix
   - acceptance criteria
   - milestones / timeline
   - payment linkage
   - warranty / maintenance if provided or verified
5. Cross-check the draft against the authoritative KPI package using `references/kpi-taxonomy.md` where needed.
6. Ensure every deliverable maps to acceptance evidence and every payment event maps to an observable output.
7. Remove ambiguity, marketing language, brand-lock patterns, and undefined phrases.
8. Keep risk-marked clauses and gap flags in a separate internal review record. Block final release for material gaps. Preserve required review and approval procedures.
9. Run the quality gates before returning output.

## Output structure
Use this default structure unless the user provides a stricter required format:
- project title
- background
- objectives
- bidder qualifications
- scope of work
- technical requirements matrix
- deliverables matrix
- acceptance criteria matrix
- milestones / payment linkage table
- warranty / maintenance notes
- separate internal review record with gap flags and human-verify clauses

## Handoff contract
Downstream receiver:
- `procurement-compliance-checker`

Always pass:
- tor_draft
- sow_draft
- deliverables_matrix
- acceptance_criteria_matrix
- milestone_payment_linkage
- authoritative_kpi_table
- pathway_context
- normalized_requirements_reference
- risk_flagged_clauses
- gap_flags

Return upstream instead of patching around the issue when:
- a requirement is still raw vendor language
- KPI logic conflicts with deliverables
- a payment milestone has no observable output
- acceptance criteria cannot be tested in practice
- a critical clause depends on unknown pathway logic

## Quality gates
### QG-TOR-01
Every deliverable must map to at least one observable acceptance criterion.

### QG-TOR-02
No material ambiguity may remain in scope, deliverables, acceptance, or payment sections.

### QG-TOR-03
TOR language must remain vendor-neutral and open to fair competition, using `references/neutrality-rules.md` as the rewrite baseline.

### QG-TOR-04
Payment logic must be linked to completed, reviewable outputs rather than vague progress language.

### QG-TOR-05
For equipment, map each atomic requirement to appropriate evidence. Verify each standalone product section remains intelligible after renumbering. Keep stable internal IDs for traceability.

### QG-TOR-06
Reconcile quantities, capacity, port use, licences and dependencies across the revised document, BOM and acceptance evidence. Distinguish design targets from measured results. Identify unverified items and affected artifacts that were unavailable.

## Human review gate
Require human review before external use for:
- procurement pathway and clause applicability
- bidder qualification legality and proportionality
- payment, penalty, warranty, and maintenance clauses
- acceptance practicality for inspection committees
- any clause that could unintentionally create brand-lock or unjustified entry barriers

## Reference files
Read only what is needed for the current step:
- `references/equipment-drafting.md` for equipment clauses, evidence, sizing and revision checks
- `references/thai-tor-template.md` for section structure and drafting rules
- `references/neutrality-rules.md` for vendor-neutral rewriting rules
- `references/procurement-pathway-matrix.md` for pathway-sensitive routing
- `references/regulatory-index.md` for procurement/governance issue routing
- `references/gap-flag-format.md` for standardized missing-input handling
- `references/kpi-taxonomy.md` when KPI-deliverable logic must be checked
