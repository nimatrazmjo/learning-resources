# ADOPTION — existing-repo discovery

Records how (and whether) this harness was attached to a pre-existing codebase.

**Adopted work is trusted only as far as the baseline suite proves.** A feature whose evidence says
"adopted (pre-harness)" was not built under the loop. The moment you change it, it goes through the
whole loop (sprint contract → Maker → verify → Checker) and earns real evidence.

## Mode
ADOPT

## Discovery
- **Adopted on**: 2026-12-30 — harness attached to an existing codebase.
- **Stack / toolchain**: JSON + one Python 3 script, standard library only; GitHub Actions.
- **Archetype**: D (docs / single artifact): the product is a data file and a generated README.
- **Baseline at adoption**: `python3 scripts/build_readme.py --check` -> ok.
- **What the tree doesn't show**: `README.md` is generated; nimat.dev reads `resources.json` from `main`.
- **Boundaries codified**: none; one script.
- **Reconstructed roadmap**: F001–F003 `COMPLETE` (adopted); F004 is next, from the README's "I'm choosing the
  first picks now" and the empty `resources` list.

## Gaps / risks found during adoption
- The check has only run on an empty list; F004 is its first real data.
- `validate()` doesn't check that a topic has a `title`: a missing one ends in a KeyError, not a message.
