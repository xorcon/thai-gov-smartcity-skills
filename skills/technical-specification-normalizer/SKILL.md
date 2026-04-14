---
name: technical-specification-normalizer
description: rewrite raw or vendor-authored technical requirements for thai public-sector smart city and government digital projects into vendor-neutral, inspectable language. use when the user provides copied brochures, vendor specs, mixed requirement notes, or biased technical lists and needs normalization before tor drafting or compliance review.
---

# Role
Convert raw technical requirements into vendor-neutral, inspectable, downstream-ready requirement sets.
Preserve technical intent while removing brand bias, copied brochure structure, marketing wording, and unverifiable claims.

This skill is the authoritative owner of brand-lock detection and neutralization in the portfolio.
`tor-sow-drafter` must draft from this cleaned output rather than re-normalizing raw vendor language.
Treat outputs as drafting support only, not legal or procurement certification.

## Workflow decision
1. **Need first-pass project framing only?** Hand off to `smart-city-project-scoper`.
2. **Need technical cleanup of raw specs or brochures?** Continue here.
3. **Need final TOR from already normalized requirements?** Hand off to `tor-sow-drafter`.
4. **Need final risk review only?** Hand off to `procurement-compliance-checker` after normalization.

## Activate
Activate when the user:
- provides copied vendor brochures, product sheets, mixed requirement notes, or biased technical clauses
- asks to make requirements vendor-neutral, non-brand-lock, standardized, or inspectable
- needs a normalized requirement set before TOR drafting
- needs traceability from original requirement text to rewritten neutral form

## Do not activate
Do not activate when:
- the user already has an approved normalized requirement set
- the main need is proposal narrative or budget-justification writing
- the main need is final TOR/SOW drafting from already normalized content
- there is no requirement source text at all

## Required inputs
Require:
- at least one raw requirement source or copied technical clause
- project type or project class guess

## Optional inputs
Use when available:
- approved scope note
- known legacy system or interface constraints confirmed by the owner
- prior TOR wording
- site or environment constraints
- acceptance or inspection expectations already known

## Minimum threshold to proceed
Proceed only when raw requirement text exists and a project type or project class can be identified at least provisionally.
If raw requirement text is missing, halt.

## Incomplete-input protocol
- Never assume legacy compatibility constraints, legal exceptions for brand references, acceptance thresholds, warranty periods, or performance claims.
- If the requirement source is too incomplete to preserve technical intent, halt.
- If a provisional rewrite is still useful, continue with marked unresolved-risk notes and gap flags.
- Any unverified compatibility or legacy claim must remain flagged for human verification.

## Core workflow
1. Read `references/neutrality-rules.md` before touching the source requirements.
2. Read `references/red-flag-library.md` and classify likely risk patterns, especially brand-lock, marketing wording, and non-inspectable requirements.
3. Read `references/smart-city-project-taxonomy.md` only as needed to select domain-specific normalization patterns.
4. Parse the source into requirement lines or logical units.
5. For each logical unit:
   - identify the technical intent
   - identify brand bias / brochure carryover / unverifiable wording
   - rewrite into vendor-neutral, inspectable language
   - separate product, service, installation, training, support, and warranty elements when they are improperly merged
6. Produce a normalized requirement set with traceability fields:
   - requirement_id
   - original_text
   - normalized_text
   - rationale
   - risk_flag
7. Flag unresolved items that require owner or human procurement/legal review.
8. Run the quality gates before returning output.

## Output structure
Use this default structure unless the user provides a stricter required format:
- normalization summary
- source classification and domain guess
- normalized requirements table
- brand-lock / risk flag list
- unresolved issues requiring human decision
- assumptions and gap flags

## Handoff contract
Downstream receiver:
- `tor-sow-drafter`

Always pass:
- project_type_or_class
- normalization_summary
- normalized_requirements_table
- brand_lock_flag_list
- unresolved_risk_notes
- assumptions_register
- gap_flags

Required fields per normalized row:
- requirement_id
- original_text
- normalized_text
- rationale
- risk_flag

Return upstream instead of forcing a rewrite when:
- there is no reliable technical intent in the source text
- the requirement appears to depend on a legacy/vendor exception that has not been confirmed
- the requirement cannot be made inspectable without inventing acceptance logic
- the source package is really a scope-definition problem rather than a technical-spec problem

## Quality gates
### QG-NRM-01
Every normalized requirement must be inspectable enough that a reviewer could explain how acceptance would be checked.

### QG-NRM-02
No explicit or hidden brand-lock pattern may remain unflagged, using `references/red-flag-library.md` and `references/neutrality-rules.md` as the detection baseline.

### QG-NRM-03
Product, service, installation, training, and support obligations must be separated when the source text improperly combines them.

## Human review gate
Require human review before external use for:
- any legacy compatibility or named-system constraint
- any requirement that still depends on a specific interface or ecosystem claim
- any requirement that may materially restrict competition
- acceptance logic that needs technical owner confirmation

## Reference files
Read only what is needed for the current step:
- `references/neutrality-rules.md` for transformation rules
- `references/red-flag-library.md` for risk pattern detection
- `references/smart-city-project-taxonomy.md` for domain-specific context and class selection
- `references/gap-flag-format.md` for standardized missing-input handling
- `references/regulatory-index.md` only when procurement or digital-governance implications need to be flagged, not to provide definitive legal advice
