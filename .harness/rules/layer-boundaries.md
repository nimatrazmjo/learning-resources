# Layer Boundaries

The enforceable rules behind `architecture/ARCHITECTURE.md`. `scripts/SCRIPTS.md` →
check-architecture validates these; a violation fails the build and blocks "done." These are
import-direction rules — dependencies point one way only.

## Boundaries
One script and one data file: there are no layers to separate, so the Check boundaries row is `n/a`. In review:

1. `scripts/build_readme.py` uses the standard library only. CI installs nothing.
2. `validate()` and `render()` do no I/O.

Write checkable rules here when a second module appears.
