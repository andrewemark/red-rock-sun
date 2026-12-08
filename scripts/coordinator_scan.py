#!/usr/bin/env python3
"""Digest of what has happened in this project since the coordinator last looked.

Reads git, the task board (if scripts/tasks.py exists) and the Claude Code session transcripts for this
checkout and its worktrees (~/.claude/projects/<slug>*/<session>.jsonl). Standard library only; nothing
here is specific to this project, so the file can be copied to another repo as it is.

  python3 scripts/coordinator_scan.py              # digest since the last check-in
  python3 scripts/coordinator_scan.py --since 24h  # or since an ISO time / Nh / Nd
  python3 scripts/coordinator_scan.py --session ID [--last 30]   # one session's recent turns, longer
  python3 scripts/coordinator_scan.py --mark       # record "checked in now" (run after writing the journal)

Prints NO ACTIVITY on the first line when no session spoke and no commit landed since the last check-in.
State: docs/coordinator/state.json  {"last_checkin": iso, "ignore_sessions": [ids]}.
"""
import argparse
import collections
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "docs", "coordinator", "state.json")
MARKER = "[coordinator check-in]"  # sessions whose first message has this are the coordinator's own runs
UTC = dt.timezone.utc


def sh(*cmd):
    try:
        return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=60).stdout.strip()
    except Exception as e:  # a missing tool should not stop the digest
        return f"(failed: {e})"


def load_state():
    try:
        with open(STATE) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def parse_since(s, state):
    now = dt.datetime.now(UTC)
    if not s:
        s = state.get("last_checkin") or "24h"
    m = re.fullmatch(r"(\d+)([hd])", s)
    if m:
        return now - dt.timedelta(**{"hours" if m.group(2) == "h" else "days": int(m.group(1))})
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.astimezone()


def ts(row):
    t = row.get("timestamp")
    if not isinstance(t, str):
        return None
    try:
        return dt.datetime.fromisoformat(t.replace("Z", "+00:00"))
    except ValueError:
        return None


def text_of(content):
    """Plain text of a message's content, or '' when it is only tool results."""
    if isinstance(content, str):
        return content
    out = []
    for b in content or []:
        if isinstance(b, dict) and b.get("type") == "text":
            out.append(b.get("text", ""))
    return "\n".join(out)


def is_human(row):
    if row.get("type") != "user" or row.get("isSidechain"):
        return False
    origin = row.get("origin")
    if isinstance(origin, dict) and origin.get("kind") not in (None, "human"):
        return False
    t = text_of(row.get("message", {}).get("content")).lstrip()
    return bool(t) and not t.startswith(("<task-notification", "<system-reminder", "<local-command", "<command-",
                                              "Base directory for this skill", "[Image:"))


def clip(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def local(t):
    return t.astimezone().strftime("%m-%d %H:%M")


def transcripts():
    slug = re.sub(r"[^A-Za-z0-9]", "-", ROOT)
    base = os.path.expanduser("~/.claude/projects")
    return sorted(glob.glob(os.path.join(base, slug + "*", "*.jsonl")), key=os.path.getmtime, reverse=True)


def read_session(path, since):
    """One pass over a transcript. Totals for the whole session, detail for rows after `since`."""
    s = dict(id=os.path.basename(path)[:-6], title="", branches=[], first=None, last=None, humans_total=0,
             humans=[], tools=0, edits=collections.Counter(), bash=0, last_text="", first_human="", turns=[])
    with open(path, errors="replace") as f:
        for line in f:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            typ = r.get("type")
            if typ == "custom-title":
                s["title"] = r.get("customTitle") or r.get("title") or s["title"]
                continue
            if typ not in ("user", "assistant") or r.get("isSidechain"):
                continue
            t = ts(r)
            if t:
                s["first"] = s["first"] or t
                s["last"] = t
            b = r.get("gitBranch")
            if b and b not in s["branches"]:
                s["branches"].append(b)
            recent = bool(t and t >= since)
            content = r.get("message", {}).get("content")
            if typ == "user":
                if is_human(r):
                    s["humans_total"] += 1
                    txt = text_of(content)
                    s["first_human"] = s["first_human"] or txt
                    s["turns"].append(("user", t, txt))
                    if recent:
                        s["humans"].append((t, txt))
                continue
            txt = text_of(content)
            if txt.strip():
                s["turns"].append(("claude", t, txt))
                if recent:
                    s["last_text"] = txt
            if recent and isinstance(content, list):
                for blk in content:
                    if isinstance(blk, dict) and blk.get("type") == "tool_use":
                        s["tools"] += 1
                        name, inp = blk.get("name", ""), blk.get("input") or {}
                        if name in ("Edit", "Write", "NotebookEdit") and inp.get("file_path"):
                            s["edits"][os.path.relpath(inp["file_path"], ROOT)] += 1
                        elif name == "Bash":
                            s["bash"] += 1
    return s


def backlog(since):
    """Counts from the task files' front matter: is the list growing faster than it is finished?"""
    files = glob.glob(os.path.join(ROOT, "docs", "tasks", "*.md"))
    by, made, finished = collections.Counter(), [], []
    day = since.astimezone().date().isoformat()
    for p in files:
        head = open(p, errors="replace").read(1500)
        if not head.startswith("---"):
            continue
        f = {m.group(1): m.group(2).split("#")[0].strip()
             for m in re.finditer(r"^(\w+):[ \t]*(.*)$", head.split("---")[1], re.M)}
        if "status" not in f:
            continue
        slug = os.path.basename(p)[:-3]
        by[f["status"]] += 1
        if f.get("created", "") >= day:
            made.append(slug)
        if f.get("done") and f["done"] >= day:
            finished.append(slug)
    if not by:
        return
    open_n = sum(n for s, n in by.items() if s != "done")
    print(f"\n## Backlog\n{open_n} open ({by['todo']} to do, {by['parked']} parked on the user), {by['done']} done.")
    print(f"Since {day} (dates only): {len(made)} created, {len(finished)} finished"
          + (f" ({', '.join(sorted(finished))})" if finished else "") + ".")
    if len(made) <= 8 and made:
        print("created: " + ", ".join(sorted(made)))


def show_session(sid, last):
    for p in transcripts():
        if os.path.basename(p).startswith(sid):
            s = read_session(p, dt.datetime.max.replace(tzinfo=UTC))
            print(f"# {s['title'] or '(untitled)'}  {s['id']}  branches: {', '.join(s['branches'])}")
            for who, t, txt in s["turns"][-last:]:
                print(f"\n[{who} {local(t) if t else '?'}] {clip(txt, 1500)}")
            return
    sys.exit(f"no transcript starts with {sid}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--since")
    ap.add_argument("--session")
    ap.add_argument("--last", type=int, default=30)
    ap.add_argument("--mark", action="store_true")
    a = ap.parse_args()
    state = load_state()

    if a.mark:
        state["last_checkin"] = dt.datetime.now(UTC).isoformat(timespec="seconds")
        state.setdefault("ignore_sessions", [])
        os.makedirs(os.path.dirname(STATE), exist_ok=True)
        with open(STATE, "w") as f:
            json.dump(state, f, indent=2)
        print("marked", state["last_checkin"])
        return
    if a.session:
        return show_session(a.session, a.last)

    since = parse_since(a.since, state)
    ignore = set(state.get("ignore_sessions", []))
    sessions = []
    for p in transcripts():
        if dt.datetime.fromtimestamp(os.path.getmtime(p), UTC) < since:
            break  # sorted newest first
        if os.path.basename(p)[:-6] in ignore:
            continue
        s = read_session(p, since)
        if MARKER in s["first_human"] or not (s["humans"] or s["tools"]):
            continue
        sessions.append(s)

    commits = sh("git", "log", "--all", "--no-merges", f"--since={since.isoformat()}",
                 "--format=%h %ad %d %s", "--date=format:%m-%d %H:%M")
    if not sessions and not commits:
        print(f"NO ACTIVITY since {local(since)}")
        return

    print(f"# Activity since {local(since)} (now {local(dt.datetime.now(UTC))}, local time)\n")
    print("## Git")
    print("checked out:", sh("git", "branch", "--show-current"))
    for line in sh("git", "for-each-ref", "refs/heads", "--format=%(refname:short)").splitlines():
        if line != "main":
            n = sh("git", "rev-list", "--count", f"main..{line}")
            files = sh("git", "diff", "--stat", f"main...{line}").splitlines()
            print(f"branch {line}: {n} commits ahead of main; {files[-1].strip() if files else 'no diff'}")
    print("worktrees:", len(sh("git", "worktree", "list").splitlines()))
    print("uncommitted:\n" + (sh("git", "status", "--short") or "(clean)"))
    print("commits:\n" + (commits or "(none)"))

    if os.path.exists(os.path.join(ROOT, "scripts", "tasks.py")):
        print("\n## Task board\n" + sh(sys.executable, "scripts/tasks.py"))
    backlog(since)

    print(f"\n## Sessions with activity ({len(sessions)})")
    for s in sessions:
        age_h = (s["last"] - s["first"]).total_seconds() / 3600 if s["first"] and s["last"] else 0
        print(f"\n### {s['title'] or '(untitled)'}  [{s['id'][:8]}]")
        print(f"branches: {', '.join(s['branches']) or '?'}; session spans {age_h:.1f} h, "
              f"{s['humans_total']} user messages in all; last active {local(s['last']) if s['last'] else '?'}")
        print(f"since last check-in: {len(s['humans'])} user messages, {s['tools']} tool calls ({s['bash']} shell)")
        if s["edits"]:
            print("files edited: " + ", ".join(f"{f} ×{n}" for f, n in s["edits"].most_common(8)))
        for t, txt in s["humans"][-10:]:
            print(f"  user {local(t)}: {clip(txt, 400)}")
        if s["last_text"]:
            print(f"  last reply: {clip(s['last_text'], 900)}")


if __name__ == "__main__":
    main()
