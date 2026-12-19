#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Commit an unpacked Debian source package to the debian/<suite> branch, then open a pull request.

The commit is made through GitHub's Git Data API with the workflow's GITHUB_TOKEN and no custom
author, so GitHub signs it and it shows as Verified, as the signed-commits rule requires.

The debian/<suite> branch holds Debian's files exactly as released, plus the Cannux-only files
listed in CANNUX_PATHS (README, workflows and so on), which are carried over unchanged. Cannux's
own changes to Debian's files happen on main only. Merging the pull request brings each new
Debian release into main, and git merges it with Cannux's changes.

Usage: import_debian.py SOURCE_DIR MESSAGE_FILE
Environment: GITHUB_TOKEN, GITHUB_REPOSITORY, and optionally SUITE (default trixie),
MAIN_BRANCH (default main) and PR_BODY_FILE.
"""
import base64
import json
import os
import stat
import sys
import urllib.error
import urllib.request

# Top-level paths that belong to Cannux, not Debian. They're kept from the branch's previous
# commit, and Debian's source must not contain them.
CANNUX_PATHS = ("README.md", ".github", "scripts", "CANNUX.md")


class GitHub:
    def __init__(self, repo, token, api="https://api.github.com"):
        self.base = f"{api}/repos/{repo}"
        self.token = token

    def call(self, method, path, body=None, ok_missing=False):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method)
        req.add_header("Authorization", f"Bearer {self.token}")
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        if data is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if ok_missing and err.code == 404:
                return None
            raise SystemExit(f"GitHub API {method} {path} failed: {err.code} {err.read().decode()[:500]}")


def scan_source(src):
    """Return {path: (mode, content bytes)} for every file and symlink under src."""
    files = {}
    for root, dirs, names in os.walk(src):
        dirs.sort()
        for name in sorted(names + [d for d in dirs if os.path.islink(os.path.join(root, d))]):
            full = os.path.join(root, name)
            rel = os.path.relpath(full, src).replace(os.sep, "/")
            st = os.lstat(full)
            if stat.S_ISLNK(st.st_mode):
                files[rel] = ("120000", os.readlink(full).encode())
            elif stat.S_ISREG(st.st_mode):
                mode = "100755" if st.st_mode & 0o111 else "100644"
                with open(full, "rb") as fh:
                    files[rel] = (mode, fh.read())
            # Other types (devices, sockets) never appear in a source package; skip them.
        dirs[:] = [d for d in dirs if not os.path.islink(os.path.join(root, d))]
    return files


def is_cannux(path):
    top = path.split("/", 1)[0]
    return top in CANNUX_PATHS


def build_tree(gh, files, kept_entries):
    """Upload blobs and create one tree. kept_entries are tree entries reused as they are."""
    entries = list(kept_entries)
    for path, (mode, content) in sorted(files.items()):
        blob = gh.call("POST", "/git/blobs",
                       {"content": base64.b64encode(content).decode(), "encoding": "base64"})
        entries.append({"path": path, "mode": mode, "type": "blob", "sha": blob["sha"]})
    return gh.call("POST", "/git/trees", {"tree": entries})["sha"]


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    src, message_file = sys.argv[1], sys.argv[2]
    suite = os.environ.get("SUITE", "trixie")
    main_branch = os.environ.get("MAIN_BRANCH", "main")
    branch = f"debian/{suite}"
    gh = GitHub(os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_TOKEN"])

    files = scan_source(src)
    clashes = sorted(p for p in files if is_cannux(p))
    if clashes:
        raise SystemExit("Debian's source contains paths reserved for Cannux files: " + ", ".join(clashes))
    if "debian/changelog" not in files:
        raise SystemExit(f"{src} doesn't look like a Debian source package (no debian/changelog)")

    # The first import starts from main, so the branches share history and a pull request works.
    # Later imports build on the previous import.
    ref = gh.call("GET", f"/git/ref/heads/{branch}", ok_missing=True)
    if ref is None:
        ref = gh.call("GET", f"/git/ref/heads/{main_branch}")
    parent = ref["object"]["sha"]
    parent_tree = gh.call("GET", f"/git/commits/{parent}")["tree"]["sha"]
    old = gh.call("GET", f"/git/trees/{parent_tree}?recursive=1")
    if old.get("truncated"):
        raise SystemExit("The previous tree is too large to read in one request")
    kept = [{"path": e["path"], "mode": e["mode"], "type": e["type"], "sha": e["sha"]}
            for e in old["tree"] if e["type"] == "blob" and is_cannux(e["path"])]

    tree = build_tree(gh, files, kept)
    if tree == parent_tree:
        print(f"{branch} already has exactly this source; nothing to import.")
        return

    with open(message_file, encoding="utf-8") as fh:
        message = fh.read()
    commit = gh.call("POST", "/git/commits", {"message": message, "tree": tree, "parents": [parent]})
    print(f"Created commit {commit['sha']} (verified: {commit.get('verification', {}).get('verified')})")

    if gh.call("GET", f"/git/ref/heads/{branch}", ok_missing=True) is None:
        gh.call("POST", "/git/refs", {"ref": f"refs/heads/{branch}", "sha": commit["sha"]})
    else:
        gh.call("PATCH", f"/git/refs/heads/{branch}", {"sha": commit["sha"], "force": False})
    print(f"Updated {branch}")

    owner = os.environ["GITHUB_REPOSITORY"].split("/")[0]
    open_prs = gh.call("GET", f"/pulls?state=open&head={owner}:{branch}&base={main_branch}")
    if open_prs:
        print(f"Pull request already open: {open_prs[0]['html_url']}")
        return
    body = message
    if os.environ.get("PR_BODY_FILE"):
        with open(os.environ["PR_BODY_FILE"], encoding="utf-8") as fh:
            body = fh.read()
    pr = gh.call("POST", "/pulls", {"title": message.splitlines()[0], "head": branch,
                                    "base": main_branch, "body": body})
    print(f"Opened pull request: {pr['html_url']}")


if __name__ == "__main__":
    main()
