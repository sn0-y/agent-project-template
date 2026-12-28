"""Remove worktrees whose pull request has merged, with their test services and branches.

A worktree goes only when GitHub says its pull request merged, every local commit was in that pull
request and nothing is uncommitted. Ignored files go with it. Used by .agents/bin/workspace sweep and new.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agentlib import ROOT, git, services_name  # noqa: E402

LABEL = "label=com.docker.compose.project="


class Keep(Exception):
    """Why a worktree stays."""


class Broken(Keep):
    """A tool failed, so the answer is unknown."""


def run(*args, timeout=60):
    try:
        result = subprocess.run(args, cwd=ROOT, text=True, capture_output=True, timeout=timeout)
    except FileNotFoundError:
        raise Broken(f"{args[0]} is not installed") from None
    except subprocess.TimeoutExpired:
        raise Broken(f"{args[0]} did not answer in {timeout} seconds") from None
    if result.returncode:
        lines = result.stderr.strip().splitlines()
        raise Broken(f"{args[0]} failed: {lines[-1] if lines else 'no message'}")
    return result.stdout.strip()


def pull_requests(*query):
    answer = run("gh", "pr", "list", *query, "--json", "number,state,headRefOid", timeout=30)
    try:
        return json.loads(answer or "[]")
    except ValueError:
        raise Broken("gh gave an answer that is not JSON") from None


def worktrees():
    """Every linked worktree as {worktree, HEAD, branch, locked...}. Git lists the main checkout first."""
    blocks = (git("worktree", "list", "--porcelain", cwd=ROOT) or "").split("\n\n")
    return [dict(line.partition(" ")[::2] for line in block.splitlines()) for block in blocks[1:] if block.strip()]


def merged_pull_request(tree, main):
    """The merged pull request that holds this worktree's commits, or Keep."""
    branch = tree.get("branch", "").removeprefix("refs/heads/")
    if not branch or branch == main:
        raise Keep("no task branch")
    found = pull_requests("--state", "all", "--head", branch)
    if any(pr["state"] == "OPEN" for pr in found):
        raise Keep("open pull request")
    merged = [pr for pr in found if pr["state"] == "MERGED"]
    if not merged:
        raise Keep("no merged pull request")
    return branch, merged


def holds(pr, commit):
    """Was this commit part of the pull request? "Update branch" on GitHub leaves the local branch behind."""
    if pr["headRefOid"] == commit:
        return True
    if git("cat-file", "-e", pr["headRefOid"], check=False, cwd=ROOT) is None:
        git("fetch", "--quiet", "origin", f"refs/pull/{pr['number']}/head", check=False, cwd=ROOT)
    return git("merge-base", "--is-ancestor", commit, pr["headRefOid"], check=False, cwd=ROOT) is not None


def check_files(tree, started_in):
    path = Path(tree["worktree"])
    if "locked" in tree:
        raise Keep("locked")
    if not path.is_dir():
        raise Keep("its folder is missing, run git worktree prune")
    if any(path == used or path in used.parents for used in (ROOT, started_in)):
        raise Keep("in use by this command")
    status = git("status", "--porcelain", "--untracked-files=normal", check=False, cwd=path)
    if status is None or status:
        raise Keep("uncommitted files")


def remove_services(name):
    """Everything Docker labels with this Compose project, and nothing else."""
    for kind, listing, removal in (("container", ["ps", "-aq"], ["rm", "-f", "-v"]),
                                   ("network", ["network", "ls", "-q"], ["network", "rm"]),
                                   ("volume", ["volume", "ls", "-q"], ["volume", "rm"])):
        ids = run("docker", *listing, "--filter", LABEL + name).split()
        if ids:
            run("docker", *removal, *ids)


def remove_origin_branch(branch, commits):
    """Delete the branch on origin unless it moved on or another pull request targets it. Returns a note."""
    ref = f"refs/heads/{branch}"
    tip = run("git", "ls-remote", "origin", ref).split("\t")[0]
    if tip and tip not in commits:
        return "origin branch kept: it has other commits"
    if tip:
        if pull_requests("--state", "open", "--base", branch):
            return "origin branch kept: an open pull request targets it"
        run("git", "push", "--quiet", "--no-verify", f"--force-with-lease={ref}:{tip}", "origin", f":{ref}")
    git("update-ref", "-d", f"refs/remotes/origin/{branch}", check=False, cwd=ROOT)
    return ""


def remove(cfg, tree, branch, merged):
    path, commit = tree["worktree"], tree["HEAD"]
    git_dir = Path(run("git", "-C", path, "rev-parse", "--absolute-git-dir"))
    if (git_dir / "agent-compose.yml").exists():
        remove_services(services_name(cfg["slug"], path, git_dir))
    run("git", "worktree", "remove", path)  # refuses if a file changed in the meantime
    run("git", "branch", "--quiet", "-D", branch)
    try:
        return remove_origin_branch(branch, {commit, *(pr["headRefOid"] for pr in merged)})
    except Keep as reason:
        return f"origin branch kept: {reason}"


def sweep(cfg, started_in, quiet=False):
    """Remove what has merged and print a line for each. With quiet, unmerged work gets no line. Never raises."""
    trees = worktrees()
    main = cfg.get("default_branch", "main")

    def ask(tree):
        try:
            return merged_pull_request(tree, main), None
        except Keep as reason:
            return None, reason

    with ThreadPoolExecutor(8) as pool:
        answers = list(pool.map(ask, trees))
    ok, told = True, set()
    for tree, (answer, reason) in zip(trees, answers):
        try:
            if not answer:
                raise reason
            branch, merged = answer
            check_files(tree, started_in)
            merged = [pr for pr in merged if holds(pr, tree["HEAD"])]
            if not merged:
                raise Keep("commits that are not in the merged pull request")
            note = remove(cfg, tree, branch, merged)
            print(f"swept {tree['worktree']}: {branch} merged in #{merged[0]['number']}" + (f" ({note})" if note else ""))
        except Keep as why:
            if isinstance(why, Broken):
                ok = False
                if quiet and str(why) in told:
                    continue
                told.add(str(why))
            elif quiet and not answer:
                continue
            print(f"kept {tree['worktree']}: {why}")
    sys.stdout.flush()
    return ok
