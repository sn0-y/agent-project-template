# How the checks behave

{{generated_part}}

- Run `.agents/bin/workspace setup` in a dedicated linked worktree first; with services configured, Docker must be running.
- Until Design picks the stack, checks show NOT RUN. That is not evidence; record manual observations instead.
- `reused` in the summary means the check passed earlier on exactly these files; the log it names is from that run. To run everything again, for example after changing something outside the repo, use `.agents/bin/workspace fast --fresh`.
- Run a long check as a background task and carry on until it reports. Don't wait for it with a `sleep` loop.
- Exclusive checks wait for other worktrees on this machine. Let them wait. If one still times out under load, run it alone before calling it a failure, and report both runs.
