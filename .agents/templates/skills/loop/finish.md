# Finish the loop

{{generated_part}}

1. If anything was merged, run {{slug}}-converge on the loop branch; if it opens tasks, carry on with the loop. Then run `.agents/bin/workspace full origin/{{default_branch}}` in your worktree. If it fails, open a task in the milestone for the cause and carry on with the loop.
2. Open one pull request from the loop branch to {{default_branch}}, with `Closes #N` for each merged task whose criteria all have evidence, `Part of #N` for the others, and a list of parked tasks. Follow {{slug}}-review. This is the one fresh look at the whole milestone: if a session reviews it instead of a bot, never one that reviewed or built a task. With new or changed screens, its description shows the pictures that compare them with the approved prototype, and asks the owner to look before merging. The owner merges it, never you.
3. Run `.agents/bin/loop stop`, delete the scheduled check, settle the workers' threads that are left, and leave a {{slug}}-handoff comment: merged, parked and why, and what the owner has to do.

If the owner tells you to stop earlier, interrupt the workers the same way and do step 3 only. `loop start` on the same milestone resumes.
