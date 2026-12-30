# DATA MODEL

> Optional by archetype (`ARCHETYPES.md`): applies to data/app and Airflow projects; a
> DevOps/IaC or pure-tooling repo may mark this "N/A — no persistent domain model."

One file, `resources.json`: `lastReviewed` (YYYY-MM-DD), `topics` (`id`, `title`), `resources`. The fields
and allowed values are `TEXT` and `ENUMS` in `scripts/build_readme.py`; `featured` is a boolean.

Invariants, enforced by `validate()`: unique resource ids, topic ids and urls; urls use https; every
`topic` exists. Ids are slugs, without a type prefix.
