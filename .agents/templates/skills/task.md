---
name: {{slug}}-task
description: Start and implement a GitHub issue.
---

{{generated}}

Read the pinned Build gate, the epic, the requirements and the latest Handoff comment. Run .agents/bin/status for ready tasks in the open milestone. If none is ready and it says to run an audit now, run that with {{slug}}-audit instead. When asked what can run in parallel, answer with the table from .agents/bin/waves, check its file overlaps against the code and start nothing. Claim one with in-progress and a comment naming the branch and files. Check for overlapping work. Start a clean linked worktree with .agents/bin/workspace new and run .agents/bin/workspace fast as the baseline.

Map each criterion to evidence. For a bug or a failure you can't explain, use {{slug}}-debug before changing code. Review the diff independently and verify every affected surface with {{slug}}-verify. Record decisions and check off proven criteria on the issue. Anything outside the task becomes a backlog issue, never extra scope. Before the final gate task of a milestone, run {{slug}}-converge; if it finds gaps, release the claim and do those tasks first. In a build loop the lead runs it. If an owner input is missing, use a placeholder at its final path and say so on the issue. If the milestone has a due date and it passes, stop and tell the integrator: scope is cut, the date does not move. Use {{slug}}-review for delivery. Once the PR has merged, run .agents/bin/workspace sweep from the main checkout. It also closes finished issues: check each one it lists as unsure against the code, and close it with the reason if it is done. It deletes ignored files such as tmp/ too, so attach evidence worth keeping to the PR first.

{{keep}}
