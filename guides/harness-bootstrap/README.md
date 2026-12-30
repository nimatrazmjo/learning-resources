# Set up a build harness for your coding agent

A coding agent forgets everything between sessions, and it tends to say "done" too early. [harness-bootstrap](https://github.com/nimatrazmjo/harness-bootstrap) adds files to your repo that fix both: the project's state is written down, every feature gets checked by a second agent, and git refuses a commit when the tests fail.

In this guide you add it to a small shop, build a discount code with it, and remove it again.

Tested on 2026-12-30 on macOS with Claude Code 2.1.358, Sonnet 5.6 and harness-bootstrap at commit `b22ede3`. An agent's words differ on every run, so yours won't match mine exactly.

## Is it worth it for you?

It costs more, and on small tasks it didn't help. I ran 10 small tasks once each, with and without the harness:

| | With the harness | Without |
|---|---|---|
| Tasks passed | 10 of 10 | 10 of 10 |
| Average cost | about $1.89 | about $0.10 |
| Average time | 354 s | 30 s |

The agent without the harness passed everything, so this test had no room to show a gain. It doesn't prove that the harness never helps. In an earlier pilot of 2 tasks, the harness runs failed both and the plain runs passed both; I changed the merge permission after that. [All results and their limits](https://github.com/nimatrazmjo/harness-bootstrap/blob/main/evals/value/RESULTS.md) are public.

- **Consider it** when work runs over many sessions, when several people or agents share a repo, or when a wrong "done" is expensive.
- **Skip it** for a script, a prototype or a one-off fix.

## Before you start

You need:

- git, `python3`, `bash` and `jq`
- Node.js 22.20 or newer
- [Claude Code](https://code.claude.com/docs/en/overview), signed in. The harness also works with other agents, but the `/` commands below are for Claude Code.

My whole run cost about $1.09 on the CLI's own estimate.

## 1. Get the example shop

```bash
git clone --depth 1 https://github.com/nimatrazmjo/learning-resources
cp -R learning-resources/guides/examples/shop shop
cd shop
git init -b main
git add .
git commit -m "feat: add example shop"
npm test
```

All 4 tests pass. The shop has one function, `checkout`, which adds up a cart in cents.

## 2. Add the skill

```bash
npx skills add nimatrazmjo/harness-bootstrap -a claude-code
```

If it asks for the installation scope, choose **Project**.

This gives your agent the setup instructions. It doesn't set anything up yet: there is still no `.harness/` folder.

## 3. Ask the agent to set it up

Start `claude` in the `shop` folder. If it was already open, restart it so that it finds the new skill. Then paste:

```text
/harness-bootstrap Set up the build harness around the code in this repo.
Tests: npm test. There is no linter and no TypeScript compiler installed: leave Lint and Typecheck off.
The next feature is a discount code at checkout: SAVE10 takes 10% off the total, rounded to the cent. An unknown code is rejected with an error.
If something is unclear, choose the simplest option and tell me.
```

![Claude Code with the setup prompt typed in: the test command, what to leave off, and the next feature](images/01-prompt.png)

For your own repo, change three things: the test command, any check that already fails, and the next feature.

## 4. Read the report

The agent runs a script that writes the files, then fills them in from your code. This took 79 seconds for the shop.

![The agent's report: 58 files created, git hooks on, two lines to check, the choices it made and the gaps it found](images/02-setup-report.png)

Look for these points:

- **`0 refused, 0 malformed`**: every file was written.
- **The two lines from `.harness/AGENTS.md`**: what the project is, and its stack. Every session reads them, so correct them if they are wrong.
- **Choices**: here it decided how to round and that codes are case-sensitive. Change your mind now, before any code exists.
- **Gaps**: here it says that nothing checks the types.

Then open `.harness/SESSION-CHECKLIST.md` and find the Commands table. Every check reads its command from there:

```text
| Typecheck         | n/a (off: no TypeScript compiler installed) |
| Lint              | n/a (off: no linter installed)              |
| Test (full suite) | `npm test`                                  |
```

## 5. Check it and commit

```bash
sh .harness/scripts/verify.sh
```

```text
skip  Lint (not set in .harness/SESSION-CHECKLIST.md)
skip  Typecheck (not set in .harness/SESSION-CHECKLIST.md)
ok    Test (full suite)
skip  Check boundaries (not set in .harness/SESSION-CHECKLIST.md)
skip  E2E (not set in .harness/SESSION-CHECKLIST.md)
```

`skip` means that you have no such check yet. `FAIL` means that you should fix it before you go on.

You don't need the setup skill any more. Remove it and commit the harness:

```bash
npx skills remove harness-bootstrap
rm skills-lock.json   # only if it lists no other skill
git add .gitignore .harness .claude .github .cursor .windsurf AGENTS.md CLAUDE.md GEMINI.md
git status            # check that only harness files are staged
git commit -m "chore: add build harness"
```

In your own repo, check `.claude`, `.github` and `.cursor` first: they may hold files of yours that don't belong in this commit.

## 6. Build the feature

Close Claude Code and start it again, so that it loads the new files. Then run:

```text
/harness-start
```

It reads the state from the files, runs the checks and tells you the next step. Your first run names the discount code as the feature to build. This screenshot is from a later session, after the feature was built: a new session with no memory still knows where the work stands.

![A new session answers /harness-start with the active feature, the next step and the state of the checks](images/03-harness-start.png)

Now build it:

```text
/harness-feature
```

The agent does this in order:

1. It writes a short contract: what "done" means and which tests prove it. Read it, then approve it. (I had approved the choices in advance, so my run went straight on.)
2. It writes the code and the tests on a branch, `feat/F003`.
3. It starts a second agent, the Checker, which hasn't seen the first agent's reasoning. The Checker runs the tests itself and gives six scores.

![The Checker's scores for the discount code, all 5 of 5 with the verdict PASS, and a problem it left for later](images/04-checker-score.png)

A pass needs an average of 4.0 or more, and no score of 1. A pass is still an agent's opinion, so read the diff yourself.

## 7. Record it

```text
/harness-record
```

This writes the evidence to `.harness/CHANGELOG.md` and commits. With a GitHub remote and the `gh` command, its next steps are to push, open a pull request, review it and ask you before it merges.

My practice repo had no remote, so I told it to stop after the commit. It then left the feature as `IN PROGRESS`, because the harness only calls a feature `COMPLETE` once it is merged.

## 8. See it stop a bad commit

Break an error message on purpose, then try to commit:

```bash
sed -i.bak 's/Unknown product/No product/' src/catalog.ts
git commit -am "refactor: reword error"
```

Git runs the tests, prints the failing one, and ends with:

```text
harness: commit blocked — red, see above. Fix it, then commit.
```

Put the file back:

```bash
git restore src/catalog.ts
rm src/catalog.ts.bak
```

Git hooks are switched on per clone. Claude Code does that when a session starts. If you use another agent, or commit by hand in a fresh clone, run this once:

```bash
git config core.hooksPath .harness/githooks
```

## What it cost

| Step | Time | Estimated cost |
|---|---|---|
| Set up | 79 s | $0.36 |
| Start, build, check, record | 133 s | $0.73 |

This is one run, on Sonnet 5.6; the Checker uses Opus 5.6. Your plan may bill it differently.

## Remove it

In the shop, everything in these paths came from the harness:

```bash
git config --unset core.hooksPath
git rm -r .harness .claude AGENTS.md CLAUDE.md GEMINI.md .github/copilot-instructions.md .cursor/rules/harness.mdc .windsurf/rules/harness.md
git commit -m "chore: remove build harness"
```

In your own repo, don't delete files that you had before. Remove only the harness section from your `AGENTS.md` or `CLAUDE.md`, and only the harness files from `.claude/`.

## If something goes wrong

- **`/harness-bootstrap` isn't found**: start Claude Code in the folder where you ran `npx skills add`, and restart it after the install.
- **Every commit is blocked**: your tests already failed before the harness. Fix them, or write `n/a` in the `Test (full suite)` row for now.
- **The Claude Code hooks do nothing**: check that `jq` is installed.
- **You have several repos, or no Node.js**: the [project README](https://github.com/nimatrazmjo/harness-bootstrap#readme) covers both.

## Next

The harness controls how work gets done. It doesn't know your framework. For that, [add skills and guardrails](../agent-skills-kit/README.md).
