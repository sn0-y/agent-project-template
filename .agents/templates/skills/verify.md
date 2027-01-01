---
name: {{slug}}-verify
description: Runs and reports the repo checks in two tiers, a fast task gate and a full integration gate, with a checklist of every surface a change can reach. Use before every commit, before handing work over, and when a check fails or cannot run.
---

{{generated}}

# Verify a change

## 1 · Pick the gate

| Gate | Who and when | Command | Covers |
| --- | --- | --- | --- |
| **Task** | Every provider, before every commit | `.agents/bin/workspace fast` | Checks with the fast gate in `.agents/project.json`, scoped to the diff where configured |
| **Integration** | Gate tasks, default branch pushes and manual runs | `.agents/bin/workspace full` | Every full-gate check: whole suite, build, acceptance |

While you work, run single tests through `.agents/bin/workspace exec COMMAND`. Run the task gate once the change is ready, not after every edit. The pre-commit hook runs it again, and counts checks marked `reuse` that passed on exactly the same files within the last hour. PRs run the fast gate against the PR base. Require a passing full run on the milestone commit before closing or releasing it.

Paste the summary block into your report unedited.

| Result | Do |
| --- | --- |
| PASS | Nothing |
| FAIL | Read the named log, find the cause with {{slug}}-debug unless it is obvious, fix it, run again. If it also fails on the base commit, show that and report it as pre-existing |
| BLOCKED | Carry on with what doesn't depend on it. Report the task as **not verified**, never as done |
| NOT RUN | Copy the reason into the report |

## 2 · Hit every surface

A change is rarely in one place. Go through this list before each commit and put one line per item in the report: what you checked, or why it doesn't apply.

- [ ] **Contract.** Inputs and outputs match `docs/design.md` on both sides and in the tests, including every error. If the contract has to change, stop and ask.
- [ ] **States.** Default, loading, empty and each error look right and have a way out.
- [ ] **Way back.** Whatever can be opened, changed or lost can be undone or retried.
- [ ] **Ways in.** It works from every entry point, not only the one you added.
- [ ] **Access.** Every read and write checks permission. Another tenant, a removed grant and a signed-out caller get nothing private.
{{#ui}}- [ ] **Screens.** For any visible change, `{{slug}}-ui-check` is done.
{{/ui}}- [ ] **Other users of the code.** You searched for everything that uses what you changed.
- [ ] **Settings.** A new required setting is blank in the example file, and the program refuses to start without a real value.
- [ ] **Criteria.** Every issue criterion has a test or recorded observation.

Repeat the checklist during integration, especially contract and access checks.

## Bug fixes: see the test fail first

Write the test before the fix and watch it fail for the reason in the report. Then fix, and watch it pass. Put both results in the evidence table. If the fix came first, undo it, run the test, and put the fix back. If no test can show the bug, record the failing steps before and after, and say why.

## Know the checks

- Run `.agents/bin/workspace setup` in a dedicated linked worktree first; with services configured, Docker must be running.
- Until Design picks the stack, checks show NOT RUN. That is not evidence; record manual observations instead.
- `reused` in the summary means the check passed earlier on exactly these files; the log it names is from that run. To run everything again, for example after changing something outside the repo, use `.agents/bin/workspace fast --fresh`.
- Run a long check as a background task and carry on until it reports. Don't wait for it with a `sleep` loop.
- Exclusive checks wait for other worktrees on this machine. Let them wait. If one still times out under load, run it alone before calling it a failure, and report both runs.
- Never make a check pass by skipping a test, loosening an assertion, suppressing a type or lint error, turning off a rule or raising a timeout.

Passing checks show the code holds together. They don't show that a requirement is met.

## Project notes

Stack-specific traps learned on this project:

{{keep}}
