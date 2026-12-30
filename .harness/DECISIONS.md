# DECISIONS — decision log

Indexes the architecture ADRs (`architecture/decisions/`) and records lighter decisions that
don't need a full ADR. Don't relitigate a decision here without a new one that supersedes it.

## Format
```
DEC-00N (<YYYY-MM-DD>): <decision, stated plainly>. — <why> [ADR-XXXX if applicable]
```

<!-- decisions go below -->
DEC-001 (2026-12-30): Guides live in `guides/` with their own `index.json`, not in `resources.json`. — One bad row in `resources.json` makes nimat.dev reject the whole file.
DEC-002 (2026-12-30): F005 goes before F004. — Nimat's decision.
DEC-003 (2026-12-30): Three topics, and no "Full stack". F006 goes before F004. — Nimat's decision: the focus is AI, DevOps and learning.
