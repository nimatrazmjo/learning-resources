# ARCHITECTURE

> Define this AFTER you have the requirement. Start from the closest shape in `ARCHETYPES.md` and
> adapt. Not every project needs `DATA_MODEL.md` or `API_SURFACE.md` — delete or mark them N/A for
> infra/tooling repos.

Archetype D (docs / single artifact). `resources.json` -> `validate()` and `render()` in
`scripts/build_readme.py`, both without I/O -> `main()`, which reads, writes and exits.

- `README.md` is generated. Never edit it by hand; CI fails when it is stale.
- `guides/` holds the guides, listed in `guides/index.json`. nimat.dev renders them from `main` too. The two
  indexes are separate, so an error in one leaves the other alone.
- `resources.json` on `main` is a public contract: nimat.dev checks its shape at runtime and rejects the
  whole file when one entry is wrong.
