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

## 2026-12-30 — F006 Topics for AI, DevOps and learning — COMPLETE
PR: #4, merged as `381e2cd`   CI: green
Evidence:
  - `sh .harness/scripts/verify.sh` -> Test (full suite) ok; other rows n/a
  - `validate()` names the topic and the field when id, title or scope is missing; `render()` lists a topic easiest first
  - nimat.dev works with the old and the new file, with and without picks (Checker)
Evaluator: acceptance=5 correctness=5 boundaries=5 modularity=5 evidence=3 simplicity=5 => avg 4.7, PASS
Proof: F006 PASS
Notes: a topic that isn't an object fails with a traceback, not a message.

## 2026-12-30 — F005 Step-by-step guides — COMPLETE
PR: #2, merged as `f404d86`   CI: green
Evidence:
  - `sh .harness/scripts/verify.sh` -> Test ok (README and guide checks, shop 4 passed); other rows n/a
  - `python3 scripts/build_readme.py --links` -> ok
  - `--check` on broken copies fails for: missing guide, bad slug, bad date, broken link (plain, titled, nested
    brackets), missing alt text, wrong image size, malformed index, stale README
  - e2e: N/A, no user interface here; nimat.dev F008 renders the guides
Evaluator round 1: acceptance=3 correctness=3 boundaries=5 modularity=5 evidence=3 simplicity=5 => avg 4.0, REVISE
Evaluator round 2: acceptance=5 correctness=4 boundaries=5 modularity=5 evidence=4 simplicity=5 => avg 4.7, PASS
Proof: F005 PASS

## 2026-12-30 — F003 Suggest-a-resource issue form — COMPLETE
Evidence: adopted (pre-harness); baseline check green (`python3 scripts/build_readme.py --check` -> ok). Code: `.github/ISSUE_TEMPLATE/suggest-resource.yml`
Proof: F003 ADOPTED

## 2026-12-30 — F002 CI check and weekly dead-link check — COMPLETE
Evidence: adopted (pre-harness); baseline check green (`python3 scripts/build_readme.py --check` -> ok). Code: `.github/workflows/ci.yml`
Proof: F002 ADOPTED

## 2026-12-30 — F001 Resource data, validation and README generator — COMPLETE
Evidence: adopted (pre-harness); baseline check green (`python3 scripts/build_readme.py --check` -> ok). Code: `resources.json`, `scripts/build_readme.py`
Proof: F001 ADOPTED
