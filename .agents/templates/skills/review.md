---
name: {{slug}}-review
description: Deliver verified changes through a pull request and resolve review findings.
---

{{generated}}

Commit with (#issue), push the branch and open or update a PR to {{default_branch}} using the template. Use Closes #n when every criterion has evidence, also for other issues this change finishes: Part of #n never closes an issue. Tick the proven criteria on the issue itself. {{#review_bot}}Wait for the review comment from {{review_bot}}: watch the PR where your client can, otherwise check `gh pr view --comments` and, for findings on single lines, `gh api repos/{owner}/{repo}/pulls/NUMBER/comments` every few minutes. {{#review_rerun}}If it hasn't started after 5 minutes, comment {{review_rerun}} once. {{/review_rerun}}**A summary, a skipped review, a rate limit notice or a green status without a review is not a review.** If that is all you get within 15 minutes, {{#review_local}}run `{{review_local}}` in the worktree instead and put its findings and the commit in a PR comment. If that command is missing, signed out or out of reviews, {{/review_local}}get an independent review: a fresh session that didn't write the change, given the issue, criteria and diff. Say on the PR which kind of review it had. Fix or explain each finding and link deferred finding issues. Rerun checks and push. {{#review_rerun}}Comment {{review_rerun}} after substantial revisions and repeat until resolved. {{/review_rerun}}{{/review_bot}}{{^review_bot}}Ask for an independent review: the owner, or a fresh session of the same provider given the issue, criteria and diff. Fix or explain each finding and link deferred finding issues. Rerun checks and push. {{/review_bot}}Hand over only when CI and the review are finished on the latest commit; until then the PR is still in progress. Check usage again. Leave merge to the owner, unless the owner told you to merge this PR: then merge once both are done.

{{keep}}
