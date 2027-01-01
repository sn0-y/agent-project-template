---
name: {{slug}}-audit
description: Clean up between milestones with one audit of CI speed, tests, stale issues, unneeded code, compute, costs, speed or repeated agent failures. Use when .agents/bin/audits or status says to run one, after a milestone closes, or when the owner asks for an audit.
---

{{generated}}

An audit improves what exists. It adds no features and never runs during a milestone.

**Start.** Check {{slug}}-usage. Run .agents/bin/audits and take the audit it says to run now; if it says wait, stop. Only the owner asking for an audit overrides that. If it says to wait for an audit issue, look whether that session has stopped: its newest comment is a Handoff, or nothing was commented or pushed for a day. If so, comment that you are resuming it and continue in that issue instead of opening one. Open an issue titled `Audit: KEY` with the labels audit and in-progress. Then run `gh api 'repos/{owner}/{repo}/issues?labels=audit'`, which shows new issues at once: if another session opened one before yours, close yours and stop.

**Work alone by default.** Audits read the same history and code, so extra agents mostly repeat each other. Use more sessions only as a wave: up to three fixes whose files don't overlap, one each, at most {{max_sessions}} at once. Never give two agents the same question.

**Measure first.** No number, no finding. Record how it is today and how you measured it. Try to prove each idea wrong before you build it.

**Deliver.** Comment a table on the audit issue: finding, evidence, size of win, risk. Build at most three pull requests, the biggest low-risk wins first, each in its own worktree with the audit label, before and after numbers and its risk near the top. Open a backlog issue for each other finding worth doing, after checking that none exists. Nothing worth doing is a good result: say so. Close the audit issue when its pull requests have merged or closed.

{{#audit_merge}}**Merge your own audit pull request** when all of these are true; otherwise leave it to the owner.

- Low risk: easy to revert, and users see no difference other than speed.
- It doesn't touch sign-in, permissions, billing, secrets, migrations, stored data, deployment, dependency versions, the CI workflow, the public contract, the spec or `.agents`.
- Required checks have passed and {{#review_bot}}{{review_bot}}, or the replacement {{slug}}-review allows, has reviewed the latest commit{{/review_bot}}{{^review_bot}}a fresh session that didn't write it has reviewed the latest commit{{/review_bot}}, with every finding fixed or explained.
- For removed code or tests: you searched for other ways in, such as config, entry points, scripts and dynamic loading.

Say on the pull request why it qualifies, merge it, then run .agents/bin/workspace sweep. This permission covers audit pull requests only. If the default branch fails afterwards, revert first and look for the cause second.
{{/audit_merge}}{{^audit_merge}}The owner merges every audit pull request.
{{/audit_merge}}
## The audits

**ci.** Make the full run at least twice as fast. Read the job timings, then look for work done twice, steps that can run side by side, missing caches and slow setup. State the time before and after, and the time saved over 30 days. Changes to the workflow wait for the owner.

**tests.** Remove tests that waste time. Get a baseline: total time, and which tests fail without a code change, from repeated runs and the last 30 days of CI. Keep every test that caught a real mistake. Delete or trim tests that can't fail, repeat what the types prove, test the framework, or check that a removed feature is gone. Fix the cause of a flaky test that guards something real. Never weaken one that covers an acceptance criterion.

**triage.** Close what is finished, without asking. Run `python3 .agents/bin/leftovers.py`, then read every open issue and pull request in full and check it against the code, recent commits and closed items. Close it when it is done, a duplicate, overtaken by a later decision or no longer possible. Age alone is no reason: the backlog holds ideas the owner chose to keep. Leave alone anything labelled gate, needs-owner, intake or decision, anything claimed with activity in the last day, and tasks still to be done in an open milestone. Look for new activity right before closing. Comment the evidence, that this was an automated check, and that it can be reopened. List what you closed and the five least certain on the audit issue.

**codebase.** Find code nobody needs: wrappers that do nothing, comments that repeat the code, support for old versions nobody uses, handling for cases that can't happen, the same logic written more than once. Start with the files changed most since the last audit. For each finding, try to prove that the code is needed before you call it waste. Report real bugs you meet as bug issues.

**compute.** Go through this project's agent history on this machine for slow tool calls and for work limited by processor or memory. Total the waiting time per command, and fix what costs most across all sessions. Keep private text from transcripts out of GitHub.

**costs.** Find what costs money or makes users wait: repeated database trips, queries that fetch more than they use, missing caches, large payloads, noisy logs, jobs that run when nobody needs them. Ask the owner for bills or provider figures you can't see; never sign in to get them.

**speed.** Find the largest slowdown a user would notice in startup, rendering, network, database, memory or background work. Measure with large accounts, slow networks and dropped connections too. When the first idea fails, keep looking elsewhere until two rounds in a row find nothing.

**evals.** Compare the last retros and findings for a mistake that agents repeat. Recreate it as a case in `.agents/evals` that fails the way it did, then change one instruction, skill or tool until `.agents/bin/evals --run CASE` passes. Propose removing an instruction whose case scores the same without its skill. Open that change as a pull request for the owner. If nothing repeats, say so and close.

Adapted from [Theo's coding agent prompts](https://theo-prompts-3yjpl7.jartifacts.dev/).

{{keep}}
