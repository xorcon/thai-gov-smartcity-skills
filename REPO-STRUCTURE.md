
# Repo Structure

This repository uses one monorepo for review and implementation, while preserving one-skill-per-package for installation.

## Top-level areas
- `docs/` review, governance, and architecture documentation
- `shared/` canonical references and shared protocols
- `skills/` self-contained source folders for each installable skill
- `scripts/` sync, validation, and packaging helpers
- `dist/` packaged outputs (one folder per skill)
- `.github/workflows/` CI validation and packaging workflows

## Operating rule
Edit shared references under `shared/` first, then run `scripts/sync_shared_refs.py` to update each skill copy before validation or packaging.
