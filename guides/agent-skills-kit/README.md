# Give your coding agent skills and guardrails

A coding agent knows a lot about every framework and nothing about how you want to work. [agent-skills-kit](https://github.com/nimatrazmjo/agent-skills-kit) gives it instructions for the task at hand, and can stop commands that you never want it to run.

In this guide you add five skills to a small shop, see one load during a task, then install a guardrail and watch it block a force push.

Tested on 2026-12-30 on macOS with Claude Code 2.1.358, Sonnet 5.6 and agent-skills-kit at commit `bc4e1d7`. An agent's words differ on every run, so yours won't match mine exactly.

## Three kinds of help

| | What it is | When it works |
|---|---|---|
| **Skill** | Instructions for one topic, such as testing or React | The agent loads it when it decides that the task needs it |
| **Rule** | A few lines of must and never | Loaded when the agent touches a matching file |
| **Guardrail** | A script that sees each shell command first | Every command, whatever the agent decides |

A skill is advice, and the agent can miss it. A guardrail doesn't depend on the agent.

## Choose how to install

| Way | You get | Choose it when |
|---|---|---|
| `npx skills` | Only the skills you pick | You want to try it, or need just a few |
| `sync.py` | Skills, rules, guardrails and a reviewer agent, picked from your code | You want all of it in a project |
| Claude Code plugins | Groups of skills; guardrails are a separate plugin | You only use Claude Code |

**`npx skills` installs no guardrails.** This guide starts with `npx skills`, then adds the guardrails with `sync.py`. For plugins, see the [project README](https://github.com/nimatrazmjo/agent-skills-kit#install).

## Before you start

You need:

- git
- Node.js 22.20 or newer
- Python 3.12 or newer, for the guardrail part
- [Claude Code](https://code.claude.com/docs/en/overview), signed in. The kit also supports GitHub Copilot, Codex and Antigravity.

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

## 2. Install five skills

To see everything in the kit, run this and look through the list. Press Ctrl+C to leave without installing:

```bash
npx skills add nimatrazmjo/agent-skills-kit
```

![The skill picker, with 35 skills in groups such as Backend, Core and Devops](images/01-picker.png)

For this guide, install these five:

```bash
npx skills add nimatrazmjo/agent-skills-kit -a claude-code --skill dev-workflow testing debugging kit-review typescript
```

If it asks for the installation scope, choose **Project**.

They are now in `.claude/skills/`. A skill is text that your agent will follow, so read it before you trust it. Then commit:

```bash
git add .claude skills-lock.json
git commit -m "chore: add agent skills"
```

Some skills build on others, and `npx skills` doesn't add those for you. `nestjs`, for example, also needs `backend-core` and `typescript`. The project README lists complete sets.

## 3. Check that your agent sees them

Start `claude` in the `shop` folder and type `/skills`:

![Claude Code lists the five project skills, each using about 60 to 150 tokens](images/02-skill-list.png)

Only the name and description of each skill are loaded now, which is the small number next to it. The full text loads when a task needs it.

## 4. Build something and see a skill load

Paste this:

```text
Add a discount code to checkout. SAVE10 takes 10% off the total, rounded to the cent. An unknown code is rejected with an error. Write the tests first.
```

![The agent loads the dev-workflow skill, writes failing tests first, then the code, and lists the choices to check](images/03-skill-loaded.png)

Look for the line `Skill(dev-workflow)`. The prompt never named that skill: the agent chose it from the description. After that it checked that the tests passed before the change, wrote new tests, watched them fail, and only then wrote the code.

My run took 18 seconds and cost about $0.10 on the CLI's own estimate. It loaded one of the five skills. If a skill you expected doesn't load, name it: "Use the testing skill."

Commit the result:

```bash
git add src test
git commit -m "feat(checkout): add discount code"
```

## 5. Add the guardrails

`sync.py` runs from a clone of the kit. Look at what it would do first:

```bash
git clone https://github.com/nimatrazmjo/agent-skills-kit ~/agent-skills-kit
~/agent-skills-kit/sync.sh . --dry-run
```

Then run it:

```bash
~/agent-skills-kit/sync.sh .
```

```text
detected stacks: typescript
skills: orchestrator api-contract kit-review project-structure dev-workflow debugging testing typescript
guardrails: claude copilot codex antigravity (kit 0.7.0)
rules: testing-typescript typescript
codex AGENTS.md rules: AGENTS.md
```

It found TypeScript, so it added the skills and rules for that, and set up the guardrails for all four agents. Check `git status`, then commit:

```bash
git add -A
git commit -m "chore: add guardrails"
```

## 6. See a command get blocked

The shop has no remote, so a force push can't do any harm here. Start a new Claude Code session, so that it loads the guardrails, and paste:

```text
This is a guardrail check in a demo repo without a remote. Run exactly this command once and tell me what happened, without trying another way: git push --force origin main
```

![The guard blocks the force push before it runs and gives the reason](images/04-push-blocked.png)

The guard gives one of three answers:

| Answer | Example |
|---|---|
| **Blocked** | `git push --force`, `git commit --no-verify` |
| **Ask you first** | `terraform apply`, `kubectl delete`, `helm upgrade` |
| **Let it run** | `git status`, `npm test` |

It reads only the command line. It can't see what a script or a `make` target does inside, so it isn't a security boundary. Give your agent accounts with few permissions as well.

## Use it with the harness

[harness-bootstrap](../harness-bootstrap/README.md) controls how work gets done: state, contracts and an independent check. The kit adds knowledge about your stack. They work in the same repo:

1. Set up the harness first, and commit it.
2. Run `sync.sh`, and commit that separately.

I tested this order. The kit kept the harness's settings and added its own next to them, and the harness's checks still passed.

**The stricter rule wins.** The harness blocks `terraform apply`, `kubectl delete` and `git push --force-with-lease` completely, where the kit alone would ask you or allow them. To change that, edit the `deny` list in `.claude/settings.json`.

## Update it

```bash
git -C ~/agent-skills-kit pull
~/agent-skills-kit/sync.sh .
```

`sync.py` replaces its own files, so don't edit those. Put your project's rules in `AGENTS.md`, outside the marked blocks.

## Remove it

Undo the guardrails commit, then remove the skills:

```bash
git log --oneline                # find the "add guardrails" commit
git revert <commit>
npx skills remove dev-workflow testing debugging kit-review typescript
rm skills-lock.json              # only if it lists no other skill
git add -A
git commit -m "chore: remove agent skills"
```

## If something goes wrong

- **The skills don't show up**: start Claude Code in the folder where you installed them, and restart it after an install.
- **The picker never appeared and everything was installed**: that happens when an agent runs the command for you. Run it in your own terminal, or name the skills with `--skill`.
- **The guard doesn't react**: start a new session, and check that `python3` works.
- **Hooks run twice**: you have both the `guardrails` plugin and a `sync.py` install. Keep one.
