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
**Status**: IN REVIEW
**Depends on**: F001

### Acceptance criteria
- [ ] `guides/<slug>/README.md` for harness-bootstrap and agent-skills-kit, listed in `guides/index.json`.
- [ ] Each guide follows one example (`guides/examples/shop`), whose tests pass.
- [ ] Commands, output and screenshots come from a real run. No personal data in a screenshot.
- [ ] The harness guide states the cost and the result of the eval.
- [ ] `--check` fails on a missing guide, bad slug, bad date, broken relative link, missing alt text or
      wrong image size, and on a stale README. `--links` covers the links in the guides.
- [ ] `resources.json` keeps its shape.

## Phase completion criteria
Every feature above is `COMPLETE` with evidence, and `sh .harness/scripts/verify.sh` is green.
