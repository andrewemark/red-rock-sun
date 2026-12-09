---
title: Brownstone Wall, the detailed way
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
checked: 2026-12-09
---
# Brownstone Wall, the detailed way

## Why
Brownstone Wall (Juniper Canyon) is not on the site. It holds some of the canyon's best-known long routes (Armatron,
The Nightcrawler, Time's Up, Sweet Thin, Black Dagger) and faces south-east, so when it is in sun matters. The owner
picked it on 2026-12-09 after Dark Shadows Wall's topos turned out not to be usable
([dark-shadows-routes](dark-shadows-routes.md)): here the topos look across the canyon at the wall, square on.

## Done when
- [x] Brownstone Wall has a page (`/juniper/brownstone-wall`), made the detailed way: its face from its routes, a
      front view, `"made": "detailed"`.
- [x] Armatron, The Nightcrawler and Time's Up are traced lines with pitch marks. Changed from "about 3 m
      leave-one-out": no usable pairs exist, so the error bar is the spread between equally good cameras (2 to 6 m)
      plus pitch lengths against published ones. Sweet Thin is left out: its photo is taken from the slabs below at an
      angle and needs its own registration.
- [x] Routes with no line on any photo are listed as unplaced, not guessed.
- [x] Juniper's map shows the wall; CLAUDE.md "Validating changes" passes with every other wall's files unchanged.
- [x] Timings and lessons added to `docs/adding-an-area.md` (the third wall done the detailed way).

## Notes
- Photos (under `data/photos/trip-reports/juniper/`, not in git, never on the site):
  `armatron-nightcrawler/003` the whole wall from high on Cloud Tower, Armatron with six belays, start in frame;
  `armatron-nightcrawler/004` a telephoto strip of the Hourglass from the same standpoint, Time's Up and The
  Nightcrawler with belays, both starts in frame; `pine-creek/red-rocks-2019/003` the right side from the slabs
  below, Sweet Thin with seven belays (and the tops of Requiem for a Tadpole and Mayday Malefactor named).
- The route database gives hand-set starts for The Nightcrawler and Time's Up (independent checks for the cast
  lines) and one approximate pin for the other 29 routes.
- `src` in the canyon file is our record; the site names no source.

## How to check
About 4 minutes, on a phone or here. Have her two topos open beside it (the Armatron page's whole-wall topo and its
Hourglass close-up).
1. [The wall, Oct 15 at 1:30 pm](http://localhost:8002/juniper/brownstone-wall?date=2027-10-15&time=13:30): the view
   is from where the topos were taken. Routes 1 and 2 (Time's Up, The Nightcrawler) should sit on the left pillar,
   the Hourglass, with 2 running up the edge of the big shaded chimney on its right; route 3 (Armatron) up the right
   side of the wall to the crest. Is each line where her topo draws it?
2. Same page, the belay dots: Armatron has six, The Nightcrawler five (the fifth is her optional extra pitch), Time's
   Up six; the last dot of each is the end of its line, the top of the last pitch she marks. Nothing is drawn above
   it (her scramble from Armatron's pitch 6 to the top is not on the page). Do they sit at the ledges she marks?
3. [10 am the same day](http://localhost:8002/juniper/brownstone-wall?date=2027-10-15&time=10:00): nearly all in sun
   (96 % with only Armatron in; the wall faces south-east). Does a morning-sun wall match what you know of it?
4. [Juniper's map](http://localhost:8002/juniper): a third wall, up-canyon and left of Ginger Buttress.

Evidence:
- The wall: 4,407 points, faces 131 degrees. Jun 21 8.8 h and 6.1 kWh/m2; Dec 21 4.3 h and 3.4 kWh/m2.
  Oct 15, whole lines: Time's Up 6.9 h, The Nightcrawler 6.2 h, Armatron 7.8 h.
- Pitch lengths, cast against published: The Nightcrawler 44, 37, 37, 16, 27 m against 46, 37, 30, 20, 24 (45, 34, 29,
  16, 27 before the line was moved into the corner: on the corner's side wall the cast line wanders in depth).
  Time's Up 30, 27, 17, 26, 21, 13 against 34, 21, 18, 27, 27, 15. Armatron 218 m in all against 207 (no published pitches).
- Camera: found without clicked pairs in the fit. The far skyline sits within 3 px; the lidar's slot rims, wall top
  and right edge sit on the photo's (pictures shown in the conversation; they contain the photo, so not in git).
  Six equally good cameras move Armatron's line by 2.3 to 6.0 m on average, about 5 m at most on its first four pitches.
- The Hourglass close-up was placed inside the whole-wall photo from 61 matched patches, 5 px (about 1 m).
- Checks: `check_sun.py` 1.5 W/m2; Dark Shadows 9.3 h / 0.1 h, 4.73 / 0.60 kWh; Ginger Buttress's two faces 7.8 / 2.7
  and 6.8 / 0.6, their files unchanged; no console errors; 375 px wide with no sideways scroll.

Not checked:
- No independent point confirms any line to better than about 30 m. The route database's hand-set starts for the two
  Hourglass routes are 27 and 32 m from the cast feet, both lower on the apron (where the scramble starts, I think,
  but that is my reading).
- The error bar is a spread between cameras, not a held-out error: it is 2 to 6 m, short of the 3 m standard, and
  blind to an error all cameras share.
- Armatron's top two pitches are on low-angle rock seen edge-on: 15 to 25 m uncertain along the line of sight.
- The route traces for the Hourglass were drawn by me by hand from the picture; you have not judged them.
- The branch also carries the Dark Shadows finding (merged in so the procedure text does not collide).

Accepted by the owner along the way: 13:5x "brownstone is probably a great candidate"; "i don't think the camera is
good yet. you can see a clear distant ridge in the photo you can't see in the lidar at all!" (right: the page did not
draw far terrain; fixed); "that render you did on the lidar with some color is super helpful for picking points";
"tried adding a few, but it's so hard"; "solved with a bit more" (that solve was not used: its pairs disagree).

## Work log
### 2026-12-09
- 13:52 start (branch and worktree made, data linked). Plan: view check; traces; the owner's pairs on photo 003;
  solve and hold-out; photo 004 placed from the same standpoint; Sweet Thin's photo if it passes the view check;
  cast; face from routes; numbers; staged check.
- View check (the new step from Dark Shadows): the lidar drawn from high on Cloud Tower (635975, 3997480, 220 m
  above the ground there, looking 299 degrees, 34 degrees high) beside photo 003 shows the same two dark slots, the
  buttress between them, the skyline and Juniper Peak. Passes. 3 minutes, including finding the wall: it is the
  south-east-facing band from about (635300, 3997600) to (635600, 3998000).
- Armatron's trace: `autotrace.py` with `--box` got the middle 600 px (the yellow belay dots break the red line);
  the two ends and the six belays were added by hand from the picture.
- Picking page started on port 8014 from that first view (`pick.py ... brownstone-003 8014 --cam
  635975,3997480,299,-3,0,34,0,0,220`). Waiting for the owner's pairs.
- Owner: four pairs. `posgrid.py` found nothing good (37 px): three of the four were on the "far ridge", and the owner
  then pointed out that the ridge in the photo was not in the lidar view at all. Cause: `pick.py` cast rays only inside
  the detailed square. Now rays carry on over the far grid (`far_hit`), far terrain is shaded from its own slopes, and
  the camera may be up to 400 m above the ground (was 80).
- Two more pairs; `posgrid.py` without its "nobody stands on a cliff" rule (now `--cliffs`) found the standpoint on
  Cloud Tower's north face, 635934, 3997440: pairs 9 px, skyline 8 px.
- Owner: "so hard"; solved with five pairs: 49 px, and leaving any one out left 40 to 70 px. Not usable.
- Tried and dropped: matching photo patches to the coloured lidar (20 of 213, inconsistent); my own pairs from zoomed
  crops (the lidar is a smear at that zoom); edge fit with the height free (drifted 50 m into the rock).
- **What worked: `edgefit.py`** (new): camera 1.6 m above the rock at each position of a 2 m grid; aim, tilt, roll and
  zoom fitted to lidar edges on photo edges, the far skyline on the sky boundary, aerial-photo bushes on photo bushes.
  Best 635935, 3997433, 1813 m, looking 309.1 degrees, 33.7 degrees high; skyline 3 px. 7 m from the pairs' standpoint.
  `spread.py` (new): Armatron's line between the six best cameras, 2.3 to 6.0 m mean.
- `cast.py`: a ray that slips past a rim is put back on the near rock (Armatron 279 m, then 227 m; published 207).
- **`photo2photo.py`** (new): the Hourglass strip found inside photo 003 at 0.41 scale; 61 patches, median 5 px.
  Time's Up and The Nightcrawler traced by hand (autotrace got 216 px of the translucent green line; orange is not one
  of its colours), cast: pitch lengths within 1 to 7 m of the published ones.
- Canyon file: area `brownstone-wall`, three routes, one face from its routes, view from the topos' standpoint
  (bearing 140, 565 m). Built: 4,512 points. Juniper's map rebuilt (three walls). Generated files committed:
  `web/walls/juniper/brownstone-wall*.json`, `index.json`, `juniper/overview.json`, `data/build_stats.json`.
- README (current state), CLAUDE.md (validation numbers), `docs/adding-an-area.md` (edge-fit way, timings).
  `web/how-it-works.html` not changed: it says routes are placed from photos and descriptions and names no method.
- Merged `task/dark-shadows-routes` into this branch (both edit the same lines of the procedure).

- **Owner on the staged check (about 14:50):** "it kinda seems like the armatron line goes too high. stephs topo marks
  the top of p6 and then a scramble to the top from there ... the hourglass nightcrawler route looks a hair off bc it
  climbs in a corner for a decent stretch." Then: "i could be wrong on nightcrawler! but def check armatron".
  - Armatron: the line does end at her belay 6 (1839 m; the owner's own pair on that spot gave 1834 m). The page drew
    dots at belays 1 to 5 only: the build leaves out the mark at the end of the last pitch, so pitch 6 read as a
    scramble above "the last belay". New route flag `top_belay` in the canyon file: `build_walls.py` then marks the
    line's end too. Set on the three Brownstone routes; other walls' files are unchanged (Ginger Buttress rebuilt:
    no diff). Whether every traced route should get it is the owner's call.
  - The Nightcrawler: the owner was right. Across the traced line the lidar shows a 7 m deep corner a steady 70 px
    (4.5 m) to its right, from belay 1 to belay 4 (74 samples, quartiles 60 to 80 px). The Hourglass photo's aim was
    turned 0.46 degrees so the line lies on it; Time's Up moves 4.5 m with it. Recast and rebuilt: 4,413 points;
    The Nightcrawler's Oct 15 sun 6.2 h (was 6.6: it is now in the corner's shade). This is a control feature used
    after the fit: it says the registration was about 4.5 m off sideways at the Hourglass, inside the 2 to 6 m spread
    but all of it in one direction. Armatron, 250 m to the right on the other photo, has no such feature to check
    against and may carry a similar offset.
- **Owner (about 15:00):** "i also notice the route for armatron goes out of the area where we do the computation?
  confused", then "maybe wall is just not steep enough there", then "if were confident our route lines are only up to a
  few m off, i think we're ok, i was just surprised by armatron a bit".
  - Not steepness: the lidar is 55 to 75 degrees at the line and 6 and 12 m to either side, bottom to top (one sample
    of 15 degrees on a ledge at 1816 m). Two causes, both mine. (1) Points whose sight line slipped past the rim had
    been put on their own ray "at the distance the line was running at", which is in the air just past the rim:
    `cast.py` now takes the nearest photo pixel (within 40) whose ray does hit the near rock. (2) The whole-wall
    photo's aim was about 2.6 m off: 26 of 384 sight lines along the trace missed the rim; the fewest, 13 to 14,
    miss at 12 to 24 px left (those left are real set-backs at belay 5 and the top). Aim turned 0.26 degrees.
  - Recast: Armatron 218 m (207 published), pitches 32, 39, 41, 32, 36, 39, top at 1833 m. On the page it now runs
    inside the coloured rock with rock on both sides. Wall rebuilt; Ginger Buttress's files unchanged.
  - On "a few m": the checks so far found 4.5 m (Hourglass, sideways) and 2.6 m (Armatron, sideways), each corrected
    against a feature the route follows. What is left is my estimate, about 3 m sideways and up the wall; Armatron's
    last two pitches can be further off along the line of sight (they are on set-back rock seen edge-on).
- Owner: "we did some good work in this session to correct the registraiton. do we have that procedure saved ... my
  goal is to get better and better at the skill for building these". Saved: `tools/route_match/control.py` (the two
  checks that found the 4.5 m and 2.6 m errors, with `--turn` to apply them), steps 6 and 7 in the edge-fit section of
  `docs/adding-an-area.md`, and a skill, `.claude/skills/add-area/SKILL.md`, that points at the procedure and says how
  to leave it better after each wall. Run on the corrected routes: The Nightcrawler's corner +1.1 m from its line,
  no sight line past a rim; Armatron 12 of 384 past the rim, the fewest within 36 px.
- **Owner: "and yes you can publish"** (about 15:10, at 01737cb, before the tool and skill were added; nothing the
  site serves changed after it). The branch includes the Dark Shadows finding, which the owner closed with "Stop,
  pick another wall".

**Review notes (2026-12-09).**
What changed: Brownstone Wall is a new page with three traced routes; four tools (`edgefit.py`, `spread.py`,
`photo2photo.py` new; `pick.py`, `posgrid.py`, `cast.py` changed). How it was checked: see How to check. Look at:
`edgefit.py` (the objective and its masks are tuned on one photo), the `src` notes in `juniper.json`, the new section
in `docs/adding-an-area.md`. `cast.py`'s new slip rule would change Ginger Buttress's and Magic Mountain's lines
slightly if they were recast; they were not.
Time: 13:52 to 14:33 for the built page, about 14:45 with the write-up. The owner clicked 8 pairs, of which 3 were used
(for the standpoint only).
Left as possible work, no task files made: Sweet Thin from its own photo; the wall's other 28 routes; an independent
check point on this wall (one photo from another direction, or the owner's word on a belay ledge); edge fit on Magic
Mountain and Ginger Buttress to compare with their pair-based cameras, which would calibrate the spread as an error bar.

**What this changes**
- Can a wall be registered without the owner clicking a dozen pairs? Yes, where it is seen from across a valley: 3
  pairs for the standpoint, then edges, skyline and bushes; lines agree between cameras to 2 to 6 m.
- Makes unnecessary: the three picking-page changes ranked first in photo-registration's notes (they sped up clicking;
  the clicking mostly goes away). Close-up topos from the same standpoint need no registration of their own.
- Worth doing next: calibrate the spread against the two walls that have pair-based cameras; then the shortlist walls
  whose topos pass the view check (Crimson Chrysalis from in front, Rainbow Wall from Brownstone).
