# CHANGELOG — completed implementation, with evidence

Newest first. One entry per feature that reached `COMPLETE`. An entry is not valid without
reproducible evidence (see `verification/acceptance-evidence.md`). The `Proof:` line goes in with the commit
that writes `COMPLETE` to `ROADMAP.md`, after the merge.

## Template
```
## <YYYY-MM-DD> — <FID> <feature name> — COMPLETE
Branch/commit: <branch> @ <sha>   PR: <url>   CI: <green + link>
Evidence:
  - <exact command> -> <result / test id / artifact path>
  - full suite: <command> -> <N passed, 0 failed> (no regressions)
  - e2e: <command> -> <scenarios passed / N-A not user-facing> (trace: .harness/evidence/<FID>/)
  - edge cases: <the applicable edge-cases.md categories covered, by test>
Evaluator: acceptance=_ correctness=_ boundaries=_ modularity=_ evidence=_ simplicity=_ => avg _._
Proof: <FID> PASS
Notes: <anything the next agent should know>
```

<!-- entries go below, newest first -->

## 2026-12-30 — F003 Suggest-a-resource issue form — COMPLETE
Evidence: adopted (pre-harness); baseline check green (`python3 scripts/build_readme.py --check` -> ok). Code: `.github/ISSUE_TEMPLATE/suggest-resource.yml`
Proof: F003 ADOPTED

## 2026-12-30 — F002 CI check and weekly dead-link check — COMPLETE
Evidence: adopted (pre-harness); baseline check green (`python3 scripts/build_readme.py --check` -> ok). Code: `.github/workflows/ci.yml`
Proof: F002 ADOPTED

## 2026-12-30 — F001 Resource data, validation and README generator — COMPLETE
Evidence: adopted (pre-harness); baseline check green (`python3 scripts/build_readme.py --check` -> ok). Code: `resources.json`, `scripts/build_readme.py`
Proof: F001 ADOPTED
