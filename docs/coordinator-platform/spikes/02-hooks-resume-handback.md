# Spike 02: hooks from a background worker, stop and resume mid-task, back to the background

Run 2026-12-09, 06:21 to 06:30, with `claude` 2.1.340. Follows [spike 01](01-starting-workers.md).
Result: **two of three pass. The third is half answered and needs the owner to release a session.**

## Set-up
- A throwaway listener on `127.0.0.1:8765` that logs each post.
- One background worker ("spike worker two") in a scratch worktree, started with
  `--permission-mode acceptEdits --allowedTools "Bash(sleep *)"` and hooks passed in `--settings`:
  `{"hooks": {"Stop": [{"hooks": [{"type": "http", "url": "http://127.0.0.1:8765/hook"}]}], …}}`
  for SessionStart, Stop, Notification, SessionEnd and UserPromptSubmit.
- Its task: write five files, with a 20-second sleep between each.

## 1. Hooks from a background worker reach a local address: yes
| Event | Arrived | Carries |
|---|---|---|
| UserPromptSubmit | 4 of 4 prompts | session id, folder |
| Notification | 2, both `permission_prompt` | the type, and "Claude needs your permission" |
| Stop (turn ended) | 1 | `last_assistant_message` (the worker's closing reply), session id, folder, transcript path, permission mode, `background_tasks` |
| SessionEnd | 4, reason `other` | fired on every `claude stop` |
| SessionStart | 0 | never arrived for a background start or a resume. Not looked into |

The `http` hook type works as configured above; no shell command or curl needed.

## 2. Stop and resume mid-task: yes, with two things to know
- Stopped at 06:22:18 with steps 1 and 2 written and the worker mid-sleep. Nothing was half-written.
- **Resume with no flags.** `claude --bg --resume <session-id> "<message>"` printed "woke session … with
  its saved options" and continued under the same id. The same command **with** flags (`--model`,
  `--settings` …) started a copy instead: "background session keeps its own saved options, so the flags
  you passed started a copy". A worker's options are fixed when it is first started.
- **It stopped at a permission prompt.** On waking it ran `ls -la` to see which files existed; only
  `sleep` was allowed, so it waited. The hub would have known two ways: the Notification post within
  8 seconds, and `agents --json` showing `status: waiting, state: blocked, waitingFor: permission prompt`.
- **Answering it:** stop, then resume the same id with the answer as the message ("use Glob, not the
  shell"). It then found the two finished files, did steps 3 to 5 without redoing 1 and 2, and ended
  with DONE. The Stop post carried that reply.

So a question or a permission prompt from a background worker can be answered from the inbox as:
stop, resume same id with the answer. A prompt cannot be approved in place from outside; the worker
has to be told another way, or its allowed tools have to be right from the start.

## 3. Back to the background after desktop: half answered
- Stop, then `claude --desktop --resume <id>`: opened in desktop as before.
- While desktop holds it, `claude --bg --resume <id> "<message>"` does **not** take it back: "session is
  open in another Claude Code process, so this started a copy". The copy did the work (wrote step 6)
  under a new id; the original was untouched.
- **Once desktop lets go, the same id goes back** (07:12, after the owner archived the desktop session).
  The same command printed "woke session 9194fcdc with its saved options", the worker wrote step 7 and
  replied, still under the original id with its history. So the round trip works: background, desktop,
  background. Not tested: turns taken in desktop being remembered afterwards (none were taken).
- Seen in passing: with the listener stopped, the hook post failed ("connect ECONNREFUSED") and the
  worker carried on. A hub that is down does not stop workers; it misses their events.

## What it means for the design
- **A worker has one holder at a time:** the background (hub) or desktop (owner). A hand-over is
  explicit in both directions, and the hub must check who holds a session before resuming, or it forks
  the conversation without meaning to. "Started a copy" in the output is the tell.
- **Events:** turn end and permission prompts arrive by hook; state comes from `agents --json`. Do not
  rely on SessionStart.
- **Permissions are the practical limit on background work.** Anything not allowed at the start stops
  the worker, and its options cannot be changed later without forking. The allowed set per kind of work
  item needs designing, and should include the harmless read commands a worker reaches for (`ls`).
- **A worker's brief should say** which tools it has, so it does not stop on the first one it lacks.

## Still open
1. Why SessionStart did not post.
2. A worker asking a real question (not a permission prompt): what the hub sees.
3. Events missed while the hub is down: it needs to catch up from `agents --json` on start.
4. Whether the release from desktop can be done without the owner archiving the session by hand.

## Cleaned up
The worker and both copies are removed, the listener is stopped, the scratch worktree and the branch
`spike/headless-worker` are removed. The desktop session was archived by the owner.
