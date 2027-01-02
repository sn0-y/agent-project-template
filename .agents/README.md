# Agent setup

Linux, macOS or WSL with Git, Python 3.9+ and the GitHub CLI. Docker Compose v2 when the
project has test services. Review hook commands before trusting a checkout.

## Daily use

From the main checkout:

    .agents/bin/workspace new feat/issue-123 ../myproject-123
    cd ../myproject-123
    .agents/bin/workspace check
    .agents/bin/workspace fast

`new` makes a linked worktree from the default branch and runs `setup`, which points this
worktree's Git hooks at `.agents/bin` (worktree config only) and starts its own services.
For a worktree created by another tool, run `.agents/bin/workspace setup` in it before
starting an agent. Open the directory in Claude Code, Codex or Antigravity, confirm the
project hooks in `/hooks` and approve only the reviewed commands. Restart after hook changes.

Stage only intended files. The commit hook rejects unstaged changes and untracked files so
verification sees exactly the staged content. Run `.agents/bin/test-hooks` to exercise the
adapters without a model.

### Cleaning up after a merge

`.agents/bin/workspace sweep` removes worktrees whose pull request has merged, also those of other
sessions. `workspace new` never removes anything. For each merged worktree sweep deletes the test
containers, networks and volumes, the worktree, the local branch, and the origin branch if GitHub
hasn't already. It prints what it removed and why anything stayed.

**Ignored files such as `tmp/`, screenshots and test results go with the worktree, even if it is still
open in an editor.** Move what you want to keep, or run `git worktree lock PATH`.

A worktree stays when its branch has an open pull request or none, has commits that weren't in the
merged pull request, has uncommitted or untracked files, is locked, or is the one you are in. Without
an answer from GitHub or Docker it stays too. An origin branch stays if it has newer commits or an
open pull request targets it. Sweep needs the GitHub CLI.

Then it closes finished issues: those a merged pull request closes, those with every criterion ticked after a
pull request that mentions them merged, and epics whose sub-issues are all closed. Issues labelled `gate`,
`needs-owner`, `intake` or `decision` stay, and so does one that was reopened. It lists issues that may be done
but need a look. To see what it would do, run `python3 .agents/bin/leftovers.py --dry-run`.

To drop unmerged work, run `.agents/bin/workspace clean` in the worktree and then `git worktree remove`.
`clean` deletes only this checkout's containers and volumes.

`project init` also turns on GitHub's own "Automatically delete head branches". In a project that
already exists, `.agents/bin/project github` turns it on.

For a terminal session, launch the agent through the wrapper so it starts without inherited
API keys: `.agents/bin/workspace exec claude`, `.agents/bin/workspace exec codex` or
`.agents/bin/workspace exec agy --sandbox`. These rely on the client's existing login. A
desktop app session inherits whatever credentials the app has; start the app itself from a
clean environment or use a wrapped CLI. Git hooks cannot sanitize a parent process.

## `.agents/project.json`

The single place that makes the workflow fit a stack. After editing it run
`.agents/bin/project render`, which regenerates the skills, `AGENTS.md`, agent hooks and
`.github/workflows/verify.yml`. Text below a `keep: project notes` line survives rendering.
A skill's optional parts come from `.agents/templates/skills/SKILL/PART.md`; the skill links each one with the condition for opening it.

| Key | Meaning |
| --- | --- |
| `name`, `slug` | Project name and the skill prefix (`<slug>-task`) |
| `default_branch` | Protected branch; PRs target it, pre-push refuses it |
| `checks[]` | `name`, `run` (bash; `{base}` is the merge base), `gates` (`fast`, `full`), optional `when_exists` (file that must exist), `when_changed` (regex; fast gate skips when the diff misses it), `needs` (env vars that must be set, else BLOCKED), `exclusive` (true for browser suites and other heavy checks: one at a time across this machine's worktrees), `ci_once` (on a pull request the full CI job leaves it to the fast job; ignored when the fast gate is scoped to the diff), `reuse` (locally, a pass on exactly the same files within an hour counts again; use it for checks whose only result is pass or fail, not for installs or builds) |
| `ci.setup[]` | GitHub Actions steps (`uses`, `with`, `run`, `name`) that install the toolchain |
| `ci.runner` | Label of your own CI runner; blank for GitHub's machines. Change it with `project runner --label` |
| `services.compose_file` | Compose file for per-worktree test services. Host ports are rebound to random `127.0.0.1` ports, `container_name` and restart policies are removed |
| `services.env` | Env vars for checks. `{service:port}` becomes the mapped host port, `{slot:N}` a port unique to this checkout, `{compose}` the compose command |
| `services.setup[]` | Commands run after services start, e.g. `{compose} exec -T postgres createdb -U postgres app_test` |
| `workspace.pass_env` | The only host variables checks inherit |
| `workspace.env` | Fixed variables for checks |
| `workspace.max_sessions` | Most agent sessions at once on this machine; caps each wave |
| `guard.deny[]` | `pattern`, `reason`, `example` for commands agents may not run. `test-hooks` asserts every example is refused |
| `guard.protected_paths[]` | Regexes for owner-only files the commit hook refuses (migrations, generated clients) |
| `ui` | `enabled` adds the `-ui-check` skill; `paths`, `widths`, `browsers` (the only ones checked) |
| `review` | `bot` login that reviews PRs (`none`: human or fresh-session review; blank: undecided, and `status` warns if a bot comments), `rerun` comment, `local` command that reviews the branch when the bot doesn't |
| `audits` | `merge` (default true): agents may merge their own low-risk audit PRs. Optional limits: `full_minutes` (10), `reruns` in 30 days (3), `open_items` (25), `stale_days` (30), `changed_lines` (3000), `again_days` (30) |
| `loop` | The unattended loop. `workers[]`: `name`, `models` (names to look for, best first), `usage` (flag of the quota command, or a whole command such as `agy usage`), `resets` (false if its provider gives no extra resets; the default for Claude). `max_active` (2) workers at once, `check_minutes` (30) between checks while there is work; when everything waits for quota the check runs once, when it is back, `attempts` (3) before a task is parked, `claude_reserve` (15) percent of Claude's week the loop never uses; the other models have none. Without this key the defaults apply |
| `usage` | Quota command and session limit percent |

Example services block for Postgres:

```json
"services": {
  "compose_file": "compose.yaml",
  "env": {"TEST_DATABASE_URL": "postgresql://postgres:postgres@localhost:{postgres:5432}/app_test"},
  "setup": ["{compose} exec -T postgres createdb -U postgres app_test || true"]
}
```

and add `"needs": ["TEST_DATABASE_URL"]` to the checks that use it.

In that Compose file, let health checks run every second only while a service starts. Each one starts a
process, all day, in every worktree:

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U postgres"]
  interval: 1m
  start_period: 40s
  start_interval: 1s
  retries: 1
```

## Keep the checks fast

- **Tests that need a database:** migrate one template database, then make each test database with
  `CREATE DATABASE name TEMPLATE template`. In one project that took 34 ms instead of 377 ms.
- **Browser tests:** skip the production build when neither its inputs nor its output changed since the last
  one, and never build the app twice in one gate. Mark the suite `exclusive`, and limit local workers when
  memory is short.
- **CI:** PRs run the fast gate against the PR base. Default branch pushes and manual runs use the full gate.
  Require a passing full run on the milestone commit before closing or releasing it.

## Reading the spec

    .agents/bin/spec FR-03 NFR-01     # the requirements, their limits, and the design sections around them
    .agents/bin/spec design.md:120    # one section
    .agents/bin/spec                  # every heading, with its line and rough size in tokens

Agents use this instead of opening whole files. In one project the spec and design had grown to 50,000 tokens; a small
fix needed 300 of them plus one design section, but its agent had read everything.

## Unattended loop

Works through the open milestone overnight, in [T3 Code](https://github.com/pingdotgg/t3code). Claude leads; Gemini and GPT build and
review each other's work, each in its own top-level thread that reports back, never as a subagent. The lead merges into `loop/<milestone>`, and you get one pull request to review.

Once per machine:

1. **Settings → Threads → Resume after usage limits**: turn it on. It is off by default, and then a thread that reaches a limit
   waits for you.
2. Sign in to Claude, Codex and Antigravity in T3 Code.
3. Keep the computer awake. Nothing runs while it sleeps, in WSL too.

Then open a Claude thread in a linked worktree, with a permission mode that doesn't ask, and say:
`Use <prefix>-loop to start a build loop on the open milestone.`

    .agents/bin/loop check     # what runs, how long it has been quiet, what comes next
    .agents/bin/loop stop      # end it; loop start on the same milestone resumes
    .agents/bin/loop reset gpt 600 "OpenAI announcement"     # a confirmed extra reset in 10 hours: no weekly pace until then

Pressing Stop in T3 Code only pauses the loop: the next check starts it again. Tell the lead to stop the loop, or run `loop stop`.
In a project set up before the loop existed, run `.agents/bin/project render` and merge the result first, so CI also runs on `loop/**`.

## Audits

    .agents/bin/audits          # which cleanup is due, why, and whether to run it now

It only reads. Nothing starts by itself: an agent runs the audit in a session, after a milestone closes or
when no task is ready. The `-audit` skill holds the instructions for each one. Setting up how long your agent
tools keep their history is not an audit, because it changes your machine: do that once yourself.

## Updating the template

From a clean linked worktree, so the update becomes a normal pull request:

    .agents/bin/project update              # newest version; --ref picks a branch or tag

It replaces template files you never changed, keeps the ones you did and puts their new versions in
`tmp/template-update` to merge by hand. It never touches `project.json`, your spec, design, skills' notes or README,
and it renders and runs nothing: read `git diff` first, then run `.agents/bin/project render`.

`.agents/template.json` records what came from the template; commit it. A project set up before this command existed
has no record: copy the new `.agents/bin/project` in by hand once, commit it, and run
`.agents/bin/project update --overwrite`. That replaces your own edits to template files too, so put back the ones you
want from `git diff` before committing.

## Skill evals

    .agents/bin/evals                      # list the cases; free
    .agents/bin/evals --run task-scope     # 3 runs with the skill, 3 without

Each case is a small folder, a prompt and a check in `.agents/evals`. Comparing both sides shows whether a skill
earns its words: the same score twice means the case found no benefit. Every run is a real agent call on your quota,
in a throwaway folder but with your own permissions. Three runs only show large differences, so use more before
removing something. Another agent: `--agent "COMMAND"`, or `"evals": {"command": "..."}` in `project.json`.

## Your own CI runner

`init` asks where CI runs. GitHub's machines need no setup. Your own server saves Actions minutes and keeps
its caches, but only for a **private** repository: on a public one, anyone's pull request could run code on it.
The commands refuse a public repository. Before you make a private one public, switch back to GitHub.

    .agents/bin/project runner                         # is it online?
    .agents/bin/project runner --host this             # install it on this machine
    .agents/bin/project runner --host root@server      # install it over SSH
    .agents/bin/project runner --label my-server       # move CI to a runner with this label
    .agents/bin/project runner --label github          # move CI back to GitHub's machines

`--label` changes `project.json` and the workflow, so commit both. The machine needs Linux with systemd,
Git, Python 3, curl, and Docker with Compose if the project has test services. Over SSH, connect as root or
as someone whose sudo asks for no password.

The installer checks GitHub's checksum, creates a `github-runner` account and starts a service from
`/opt/github-runner/<name>`. With test services that account joins the `docker` group, which is as powerful as
root on that machine. Every runner this installs on one machine shares the account, so don't put a runner next
to anything its jobs must not reach. One runner takes one job at a time.

On a personal GitHub account a runner serves one repository, so run the command once per project.
To remove one, get a token from the repository's Settings → Actions → Runners → Remove, then on the machine:

    cd /opt/github-runner/<name>
    sudo ./svc.sh stop && sudo ./svc.sh uninstall
    sudo -u github-runner ./config.sh remove --token TOKEN

## CodeRabbit

Install the [GitHub app](https://github.com/apps/coderabbitai) on the repository. With `review.bot` set to
`coderabbitai[bot]`, `project render` writes a `.coderabbit.yaml` if there is none. It reads `AGENTS.md` by itself.

| Repository | What is free (December 2026, [current terms](https://docs.coderabbit.ai/management/plans)) |
| --- | --- |
| Public | Full reviews, with rate limits. Under 10 stars you may have to comment `@coderabbitai review` |
| Private | Full reviews during the 14-day trial. After that only a summary of the pull request, plus 3 command line reviews an hour |

A summary is not a review. For private repositories install the command line tool once per machine, and
the `-review` skill uses it when the pull request gets no real review:

    curl -fsSL https://cli.coderabbit.ai/install.sh | sh
    coderabbit auth login

Paid reviews cost from $1 per 25 files. To move a project from another bot, change `review` in `project.json` to
`{"bot": "coderabbitai[bot]", "rerun": "@coderabbitai review", "local": "coderabbit review --committed --base origin/main --agent"}`
and run `.agents/bin/project render`.

## Owner controls

A linked worktree shares Git metadata. HOME, host files, Docker and signed-in CLIs remain
reachable to processes with the same OS permissions. For untrusted work use an isolated VM
with its own Docker, a clean clone and a linked worktree inside it. Keep personal home
directories, agent sockets, real credentials and production services outside. Grant only the
repository permissions needed. Never expose a host Docker socket to untrusted code. Keep live
runs and migrations in the owner environment. A command filter cannot cover arbitrary shell syntax.

After the bootstrap commit, configure GitHub:

1. Add a branch ruleset for the default branch: require a pull request, block force pushes and
   deletions. After the first PR has run, require the `verify (fast)` check.
   For existing rulesets, once the fast check passes, replace any required `verify (full)` with
   `verify (fast)` in the same update. Update older PR branches to pick up the new workflow.
2. Install the review bot if you use one (the default is CodeRabbit, see below) and decide who merges: agents merge a PR you tell them to and their own low-risk audit PRs. `"audits": {"merge": false}` keeps those with you, and requiring an approval in the ruleset makes GitHub enforce it.
3. Enable secret scanning and push protection where available.
4. Run `.agents/bin/owner-check`; anything it reports as unreported needs manual confirmation.
5. Review past broad command approvals in each agent client.

## Coordination

`.agents/bin/waves` prints the tasks that can run side by side, wave by wave, from their blocked-by
links and Main files. Start a wave when the one before it has merged. It only knows the files the
issues name, so check for shared files they leave out.

`.agents/bin/status` shows the open milestone, ready and claimed tasks, issues waiting on the
owner, PR conflicts and checks, and recent verification outcomes by attempt. In each retro,
count actionable review findings, reopened issues, owner interventions and setup failures,
and compare elapsed time and usage only within one provider and comparable tasks. Shared quota
changes cannot reliably be attributed to a single concurrent task.
