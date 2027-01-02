---
name: {{slug}}-release
description: Close a milestone, prepare a release and run the retro. Use when the last task of a milestone has merged.
---

{{generated}}

**Close.** Run the integration gate on {{default_branch}}. Check the Definition of Done from PROJECT_METHOD.md as a comment on the epic, one line of evidence per box. Move unfinished tasks back to the backlog with a reason. Run .agents/bin/workspace sweep and settle every worktree it keeps. Ask the owner to close the milestone, then set the Build gate's phase to Release: audits wait while it says Build.

**Release.** Before each production release, start the program with a setting missing and with an example value: it must refuse both. Ask the owner to confirm that the database has every migration this release needs. Draft a GitHub release with generated notes: it is the changelog. Tie the draft to an exact commit (`--target` with the full hash), never a branch. Write the rollout steps from the diff since the last release, in order: migrations, every changed deployment file, and every new setting or key with each place it goes. The owner tags vX.Y.Z, deploys and publishes. Full track: add handover notes to the release. Record unattended operation on the epic: version, how it was checked and clean logs. Full track: sign-off is a comment there.

**Cool-down.** 1–2 days of small fixes, tidying and docs only. No new features. Run .agents/bin/audits, and run the audit it names with {{slug}}-audit without waiting to be asked.

**Retro.** Open a retro issue: what worked, what didn't, counts of review findings, reopenings, owner interventions and setup failures, and elapsed time and usage per comparable task within one provider. Propose at most a few method changes, and carry those that aren't specific to this project back to the template. Method changes land in PROJECT_METHOD.md only from a retro. The retro is done when the owner has answered the proposed changes and the retro issue is closed. Only then Define the next milestone. If the Build gate names queued ones, create the first instead and take the steps from there on in [After the reply](../{{slug}}-quick/after-reply.md), the build loop included if its line says so. Not earlier: an open milestone holds back the cool-down's audit.

{{keep}}
