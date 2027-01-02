# Project Method

_Version 7 · 2027-01-02 · Maintainer: [@sn0-y](https://github.com/sn0-y) · Changes only through a retro_

One method from idea to maintenance for every project, personal or client, built to be run by
the owner together with AI coding agents (Claude Code, Codex, Antigravity and others). The order
and the gates stay fixed; only the depth changes with project size.

## Contents

- [Principles](#principles)
- [Where things live](#where-things-live)
- [Key terms](#key-terms)
- [Roles](#roles)
- [Tracks](#tracks)
- [Phases](#phases)
- [Quick milestone](#quick-milestone)
- [The build loop](#the-build-loop)
- [Unattended loop](#unattended-loop)
- [Audits](#audits)
- [Definition of Done and task rules](#definition-of-done-and-task-rules)
- [Labels](#labels)
- [Working with AI](#working-with-ai)
- [Safety](#safety)
- [Blocker safeguards](#blocker-safeguards)
- [Templates](#templates)

## Principles

- **The spec is the source of truth.** Requirements are written before code. If code and spec disagree, the code gets fixed, or the spec is changed first on purpose.
- **GitHub tracks everything, the repo defines everything.** Intake, plans, tasks, claims, decisions in progress, sign-offs, handoffs, releases and retros live on GitHub. What the product *is* (spec, design, accepted decisions, agent instructions) lives as markdown in the repo, so any tool reads it without extra access.
- **Fixed time, variable scope.** A milestone has an appetite and a due date; when time runs out, scope is cut and the date never moves. The owner may choose no appetite at Intake. Then there are no dates, but the spec still names a cut order.
- **One phase at a time.** A phase ends only when its gate is met, and the session stops there for the owner. Nothing from a later phase is written early: a plan built on unanswered questions gets redone. The exception is a [quick milestone](#quick-milestone).
- **Small, visible progress.** Tasks take a day or less and ship as reviewed pull requests.
- **Evidence over claims.** A criterion is met when a test or a recorded observation shows it. Passing checks show the code holds together, not that a requirement is met.
- **Agents propose, the owner decides.** Agents draft, implement, verify and review; approvals, merges, releases and anything live stay with the owner. The exceptions are a low-risk [audit](#audits) pull request and task pull requests into a [loop branch](#unattended-loop).
- **New ideas go to the backlog.** Only the owner can pull one into the open milestone, and then it follows [scope changes](#4--build).
- **Improve the method, not mid-project.** Changes to this document happen at the retro. So do changes to agent tooling, unless the milestone can't continue without them.

## Where things live

| Record | Lives in | Created in |
| --- | --- | --- |
| Go/no-go, problem, track, appetite | Intake issue | 0 · Intake |
| Spec: FR/NFR, EARS criteria, out of scope, clarify log | `docs/requirements.md` (Lite: README) | 1 · Define |
| Clarify questions and owner answers | Intake issue comments, then the clarify log | 1 · Define |
| Client sign-off | Intake issue comment linking the merged spec | 1 · Define |
| Architecture, data model, interfaces | `docs/design.md` | 2 · Design |
| Approved look and feel (projects with a UI) | A prototype in `docs/`, linked from `docs/design.md` | 2 · Design |
| Decisions being discussed | `decision` issues | 2 · Design onward |
| Accepted decisions (binding for agents) | `docs/decisions/ADR-NNN-*.md` | On acceptance |
| Stack, checks, services, guards | `.agents/project.json` | 2 · Design |
| Plan: increments, appetites, due dates | GitHub milestones and epic issues | 3 · Plan |
| Tasks with criteria, main files and dependencies | `task` sub-issues with native blocked-by links | 3 · Plan |
| Current phase, scope, waves and method exceptions | Pinned **Build gate** issue | 0 · Intake onward |
| Claims, progress, evidence, handoffs | Issue comments | 4 · Build |
| Code review and findings | Pull requests; deferred ones as `finding` issues | 4 · Build |
| Changelog and handover notes | GitHub releases | 5 · Release |
| Unattended-operation check, release sign-off | Epic comments | 5 · Release |
| Bugs and requests | `bug` and `backlog` issues | 6 · Maintain |
| Retro and method changes | `retro` issue, then this file | 6 · Maintain |

No `plan.md`, `next-session.md`, `CHANGELOG.md` or `retro.md`: their GitHub equivalents replace them.

## Key terms

| Term | Meaning |
| --- | --- |
| **EARS** | Easy Approach to Requirements Syntax: requirements written in fixed sentence patterns such as `WHEN <event> THE SYSTEM SHALL <response>`. People and AI read them the same way, and each one maps to a test. |
| **Acceptance criterion** | One testable condition a feature must meet, written in EARS. |
| **Clarify pass** | Asking an AI to list gaps, ambiguities and conflicts in the spec before it is frozen. |
| **Appetite** | A fixed time budget for a milestone, set before work starts (from Shape Up). |
| **Circuit breaker** | When the appetite runs out, scope is cut instead of the date moving. |
| **Cool-down** | 1–2 days after a release for small fixes, tidying and planning, with no new features. |
| **ADR** | Architecture Decision Record: one file per hard-to-reverse decision with context, options, choice and consequences. |
| **Build gate** | The pinned issue naming the phase, the open milestone and the frozen spec revision. Sessions only build what it allows. |
| **Wave** | Tasks that can run at the same time: nothing blocks them and their main files don't overlap. `.agents/bin/waves` prints the table. |
| **Task gate / integration gate** | The fast checks run before every commit, and the full checks (whole suite, build, acceptance) run after merge and on gate tasks. PRs run the fast checks. Require a passing full run on the milestone commit before closing or releasing it. |
| **Linked worktree** | A separate checkout of the same repo (`git worktree`). Each session works in its own, with its own test services. |
| **Handoff** | An issue comment that lets the next session start cold: state, decisions, reading order, next step. |

## Roles

| Role | Does | Never does |
| --- | --- | --- |
| **Owner** | Decides go/no-go, answers clarify questions, accepts decisions, signs off, merges, tags, deploys, runs migrations and live checks | Lets an unreviewed change reach the default branch |
| **Integrator** | One designated session or person: creates milestones and issues, updates the Build gate, owns shared contracts, dependencies, lockfiles and root docs, runs gate tasks | Changes scope without the owner |
| **Agent session** | Claims one ready task, implements it in its own worktree, verifies, opens a PR, resolves review | Merges without the owner's word for that PR (low-risk audit PRs and an unattended loop's own branch excepted), pushes to the default branch, touches live services or secrets |
| **Reviewer** | A review bot and/or an independent session: reviews every PR diff for unhandled paths, behaviour lost in deletions and false claims | Approves its own author's work |

## Tracks

All seven phases run on both tracks in the same order; the track changes the depth. Pick it at Intake.

**Use Full if any of these is true; otherwise Lite:** someone else (a client or community) depends on it; it stores user data or handles permissions or moderation; it needs more than 5 days of build work. A Lite project that later meets one moves to Full at its next milestone.

| Track | Appetite | Paperwork limit (phases 0–3) | Sign-offs |
| --- | --- | --- | --- |
| Lite | Whole project: 5 days or less, or none | Under 1 hour, excluding a prototype | None |
| Full | Each milestone: 1–2 weeks, or none | At most 1 day, excluding a prototype and client wait time | After Define and after Release |

## Phases

```mermaid
flowchart LR
    P0["0 · Intake<br/><i>owner says go</i>"] --> P1["1 · Define<br/><i>spec clarified and frozen</i>"]
    P1 --> P2["2 · Design<br/><i>decisions accepted, prototype approved</i>"]
    P2 --> P3["3 · Plan<br/><i>milestones, tasks and waves on GitHub</i>"]
    P3 --> P4["4 · Build<br/><i>criteria pass, PRs merged</i>"]
    P4 -- next milestone --> P4
    P4 --> P5["5 · Release<br/><i>runs unattended</i>"]
    P5 --> P6["6 · Maintain<br/><i>spec updated first</i>"]
    P6 -- new work --> P1
    classDef signoff stroke-width:3px;
    class P1,P5 signoff;
```

Thick border: client sign-off on the Full track. Agents run phases 0–3 with the `<prefix>-define` skill, phase 4 with `-task`, `-verify`, `-review` and `-handoff`, and phases 5–6 with `-release`.

### 0 · Intake
Decide whether it is worth doing now, which track, and how much time it deserves.
**Do:** draft the Intake issue (problem, for whom, why now, track, appetite or none, priority against other projects, out of scope). Challenge it with three to five hard questions: what people do today, the assumption that would sink it, the cheapest test of that, what it displaces, when to stop. Ask the owner the setup questions there too: which review bot is installed, which browsers and devices count, what the owner must supply, and whether any names must stay out of the repo. `init` raises the names before the first commit; ask again here before committing any project text, because Git history keeps it, and get the names themselves in private.
**Not yet:** no requirements, design, milestones or tasks.
**Gate:** the owner comments go. Otherwise the issue is closed as not planned and stays as an idea.

### 1 · Define
Write what v1 must do as testable criteria, and what it will not do.
**Do:** write Musts (Full: also Shoulds and Coulds) as EARS criteria with FR/NFR IDs, and Out of scope. When something is being replaced, list every feature, message and setting the old one has; the owner marks each keep, change or drop. Run the clarify pass, including normal and highest use and how each costly feature will be used. An unconfirmed number is marked as a guess, and no task is built on it. Post the questions as one numbered Intake comment; record each owner answer in the clarify log. Freeze the spec with a merged PR.
**Not yet:** no stack, milestones or tasks.
**Gate:** no open clarify questions; every item of a replaced product decided; spec frozen. Full: client sign-off comment on the Intake issue linking the merged revision.

### 2 · Design
Decide how it works, and how it looks and feels, before planning the work.
**Do:** write `docs/design.md` (Lite: a few bullets in README): architecture, data model, interfaces and errors. Open a `decision` issue for each hard-to-reverse choice, starting with the stack; on owner acceptance label it `accepted`, add the ADR file and close the issue with the link. Set the stack's checks, services and CI steps in `.agents/project.json`, then run `.agents/bin/project render`.
**With a UI:** ask for sites or apps the owner likes and what they like about them. Build a prototype the owner can click: the main screen and one inner page, at phone and desktop widths, in every theme, with its movement and its answers to presses. The owner approves it where users will see it: a chat message in the chat client, an email in a mail client, a phone app on a phone. A web page only counts for a web page. This comes before any screen is planned. Changing the look after the build means rebuilding every screen.
**Not yet:** no milestones or tasks.
**Gate:** you can explain how it works in 2 minutes, every hard-to-reverse decision has an accepted ADR, and with a UI the owner has approved the prototype.

### 3 · Plan
Fit the work to the appetite, and order it so agents can work side by side.
**Do:** the integrator creates one milestone per release (appetite in the description and due date set, unless there is none), an epic per increment and `task` sub-issues with requirement IDs, criteria, main files, boundaries and blocked-by links. Musts first; Shoulds and Coulds are what gets cut. Gate tasks (integration, acceptance) depend on everything they verify. Unscheduled ideas are `backlog` issues with no milestone. Record the open milestone in the Build gate.
**Order:** the scaffold comes first and proves that both gates run real checks. Right after it, a live check task deploys to a test environment and shows one real result where its users meet it: a screen, a chat reply, or the output of a command or API call. Each later increment gets one too, and the final gate task depends on all of them. New or changed screens get a task that compares them with the approved prototype, and the owner looks at the pictures before the last pull request is opened. A migration the owner generates gets its own early pull request, outside any build loop. A live check the owner must run or approve, or that needs their accounts, is a `needs-owner` task. Shared parts such as the layout, contracts and loaders come next, then the tasks that only use them. If a requirement needs two increments to pass, they belong in one milestone.
**Owner inputs** (copy, files, accounts) are their own `needs-owner` tasks. They block the final gate task, never the build: agents use placeholders at the final paths, and the gate task checks that none are left.
**Gate:** every task takes a day or less, starts with a verb, names its requirement IDs and main files and has criteria; spec, design and tasks agree; the owner approves the table from `.agents/bin/waves`.

### 4 · Build
One milestone at a time, inside its appetite. See [the build loop](#the-build-loop).
**Scope changes:** when the owner pulls new work into the open milestone, the integrator records it on the Build gate as an exception, changes the spec first, prototypes it if it changes the look or feel, adds the tasks, and makes the open gate tasks wait for them so everything is checked once. Then print the waves again.
**Circuit breaker:** when the due date arrives, cut the remaining Coulds, then Shoulds, and ship what passes. Cut tasks go back to `backlog` with a reason. The date never moves.
**Converge:** before the final gate task, compare the whole spec with the code using `-converge`. Gaps become tasks that block the gate.
**Gate:** every criterion in the milestone passes and the milestone meets the Definition of Done.

### 5 · Release
Move the build into production so it runs without anyone watching.
**Do:** check that the program refuses to start with a missing or example setting, and that its database has every migration the release needs. Draft a GitHub release with generated notes (it is the changelog), tied to an exact commit, with rollout steps taken from the diff; the owner tags `vX.Y.Z`, deploys and publishes. Full: add handover notes to the release. Record the unattended-operation check on the epic. Then cool down for 1–2 days and run the [audit](#audits) that is due.
**Gate:** runs in production unattended. Full: client sign-off comment.

### 6 · Maintain
Keep it running and feed new work back through the spec.
**Change rule:** spec first (new or changed criteria), then issues, then code. Bugs and requests never go straight to code.
**Retro:** after each release, a `retro` issue: what worked, what didn't, counts of review findings, reopened issues, owner interventions and setup failures, elapsed time and usage per comparable task. Method changes agreed there are the only changes to this file.
**Gate:** each change is in the spec before it is built; retro done.

## Quick milestone

For a follow-up milestone on a project that already has a merged spec and design. Define, Design and Plan are drafted
in one pass and approved once, with the `-quick` skill.

- **Not for** hard-to-reverse choices without an ADR, a new look or feel, or work that needs client sign-off. Those take the full phases.
- **One page.** The spec pull request describes the result, questions, assumptions, what is left out and one line per task. The full tasks are in a comment on it.
- **Questions have no limit.** Agents ask whenever they are unsure, to clarify and never to confirm. Each question has a suggested answer, and the draft is built on it.
- **One go.** It accepts the suggestions, except keep, change or drop decisions about a replaced product, which each need an answer. It allows the agent to merge that pull request. Only then do the milestone and issues exist.

## The build loop

1. **Pick.** Read the Build gate, epic, spec and the latest Handoff. `.agents/bin/status` lists ready tasks in the open milestone and `.agents/bin/waves` shows which can run side by side. Claim one: label `in-progress` and comment the branch and files you expect to touch.
2. **Isolate.** `.agents/bin/workspace new BRANCH PATH` creates a linked worktree from the default branch, installs the git hooks for it and starts its own test services. Run `.agents/bin/workspace fast` as a baseline.
3. **Build.** Map each criterion to evidence. Find the cause of a bug before fixing it. A bug fix shows its test failing before and passing after. Otherwise test-first where it fits.
4. **Verify.** `.agents/bin/workspace fast` before every commit (the pre-commit hook enforces it), plus the surface checklist in the verify skill. UI changes also get a real-browser check. Results are PASS, FAIL, BLOCKED or NOT RUN, never "should work".
5. **Deliver.** Commit with `(#issue)`, push, open a PR to the default branch with the evidence table. `Closes #n` only when every criterion has evidence.
6. **Review.** Wait for CI and for the review bot or an independent reviewer, both on the latest commit; check each finding against the code, then fix or explain it; defer only into linked `finding` issues. The PR links its review, or the owner's comment that waives it. A PR isn't handed over while either is still running. The owner can waive the review, never CI.
7. **Merge.** The owner reviews and merges. Permission to merge names the PRs it covers. An agent merges only when the owner says so for that PR, for its own [low-risk audit PR](#audits), or into a [loop branch](#unattended-loop), and only once checks and review are done or the review is waived. CI runs the integration gate on the default branch, because PRs that pass alone can fail together.
8. **Clean up.** After the merge, run `.agents/bin/workspace sweep` from the main checkout. It removes merged worktrees with their test services and branches, and keeps anything unmerged or uncommitted. It then closes issues whose work has merged and epics whose sub-issues are all closed, and lists issues that may be done: check those against the code and close the finished ones.
9. **Pause.** Unfinished work gets a Handoff comment before the session ends. Anything not seen live becomes a `task` issue in the open milestone that blocks the final gate task.

## Unattended loop

The owner can start a loop that works through the open milestone without waiting for a merge after every task.
One lead session runs it with a small pool of other models (`loop` in `.agents/project.json`). The `-loop` skill holds the steps.

- **Its own branch.** Task pull requests go to `loop/<milestone>` and the lead merges them there. The owner reviews one pull request from that branch to the default branch, and only the owner merges it.
- **Few workers.** One job per model, two at once by default, reviewers included. Each worker is a separate agent in its own thread that reports back to the lead, never a subagent, and starts none itself.
- **A different model reviews.** The builder's own model reviews, in a fresh session, only when no other has quota left. Fixes go back to the same reviewer, which looks only at what changed; the final pull request gets a fresh one.
- **It keeps going.** `.agents/bin/loop next` names the next step, the stop hook holds the lead while there is one, and a scheduled check finds stuck workers and starts the lead again: every 30 minutes while there is work, or once at the right time when everything waits for quota.
- **It parks, it doesn't ask.** A task that needs the owner, or fails three times, gets `needs-owner` and the loop goes on with the rest.
- **It ends** when nothing is left that it can do. Session limits and the weekly pace pause it. The pace is waived for a model only until a confirmed extra reset lands. Claude keeps the last 15% of its week for the owner.

## Audits

An audit cleans up what exists: CI speed, tests, stale issues, unneeded code, compute, costs, speed or a mistake agents repeat. `.agents/bin/audits` reads the project's state and says which are due. The `-audit` skill says how to run one.

- **Between milestones only.** An audit waits while a task is claimed or an open milestone has started. Only the owner can ask for one sooner. The release skill starts the due one during the cool-down, and a session with no ready task does too.
- **One at a time.** The one that has waited longest goes first. It returns only if its signal is still there after another milestone or 30 days.
- **A small wave, not a swarm.** One session does the audit. Up to three fixes run side by side when their files don't overlap.
- **Findings follow the plan.** Up to three pull requests per audit; everything else becomes a `backlog` issue.
- **Merging.** An agent merges its own audit pull request when it is low risk, checks and review are done, and it touches nothing sensitive; the skill lists what counts. `"audits": {"merge": false}` in `.agents/project.json` keeps every merge with the owner.
- **Closing.** Finished, duplicate and overtaken issues are closed without asking, with the evidence in a comment. Age alone is never a reason, and the owner's own issues stay open.

## Definition of Done and task rules

**Definition of Done (per milestone)**

- [ ] Every acceptance criterion in the milestone passes (test or recorded observation)
- [ ] Both gates pass on the default branch; no known errors in logs during a normal run
- [ ] All tasks merged through reviewed PRs with readable commit messages
- [ ] README and release notes cover anything user-facing
- [ ] Spec, design, ADRs, `AGENTS.md` and skills still match the code

**Task rules**

- A task fits in a day or less; bigger ones are split.
- It starts with a verb and names its result and requirement: "Add /ticket close command (FR-03)".
- It belongs to exactly one milestone and carries its criteria, main files and boundaries.
- One session per task, one task per worktree.
- Ideas that appear mid-build become `backlog` issues.

## Labels

`intake`, `epic`, `task`, `gate`, `decision`, `accepted`, `in-progress`, `needs-owner`, `finding`, `bug`, `backlog`, `retro`, `audit`. Created by `.agents/bin/project github`. Milestones carry the plan; labels carry the state.

## Working with AI

Any agent gets full context from the repo (`AGENTS.md`, the spec, design and ADRs) plus GitHub. `CLAUDE.md` and `GEMINI.md` contain only `@AGENTS.md`, so every tool reads the same instructions.

| Phase | AI does | Owner does |
| --- | --- | --- |
| Intake, Define | Drafts the brief and EARS criteria, runs the clarify pass | Decides every answer, signs off |
| Design, Plan | Drafts the design, decision issues and prototype, then milestones, tasks and waves | Accepts decisions, approves the prototype, then the plan |
| Build | Implements one task at a time, writes tests from criteria, verifies, reviews | Reviews and merges PRs |
| Release, Maintain | Drafts release notes and the retro, updates the spec first for changes | Tags, deploys, signs off, agrees method changes |

**Skills.** `.agents/bin/project init` generates one skill per job, prefixed with the project's short name: `-usage`, `-define`, `-quick`, `-task`, `-verify`, `-ui-check` (projects with a UI), `-review`, `-handoff`, `-release`, `-audit`, `-loop`, `-debug`, `-converge`. They are short on purpose: each step is a sentence an agent can follow without interpretation. Lessons learned go below the keep line of the relevant skill, where re-rendering preserves them.

**Session limits.**

- **Watch usage.** Read it at session start, before starting or delegating a task, and after each review. Stay under the limit (80% of the window by default). Pace the weekly window: weekly percent used divided by percent of the week elapsed should stay at or below one.
- **One window per session.** Don't start work that won't finish before the window resets; bring anything running to a consistent state first.
- **Subagents watch it too.** Every brief carries the limit, the current reading and the reset time. Children recheck before large steps and stop at a consistent state.
- **The owner can waive a limit.** Say so on the issue. It holds for that session only.
- **Never start cold.** Unfinished work gets a Handoff comment on its issue before the session stops.

**Parallel sessions.** Start a wave only when the one before it has merged. Keep to `workspace.max_sessions` sessions on one machine (3 by default). Checks marked `exclusive`, such as browser suites, run one at a time across worktrees: running them side by side causes timeouts that look like failures.

**Delegation.** Only for many independent tasks where parallelism helps, and only with the same provider. An [unattended loop](#unattended-loop) works differently: its workers are separate agents in their own threads, not children. Each child gets its own worktree, issue, criteria, boundaries and usage budget, and leaves uncommitted edits. The parent reviews, verifies and commits. A loop's builder commits and opens its own pull request, so a crash loses nothing.

## Safety

- Agents never see real secrets or user data: checks run through `.agents/bin/workspace`, which starts commands with an allow-listed environment, refuses `.env` files in agent checkouts and gives each worktree its own disposable services on localhost.
- Hooks are reminders and guards, not a sandbox: the pre-commit hook blocks secrets, owner-only paths and unverified commits; pre-push blocks the default branch; the agent hook refuses destructive or owner-only commands listed in `.agents/project.json`. Rulesets and CI are the real enforcement.
- Untrusted work runs in an isolated VM with its own Docker and a clean clone. Live credentials, production services and migrations stay in the owner's environment.

## Blocker safeguards

| Blocker | Safeguard |
| --- | --- |
| Unclear tasks | Day-sized tasks with verb, result, requirement ID and criteria |
| Unclear requirements | EARS criteria and the clarify pass |
| Problems only the real client shows | A live check after the scaffold and in every increment |
| Features lost in a replacement | A list of what the old product does, decided item by item |
| Perfectionism | Appetite with a circuit breaker; a fixed Definition of Done |
| Low motivation | Short milestones with visible, merged output |
| Scope shifting | Build gate; backlog issues; spec changes first |
| Planning too early | One phase at a time; tasks written only after decisions and the prototype are approved |
| Waiting on the owner | Owner inputs block the final gate, not the build |
| Wrong setup | The owner answers the setup questions at Intake; `status` reports a review bot the settings don't name |
| Agents colliding | One claimed task per worktree; waves without shared files; integrator owns shared files |
| Agents claiming success | PASS/FAIL/BLOCKED/NOT RUN evidence, review on every PR, owner merges |
| Issues left open after a merge | `workspace sweep` closes finished ones; the triage audit checks the rest |
| Lost context | Handoff comments; everything in the repo or on GitHub |
| Process drift | Method changes only at the retro |

## Templates

Issue forms for intake, tasks, decisions, bugs, findings and retros live in `.github/ISSUE_TEMPLATE/`; the PR template in `.github/pull_request_template.md`; the spec, design and ADR skeletons in `docs/`.

EARS patterns:

| Pattern | Use for | Form |
| --- | --- | --- |
| Ubiquitous | Always true | THE SYSTEM SHALL … |
| Event-driven | Something happens | WHEN … THE SYSTEM SHALL … |
| State-driven | While in a state | WHILE … THE SYSTEM SHALL … |
| Unwanted behaviour | Errors, bad input | IF … THEN THE SYSTEM SHALL … |
| Optional feature | Only when a feature exists | WHERE … THE SYSTEM SHALL … |

Sources: EARS (Mavin et al., 2009); Shape Up (Basecamp) for appetites, circuit breakers and cool-downs; ADRs (Nygard, 2011); `AGENTS.md` open standard; Spec Kit for convergence and consistency checks; Superpowers for debugging and review habits; BMAD for review passes and skill evals.
