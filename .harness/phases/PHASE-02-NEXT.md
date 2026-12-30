# Phase 02 — First picks

## F004 — Add the first picks
**Status**: NOT STARTED
**Depends on**: F001

### Acceptance criteria
- [ ] Nimat chose every resource and its `why`; none is invented by an agent.
- [ ] `resources.json` holds at least one resource; `README.md` is regenerated.
- [ ] `python3 scripts/build_readme.py --check` and `--links` pass.
- [ ] `lastReviewed` is the date of the review.

## F005 — Step-by-step guides
**Status**: COMPLETE
**Depends on**: F001

### Acceptance criteria
- [x] `guides/<slug>/README.md` for harness-bootstrap and agent-skills-kit, listed in `guides/index.json`.
- [x] Each guide follows one example (`guides/examples/shop`), whose tests pass.
- [x] Commands, output and screenshots come from a real run. No personal data in a screenshot.
- [x] The harness guide states the cost and the result of the eval.
- [x] `--check` fails on a missing guide, bad slug, bad date, broken relative link, missing alt text or
      wrong image size, and on a stale README. `--links` covers the links in the guides.
- [x] `resources.json` keeps its shape.

## F006 — Topics for AI, DevOps and learning
**Status**: IN REVIEW
**Depends on**: F001

### Acceptance criteria
- [ ] The topics are AI engineering, DevOps and cloud, and How to learn, each with a one-line `scope`.
- [ ] `--check` fails on a topic without id, title or scope.
- [ ] The README shows the scope and lists each topic easiest first. The issue form offers the same topics.
- [ ] nimat.dev keeps working before and after the merge: it ignores the new field until its F010.

## Phase completion criteria
Every feature above is `COMPLETE` with evidence, and `sh .harness/scripts/verify.sh` is green.
