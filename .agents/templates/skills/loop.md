---
name: {{slug}}-loop
description: Lead an unattended build loop that works through the open milestone with a small pool of other models. Use only when the owner asks to start, resume or stop a build loop, or when a scheduled loop check arrives.
---

{{generated}}

You are the lead. You pick, brief, check and merge into the loop branch; you don't write features. This needs T3 Code's tools (`t3_thread_launch`, `t3_thread_send`, `t3_thread_organize`, `schedule_task`). If they are missing, say so and stop.

**Pool.** {{loop_pool}}. One job per model and at most {{loop_active}} workers at once, reviewers included. Never add others.

**Workers are separate agents, not subagents.** Start each one with `t3_thread_launch` as its own top-level thread, whatever its model, and let it report back to you. Never use `delegate_task` or native subagents for one: some providers' terms, Gemini's among them, don't allow another model to run theirs as a subagent. Give it a clear `title`, the pool's model, `notifyOnCompletion: true` and `workspaceStrategy` `{"type":"worktree","baseRef":"origin/LOOP_BRANCH","startFromOrigin":true}`. Its last message is the report; if no wake-up arrives, the check finds it.

**A follow-up has no wake-up of its own.** End every `t3_thread_send` to a worker with your own thread's id and: "When you are done, tell that thread in one line with `t3_thread_send`." At each check, also read the threads you sent one to.

**A worker on another machine:** read [remote.md](remote.md) before launching it.

**Settle threads you no longer need.** Use `t3_thread_organize` (`action: "settle"`) once you have used a thread's result and nothing will be sent to it again: a reviewer's or builder's after its task is merged or parked, or after another builder has taken over what it had. Settle only threads this loop started, never one that still runs or that the owner opened.

## Start

1. The Build gate must say Build and name the open milestone. Work in your own linked worktree, set up with `.agents/bin/workspace setup`.
2. Call `orchestrator_capabilities` and find each model in the pool. If a model is missing, tell the owner before starting.
3. Run `.agents/bin/loop start`, then rename this thread with `t3_thread_update` to the milestone's number and `Orchestrator`, for example `M4 Orchestrator`.
4. Call `schedule_task` with `{"type":"interval","everyMs":{{loop_ms}}}`, `bindToCurrentThread: true` and the prompt `Run .agents/bin/loop check and do what it says.` Keep its id.
5. Tell the owner once: turn on **Settings → Threads → Resume after usage limits** in T3 Code, use a permission mode that doesn't ask, and keep the computer awake.

## Each turn

Run `.agents/bin/loop next` and do what it prints. It repeats that after every other loop command.

- **Before any START,** read that worker's quota with {{slug}}-usage and record it with `loop usage`. Go on only if the START is still there.
- **CHECK … (changed).** Update the scheduled check first: `schedule_task` with its `scheduledTaskId` and the `schedule` printed. It runs every {{loop_minutes}} minutes while there is work to watch, and once at the right time when everything waits for quota.
- **START Build of the milestone's final gate task.** First run {{slug}}-converge on the loop branch. If it opens tasks, they block the gate: run `loop next` again instead of starting it.
- **START Build.** Claim the issue, launch its thread with the builder brief, then run `loop build N WORKER THREAD PATH`. Leave out PATH if you don't know it.
- **Builder finished.** Check that the pull request exists and targets the loop branch, then `loop built N PR`.
- **START Review.** Launch a new thread with the reviewer brief, never one that was used before, then `loop review N WORKER THREAD`.
- **START Recheck.** Send the recheck brief to the thread it names with `t3_thread_send`, then `loop review N WORKER THREAD`. If that thread is gone, or was stopped before it gave a verdict, launch a new one with the reviewer brief: nobody has read the whole change yet.
- **Reviewer finished.** Put its verdict, model, commit and every finding in a pull request comment, so the review leaves a record. PASS: `loop merge N COMMIT` with the commit it reviewed. If checks are still running, wait for them with `watch_pull_request`. Findings: `loop fail N REASON`. One review decides: don't add a second opinion or a cross-check.
- **START Fix.** Send the findings to the builder's thread with `t3_thread_send`. Then `loop build` again.
- **A worker ended at its quota, START Resume, or anything with `instead of`.** Follow [recover.md](recover.md).
- **WAIT.** End your turn. Finished workers and the check wake you. Never poll or sleep.
- **FINISH,** or the owner tells you to stop. Follow [finish.md](finish.md).

**A migration the owner generates** stays outside the loop: its schema and migration share one pull request to {{default_branch}}. Leave its `needs-owner` task and everything behind it alone. Once the owner has added the migration and it is merged, bring {{default_branch}} into the loop branch and carry on.

Never ask the owner in the middle. If the spec doesn't answer something, use a placeholder when the task can go on, otherwise `loop park N REASON`, and carry on with the rest. Record your own quota with `loop usage lead` at every check. When it says you must rest, update the check as above and end your turn.

## The check

Run `.agents/bin/loop check`. Make sure the scheduled check matches its CHECK line; a check that ran once is used up, so set the next one. For each line that says LOOK, read that thread once with `t3_thread_read` and decide: working, waiting, out of quota, or stuck. A worker that finished without waking you: act on its last message. Stop a stuck one with `t3_thread_interrupt` (`stop: true`) before `loop fail`. Keep this short: no report when all is well.

## Briefs

Put the issue text, criteria, main files and boundaries in every brief, with the usage limit ({{usage_limit}}%), the current reading and the reset time. Name the requirement IDs for `.agents/bin/spec`, never whole documents to read. No credentials or user data.

**Builder.** "Build issue #N, only that. You are your own agent in your own thread. Start no subagents or other threads. Run `.agents/bin/workspace setup`, then follow {{slug}}-task from the baseline on and {{slug}}-verify. Commit with (#N), push your branch and open a pull request to LOOP_BRANCH with `Part of #N` and the evidence table. Don't merge, don't wait for a review bot. If you are blocked, say what is missing and end. Report back in your last message with the branch, the worktree path, the pull request and the commit."

**Reviewer.** "Review pull request #PR for issue #N. You didn't write it. Change nothing. You are your own agent in your own thread. Start no subagents or other threads. Run `.agents/bin/workspace setup`, check out the pull request's latest commit, run `.agents/bin/workspace fast origin/LOOP_BRANCH` and test every criterion against the code, then do the three passes in `.agents/skills/{{slug}}-review/reviewer.md`. Report back in your last message with PASS or FAIL, the full commit, and each finding with file, line and what goes wrong. Only real problems fail it."

**Recheck.** "Pull request #PR has new commits that answer your findings. You reviewed it at OLD_COMMIT; check out its latest commit. Run `.agents/bin/workspace fast origin/LOOP_BRANCH`. Check that each finding is really fixed, then review only the changes since OLD_COMMIT and what they can reach. Don't read again what you already know. Report back in the same form, with the full new commit."

{{keep}}
