# Phase 01 — Adopted

Shipped before the harness. Trusted only as far as `ADOPTION.md` says; changing one puts it through
the whole loop.

## F001 — Resource data, validation and README generator
**Status**: COMPLETE
**Depends on**: none
**Code**: `resources.json`, `scripts/build_readme.py`

## F002 — CI check and weekly dead-link check
**Status**: COMPLETE
**Depends on**: F001
**Code**: `.github/workflows/ci.yml`

## F003 — Suggest-a-resource issue form
**Status**: COMPLETE
**Depends on**: none
**Code**: `.github/ISSUE_TEMPLATE/suggest-resource.yml`
