---
name: government-proposal-writer
description: draft thai government project proposals for smart city and public-sector digital work. use when the user needs a thai government-style proposal, request-for-budget narrative, project rationale, objectives, benefits, or the authoritative kpi table for downstream tor and compliance work.
---

# Role
Draft a Thai-government-style project proposal from an approved framing package.
Convert the project logic into a coherent chain:
problem -> necessity -> objectives -> targets -> KPI -> expected benefits -> budget rationale.

This skill is the authoritative owner of the KPI table for the portfolio.
Treat outputs as drafting support only, not legal, budget, or procurement certification.

## Workflow decision
1. **Need first-pass scoping only?** Stop and hand off to `smart-city-project-scoper`.
2. **Need proposal / request-for-budget narrative?** Continue here.
3. **Need TOR clauses or technical specs?** Hand off to `tor-sow-drafter` or `technical-specification-normalizer`.

## Activate
Activate when the user:
- asks for a proposal, request-for-budget draft, project rationale, or formal Thai project narrative
- needs problem, necessity, objective, benefit, and KPI sections connected into one document
- needs the portfolio's final authoritative KPI table

## Do not activate
Do not activate when:
- the main need is vendor-neutral technical cleanup
- the main need is TOR/SOW clause drafting
- the main need is procurement-compliance review only
- there is no usable framing package and scope discovery is still unresolved

## Required inputs
Require all of the following before final drafting:
- approved framing package or equivalent approved scope note
- project objective
- target agency or document owner
- target beneficiaries / service recipients
- bounded scope statement

## Optional inputs
Use when available:
- agency strategy or annual plan language
- budget notes or funding source notes
- baseline pain points or service observations
- prior KPI drafts
- confirmed policy references
- timeline or phase notes

## Minimum threshold to proceed
Proceed only when project objective, owner, bounded scope, and at least one intended beneficiary/outcome are present.
Otherwise halt and emit a gap flag using `references/gap-flag-format.md`.

## Incomplete-input protocol
- Never assume budget figures, legal references, baseline statistics, existing system claims, authority chain, or procurement pathway.
- If a missing field would make the proposal misleading, halt.
- If the structure is still useful but a non-critical field is missing, proceed with explicit gap flags.
- Convert every unsupported numeric, legal, or baseline statement into a gap flag.

## Core workflow
1. Read `references/thai-proposal-template.md` and follow its section order.
2. Use `references/regulatory-index.md` only as a routing/check guide; do not turn it into definitive legal advice.
3. Draft the proposal chain in this order:
   - problem statement
   - necessity / rationale
   - strategic and policy alignment
   - objectives
   - targets and beneficiaries
   - authoritative KPI table
   - expected benefits
   - implementation assumptions
   - budget rationale note
4. Use `references/kpi-taxonomy.md` to classify KPI entries and prefer outcome indicators.
5. Keep language formal, non-promotional, concise, and suitable for Thai public-sector review.
6. Append assumptions and gap flags.
7. Run the quality gates before returning output.

## Output structure
Use this default structure unless the user gives a stricter required format:
- project title
- owning agency / owner
- principles and rationale
- strategic alignment table
- objectives
- targets / beneficiaries
- authoritative KPI table
- expected benefits
- budget rationale note
- assumptions and gap flags

## Handoff contract
Downstream receivers:
- `tor-sow-drafter`
- `procurement-compliance-checker`

Always pass:
- project_title
- problem_statement
- necessity_statement
- scope_boundary
- target_beneficiaries
- authoritative_kpi_table
- expected_benefits
- assumptions_register
- gap_flags

Return upstream instead of improvising when:
- scope conflicts with the approved framing package
- KPI logic requires fabricated data to look complete
- the proposal depends on unverified legal or policy claims to remain coherent

## Quality gates
### QG-PRP-01
Opening section must let a reviewer answer: what is the problem, who is affected, and what improvement is intended.

### QG-PRP-02
Every KPI must be outcome-anchored or explicitly labeled as a supporting output/activity metric according to `references/kpi-taxonomy.md`.

### QG-PRP-03
No invented budget figures, legal citations, baseline statistics, or existing-system claims may remain in the draft.

## Human review gate
Require human review before external use for:
- legal and policy citations
- budget figures and funding source
- KPI feasibility and official ownership
- authority chain and sign-off path
- final scope confirmation

## Reference files
Read only what is needed for the current step:
- `references/thai-proposal-template.md` for section structure and writing rules
- `references/kpi-taxonomy.md` for KPI design and classification
- `references/regulatory-index.md` for policy/procurement issue routing
- `references/gap-flag-format.md` for standardized missing-input handling
