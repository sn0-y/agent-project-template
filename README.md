# Agent Project Template

A GitHub template for running software projects with AI coding agents (Claude Code, Codex,
Antigravity) the way a careful team would: spec first, small reviewed pull requests, evidence
for every claim, and GitHub as the single tracker from intake to retro.

It packages two things:

- **[PROJECT_METHOD.md](PROJECT_METHOD.md)**: a seven-phase method (Intake, Define, Design, Plan,
  Build, Release, Maintain) with gates, EARS requirements, fixed appetites and ADRs, adapted so
  every record lives either in the repo or on GitHub.
- **An agent workflow generated for your stack**: short skills for each job, hooks for every
  supported agent, isolated worktrees with their own test services, a two-tier verify gate,
  git hooks and CI. Nothing is tied to one language.

## Quick start

```sh
gh repo create my-project --template sn0-y/agent-project-template --private --clone
cd my-project
python3 .agents/bin/project init
```

Run `init` yourself: it asks a few questions (name, skill prefix, stack, UI, test services, review bot, CI runner)
that an agent shouldn't guess. Then it:

- writes `.agents/project.json`, the one file that adapts the workflow to your stack
- generates the skills in `.agents/skills/` (linked into `.claude/skills/`):
  `<prefix>-usage`, `-define`, `-quick`, `-task`, `-verify`, `-review`, `-handoff`, `-release`, `-audit`, `-loop`, `-debug`, `-converge`,
  and `-ui-check` if the project has a UI
- generates `AGENTS.md` (with `CLAUDE.md` and `GEMINI.md` pointing at it), the hook config for
  Claude Code, Codex and Antigravity, and `.github/workflows/verify.yml`
- creates the GitHub labels, a pinned **Build gate** issue and an **Intake** issue
- installs a self-hosted CI runner on this machine or over SSH, if you want CI on your own server
  ([details](.agents/README.md#your-own-ci-runner))

If a client or product name must stay out of the repo, check the project and repo names now: Git
history keeps them. Then commit and push that bootstrap commit, protect the default branch (see
[.agents/README.md](.agents/README.md#owner-controls)) and start the first agent session
from a worktree:

```sh
.agents/bin/workspace new define/intake ../my-project-intake
```

Ask the agent to use `<prefix>-define` for Intake. Then take the phases one at a time:

| Phase | The agent stops with | You |
| --- | --- | --- |
| Intake | The filled-in issue and setup questions | Answer, then comment go |
| Define | Clarify questions, then the spec PR | Answer, then merge |
| Design | Decisions, and a clickable prototype if there is a UI | Accept and approve |
| Plan | Milestones, tasks and a table of waves | Approve |
| Build | One pull request per task | Merge, wave by wave |

If tasks appear before you have answered the questions, stop the session: that plan will be redone.

Later milestones can be quicker. Say `Use <prefix>-quick:` and a few lines of scope. You get one page with questions,
assumptions and tasks, and reply "go", or "go and loop" to start building.

Non-interactive: `python3 .agents/bin/project init --yes --name "My Project" --stack python --no-ui --review-bot none`.

## Stacks

Presets set sensible checks and CI steps for **Bun**, **Node (npm)**, **pnpm**, **Python (uv)**,
**Go** and **Rust**, or **later** to start with no checks and pick the stack during Design.
Checks stay NOT RUN until the manifest they need (`package.json`, `pyproject.toml`…) exists, so
docs-only commits work from day one. Change anything in `.agents/project.json` and run
`.agents/bin/project render`; see the [reference](.agents/README.md#agentsprojectjson).

## What a session looks like

1. `<prefix>-usage` reads the quota window; the session stays under the limit and never starts work it cannot finish before reset.
2. `.agents/bin/waves` shows what can run side by side. `<prefix>-task` picks a ready issue from the open milestone, claims it on GitHub and starts a clean linked worktree.
3. The agent implements against the issue's EARS criteria, then `<prefix>-verify` runs the task gate through a credential-free wrapper and walks a checklist of every surface the change can reach.
4. `<prefix>-review` opens a PR with an evidence table, waits for CI and the review bot, resolves every finding. The owner merges. The next `workspace new` removes the merged worktree, its test services and its branches, and closes the finished issues.
5. When a milestone closes, `.agents/bin/audits` picks one cleanup that is due, such as slow CI, flaky tests or stale issues, and `<prefix>-audit` runs it. The agent may merge its own low-risk fixes; [turn that off](.agents/README.md#agentsprojectjson) if you want.
6. To work through a milestone overnight, `<prefix>-loop` lets Claude lead a pool of two other models in T3 Code. You review one pull request at the end ([setup](.agents/README.md#unattended-loop)).
7. Unfinished work ends with a `<prefix>-handoff` comment so the next session never starts cold.

## Requirements

Git, Python 3.9+, the GitHub CLI signed in, and Docker Compose v2 if you use test services.
Linux, macOS or WSL.

## License

[MIT](LICENSE)
