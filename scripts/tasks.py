"""Crude project board for this repo: one markdown file per feature in docs/tasks/, git branches as claims.

  python3 scripts/tasks.py              board: in progress, awaiting review, ready (in order), blocked, parked, done
  python3 scripts/tasks.py next [-i initiative]   the top ready task (unclaimed, dependencies done)
  python3 scripts/tasks.py new <slug> "Title" [-p 2] [-d slug,slug] [-a area] [-i initiative] [-k explore]
  python3 scripts/tasks.py initiative            initiatives with progress
  python3 scripts/tasks.py initiative <slug>     one initiative's tasks by state
  python3 scripts/tasks.py initiative new <slug> "Title" [-p 2]
  python3 scripts/tasks.py check        validate every task file (exit 1 on problems)
  python3 scripts/tasks.py board --write   also write docs/tasks/BOARD.md (on main only)
  python3 scripts/tasks.py review [slug]   finished tasks waiting for the user's check, with how to check each
  python3 scripts/tasks.py review --wait <slug>   block until the user decides on that task's current commit, then
                                           print the decision and exit (run it in the background after staging a check)
                                           (the same list with approve / send back buttons: scripts/review.py)

How state is read (no server, no GitHub):
  - main's copy of each task file is the truth for todo / parked / done. On main the working tree is read (so
    uncommitted edits show); on any other branch the `main` ref is read, so every worktree sees the same board.
  - A task is claimed (in progress) when a branch named task/<slug> or containing task-<slug> exists. Its own copy
    of the task file on that branch says how far it got; status: done there means "finished, awaiting review".
  - Merging the branch into main makes it done on the board (done on main wins over any leftover branch).
  - An initiative (docs/tasks/initiatives/<slug>.md) groups tasks that name it in `initiative:`. It is never
    claimed; its progress is read from its tasks. It is edited on main, like the board.
  - A task says how much it needs the user in `user:` (check = runs alone and ends with a staged check;
    hands-on = the user is in the loop throughout). A finished task has a `## How to check` section. The user's
    decision on it (approved / sent back, with a note) is kept per task in <git dir>/review/<slug>.json, shared
    by every worktree and never committed; it counts only for the commit it was made on.
Standard library only; run with any python3 from the repo root.
"""
import datetime, json, os, re, subprocess, sys, time

TASKS = "docs/tasks"
INITS = TASKS + "/initiatives"
STATUSES = ("todo", "parked", "done")
INIT_STATUSES = ("active", "parked", "done")
USERS = ("check", "hands-on")      # check: runs alone, ends with How to check; hands-on: needs the user throughout
KINDS = ("build", "explore")          # explore: answer questions and write findings; ships no site changes
SLUG = r"[a-z0-9]+(-[a-z0-9]+)*"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git(*a):
    r = subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            line = line.split("  #")[0].rstrip()
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
    deps = meta.get("depends", "").strip("[] ")
    meta["depends"] = [d.strip() for d in deps.split(",") if d.strip()]
    try: meta["priority"] = int(meta.get("priority", 9))
    except ValueError: meta["priority"] = 9
    meta["boxes"] = len(re.findall(r"^\s*- \[[ xX]\]", text, re.M))
    meta["ticked"] = len(re.findall(r"^\s*- \[[xX]\]", text, re.M))
    logs = re.findall(r"^### (\d{4}-\d{2}-\d{2})", text.split("## Work log", 1)[-1], re.M) if "## Work log" in text else []
    meta["last_log"] = max(logs) if logs else ""
    meta["how"] = section(text, "How to check")
    return meta


def section(text, name):
    """The body of a `## name` section of a task file, or ''."""
    m = re.search(rf"^## {re.escape(name)}[ \t]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1).strip() if m else ""


def review_dir():
    d = git("rev-parse", "--path-format=absolute", "--git-common-dir").strip()
    return os.path.join(d, "review") if d else ""


def decision(slug, tip=None):
    """The user's decision on a finished task, if it was made on this commit of its branch."""
    try: d = json.load(open(os.path.join(review_dir(), slug + ".json")))
    except (OSError, ValueError): return {}
    return d if tip is None or d.get("tip") == tip else {}


def decide(slug, what, note, tip):
    os.makedirs(review_dir(), exist_ok=True)
    d = {"slug": slug, "decision": what, "note": note, "tip": tip,
         "at": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
    json.dump(d, open(os.path.join(review_dir(), slug + ".json"), "w"), indent=1)
    return d


def branch():
    return git("rev-parse", "--abbrev-ref", "HEAD").strip()


def local_files(folder):
    """{slug: text} for the .md files in folder, from the working tree."""
    d = os.path.join(HERE, folder)
    return {f[:-3]: open(os.path.join(d, f)).read() for f in (sorted(os.listdir(d)) if os.path.isdir(d) else [])
            if f.endswith(".md") and f not in ("README.md", "BOARD.md")}


def main_files(folder=TASKS):
    """{slug: text} from main: working tree when on main, else the main ref."""
    if branch() == "main": return local_files(folder)
    out = {}
    for path in git("ls-tree", "--name-only", "main", folder + "/").split():
        f = os.path.basename(path)
        if f.endswith(".md") and f not in ("README.md", "BOARD.md"):
            out[f[:-3]] = git("show", f"main:{path}")
    return out


def load_inits(files=None):
    files = main_files(INITS) if files is None else files
    return {s: {"slug": s, **parse(t)} for s, t in files.items()}


def claims(slugs):
    """{slug: [branch, ...]} for branches named task/<slug> or containing task-<slug> (longest slug wins)."""
    found = {}
    for b in git("for-each-ref", "--format=%(refname:short)", "refs/heads").split():
        best = None
        for s in slugs:
            if re.search(rf"(^|[/-])task[-/]{re.escape(s)}($|[^a-z0-9])", b) and (best is None or len(s) > len(best)):
                best = s
        if best: found.setdefault(best, []).append(b)
    return found


def branch_only_files(known):
    """{slug: text} for task files that are not on main yet and sit on a branch claiming that slug (a task created on
    its own branch), so the board and the review page show it before it is merged."""
    out = {}
    for b in git("for-each-ref", "--format=%(refname:short)", "refs/heads").split():
        if not re.search(r"(^|[/-])task[-/]", b): continue
        for path in git("ls-tree", "--name-only", b, TASKS + "/").split():
            s = os.path.basename(path)[:-3]
            if path.endswith(".md") and s not in known and s not in out and s not in ("README", "BOARD") and claims([s]).get(s) == [b]:
                out[s] = git("show", f"{b}:{path}")
    return out


def load():
    files = main_files(); only = branch_only_files(files); files.update(only)
    tasks = {s: {"slug": s, **parse(t)} for s, t in files.items()}
    for s in only: tasks[s]["status"] = "todo"     # not on main yet: its own branch says how far it got (branch_status)
    for s, bs in claims(list(tasks)).items():
        t = tasks[s]; t["branches"] = bs
        bt = git("show", f"{bs[0]}:{TASKS}/{s}.md")
        if bt:
            bm = parse(bt); t["branch_status"] = bm.get("status"); t["branch_boxes"] = (bm["ticked"], bm["boxes"])
            t["branch_log"] = bm["last_log"]
            t["ahead"] = git("rev-list", "--count", f"main..{bs[0]}").strip()
            t["how"] = bm["how"]; t["user"] = bm.get("user") or t.get("user")
            t["tip"] = git("rev-parse", "--short", bs[0]).strip()
            t["tip_date"] = git("log", "-1", "--format=%cI", bs[0]).strip()
            t["decision"] = decision(s, t["tip"])
    return tasks


PARKED = "Parked (waiting on the user)"


def state(t, done):
    if t.get("status") == "done": return "Done"
    if t.get("branches"):                # a fresh claim has no commits yet; a merged one is done on main (checked above)
        return "Awaiting review" if t.get("branch_status") == "done" else "In progress"
    if t.get("status") == "parked": return PARKED
    return "Ready" if all(d in done for d in t["depends"]) else "Blocked"


def board(tasks, initiative=None):
    done = {s for s, t in tasks.items() if t.get("status") == "done"}
    rows = {"In progress": [], "Awaiting review": [], "Ready": [], "Blocked": [], PARKED: [], "Done": []}
    for t in sorted(tasks.values(), key=lambda t: (t["priority"], t.get("created", ""), t["slug"])):
        if initiative is None or t.get("initiative") == initiative: rows[state(t, done)].append(t)
    rows["Done"].sort(key=lambda t: t.get("done", ""), reverse=True)
    return rows


def progress(tasks, inits):
    """Per initiative: counts by state and the next ready task."""
    out = {}
    for s, i in sorted(inits.items(), key=lambda kv: (kv[1].get("status") == "done", kv[1]["priority"], kv[0])):
        rows = board(tasks, s)
        out[s] = {**i, "rows": rows, "n": sum(len(v) for v in rows.values())}
    return out


def init_line(p, md=False):
    r = p["rows"]; name = f"[{p['slug']}](initiatives/{p['slug']}.md)" if md else p["slug"]
    parts = [f"{len(r['Done'])}/{p['n']} done"]
    parts += [f"{len(r[k])} {k.lower()}" for k in ("In progress", "Awaiting review", "Ready", "Blocked") if r[k]]
    if r[PARKED]: parts.append(f"{len(r[PARKED])} waiting on the user")
    s = f"{name} {p.get('title', '')} — {', '.join(parts)}"
    if p.get("status") != "active": s += f" [{p.get('status')}]"
    elif r["Ready"]: s += f"; next: {r['Ready'][0]['slug']}"
    return s


def line(t, sec, md=False):
    name = f"[{t['slug']}]({t['slug']}.md)" if md else t["slug"]
    s = f"{name} {t.get('title', '')}"
    if t.get("kind") == "explore": s = s.replace(name + " ", name + " (explore) ", 1)
    if t.get("user") == "hands-on": s = s.replace(name + " ", name + " (hands-on) ", 1)
    if t.get("initiative") and not md: s += f" [{t['initiative']}]"
    elif t.get("initiative"): s += f" [{t['initiative']}](initiatives/{t['initiative']}.md)"
    if sec == "Ready": s = f"P{t['priority']} " + s
    elif sec in ("In progress", "Awaiting review"):
        tb = t.get("branch_boxes")
        s += f" — branch {', '.join(t['branches'])}" + (f", {t['ahead']} commits ahead of main" if t.get("ahead") else "")
        if tb: s += f", {tb[0]}/{tb[1]} done-when ticked"
        if t.get("branch_log"): s += f", last log {t['branch_log']}"
        if sec == "Awaiting review":
            d = t.get("decision") or {}
            s += {"approved": "; APPROVED by the user" + (f", with a note: {d['note']}" if d.get("note") else ", ready to merge"),
                  "sent-back": f"; SENT BACK by the user: {d.get('note', '')}"}.get(d.get("decision"), "; waiting for the user's check")
    elif sec == "Blocked": s += f" — needs {', '.join(t['depends'])}"
    elif sec.startswith("Parked"): s += f" — {t.get('waiting') or 'see file'}"
    elif sec == "Done": s += f" ({t.get('done', '')})"
    return s


def render(rows, md=False, inits=None):
    out = []
    if md:
        out += ["# Board", "", f"Generated on main by `python3 scripts/tasks.py board --write` ({datetime.date.today()}). "
                "Don't edit by hand: edit the task files. How this works: [README.md](README.md).", ""]
    live = [p for p in (inits or {}).values() if p.get("status") != "done" or md]
    if live:
        out.append("## Initiatives" if md else f"Initiatives ({len(live)})")
        out += [("- " if md else "  ") + init_line(p, md) for p in live]
        out.append("")
    for sec, ts in rows.items():
        if not ts: continue
        if sec == "Done" and not md: ts = ts[:8]
        out.append(f"## {sec}" if md else f"{sec} ({len(ts)})")
        out += [("- " if md else "  ") + line(t, sec, md) for t in ts]
        out.append("")
    return "\n".join(out)


TEMPLATE = """---
title: {title}
status: todo        # todo | parked | done
priority: {p}         # 1 = first; the board orders Ready tasks by this, then by created
depends: [{deps}]   # task slugs that must be done first
area: {area}
kind: {kind}         # build | explore (questions answered and findings written; ships no site changes)
initiative: {init}       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: {today}
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# {title}

## Why
What problem this solves for someone using the site, and why now.

## Done when
- [ ] The visible result, in a sentence someone can check.
- [ ] Checks from CLAUDE.md "Validating changes" pass; web/how-it-works.html updated if a calculation changed.

## Notes
Design, links, open questions.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
"""


INIT_TEMPLATE = """---
title: {title}
status: active      # active | parked | done
priority: {p}         # 1 = first
created: {today}
done:
waiting:            # for parked initiatives: what the user needs to decide or do
---
# {title}

## Goal
What someone using the site gets when this is finished, and why it matters.

## Done when
- [ ] Outcomes for the whole initiative, checkable once its tasks are merged.

## Plan
The order tasks should land in and why; what is out of scope. Tasks join by naming this initiative in their
`initiative:` field; `python3 scripts/tasks.py initiative {slug}` lists them.

## Decisions
Choices that span several tasks, with dates.

## Work log
"""


def check(tasks, inits=None):
    bad = []
    inits = inits or {}
    for s, i in inits.items():
        if not re.fullmatch(SLUG, s): bad.append(f"initiative {s}: slug must be lowercase words joined by -")
        if s in tasks: bad.append(f"initiative {s}: same slug as a task")
        if i.get("status") not in INIT_STATUSES: bad.append(f"initiative {s}: status must be one of {INIT_STATUSES}")
        if not i.get("title"): bad.append(f"initiative {s}: missing title")
        if i.get("status") == "parked" and not i.get("waiting"): bad.append(f"initiative {s}: parked needs a waiting: line")
        if i.get("status") == "done":
            if i["ticked"] < i["boxes"]: bad.append(f"initiative {s}: done but {i['boxes'] - i['ticked']} done-when boxes unticked")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", i.get("done", "")): bad.append(f"initiative {s}: done needs a done: YYYY-MM-DD date")
            open_ = [t for t, v in tasks.items() if v.get("initiative") == s and v.get("status") != "done"]
            if open_: bad.append(f"initiative {s}: done but tasks not done: {', '.join(open_)}")
    for s, t in tasks.items():
        if t.get("initiative") and t["initiative"] not in inits: bad.append(f"{s}: unknown initiative {t['initiative']}")
        if not re.fullmatch(SLUG, s): bad.append(f"{s}: slug must be lowercase words joined by -")
        if (t.get("kind") or "build") not in KINDS: bad.append(f"{s}: kind must be one of {KINDS}")
        if (t.get("user") or "check") not in USERS: bad.append(f"{s}: user must be one of {USERS}")
        if t.get("status") == "done" and "user" in t and (len(t.get("how", "")) < 40 or t["how"].startswith("Filled in when")):
            bad.append(f"{s}: done but '## How to check' is not filled in")
        if t.get("status") not in STATUSES: bad.append(f"{s}: status must be one of {STATUSES}")
        if not t.get("title"): bad.append(f"{s}: missing title")
        for d in t["depends"]:
            if d not in tasks: bad.append(f"{s}: depends on unknown task {d}")
        if t.get("status") == "done":
            if t["ticked"] < t["boxes"]: bad.append(f"{s}: done but {t['boxes'] - t['ticked']} done-when boxes unticked")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", t.get("done", "")): bad.append(f"{s}: done needs a done: YYYY-MM-DD date")
        if t.get("status") == "parked" and not t.get("waiting"): bad.append(f"{s}: parked needs a waiting: line")
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    cmd = a[0] if a else "board"
    if cmd == "new":
        if len(a) < 3: sys.exit('usage: tasks.py new <slug> "Title" [-p N] [-d a,b] [-a area] [-i initiative] [-k explore]')
        slug, title = a[1], a[2]; opt = dict(zip(a[3::2], a[4::2]))
        path = os.path.join(HERE, TASKS, slug + ".md")
        if os.path.exists(path): sys.exit(f"{path} exists")
        if not re.fullmatch(SLUG, slug): sys.exit("slug: lowercase words joined by -")
        if opt.get("-i") and not os.path.exists(os.path.join(HERE, INITS, opt["-i"] + ".md")):
            sys.exit(f"no initiative {opt['-i']}: create it with tasks.py initiative new")
        open(path, "w").write(TEMPLATE.format(title=title, p=opt.get("-p", 3), deps=", ".join(opt.get("-d", "").split(",")).strip(", "),
                                              area=opt.get("-a", ""), init=opt.get("-i", ""), kind=opt.get("-k", "build"),
                                              today=datetime.date.today()))
        print(f"wrote {os.path.relpath(path, HERE)}: fill in Why and Done when")
    elif cmd == "check":
        tasks = {s: {"slug": s, **parse(t)} for s, t in local_files(TASKS).items()}
        inits = load_inits(local_files(INITS))
        bad = check(tasks, inits)
        print("\n".join(bad) or f"{len(tasks)} task files, {len(inits)} initiative(s) OK"); sys.exit(1 if bad else 0)
    elif cmd == "next":
        init = dict(zip(a[1::2], a[2::2])).get("-i")
        r = board(load(), init)["Ready"]
        print(f"{r[0]['slug']}: {r[0].get('title', '')}  ({TASKS}/{r[0]['slug']}.md)" if r else "nothing ready; see the board")
    elif cmd == "initiative" and a[1:2] == ["new"]:
        if len(a) < 4: sys.exit('usage: tasks.py initiative new <slug> "Title" [-p N]')
        slug, title = a[2], a[3]; opt = dict(zip(a[4::2], a[5::2]))
        path = os.path.join(HERE, INITS, slug + ".md")
        if os.path.exists(path): sys.exit(f"{path} exists")
        if not re.fullmatch(SLUG, slug): sys.exit("slug: lowercase words joined by -")
        if os.path.exists(os.path.join(HERE, TASKS, slug + ".md")): sys.exit(f"{slug} is already a task slug")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(INIT_TEMPLATE.format(title=title, slug=slug, p=opt.get("-p", 3), today=datetime.date.today()))
        print(f"wrote {os.path.relpath(path, HERE)}: fill in Goal and Done when, then add tasks with -i {slug}")
    elif cmd == "initiative":
        tasks, inits = load(), load_inits()
        prog = progress(tasks, inits)
        if len(a) < 2:
            print("\n".join(init_line(p) for p in prog.values()) or "no initiatives yet")
        elif a[1] not in prog: sys.exit(f"no initiative {a[1]} in {INITS}/")
        else:
            p = prog[a[1]]
            print(f"{p.get('title', '')}  ({INITS}/{a[1]}.md)\n  {init_line(p)}\n  initiative done-when: {p['ticked']}/{p['boxes']} ticked\n")
            print(render(p["rows"]))
    elif cmd == "review" and a[1:2] == ["--wait"]:
        if len(a) < 3: sys.exit("usage: tasks.py review --wait <slug>")
        slug = a[2]
        while True:                              # the branch may move while waiting: a decision counts for its tip only
            bs = claims([slug]).get(slug)
            if not bs: sys.exit(f"{slug}: no task branch any more (merged or deleted)")
            tip = git("rev-parse", "--short", bs[0]).strip()
            d = decision(slug, tip)
            if d.get("decision"):
                print(f"{slug} at {tip}: {'APPROVED' if d['decision'] == 'approved' else 'SENT BACK'} by the user at {d.get('at', '')}")
                print("note: " + (d.get("note") or "(none)"))
                print("An approval with no note is the user's say to merge. A note is a condition or a request: do it first. "
                      "Sent back: fix what the note says, then stage the check again. See the worklist skill, Finish and Merge.")
                break
            time.sleep(2)
    elif cmd == "review":
        ts = [t for t in board(load())["Awaiting review"] if not a[1:] or t["slug"] in a[1:]]
        for t in ts:
            print(line(t, "Awaiting review") + "\n")
            print("\n".join("    " + l for l in (t.get("how") or "(no How to check section)").splitlines()) + "\n")
        if not ts: print("nothing is waiting for the user's check")
    elif cmd == "board":
        tasks = load()
        rows = board(tasks); prog = progress(tasks, load_inits())
        print(render(rows, inits=prog))
        if "--write" in a:
            if branch() != "main": sys.exit("--write only on main (the board would conflict between branches)")
            open(os.path.join(HERE, TASKS, "BOARD.md"), "w").write(render(rows, md=True, inits=prog))
            print(f"wrote {TASKS}/BOARD.md")
    else:
        sys.exit(__doc__)
