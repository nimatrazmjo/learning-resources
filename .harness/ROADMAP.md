# ROADMAP

All features across all phases, with permanent ids and status. This is the source of truth
for **scope**. Statuses: `NOT STARTED` · `IN PROGRESS` · `BLOCKED` · `IN REVIEW` ·
`COMPLETE` · `DEPRECATED`.

**Progress**: 4 / 6 COMPLETE (67%)

**`deps:`** lists the features that must be `COMPLETE` **and merged to `main`** first, not merely passed on a
branch. A later phase starts only when the completion criteria of the current one pass.

## Phase 01 — Adopted (shipped before the harness)
- [x] **F001** — Resource data, validation and README generator — `deps: none` — `COMPLETE`
- [x] **F002** — CI check and weekly dead-link check — `deps: F001` — `COMPLETE`
- [x] **F003** — Suggest-a-resource issue form — `deps: none` — `COMPLETE`

## Phase 02 — First picks
- [x] **F005** — Step-by-step guides, for harness-bootstrap and agent-skills-kit — `deps: F001` — `COMPLETE`
- [ ] **F006** — Topics for AI, DevOps and learning — `deps: F001` — `IN REVIEW`
- [ ] **F004** — Add the first picks — `deps: F001` — `NOT STARTED`

## Build order
F006 → F004
