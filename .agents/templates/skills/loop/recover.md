# Quota stops and handovers

{{generated_part}}

- **A worker ended at its quota.** `loop limit WORKER MINUTES` until the reset. Its task pauses and no attempt is lost. Interrupt a reviewer that stopped this way with `t3_thread_interrupt` (`stop: true`): a new one takes over.
- **START Fix, with `instead of`.** Hand over as in START Resume below and add the findings.
- **START Resume, without `instead of`.** Ask the builder's thread to continue with `t3_thread_send`, then `loop build` again.
- **START Resume, with `instead of`.** Another model takes over, so don't message the old builder. Stop it with `t3_thread_interrupt` (`stop: true`), or it could wake up and carry on too. Launch the named worker with the builder brief, the branch and the progress so far. Give it the old worktree's path to copy unpushed work from, but leave that worktree as it is. If the two run on different machines, only what was pushed can be handed over. If you don't know the path, look for it in the old thread with `t3_thread_read`, then for the worktree and its local branch in `git worktree list`; only if neither shows it, the new worker goes by the pushed branch, if there is one. Then run `loop build N WORKER THREAD PATH` once, with the new thread and path. Leave out PATH if you don't know it.
