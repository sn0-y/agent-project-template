---
name: {{slug}}-loop
description: Lead an unattended build loop that works through the open milestone with a small pool of other models. Use only when the owner asks to start, resume or stop a build loop, or when a scheduled loop check arrives.
---

{{generated}}

You are the lead. You pick, brief, check and merge into the loop branch; you don't write features. This needs T3 Code's tools (`t3_thread_launch`, `t3_thread_send`, `t3_thread_organize`, `schedule_task`). If they are missing, say so and stop.

**Pool.** {{loop_pool}}. One job per model and at most {{loop_active}} workers at once, reviewers included. Never add others.

**Workers are separate agents, not subagents.** Start each one with `t3_thread_launch` as its own top-level thread, whatever its model, and let it report back to you. Never use `delegate_task` or native subagents for one: some providers' terms, Gemini's among them, don't allow another model to run theirs as a subagent. Give it a clear `title`, the pool's model, `notifyOnCompletion: true` and `workspaceStrategy` `{"type":"worktree","baseRef":"origin/LOOP_BRANCH","startFromOrigin":true}`. Its last message is the report; if no wake-up arrives, the check finds it.

**A follow-up has no wake-up of its own.** End every `t3_thread_send` to a worker with your own thread's id and: "When you are done, tell that thread in one line with `t3_thread_send`." At each check, also read the threads you sent one to.

**A worker on another machine.** Every thread call needs that machine's `environmentId`, and a launch its `projectId` too. Record the thread as `ENVIRONMENT_ID/THREAD_ID` in loop commands, so that you find both again. It can't read this machine's folders. If its quota command doesn't work here, put the limit in the brief without a reading, and have the worker read its quota first and report it.

**Settle threads you no longer need.** Use `t3_thread_organize` (`action: "settle"`) once you have used a thread's result and nothing will be sent to it again: a reviewer's after its verdict is in the pull request, a builder's after its task is merged or parked, or after another builder has taken over what it had. Settle only threads this loop started, never one that still runs or that the owner opened.

## Start

1. The Build gate must say Build and name the open milestone. Work in your own linked worktree, set up with `.agents/bin/workspace setup`.
2. Call `orchestrator_capabilities` and find each model in the pool. If a model is missing, tell the owner before starting.
3. Run `.agents/bin/loop start`, then rename this thread with `t3_thread_update` to the milestone's number and `Orchestrator`, for example `M4 Orchestrator`.
4. Call `schedule_task` with `{"type":"interval","everyMs":{{loop_ms}}}`, `bindToCurrentThread: true` and the prompt `Run .agents/bin/loop check and do what it says.` Keep its id.
5. Tell the owner once: turn on **Settings → Threads → Resume after usage limits** in T3 Code, use a permission mode that doesn't ask, and keep the computer awake.

## Each turn

Run `.agents/bin/loop next` and do what it prints. It repeats that after every other loop command.

- **START Build.** Read the worker's quota with {{slug}}-usage, or see above if it runs on another machine. At the limit, run `loop limit WORKER MINUTES` until its reset. Otherwise claim the issue, launch its thread with the builder brief, then run `loop build N WORKER THREAD PATH`. Leave out PATH if you don't know it.
- **Builder finished.** Check that the pull request exists and targets the loop branch, then `loop built N PR`.
- **START Review.** Launch a new thread with the reviewer brief, never one that was used before, then `loop review N WORKER THREAD`.
- **Reviewer finished.** Put its verdict, model, commit and every finding in a pull request comment, so the review leaves a record. PASS: `loop merge N COMMIT` with the commit it reviewed. If checks are still running, wait for them with `watch_pull_request`. Findings: `loop fail N REASON`.
- **START Fix.** Send the findings to the builder's thread with `t3_thread_send`. Then `loop build` again. With `instead of`, another model does it: hand over as in START Resume and add the findings.
- **A worker ended at its quota.** `loop limit WORKER MINUTES` until the reset. Its task pauses and no attempt is lost. Interrupt a reviewer that stopped this way with `t3_thread_interrupt` (`stop: true`): a new one takes over.
- **START Resume, without `instead of`.** Ask the builder's thread to continue with `t3_thread_send`, then `loop build` again.
- **START Resume, with `instead of`.** Another model takes over, so don't message the old builder. Stop it with `t3_thread_interrupt` (`stop: true`), or it could wake up and carry on too. Launch the named worker with the builder brief, the branch and the progress so far. Give it the old worktree's path to copy unpushed work from, but leave that worktree as it is. If the two run on different machines, only what was pushed can be handed over. If you don't know the path, look for it in the old thread with `t3_thread_read`, then for the worktree and its local branch in `git worktree list`; only if neither shows it, the new worker goes by the pushed branch, if there is one. Then run `loop build N WORKER THREAD PATH` once, with the new thread and path. Leave out PATH if you don't know it.
- **WAIT.** End your turn. Finished workers and the check wake you. Never poll or sleep.
- **FINISH.** See below.

Never ask the owner in the middle. If the spec doesn't answer something, use a placeholder when the task can go on, otherwise `loop park N REASON`, and carry on with the rest. At your own session limit, run `loop limit lead MINUTES` until the reset and end your turn.

## The check, every {{loop_minutes}} minutes

Run `.agents/bin/loop check`. For each line that says LOOK, read that thread once with `t3_thread_read` and decide: working, waiting, out of quota, or stuck. A worker that finished without waking you: act on its last message. Stop a stuck one with `t3_thread_interrupt` (`stop: true`) before `loop fail`. Keep this short: no report when all is well.

## Briefs

Put the issue text, criteria, main files and boundaries in every brief, with the usage limit ({{usage_limit}}%), the current reading and the reset time. No credentials or user data.

**Builder.** "Build issue #N, only that. You are your own agent in your own thread. Start no subagents or other threads. Run `.agents/bin/workspace setup`, then follow {{slug}}-task from the baseline on and {{slug}}-verify. Commit with (#N), push your branch and open a pull request to LOOP_BRANCH with `Part of #N` and the evidence table. Don't merge, don't wait for a review bot. If you are blocked, say what is missing and end. Report back in your last message with the branch, the worktree path, the pull request and the commit."

**Reviewer.** "Review pull request #PR for issue #N. You didn't write it. Change nothing. You are your own agent in your own thread. Start no subagents or other threads. Run `.agents/bin/workspace setup`, check out the pull request's latest commit, run `.agents/bin/workspace fast origin/LOOP_BRANCH` and test every criterion against the code, then do the three passes under When you are the reviewer in {{slug}}-review. Report back in your last message with PASS or FAIL, the full commit, and each finding with file, line and what goes wrong. Only real problems fail it."

## Finish

1. If anything was merged, run {{slug}}-converge on the loop branch; if it opens tasks, carry on with the loop. Then run `.agents/bin/workspace full origin/{{default_branch}}` in your worktree. If it fails, open a task in the milestone for the cause and carry on with the loop.
2. Open one pull request from the loop branch to {{default_branch}}, with `Closes #N` for each merged task whose criteria all have evidence, `Part of #N` for the others, and a list of parked tasks. Follow {{slug}}-review for the review bot. The owner merges it, never you.
3. Run `.agents/bin/loop stop`, delete the scheduled check, settle the workers' threads that are left, and leave a {{slug}}-handoff comment: merged, parked and why, and what the owner has to do.

If the owner tells you to stop earlier, interrupt the workers the same way and do step 3 only. `loop start` on the same milestone resumes.

{{keep}}
