# Spike 01: can work be started outside the desktop app and opened in it?

Run 2026-12-09. Result: **yes.** A worker started from outside the app ran, and was then opened in the
desktop app as an ordinary session under the same id. One part is left for the owner to look at.

## Why
The owner does not want a pinned launcher session as the way to start work. The alternative: the hub
starts a worker outside the desktop app, and the owner opens it in desktop only to help it along.

## Set-up
- First run (05:50): no `claude` command on the PATH; the copy inside the desktop app was borrowed and
  its sign-in had expired, so the session started but could not work.
- Second run (06:15): the owner installed the command-line tool (`~/.local/bin/claude`, 2.1.340) and
  signed in. Everything below is from the second run.

## What was run
1. Scratch worktree on a throwaway branch (`spike/headless-worker`), outside the repo folder.
2. `claude --bg -n "spike headless worker" --model haiku --permission-mode dontAsk "<reply READY>"`
3. `claude agents --json --all` and `claude logs <id>`
4. `claude --bg --resume <session-id> "<reply AGAIN>"`
5. `claude stop <id>`, then `claude --desktop --resume <session-id>` (needs a terminal attached)
6. The desktop app's own session list, read from inside a desktop session.

## Results
| Question | Result |
|---|---|
| Can an outside process start a worker and get an id back? | **Yes.** Returned at once; the worker replied READY within seconds. |
| Can it see sessions and their state? | **Yes, desktop's too.** `agents --json` lists every live session on the machine with name, folder, busy or idle, and for background ones a state (`done`, `blocked`). |
| Can it send a further message? | **Partly.** `--bg --resume` on a session that is still alive does not message it: it starts a copy with the history, and the copy answered AGAIN. Stop the session first and the same id continues. No command was found that sends a message into a live background session. |
| Does desktop list a background session by itself? | **No.** It was absent from the app's list while it ran in the background. |
| Can it be opened in desktop? | **Yes.** After `stop`, `--desktop --resume` printed "Opening session … in Claude Desktop" and the app's list then showed it as a live session with the same id and name. While it is still running in the background the command refuses and says to stop it first. |
| Does it carry on normally there (history shown, replies, rendered output)? | **For the owner to look at:** the session "spike headless worker" is open in desktop. |
| Does a link open a local desktop session with the brief filled in? | Not tested. No longer needed for starting work. |

## What it means for the design
- **The launcher session is not needed.** "Start" on the web page can have the hub run `claude --bg` in
  a fresh worktree with the item's brief. It works from the phone.
- **"Open in Claude" is a hand-over, not a window.** A worker is either in the background (the hub's) or
  in desktop (the owner's). Opening it in desktop means: stop it in the background, then open it. It
  keeps its id and history. Whether it can go back to the background afterwards was not tested.
- **Answering a background worker's question from the inbox** has to be: stop, then resume the same id
  with the answer as the prompt. Worth one more test with a worker that is mid-task.
- **Observing needs no scraping:** `agents --json` for state, hooks for turn ends and questions.
- **Permissions must be set per worker up front** (`--permission-mode`, allowed tools), since nobody is
  there to click allow. `dontAsk` was used here; what a real worker gets is a design decision.
- Starting work this way is the same mechanism "start safe work" needs later. The only difference then
  is who presses Start.

## Still open
1. Owner: look at the opened session in desktop, send it a message, say whether it behaves like any other.
2. Hooks from a background worker reaching a local address (not tested here).
3. Stop-and-resume on a worker that is in the middle of a task: does it lose anything?
4. Back to the background after desktop.

## Cleaned up
The owner looked at the opened session in desktop and confirmed it behaves like any other (open
question 1 is closed). The session is archived; its background entry, the scratch worktree and the branch
`spike/headless-worker` are removed, as are the copied session and the first run's session. The repo's
only change is this folder (untracked, not committed).
