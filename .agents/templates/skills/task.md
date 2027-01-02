---
name: {{slug}}-task
description: Start and implement a GitHub issue.
---

{{generated}}

## Start

1. Read the pinned Build gate, the epic, the issue and its latest Handoff comment.
2. Run .agents/bin/status for ready tasks in the open milestone. If none is ready and it says to run an audit now, run that with {{slug}}-audit instead.
3. Check for overlapping work, then claim one task with in-progress and a comment naming the branch and files.
4. Run .agents/bin/spec with the issue's requirement IDs, and open the design sections it lists that your change touches.
5. Start a clean linked worktree with .agents/bin/workspace new and run .agents/bin/workspace fast as the baseline.

When asked what can run in parallel, answer with the table from .agents/bin/waves, check its file overlaps against the code and start nothing.

## Build

- Map each criterion to evidence. Record decisions and check off proven criteria on the issue.
- Review the diff independently and verify every affected surface with {{slug}}-verify.
- Anything outside the task becomes a backlog issue, never extra scope.

| If | Then |
| --- | --- |
| It is a bug, or something fails and you can't explain why | {{slug}}-debug before changing code |
| It removes a feature | Also search the README, docs and skills for its name and commands |
| You want to change the method | Note it for the retro |
| You want to change agent tooling | Note it for the retro, unless the milestone can't continue without it |
| An owner input is missing | Use a placeholder at its final path and say so on the issue |
| The milestone's due date passes | Stop and tell the integrator: scope is cut, the date does not move |
| This is the milestone's final gate task | {{slug}}-converge first. If it finds gaps, release the claim and do those tasks first. In a build loop the lead runs it |

## Deliver

1. Use {{slug}}-review.
2. Attach evidence worth keeping to the PR: cleanup deletes ignored files such as tmp/.
3. Once the PR has merged, run .agents/bin/workspace sweep from the main checkout. It also closes finished issues: check each one it lists as unsure against the code, and close it with the reason if it is done.

{{keep}}
