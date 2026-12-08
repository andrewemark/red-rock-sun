#!/usr/bin/env python3
"""Review page: every finished task waiting for the user's check, ready to verify, with Approve and Send back.

  python3 scripts/review.py [port]        then open http://localhost:8020   (Claude desktop: launch entry "review")

Reads the same state as scripts/tasks.py (main's task files, task branches, each branch's own copy of its task
file), so it can run from any checkout and always shows every branch. For each task whose branch says
`status: done` and is not merged, it shows that task's `## How to check` section: links open in a new tab,
pictures are shown in place (paths relative to docs/tasks/, read from the task's branch).

Approve and Send back record the user's decision for that commit of the branch (tasks.py `decide`); the board and
`tasks.py review` show it. Approve means merge and deploy. The page itself merges nothing: the task's session is
waiting on `tasks.py review --wait <slug>`, is woken by the decision, and merges and deploys an approved branch or
fixes a sent-back one (worklist skill, "Finish" and "Merge"). Local only: binds to 127.0.0.1.
Standard library only.
"""
import datetime
import html
import json
import mimetypes
import os
import re
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import quote, unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tasks as T  # noqa: E402

MAIN = os.path.dirname(os.path.dirname(T.review_dir())) if T.review_dir() else T.HERE   # the main checkout
SHOW = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".mp4", ".webm", ".md", ".txt", ".json")


def src(path, branch):
    """Address for a link or picture in a task file: web addresses as they are, files from the task's branch."""
    if re.match(r"(https?:|mailto:|/file/)", path):
        return path
    rel = os.path.normpath(os.path.join(T.TASKS, path)) if not path.startswith("/") else path.lstrip("/")
    return f"/file/{quote(branch, safe='')}/{quote(rel)}"


def inline(s, branch):
    s = html.escape(s, quote=False)
    def pic(m):
        u = src(m.group(2), branch).replace('"', "%22")     # the text is already escaped once
        if u.lower().endswith((".mp4", ".webm")):
            return f'<video controls muted loop src="{u}"></video>'
        return f'<a href="{u}" target="_blank"><img alt="{html.escape(m.group(1))}" src="{u}"></a>'
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", pic, s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
               lambda m: '<a href="%s" target="_blank">%s</a>' % (src(m.group(2), branch).replace('"', "%22"), m.group(1)), s)
    s = re.sub(r'(?<![">=])\b(https?://[^\s<)]+)', r'<a href="\1" target="_blank">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", s)


def render(text, branch):
    """Enough markdown for a check: paragraphs, bullets, numbered steps, bold, code, links, pictures."""
    out, kind = [], None
    def close():
        nonlocal kind
        if kind: out.append(f"</{kind}>")
        kind = None
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"(?:[-*]|(\d+)[.)])\s+(.*)", line)
        if m:
            want = "ol" if m.group(1) else "ul"
            if kind != want:
                close(); out.append(f"<{want}>"); kind = want
            out.append(f"<li>{inline(m.group(2), branch)}</li>")
        elif not line:
            close()
        elif raw.startswith((" ", "\t")) and kind and out[-1].endswith("</li>"):
            out[-1] = out[-1][:-5] + " " + inline(line, branch) + "</li>"     # a wrapped list line
        else:
            close(); out.append(f"<p>{inline(line.lstrip('# '), branch)}</p>")
    close()
    return "\n".join(out)


def ago(iso):
    try: d = datetime.datetime.now().astimezone() - datetime.datetime.fromisoformat(iso)
    except (TypeError, ValueError): return ""
    h = d.total_seconds() / 3600
    return f"{int(h * 60)} min ago" if h < 1 else f"{h:.0f} h ago" if h < 48 else f"{h / 24:.0f} days ago"


def card(t):
    d = t.get("decision") or {}
    b = t["branches"][0]
    state = {"approved": "approved", "sent-back": "sent"}.get(d.get("decision"), "waiting")
    head = (f'<h2>{html.escape(t.get("title", t["slug"]))}</h2><div class="meta"><code>{t["slug"]}</code> · '
            f'{"hands-on" if t.get("user") == "hands-on" else "ran alone"} · {t.get("kind") or "build"} · '
            f'branch <code>{html.escape(b)}</code> at <code>{t.get("tip", "")}</code> · finished {ago(t.get("tip_date"))}</div>')
    how = render(t["how"], b) if t.get("how") else '<p class="warn">This task has no "How to check" section. Send it back.</p>'
    if state == "approved":
        foot = f'<div class="done ok">Approved {ago(d.get("at"))}{(" with a note: " + html.escape(d["note"])) if d.get("note") else ""}. Its session merges and deploys it. <button class="link" data-a="clear">Undo</button></div>'
    elif state == "sent":
        foot = f'<div class="done no">Sent back {ago(d.get("at"))}: {html.escape(d.get("note", ""))} <button class="link" data-a="clear">Undo</button></div>'
    else:
        foot = ('<div class="act"><textarea placeholder="Note (needed to send back; optional when approving)"></textarea>'
                '<button class="yes" data-a="approved">Approve</button><button class="nope" data-a="sent-back">Send back</button></div>'
                '<p class="fine">Approve means: merge it and deploy it. A note with an approval is done first. '
                'The task\'s session is waiting and acts as soon as you decide.</p>')
    return f'<section class="card {state}" data-slug="{t["slug"]}">{head}<div class="how">{how}</div>{foot}</section>'


CSS = """
:root{color-scheme:light dark;--bg:#f6f5f2;--fg:#1d1c1a;--mut:#6b675f;--card:#fff;--line:#dedad2;--ok:#1f7a4d;--no:#a5402d}
@media(prefers-color-scheme:dark){:root{--bg:#161615;--fg:#eceae5;--mut:#9c978d;--card:#1f1f1d;--line:#34332f;--ok:#5fc592;--no:#e58a76}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif}
main{max-width:860px;margin:0 auto;padding:24px 16px 80px}h1{font-size:22px;margin:0 0 4px}
.sub{color:var(--mut);margin:0 0 24px}h3{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);margin:32px 0 8px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin:0 0 16px}
.card.approved{border-left:4px solid var(--ok)}.card.sent{border-left:4px solid var(--no)}
h2{font-size:18px;margin:0 0 2px}.meta{color:var(--mut);font-size:13px;margin-bottom:10px}
code{font:13px ui-monospace,monospace;background:color-mix(in srgb,var(--fg) 8%,transparent);padding:1px 4px;border-radius:4px}
.how img,.how video{max-width:100%;border:1px solid var(--line);border-radius:6px;margin:6px 0;display:block}
.how li{margin:4px 0}.how a{color:inherit}.warn{color:var(--no)}
.act{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px;align-items:flex-start}
textarea{flex:1 1 320px;min-height:44px;font:inherit;padding:8px;border:1px solid var(--line);border-radius:6px;background:transparent;color:inherit}
button{font:inherit;padding:9px 16px;border-radius:6px;border:1px solid var(--line);background:transparent;color:inherit;cursor:pointer;min-width:112px}
button.yes{background:var(--ok);border-color:var(--ok);color:#fff}button.nope{border-color:var(--no);color:var(--no)}
button.link{border:0;padding:0;min-width:0;text-decoration:underline;color:var(--mut)}
.done{margin-top:12px}.done.ok{color:var(--ok)}.done.no{color:var(--no)}
.fine{color:var(--mut);font-size:13px;margin:8px 0 0}
ul.plain{list-style:none;padding:0;margin:0}ul.plain li{padding:4px 0;border-bottom:1px solid var(--line)}.empty{color:var(--mut)}
"""

JS = """
document.addEventListener('click', async e => {
  const b = e.target.closest('button[data-a]'); if (!b) return;
  const c = b.closest('.card'), t = c.querySelector('textarea'), note = t ? t.value.trim() : '';
  if (b.dataset.a === 'sent-back' && !note) { t.focus(); t.placeholder = 'Say what is wrong, so the session can fix it'; return; }
  b.disabled = true;
  const r = await fetch('/decide', {method: 'POST', headers: {'Content-Type': 'application/json', 'X-Review': '1'},
    body: JSON.stringify({slug: c.dataset.slug, decision: b.dataset.a, note})});
  if (r.ok) location.reload(); else { b.disabled = false; alert(await r.text()); }
});
"""


def page():
    rows = T.board(T.load())
    wait = sorted(rows["Awaiting review"], key=lambda t: t.get("tip_date") or "")
    todo = [t for t in wait if not (t.get("decision") or {}).get("decision")]
    acted = [t for t in wait if (t.get("decision") or {}).get("decision")]
    out = [f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
           f"<title>To check ({len(todo)})</title><style>{CSS}</style><main><h1>To check</h1>"
           f"<p class=sub>{len(todo)} finished and waiting for you, oldest first. <a href='/'>Reload</a></p>"]
    out += [card(t) for t in todo] or ["<p class=empty>Nothing is waiting for your check.</p>"]
    if acted:
        out.append("<h3>Decided, not yet acted on</h3>"); out += [card(t) for t in acted]
    if rows["In progress"]:
        out.append("<h3>In progress</h3><ul class=plain>")
        out += [f"<li>{html.escape(T.line(t, 'In progress'))}</li>" for t in rows["In progress"]]
        out.append("</ul>")
    out.append(f"</main><script>{JS}</script>")
    return "\n".join(out)


class H(BaseHTTPRequestHandler):
    def send(self, code, body, ctype="text/html; charset=utf-8"):
        body = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body))); self.send_header("Cache-Control", "no-store")
        self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            return self.send(200, page())
        m = re.fullmatch(r"/file/([^/]+)/(.+)", path)
        if m:
            br, rel = unquote(m.group(1)), os.path.normpath(unquote(m.group(2)))
            known = T.git("for-each-ref", "--format=%(refname:short)", "refs/heads").split()
            if br not in known or rel.startswith(("..", "/")) or not rel.lower().endswith(SHOW):
                return self.send(404, "not found", "text/plain")
            r = subprocess.run(["git", "show", f"{br}:{rel}"], cwd=T.HERE, capture_output=True)
            data = r.stdout if r.returncode == 0 else None
            if data is None:                       # not committed on the branch: the main checkout's copy, if any
                full = os.path.realpath(os.path.join(MAIN, rel))
                if full.startswith(os.path.realpath(MAIN) + os.sep) and os.path.isfile(full):
                    data = open(full, "rb").read()
            if data is None:
                return self.send(404, "not found", "text/plain")
            ctype = mimetypes.guess_type(rel)[0] or "text/plain"
            return self.send(200, data, "text/plain; charset=utf-8" if ctype.startswith(("text/", "application/json")) else ctype)
        self.send(404, "not found", "text/plain")

    def do_POST(self):
        if self.path != "/decide" or self.headers.get("X-Review") != "1":   # the header keeps other sites' forms out
            return self.send(403, "refused", "text/plain")
        try:
            d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            slug, what, note = d["slug"], d["decision"], str(d.get("note", ""))[:2000]
        except (ValueError, KeyError):
            return self.send(400, "bad request", "text/plain")
        t = {x["slug"]: x for x in T.board(T.load())["Awaiting review"]}.get(slug)
        if not t:
            return self.send(409, f"{slug} is not waiting for a check any more; reload", "text/plain")
        if what == "clear":
            try: os.remove(os.path.join(T.review_dir(), slug + ".json"))
            except OSError: pass
        elif what in ("approved", "sent-back") and (what == "approved" or note):
            T.decide(slug, what, note, t["tip"])
        else:
            return self.send(400, "a note is needed to send work back", "text/plain")
        self.send(200, "ok", "text/plain")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8020
    print(f"review page: http://localhost:{port}")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
