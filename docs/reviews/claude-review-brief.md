# Review Brief for Claude.ai

## Purpose
Review this Smart City skill portfolio source as a **design and readiness review**, not as a full rewrite task.

The portfolio is intended for Thai public-sector Smart City / Government Digital consulting work, especially for:
1. project framing and budget-request documents
2. TOR / SOW / scope drafting
3. procurement / governance / document-quality review

This package is currently **source-complete for review** but is **not yet intended as a final packaged skill release**.

## What is in scope for review
Review the package for:
- portfolio architecture quality
- realism for Thai public-sector usage
- role clarity across the 5 skills
- activation boundaries and overlap risk
- handoff logic and authority ownership
- quality gate quality and testability
- incomplete-input protocol realism
- reference-library sufficiency and structure
- portfolio-wide consistency of terminology and logic
- build readiness for the next implementation round

## What is not in scope
Do **not**:
- package the skills
- turn this into a final distribution zip
- invent legal citations, procurement thresholds, or agency-specific rulings
- rewrite the entire portfolio from scratch unless a severe structural issue requires it
- convert draft-review support language into legal/procurement certification language

## Critical portfolio rules that must be preserved
These are intentional design constraints. Flag if they are unclear or weakly implemented, but do not remove them casually.

1. `government-proposal-writer` is the authoritative owner of the KPI table.
2. `technical-specification-normalizer` is the authoritative owner of brand-lock detection and vendor-neutral transformation.
3. `tor-sow-drafter` must consume only approved scope + normalized requirements; it must not re-normalize raw vendor language.
4. `procurement-compliance-checker` is the terminal gate and must send critical contradictions back upstream.
5. All AI outputs are drafting/review support only, not legal or procurement certification.
6. The portfolio must not assume budget figures, legal references, procurement pathway, baseline statistics, existing system claims, or authority chain.

## Regulatory and domain framing to respect
The design is intentionally aligned to Thai public-sector practice and should remain compatible with:
- National Strategy 20 Years
- Thailand Digital Government Development Plan
- TOR writing guidance emphasizing inspectability, specificity, fair competition, and non-brand-locking
- vendor-neutral requirements and testable acceptance criteria

Review whether the current source reflects these principles with implementation realism.

## Files to review first
Start with these in order:
1. `README.md`
2. `SOURCE-MANIFEST.md`
3. all five `SKILL.md` files
4. embedded `references/` files used by each skill

## Review questions
Please answer these questions explicitly.

### A. Portfolio architecture
1. Does the 5-skill portfolio have a coherent and realistic workflow?
2. Are there any missing roles, duplicated responsibilities, or weak boundaries?
3. Is the sequencing logic strong enough for real implementation?
4. Are there any hidden circular dependencies or handoff ambiguities?

### B. Skill trigger and boundary quality
5. Are `Activate` / `Do not activate` sections mutually clear enough?
6. Is there still trigger overlap that may cause the wrong skill to fire?
7. Are minimum thresholds realistic, too strict, or too weak?

### C. Handoffs and authority ownership
8. Is KPI authority assigned clearly and consistently?
9. Is brand-lock authority assigned clearly and consistently?
10. Does the compliance checker truly behave like a terminal gate?
11. Are upstream return conditions strong enough and correctly assigned?

### D. Reference library quality
12. Are the current references sufficient for a next implementation round?
13. Are any critical reference files missing, under-specified, or misplaced?
14. Should any guidance move from SKILL.md into references, or from references into SKILL.md?

### E. Quality gates and review logic
15. Are the quality gates binary and testable enough?
16. Which gates are too vague to be operational?
17. Which gates are likely to create false confidence?
18. Are human review gates placed correctly?

### F. Thai public-sector realism
19. Does the portfolio feel usable in Thai government / quasi-government document workflows?
20. Are proposal/TOR/compliance patterns realistic enough for public-sector drafting support?
21. Are there any areas where the package sounds correct but would likely fail in practice?

### G. Release readiness
22. Is this package ready for a Codex implementation pass?
23. What should be fixed before packaging?
24. What can wait until post-build iteration?

## Requested output format
Please structure your response as follows:

1. **Executive verdict**
   - Go for implementation pass
   - Conditional go
   - Hold

2. **Top 5 portfolio-wide findings**
   - highest leverage issues first

3. **Findings by severity**
   - Critical
   - Major
   - Moderate
   - Minor

4. **Per-skill review**
   - smart-city-project-scoper
   - government-proposal-writer
   - technical-specification-normalizer
   - tor-sow-drafter
   - procurement-compliance-checker

5. **Reference-library review**
   - what is strong
   - what is missing
   - what should be tightened

6. **Concrete revision list before Codex handoff**
   - prioritized
   - actionable
   - specific to files or sections where possible

## Review style preference
Prefer:
- direct criticism over polite generalities
- implementation realism over elegant wording
- contradiction hunting over copyediting
- design integrity over unnecessary expansion

Assume the next step after your review will be a Codex implementation/refinement pass.
