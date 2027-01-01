---
name: {{slug}}-review
description: Deliver verified changes through a pull request and resolve review findings.
---

{{generated}}

Commit with (#issue), push the branch and open or update a PR to {{default_branch}} using the template. Use Closes #n when every criterion has evidence, also for other issues this change finishes: Part of #n keeps an issue open while a criterion is unticked; once all are ticked, cleanup closes it after the merge. Tick the proven criteria on the issue itself. {{#review_bot}}Wait for the review comment from {{review_bot}}: watch the PR where your client can, otherwise check `gh pr view --comments` and, for findings on single lines, `gh api repos/{owner}/{repo}/pulls/NUMBER/comments` every few minutes. {{#review_rerun}}If it hasn't started after 5 minutes, comment {{review_rerun}} once. {{/review_rerun}}**A summary, a skipped review, a rate limit notice or a green status without a review is not a review.** If that, or nothing at all, is what you have after 15 minutes, {{#review_local}}run `{{review_local}}` in the worktree instead and put its findings and the commit in a PR comment. It counts only if it finished: if it fails twice, or is missing, signed out or out of reviews, {{/review_local}}get an independent review: a fresh session that didn't write the change, given the issue, criteria and diff. Say on the PR which kind of review it had. Confirm each finding against the code before you change anything: reviewers can be wrong. Fix the real ones, explain the others with evidence, and link deferred finding issues. Rerun checks and push. {{#review_rerun}}Pushing does not start a new review: when your fixes are ready, comment {{review_rerun}} once for the final commit, and repeat until resolved. {{/review_rerun}}{{/review_bot}}{{^review_bot}}Ask for an independent review: the owner, or a fresh session of the same provider given the issue, criteria and diff. Confirm each finding against the code before you change anything: reviewers can be wrong. Fix the real ones, explain the others with evidence, and link deferred finding issues. Rerun checks and push. {{/review_bot}}If the owner waives the review for this PR, link that comment on it and skip the review, never CI. Otherwise hand over only when CI and the review are finished on the latest commit; until then the PR is still in progress. If the pull request changes more than about 300 lines, or touches sign-in, permissions, stored data, money or a public contract, fill in Reading guide in its description: what changes for users, the 3–5 places to read in the order that explains it best, and what is most likely to be wrong. Check usage again. Leave merge to the owner, unless the owner told you to merge this PR{{#audit_merge}} or {{slug}}-audit allows it for your own audit PR{{/audit_merge}}: then merge once CI is done and the review is done or waived.

## When you are the reviewer

Check every criterion against the code, then go over the diff three times, one question at a time:

1. **Paths.** Walk each changed branch and boundary: empty, zero, missing, repeated, too large, failed halfway, at the same time. Report only those nothing handles.
2. **Deletions.** For each piece of removed code, ask what it did or guaranteed. Report what is gone without the issue asking for it.
3. **Claims.** Only now read the pull request's description. Try to prove each claim wrong in the code.

Give each finding a file, a line and what goes wrong for whom. No findings is a good result: don't invent any.

{{keep}}
