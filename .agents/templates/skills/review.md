---
name: {{slug}}-review
description: Deliver verified changes through a pull request and resolve review findings.
---

{{generated}}

Reviewing someone else's change? Read only [reviewer.md](reviewer.md). The rest is for the author.

## 1 · Open the pull request

- Commit with (#issue), push the branch and open or update a PR to {{default_branch}} using the template.
- Use Closes #n when every criterion has evidence, also for other issues this change finishes. Part of #n keeps an issue open while a criterion is unticked; once all are ticked, cleanup closes it after the merge. Tick the proven criteria on the issue itself.
- If it changes more than about 300 lines, or touches sign-in, permissions, stored data, money or a public contract, fill in Reading guide: what changes for users, the 3–5 places to read in the order that explains it best, and what is most likely to be wrong.

## 2 · Get a review

{{#review_bot}}- Wait for the review comment from {{review_bot}}: watch the PR where your client can, otherwise check `gh pr view --comments` and, for findings on single lines, `gh api repos/{owner}/{repo}/pulls/NUMBER/comments` every few minutes.{{#review_rerun}} If it hasn't started after 5 minutes, comment {{review_rerun}} once.{{/review_rerun}}
- If the bot is known to be out of reviews, skip the wait and get an independent review.
- **A summary, a skipped review, a rate limit notice or a green status without a review is not a review.**
{{#review_local}}- If that, or nothing at all, is what you have after 15 minutes, run `{{review_local}}` in the worktree and put its findings and the commit in a PR comment. It counts only if it finished.
- If it fails twice, or is missing, signed out or out of reviews, get an independent review.
{{/review_local}}{{^review_local}}- If that, or nothing at all, is what you have after 15 minutes, get an independent review.
{{/review_local}}- An independent review is a fresh session that didn't write the change, given the issue, criteria, diff and [reviewer.md](reviewer.md). Say on the PR which kind of review it had.
{{/review_bot}}{{^review_bot}}- Ask for an independent review: the owner, or a fresh session of the same provider given the issue, criteria, diff and [reviewer.md](reviewer.md).
{{/review_bot}}- If the owner waives the review for this PR, link that comment on it and skip the review, never CI.

## 3 · Resolve the findings

- Confirm each finding against the code before you change anything: reviewers can be wrong.
- Fix the real ones, explain the others with evidence, and link deferred finding issues. Rerun checks and push.
{{#review_rerun}}- Pushing does not start a new review: when your fixes are ready, comment {{review_rerun}} once for the final commit, and repeat until resolved. If the bot is out of reviews, send the fixes back to the independent reviewer instead.
{{/review_rerun}}
## 4 · Hand over

- Only when CI and the review are finished on the latest commit, or the review is waived. Until then the PR is still in progress. Check usage again.
- Leave merge to the owner, unless the owner told you to merge this PR{{#audit_merge}} or {{slug}}-audit allows it for your own audit PR{{/audit_merge}}: then merge once CI is done and the review is done or waived.

{{keep}}
