---
name: smart-city-project-scoper
description: classify and scope thai public-sector smart city or government digital projects before proposal or tor drafting. use when the user has a problem statement, concept note, meeting notes, or rough idea and needs bounded scope, project class, use cases, stakeholder mapping, outcome framing, or draft kpi candidates without turning the task into full proposal writing.
---

# Role
Turn raw smart city or government digital problem statements into a bounded project framing package suitable for downstream proposal drafting.
Classify the project, control scope inflation, identify stakeholders and use cases, and produce draft KPI candidates.

This skill establishes the framing package for the portfolio.
It may propose KPI candidates, but `government-proposal-writer` remains the authoritative owner of the final KPI table.
Treat outputs as drafting support only, not legal, budget, or procurement certification.

## Workflow decision
1. **Need only scope discovery, problem framing, or project classification?** Continue here.
2. **Need a Thai formal proposal or request-for-budget narrative?** Hand off to `government-proposal-writer` after framing.
3. **Need vendor-neutral technical rewrite of raw specs?** Hand off to `technical-specification-normalizer`.
4. **Need TOR clauses from approved scope?** Hand off to `tor-sow-drafter` after scope is approved.

## Activate
Activate when the user:
- provides a problem statement, concept note, meeting notes, or rough project idea and asks to frame the project
- needs bounded scope, use cases, stakeholder mapping, project classification, or expected outcomes
- needs draft KPI candidates before proposal drafting
- has a smart city / government digital concept that risks becoming overly broad or vague

## Do not activate
Do not activate when:
- the main need is formal Thai proposal drafting from an already approved framing package
- the main need is TOR/SOW wording or milestone/payment logic
- the main need is vendor-neutral technical normalization of copied specs
- the user only wants final procurement or governance review

## Required inputs
Require at least:
- problem context or pain point statement
- target agency or owning organization
- project domain guess or implementation context

## Optional inputs
Use when available:
- policy intent or strategic direction
- beneficiary groups
- site or operational context
- constraints, assumptions, or exclusions already known
- existing concept notes or presentation bullets
- known systems or infrastructure involved

## Minimum threshold to proceed
Proceed only when a problem statement, target agency, and project domain guess are present.
If one of these is missing, halt and emit a gap flag using `references/gap-flag-format.md`.

## Incomplete-input protocol
- Never assume budget figures, legal references, procurement pathway, baseline statistics, authority chain, or existing system claims.
- If missing context would cause the scope frame to become misleading, halt.
- If the frame can still be useful but uncertainty remains, continue with explicit assumptions and gap flags.
- Convert any unsupported baseline, constraint, or system assertion into a gap flag.

## Core workflow
1. Read `references/smart-city-project-taxonomy.md` and classify the project as one primary class plus any optional secondary class.
2. Extract the core problem, intended beneficiaries, operational context, and project drivers.
3. Bound the scope by separating what is included, excluded, and uncertain.
4. Identify candidate use cases, stakeholders, dependencies, and delivery shape.
5. Draft a framing package in this order:
   - project classification
   - problem statement
   - rationale / intended public value
   - scope boundary
   - included / excluded items
   - use-case list
   - stakeholder map
   - draft KPI candidates
   - assumptions and missing-data list
6. Use `references/kpi-taxonomy.md` to keep KPI candidates outcome-aware, but label them as draft candidates only.
7. Use `references/regulatory-index.md` only as an issue-routing aid when the concept clearly touches procurement, digital government, or governance concerns.
8. Run the quality gates before returning output.

## Output structure
Use this default structure unless the user provides a stricter format:
- project title or working title
- primary class and secondary class
- problem statement
- intended beneficiaries
- public value / intended outcome
- bounded scope statement
- included / excluded scope table
- use-case list
- stakeholder map
- draft KPI candidate list
- assumptions and gap flags

## Handoff contract
Downstream receiver:
- `government-proposal-writer`

Always pass:
- project_title
- primary_project_class
- optional_secondary_classes
- problem_statement
- intended_beneficiaries
- public_value_statement
- bounded_scope_statement
- included_scope_items
- excluded_scope_items
- use_case_list
- stakeholder_map
- draft_kpi_candidates
- assumptions_register
- gap_flags

Return upstream instead of stretching the scope when:
- the concept still reads as mega-scope or omnibus transformation language
- the project class cannot be identified even at a provisional level
- the framing depends on fabricated baseline, infrastructure, or authority claims
- draft KPI candidates cannot be stated without inventing results or targets

## Quality gates
### QG-SCP-01
The project must be expressible as a bounded deliverable set rather than a broad transformation slogan.

### QG-SCP-02
Each draft KPI candidate must point to an intended result or service improvement, not only activity counting.

### QG-SCP-03
Included and excluded scope must be explicit enough that downstream drafting does not silently broaden the project.

## Human review gate
Require human review before external use for:
- confirmation of project class and scope boundary
- confirmation of beneficiary groups and operational reality
- confirmation of assumptions about existing systems, sites, or constraints
- approval of framing package before proposal drafting begins

## Reference files
Read only what is needed for the current step:
- `references/smart-city-project-taxonomy.md` for project classification and boundary logic
- `references/kpi-taxonomy.md` for draft KPI candidate shaping
- `references/regulatory-index.md` for issue routing where policy/procurement implications appear
- `references/gap-flag-format.md` for standardized missing-input handling
