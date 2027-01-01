# When you are the reviewer

{{generated_part}}

Get the criteria with `.agents/bin/spec` and the issue's requirement IDs. Check each one against the code, then go over the diff three times, one question at a time:

1. **Paths.** Walk each changed branch and boundary: empty, zero, missing, repeated, too large, failed halfway, at the same time. Report only those nothing handles.
2. **Deletions.** For each piece of removed code, ask what it did or guaranteed. Report what is gone without the issue asking for it.
3. **Claims.** Only now read the pull request's description. Try to prove each claim wrong in the code.

Give each finding a file, a line and what goes wrong for whom. No findings is a good result: don't invent any.
