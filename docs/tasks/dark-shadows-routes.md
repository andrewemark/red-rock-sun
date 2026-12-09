---
title: Dark Shadows Wall's routes, the detailed way
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-09
done: 2026-12-09
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on        # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Dark Shadows Wall's routes, the detailed way

## Why
Dark Shadows Wall was one of the first walls made, before routes could be lines. Its five routes are a start position
each, most of them guessed from "about 50 ft left of", with sun numbers for a box at the start. The owner
(2026-12-09): "we didn't do a great job with" it, and has permission to use a climber's photo topos to place routes.
The standard is accuracy before coverage: show only lines we would stand behind.

## Done when
- [x] What the wall has now is written down: which routes, how each was placed, which are missing.
- [x] Every topo photo of this wall is listed with the routes it shows and whether the start is in frame.
- [x] Either: each route the topos show has a traced line with pitch marks from a registration with about 3 m
      leave-one-out error; or: the evidence that these photos cannot give that, and what would.
- [x] The owner has decided: stop here, the wall's routes stay as they are, and the detailed way goes to another wall (13:20, "Stop, pick another wall"; "brownstone is probably a great candidate").
- [x] Checks from CLAUDE.md "Validating changes" pass (the wall's outline and full view stay as they are: owner,
      2026-12-09 13:10, "i kinda like our full wall view right now").

## Notes
- The face is not remade from its routes and gets no new front view: the owner likes the present full-wall view. So
  the validation numbers (9.3 h / 0.1 h, 4.7 / 0.6 kWh) do not move.
- Photos stay in `data/photos/` (not in git, not on the site). `src` in the canyon file is our record only.

### What the wall has now (2026-12-09)
| Route | Stored as | How it was placed |
|---|---|---|
| Dark Shadows | `u` 0 = the wall's anchor point | a climber-shared GPS point. The route database's hand-set start is 18 m from it, and lies 15 m out from the foot of the rock (the start is on a boulder) |
| Sandstone Sandwich | `u` -5 | "between Excellent Adventure and Dark Shadows": spaced evenly, a guess |
| Excellent Adventure | `u` -10 | "at the pools": spaced evenly, a guess. The database has a hand-set start, not used |
| Risky Business | `u` -15 | "about 50 ft left of Dark Shadows". The database has a hand-set start 21 m from Dark Shadows', not used |
| Peyote Power | `u` 91, 9 m up | "about 100 yd right, on a terrace 30 ft up" |
Thin or wrong: every position is a distance along the wall from the wall's own anchor (move the anchor and all five
move); none has a line, a length or pitch marks, so the sun numbers are for the first metres of 100 to 300 m routes;
three of the five are spaced by guess at 5 m steps. Missing altogether (13): Dark Shadows (Full), Chasing Shadows,
Edge Dressing, Slot Machine, Lost Shadows, Heart of Darkness, Dream Safari, Parental Guidance, Lethal Weapon, Short
Circuit, Negro Blanco, Lost Voices, Extra Credit.

### The topo photos of this wall
All were fetched on 2026-12-08 (`pipeline/photos/trip-reports.json`); a search of the site on 2026-12-09 found no others.
| Photo (under `data/photos/trip-reports/pine-creek/`) | Routes with a line | Start in frame | View |
|---|---|---|---|
| `red-rocks-2015-2/008` (1024 x 1365) | Dark Shadows pitches 1 to 4, four belays | behind trees, at the frame's edge | from the creek, close, looking up; no skyline on the route's part |
| `peyotepower/004` (1550 x 2560) | Peyote Power, seven belays, rappel line | at the bottom edge behind a bush | from below, far steeper than one frame of its lens can see: a stitched picture |
| `risky-business/003` (2018 x 2560) | Risky Business, four belays; the Dark Shadows corner is named | behind leaves | from the creek bed looking almost straight up; the image says "best guess" and "foreshortened" |
| `red-rocks-2018/004` (1343 x 1000) | Dark Shadows (Full) as one line | too far to place | all of Mescalito from the approach, "approximate route line only" |
No photo shows the wall from in front or from across the canyon, and no clean (unlined) one does either.

## How to check
About 1 minute. Nothing on the site changes: this merges a finding and a lesson, no wall data.
1. [The wall's page](http://localhost:8001/pine-creek/dark-shadows?d=2027-06-21): the same five routes and the same
   full-wall view as the live site, 9.3 h on Jun 21.
2. Read the new paragraph "Check the view before preparing anything" in `docs/adding-an-area.md`: it should say what
   you saw, that a photo from the foot of a steep wall cannot be matched to the lidar.

Evidence:
- The lidar drawn from twelve standpoints in the creek bed beside the three topos: a smooth lump on each, no corner,
  roof or ledge (the picture was shown in the conversation; it contains the photo, so it is not in git).
- `git diff main --stat`: this task file, `docs/adding-an-area.md`, a note in `pipeline/photos/trip-reports.json`
  and three trace files under `pipeline/photos/`. No file under `web/` or `pipeline/canyons/`.

Not checked: whether a photo from across the canyon would register (none exists in what we have); the four-pair
test on the pitches 1 to 4 photo, which the owner chose not to spend time on.

Accepted by the owner along the way: 13:10 "this canyon might be too tight to do a good job, but tbd. i kinda like
our full wall view right now"; 13:20 "Stop, pick another wall".

## Work log
### 2026-12-09
- 13:06 start. Read the procedure, the initiative and the status. Branch and worktree made; data linked.
- Plan: say what is there; list the photos; register the best with the owner's pairs; cast lines; keep the face.
- Traces prepared for three photos (`pipeline/photos/dark-shadows-{pp-004,rb-003,ds-008}.json`, traces and belays
  only, no camera). `autotrace.py` picked up the title lettering on two; run on a copy with the lettering blacked
  out it traced Peyote Power whole and Risky Business to belay 2; the rest and all belays were added by hand. Dark
  Shadows' purple line is not one of autotrace's colours: traced by hand from the picture.
- **Finding: none of the three close photos can be registered the way Ginger Buttress and Magic Mountain were.**
  Evidence: the lidar drawn from the creek bed at twelve standpoints (`tools/quick_area.py look`, and the picking
  page's own renderer) is a smooth lump on all of them. The 1 m lidar holds one height per square metre, so on a
  wall this steep seen from below it has no corner, roof, crack or ledge to click: the Dark Shadows corner itself
  does not appear. `guess.py` on the Peyote Power photo fitted a camera 19 m from the wall to 1 px of skyline, and
  the picture is nonsense (only a corner of the sky was found). And the geometry is against it even with a camera:
  looking up a wall at 70 degrees or more, the rays meet the rock at 10 to 15 degrees, so 2 m of error in the lidar
  becomes 8 to 10 m along the route. Both earlier walls were seen from across a valley, nearly square on.
- The owner, unprompted, 13:10: "this canyon might be too tight to do a good job, but tbd. i kinda like our full wall
  view right now". Taken as: keep the face and its view; registration is in doubt.
- Stopped before asking the owner for pairs. Question put to them: try four pairs on the Dark Shadows photo as a
  five-minute test, stop here, or find a photo from across the canyon.
- 13:20 the owner: "Stop, pick another wall", then "brownstone is probably a great candidate". Lesson written into
  `docs/adding-an-area.md` (a new check under step 1, autotrace notes) and a line in `trip-reports.json`.

**Review notes (2026-12-09).**
What changed: no wall data. A written record of what Dark Shadows Wall's routes are and how each was placed, the
list of its topo photos, the evidence that the close ones cannot be registered, and a two-minute check in the
procedure that would have caught it before any preparation. How it was checked: lidar views beside the photos;
`tasks.py check`. Look at: the new paragraph in `docs/adding-an-area.md`.
Time: 13:06 to about 13:50 by the machine's clock (the times given for the owner's messages are approximate); the owner spent two short messages.
Left as possible work, no task files made: use the route database's five hand-set starts on this wall (Dark
Shadows, Risky Business, Excellent Adventure, Slot Machine, Parental Guidance) in place of the guessed 5 m spacing
(belongs with `world-anchored-routes`); a photo of the wall from the Brass Wall side would make lines possible.

**What this changes**
- Can Dark Shadows Wall's routes be done the detailed way from the topos we have? No: 0 of 3 close photos usable.
- Makes unnecessary: trying other walls whose only topos look up from the foot (Adventure Punks' two are of that
  kind: check before starting). The view check comes before the prepare step from now on.
- Worth doing next: Brownstone Wall the detailed way (the owner's pick): its topos look across the canyon.
