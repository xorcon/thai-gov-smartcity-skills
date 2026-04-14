
# Reference Duplication Strategy

This repository uses **canonical shared references + version-locked per-skill copies**.

## Why
- reviewers and implementers need a single source of truth
- packaged skills need self-contained `references/` folders
- installation is easier when each skill can be uploaded independently

## Rule
Edit under `shared/` first, then run `scripts/sync_shared_refs.py` before validation or packaging.

## Drift policy
Per-skill copies must remain byte-identical to canonical shared files unless a file is intentionally skill-specific and documented as such.
