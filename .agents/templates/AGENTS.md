# {{name}}

The skills carry the steps of PROJECT_METHOD.md, so don't read it in full. Open a section only when a skill doesn't
settle something: [where records live](PROJECT_METHOD.md#where-things-live), [roles](PROJECT_METHOD.md#roles),
[scope changes](PROJECT_METHOD.md#4--build), [task rules](PROJECT_METHOD.md#definition-of-done-and-task-rules),
[safety](PROJECT_METHOD.md#safety). In a skill, open a linked file only when its condition applies. Any provider may take any ready issue. Work inline, one issue per linked worktree.
Use {{slug}}-usage at session start, before delegation and after review. Report missing readings.
Use {{slug}}-define for intake, requirements, design and planning, {{slug}}-quick when the owner asks for a quick
follow-up milestone, {{slug}}-task for implementation,
{{slug}}-debug when something fails for an unknown reason, {{slug}}-verify before commits{{#ui}}, {{slug}}-ui-check for screens{{/ui}}, {{slug}}-review for delivery,
{{slug}}-converge before a milestone's final gate task, {{slug}}-handoff before pausing unfinished work, {{slug}}-release for release and retro and
{{slug}}-audit for cleanup between milestones. Use {{slug}}-loop only when the owner starts a build loop.

GitHub on {{repo}} tracks all work from intake to retro: milestones are the plan, issues the
tasks and decisions, comments the claims, sign-offs and handoffs. The pinned Build gate controls
product scope and names the current phase: do only that phase's work, then stop for the owner.
Only the designated integrator updates it. Read only what your task names:
`.agents/bin/spec ID...` prints a requirement with its limits and lists the design sections around it. Open the
sections and accepted ADRs your change touches, and check open decision issues. Read docs/requirements.md or
docs/design.md in full only to plan, converge or change the spec. The spec changes before the code. Ask on spec conflicts or contract changes. Don't invent facts; ask the owner.
Ask to clarify what is unclear, not to confirm what the owner already said.

Start with .agents/bin/workspace new BRANCH PATH. Before starting a session in another worktree
run .agents/bin/workspace setup there. Run checks through .agents/bin/workspace so they see no
inherited credentials. Desktop sessions inherit host credentials: use a clean host environment
or launch a wrapped CLI with .agents/bin/workspace exec claude|codex. The stack, checks,
services and guards live in .agents/project.json; after changing it run .agents/bin/project render.

Never copy .env files or expose secrets, user data, transcripts or private notes.
Use localhost, separate browser profiles and this checkout's own test services. Don't stop shared
services or kill other processes. The owner handles {{owner_ops}}.
Never push to {{default_branch}}. Push finished branches and open PRs to {{default_branch}}. Merge one only when the owner says so for that PR{{#audit_merge}}, or when {{slug}}-audit allows it for a low-risk audit PR{{/audit_merge}}. A build loop's lead also merges reviewed task PRs into its loop/ branch, with .agents/bin/loop merge only.

For parallel work use the table from .agents/bin/waves, at most {{max_sessions}} sessions at once on this machine.
Only delegate many independent tasks where parallelism helps. Same provider only,
except a build loop's pool, whose workers are separate top-level threads that report back,
never subagents. A loop's builder commits and opens its PR to the loop branch. Never start subagents if you are one.
Give each child a separate worktree, issue, criteria, boundaries, usage reading, limit
and reset time. Children recheck usage before large steps and leave uncommitted edits.
The parent reviews, verifies and commits. Keep credentials and user data out of briefs.

## Project notes

{{keep}}
