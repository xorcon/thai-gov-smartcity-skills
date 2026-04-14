
# Workflow Map

## Primary sequence
`smart-city-project-scoper` -> `government-proposal-writer` -> `tor-sow-drafter` -> `procurement-compliance-checker`

## Technical normalization path
`technical-specification-normalizer` can run after scoping and before TOR drafting.
It may also run in parallel with proposal drafting when raw vendor language exists in the source pack.

## Upstream returns
Critical contradictions found by `procurement-compliance-checker` are returned to the owning upstream skill using `shared/protocols/upstream-return-protocol.md`.
