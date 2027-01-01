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

Read only the one you are running: [ci](ci.md), [tests](tests.md), [triage](triage.md), [codebase](codebase.md), [compute](compute.md), [costs](costs.md), [speed](speed.md), [evals](evals.md).

Adapted from [Theo's coding agent prompts](https://theo-prompts-3yjpl7.jartifacts.dev/).

{{keep}}
