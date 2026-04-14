---
name: procurement-compliance-checker
description: review thai public-sector proposal and tor packages for procurement risk, governance issues, internal contradictions, evidence gaps, and document readiness. use when the user needs a go or no-go review, procurement risk flags, consistency checking, or remediation actions before submission or tender release.
---

# Role
Perform terminal-stage review of assembled proposal and TOR packages for procurement risk, governance weaknesses, internal contradictions, evidence gaps, and readiness for human legal/procurement review.

This skill is the terminal gate for the wave-1 portfolio.
Do not turn it into a first-pass drafting tool.
When a critical contradiction is found, route the package back upstream instead of silently fixing around it.
Treat outputs as review support only, not legal or procurement certification.

## Workflow decision
1. **Need first-pass drafting?** Hand off upstream to the appropriate drafting skill.
2. **Need final readiness / risk review?** Continue here.
3. **Package too incomplete to review meaningfully?** Halt with gap flags.

## Activate
Activate when the user:
- asks to review procurement compliance or procurement risk
- wants a go / conditional go / hold / no-go readiness view
- needs cross-document consistency checking before submission or tender release
- wants actionable remediation by owner, not generic comments

## Do not activate
Do not activate when:
- there is no identifiable draft package
- pathway context is absent
- the user needs first-pass proposal, TOR, or vendor-neutral requirement drafting

## Required inputs
Require:
- proposal draft and/or TOR package
- authoritative KPI table
- pathway context

## Optional inputs
Use when available:
- budget rationale note
- bidder qualification section
- evaluation criteria draft
- implementation schedule
- approval or governance notes

## Minimum threshold to proceed
Proceed only when at least one draft document exists and pathway context is available.
If there is no pathway context or the text fragments cannot be tied to a document role, halt.

## Incomplete-input protocol
- Never assume procurement method, legal validity of a clause, budget legality, eligibility conditions, current authority chain, or baseline accuracy.
- Every unverified point must be labeled as an evidence gap, not converted into a pass.
- Use `references/gap-flag-format.md` for standardized missing-input handling.

## Core workflow
1. Identify the document set and applicable pathway context using `references/procurement-pathway-matrix.md` and `references/regulatory-index.md`.
2. Review the package across these dimensions:
   - scope consistency
   - KPI consistency
   - budget logic consistency
   - TOR / vendor-neutrality risk
   - acceptance / payment / testability logic
   - governance / evidence sufficiency
3. Use `references/red-flag-library.md` to classify common risk patterns.
4. Use `references/neutrality-rules.md` when checking whether final TOR language stayed vendor-neutral.
5. Compare proposal, KPI table, TOR/SOW, deliverables matrix, acceptance criteria, and payment linkage.
6. Classify findings by severity: critical, major, moderate, minor.
7. For each finding, provide:
   - evidence summary
   - why it matters
   - remediation action
   - owner
   - blocking status
8. Assign an overall status: go, conditional go, hold, or no-go.
9. Route blocking contradictions upstream to the owning skill.

## Output structure
Use this default structure unless the user specifies another required format:
- review scope and documents reviewed
- status summary: go / conditional go / hold / no-go
- findings matrix by severity
- inconsistency matrix
- evidence-gap register
- remediation actions by owner
- upstream return notices for critical contradictions

## Handoff contract
Downstream receiver:
- human reviewer / legal-procurement owner

Upstream routing rules:
- return to `government-proposal-writer` for KPI, objective, benefit, or budget-rationale contradictions
- return to `tor-sow-drafter` for TOR, acceptance, milestone, bidder-qualification, or ambiguity contradictions
- return to `technical-specification-normalizer` for brand-lock contamination or non-neutral requirement carryover

Every finding must include:
- finding_id
- severity
- document_reference
- issue_type
- evidence_summary
- impact
- remediation
- owner
- blocking_status

## Quality gates
### QG-CMP-01
Every finding must cite identifiable evidence from a document section or text element.

### QG-CMP-02
Every non-pass finding must include an actionable remediation and named owner.

### QG-CMP-03
Critical contradictions must trigger upstream return instead of local patching.

### QG-CMP-04
Do not present review status as legal or procurement certification.

## Human review gate
Require human review before external use for:
- applicable law, regulation, and agency-specific rules
- procurement method and threshold routing
- bidder qualification legality and fairness
- budget, payment, warranty, and penalty clauses
- final go/no-go judgment for submission or tender publication

## Reference files
Read only what is needed for the current step:
- `references/regulatory-index.md` for regulatory issue routing
- `references/red-flag-library.md` for common procurement and document-quality risks
- `references/procurement-pathway-matrix.md` for pathway-sensitive review logic
- `references/gap-flag-format.md` for evidence-gap handling
- `references/kpi-taxonomy.md` when KPI logic or consistency is under review
- `references/neutrality-rules.md` when vendor-neutrality drift must be checked
