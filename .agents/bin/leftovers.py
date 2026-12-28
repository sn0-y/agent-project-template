#!/usr/bin/env python3
"""Close issues whose work has merged. .agents/bin/workspace sweep and new run this after removing worktrees.

  python3 .agents/bin/leftovers.py [--dry-run]

GitHub closes an issue only when a pull request says "Closes #n". This also closes a task whose criteria are all
ticked after a "Part of #n" pull request merged, and an epic whose sub-issues are all closed. Anything less certain
is listed for an agent to check against the code. Issues labelled gate, needs-owner, intake or decision never close here.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agentlib import ROOT, load  # noqa: E402

OWNER_LABELS = {"gate", "needs-owner", "intake", "decision"}
QUERY = """query($owner: String!, $name: String!, $endCursor: String) {
  repository(owner: $owner, name: $name) { nameWithOwner issues(first: 50, after: $endCursor, states: OPEN) {
    pageInfo { hasNextPage endCursor }
    nodes { number title createdAt body labels(first: 20) { nodes { name } } subIssuesSummary { completed total }
      reopened: timelineItems(itemTypes: [REOPENED_EVENT]) { totalCount }
      references: timelineItems(last: 50, itemTypes: [CROSS_REFERENCED_EVENT]) { nodes { ... on CrossReferencedEvent {
        willCloseTarget source { ... on PullRequest { number state baseRefName createdAt repository { nameWithOwner } } } } } }
    } } } }"""


class Unavailable(Exception):
    """GitHub could not be asked."""


def gh(*args):
    try:
        result = subprocess.run(["gh", *args], cwd=ROOT, text=True, capture_output=True, timeout=30)
    except (FileNotFoundError, subprocess.TimeoutExpired) as problem:
        raise Unavailable(f"gh: {type(problem).__name__}") from None
    if result.returncode:
        lines = result.stderr.strip().splitlines()
        raise Unavailable(f"gh failed: {lines[-1] if lines else 'no message'}")
    return result.stdout.strip()


def open_issues():
    """(owner/name, every open issue). gh fills in {owner} and {repo} from the checkout."""
    out = gh("api", "graphql", "--paginate", "-f", f"query={QUERY}", "-F", "owner={owner}", "-F", "name={repo}",
             "--jq", ".data.repository | {repo: .nameWithOwner, issues: .issues.nodes}")
    pages = [json.loads(line) for line in out.splitlines()]
    return pages[0]["repo"], [issue for page in pages for issue in page["issues"]]


def decide(issue, repo, main):
    """("close" | "check" | "keep", why)"""
    labels = {label["name"] for label in issue["labels"]["nodes"]}
    if labels & OWNER_LABELS:
        return "keep", "the owner's"
    events = [(e["willCloseTarget"], e["source"]) for e in issue["references"]["nodes"] if e.get("source")]
    events = [(closes, pr) for closes, pr in events if pr["repository"]["nameWithOwner"] == repo]
    if any(pr["state"] == "OPEN" for _, pr in events):
        return "keep", "an open pull request"
    subs = issue["subIssuesSummary"]
    if subs["total"] > subs["completed"]:
        return "keep", "open sub-issues"
    merged = [(closes, pr) for closes, pr in events if pr["state"] == "MERGED" and pr["baseRefName"] == main]
    boxes = re.findall(r"(?m)^\s*[-*] \[([ xX])\]", issue["body"] or "")
    closing = [pr["number"] for closes, pr in merged if closes]
    why = ""
    if "epic" in labels:
        if subs["total"]:
            why = "every sub-issue is closed"
    elif closing:
        why = f"#{closing[-1]} closes it and has merged"
    elif merged and boxes and " " not in boxes:
        why = f"every criterion is ticked and #{merged[-1][1]['number']} has merged"
    if why:
        return ("check", f"{why}, but it was reopened") if issue["reopened"]["totalCount"] else ("close", why)
    # An older pull request only led to this issue. A newer one may have fixed it.
    later = [pr["number"] for _, pr in merged if pr["createdAt"] > issue["createdAt"]]
    if later and "epic" not in labels:
        return "check", "mentioned by merged " + ", ".join(f"#{n}" for n in later[-3:])
    return "keep", ""


def tidy(cfg, dry_run=False, quiet=False):
    """Close what is finished and print a line for each. False if GitHub could not be asked. Never raises."""
    main, check = cfg.get("default_branch", "main"), []
    try:
        for _ in range(5):  # closing the last task can finish its epic
            repo, issues = open_issues()
            verdicts = [(issue, *decide(issue, repo, main)) for issue in issues]
            check = [(issue, why) for issue, verdict, why in verdicts if verdict == "check"]
            finished = [(issue, why) for issue, verdict, why in verdicts if verdict == "close"]
            for issue, why in finished:
                if not dry_run:
                    gh("issue", "close", str(issue["number"]), "--reason", "completed", "--comment",
                       f"Closed automatically: {why}. Reopen it if something is left; it won't be closed this way again.")
                print(f"{'would close' if dry_run else 'closed'} #{issue['number']} {issue['title']}: {why}")
            if dry_run or not finished:
                break
        stale = json.loads(gh("issue", "list", "--state", "closed", "--label", "in-progress", "--limit", "100",
                              "--json", "number") or "[]")
        for issue in stale:
            if not dry_run:
                gh("issue", "edit", str(issue["number"]), "--remove-label", "in-progress")
            print(f"{'would remove' if dry_run else 'removed'} in-progress from closed #{issue['number']}")
    except (Unavailable, ValueError, IndexError) as problem:
        print(f"issues not tidied: {problem}")
        return False
    if check and quiet:
        print(f"{len(check)} open issues may be finished: python3 .agents/bin/leftovers.py lists them")
    elif check:
        print("Check these against the code, and close each one that is done with a comment that says why:")
        for issue, why in check:
            print(f"  #{issue['number']} {issue['title']}: {why}")
    sys.stdout.flush()
    return True


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--dry-run"]):
        sys.exit(__doc__)
    sys.exit(0 if tidy(load(), dry_run=bool(sys.argv[1:])) else 1)
