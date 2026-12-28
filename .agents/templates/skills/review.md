---
name: {{slug}}-review
description: Deliver verified changes through a pull request and resolve review findings.
---

{{generated}}

Run the full gate locally and paste its unedited summary into the PR before opening it. Commit with (#issue), push the branch and open or update a PR to {{default_branch}} using the template. Use Closes #n only with evidence for every criterion. {{#review_bot}}Wait for the review comment from {{review_bot}}: watch the PR where your client can, otherwise check `gh pr view --comments` and, for findings on single lines, `gh api repos/{owner}/{repo}/pulls/NUMBER/comments` every few minutes. If no review arrives within 15 minutes, say so on the PR and ask the owner for a review or an explicit waiver for this PR. Fix or explain each finding and link deferred finding issues. Rerun checks and push. {{#review_rerun}}Comment {{review_rerun}} after substantial revisions and repeat until resolved. {{/review_rerun}}{{/review_bot}}{{^review_bot}}Ask for an independent review: the owner, or a fresh session of the same provider given the issue, criteria and diff. Fix or explain each finding and link deferred finding issues. Rerun checks and push. {{/review_bot}}Record the review link, or the owner's explicit review waiver for this PR, in the PR. Hand over only when CI (if enabled on PRs) and the review or waiver are finished on the latest commit; until then the PR is still in progress. Check usage again. Leave merge to the owner, unless the owner authorizes this specific PR number: then merge once checks and review or waiver are done. Never infer permission for other PRs from that authorization.

{{keep}}
