#!/usr/bin/env python3
"""Close issues whose work has merged. .agents/bin/workspace sweep and new run this after removing worktrees.

  python3 .agents/bin/leftovers.py [--dry-run]

GitHub closes an issue only when a pull request says "Closes #n". This also closes a task whose criteria are all
ticked after a "Part of #n" pull request merged, and an epic whose sub-issues are all closed. Anything less certain
is listed for an agent to check against the code. Issues labelled gate, needs-owner, intake or decision never close here,
and a claimed task whose claim is still fresh stays open unless a merged pull request says it closes it.
"""
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agentlib import ROOT, load  # noqa: E402

OWNER_LABELS = {"gate", "needs-owner", "intake", "decision"}
CLAIM_LASTS = timedelta(days=1)  # without activity for longer, in-progress is a forgotten label
FIELDS = """number title state createdAt updatedAt body labels(first: 100) { nodes { name } } subIssuesSummary { completed total }
  reopened: timelineItems(itemTypes: [REOPENED_EVENT]) { totalCount }
  references: timelineItems(last: 100, itemTypes: [CROSS_REFERENCED_EVENT]) { pageInfo { hasPreviousPage } nodes { ... on CrossReferencedEvent {
    willCloseTarget source { ... on PullRequest { number state baseRefName createdAt mergedAt repository { nameWithOwner } } } } } }"""
QUERY = """query($owner: String!, $name: String!, $endCursor: String) {
  repository(owner: $owner, name: $name) { nameWithOwner issues(first: 50, after: $endCursor, states: OPEN) {
    pageInfo { hasNextPage endCursor } nodes { %s } } } }""" % FIELDS
ONE = """query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) { issue(number: $number) { %s } } }""" % FIELDS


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


def reread(number):
    """The issue as it is now: labels, pull requests and state can change while the others are handled."""
    return json.loads(gh("api", "graphql", "-f", f"query={ONE}", "-F", "owner={owner}", "-F", "name={repo}",
                         "-F", f"number={number}", "--jq", ".data.repository.issue"))


def fresh_claim(issue):
    touched = datetime.fromisoformat(issue["updatedAt"].replace("Z", "+00:00"))
    return datetime.now(timezone.utc) - touched < CLAIM_LASTS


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
    boxes = re.findall(r"(?m)^[\s>]*(?:[-*+]|\d+[.)])\s+\[([^\]\n]{0,3})\](?![(\[:])", issue["body"] or "")
    ticked = bool(boxes) and all(box in ("x", "X") for box in boxes)
    # A pull request merged before the issue existed only led to it.
    after = [pr["number"] for _, pr in merged if pr["mergedAt"] > issue["createdAt"]]
    closing = [pr["number"] for closes, pr in merged if closes]
    why = ""
    if "epic" in labels:
        if subs["total"]:
            why = "every sub-issue is closed"
    elif closing:
        why = f"#{closing[-1]} closes it and has merged"
    elif after and ticked:
        if "in-progress" in labels and fresh_claim(issue):
            return "keep", "claimed, with activity in the last day"
        why = f"every criterion is ticked and #{after[-1]} has merged"
    if why and issue["references"]["pageInfo"]["hasPreviousPage"]:
        return "check", f"{why}, but it has too many references to rule out an open pull request"
    if why:
        return ("check", f"{why}, but it was reopened") if issue["reopened"]["totalCount"] else ("close", why)
    # An older pull request only led to this issue. A newer one may have fixed it.
    later = [pr["number"] for _, pr in merged if pr["createdAt"] > issue["createdAt"]]
    if merged and ticked and "epic" not in labels and not after:
        return "check", "every criterion is ticked, but no pull request has merged since it was opened"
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
            closed = 0
            for issue, why in finished:
                if not dry_run:
                    now = reread(issue["number"])
                    verdict, reason = decide(now, repo, main) if now["state"] == "OPEN" else ("keep", "")
                    if verdict == "check":
                        check.append((now, reason))
                    if verdict != "close":
                        continue
                    gh("issue", "close", str(issue["number"]), "--reason", "completed", "--comment",
                       f"Closed automatically: {why}. Reopen it if something is left; it won't be closed this way again.")
                closed += 1
                print(f"{'would close' if dry_run else 'closed'} #{issue['number']} {issue['title']}: {why}")
            if dry_run or not closed:
                break
        stale = json.loads(gh("issue", "list", "--state", "closed", "--label", "in-progress", "--limit", "100",
                              "--json", "number") or "[]")
        for issue in stale:
            if not dry_run:
                if reread(issue["number"])["state"] != "CLOSED":
                    continue  # reopened meanwhile, so the label may be a new claim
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
