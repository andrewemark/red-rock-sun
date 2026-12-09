---
title: Write down the two ways to add an area: quick, and detailed for big trad walls
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: docs
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Write down the two ways to add an area: quick, and detailed for big trad walls

## Why
Two areas were added on 2026-12-08 in two very different ways. Ginger Buttress took hours: photos registered to the
lidar, lines traced, several rounds on the look. Funk Rock took eleven minutes: starts by eye, fall lines, a rough
draft. Both are right, for different walls (see the decision in the
[initiative](initiatives/photo-topos.md)). Neither is written down as steps. Today the detailed way exists only in
two task logs and in tools nobody has documented, so the next session to add a big trad wall will either reinvent
it or quietly do the quick version. The user wants big, popular trad walls done the detailed way, every time.

## Done when
- [x] `docs/adding-an-area.md` exists and README "Docs and work tracking" and `CLAUDE.md` point to it. It opens with
      which way to use: detailed for big multi-pitch trad walls and anything on the confirmed shortlist; quick
      for sport crags, single-pitch areas and "I need an answer today"; and what to do when unsure (ask the user).
- [x] The quick way as numbered steps with the commands, taken from [funk-wall](funk-wall.md): find the area and
      its routes, check the terrain covers it, place starts, build the face from its routes, show the user the
      selected rock, publish as a rough draft. With the time each step took.
- [x] The detailed way as numbered steps with the commands, taken from [photo-registration](photo-registration.md)
      and [wall-front-view](wall-front-view.md): choose photos (and whether we may show them or lines from
      them), register each with `tools/route_match/pick.py` (how many pairs, where to put them, what error is
      good enough, what the user does and what Claude does), cast the lines, pitch marks from lengths, the face
      from the lines, the front view's camera and framing, the user's check, publish without the rough-draft
      label. With the time each step took on Ginger Buttress and where it should now be faster.
- [x] What makes a quick area into a detailed one later, so a rough draft can be upgraded without starting again.
- [x] A wall's configuration records which way it was made, so the board and the site can tell them apart.
- [ ] Tried by someone who was not there: a fresh session follows the detailed steps on one more wall (this can be
      the second wall that [photo-registration](photo-registration.md) still needs) and the steps are corrected
      where it stumbled.

## Notes
- Tools as of 2026-12-08: `tools/route_match/pick.py` (picking page, solver, outline drawing), `register.py`,
  `persp.py`, `drape.py`, `scratch/cast.py`; `select_routes` and `front_view` in `pipeline/build_walls.py`;
  registered cameras and cast lines in `pipeline/photos/`.
- The picking page's known rough edges are in photo-registration's log ("Where this stands"): the eye-height
  flaw at the foot of pitch 1, comparison views, a solve pushed to its limit on the second photo.
- Photos stay out of git and the deploy. The site never names a source (CLAUDE.md, "Never on the site").

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
### 2026-12-09
- From the `photo-registration` session (branch `task-photo-registration`, with the coordinator's leave to edit this
  file): `docs/adding-an-area.md` now exists with the opening (which way to use), the detailed way as seven steps with
  commands, who does what, pair counts, the error that is good enough and times on both walls, and how a rough draft
  is upgraded. README and `CLAUDE.md` point to it. A wall records how it was made: `"made": "detailed"` on the area
  (Magic Mountain; Ginger Buttress was not edited), `"rough": true` for the quick way; nothing on the board or site
  reads `made` yet.
- Left open: the first box (the file exists and is pointed to, but its quick half is a pointer, not steps), the quick
  way's steps, and the trial by a fresh session. Magic Mountain was not that trial: the steps were written from it.
- From the `running-man-wall` session (branch `task-running-man-wall`, with the coordinator's leave to edit this file):
  "The quick way" is now written in `docs/adding-an-area.md` as six numbered steps with commands, who does what, times
  on Running Man Wall and Funk Rock, what goes wrong, and a pointer to the upgrade section; the opening names both
  examples. It was written from Running Man Wall as it was done, with a new helper, `tools/quick_area.py`. First two
  boxes ticked.
- Left open: only the last box, the trial of the detailed steps by a fresh session. The quick steps have likewise been
  followed by nobody but the session that wrote them; the batch of five would be their trial.
