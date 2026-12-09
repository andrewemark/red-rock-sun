# Adding an area

Two ways, decided by the owner on 2026-12-08 ([initiative](tasks/initiatives/photo-topos.md)):

- **Detailed**, for big, popular multi-pitch trad walls and anything on the confirmed shortlist
  ([ideas/redrockbeta.md](ideas/redrockbeta.md)): a photo registered to the lidar, route lines traced from it with
  pitch marks, the face made from those lines, a front view, the owner's check. Published without a label.
  Done on Ginger Buttress (Juniper, 2026-12-08, hours) and Magic Mountain's north face (Pine Creek, 2026-12-09, 53 minutes).
- **Quick**, for sport crags, single-pitch areas and "I need an answer today": starts by eye, fall lines, published as a
  rough draft. Done on Funk Rock (about eleven minutes). Its steps are not written here yet: see
  [tasks/funk-wall.md](tasks/funk-wall.md) and the task [area-procedure](tasks/area-procedure.md).
- Unsure which a wall is: ask the owner. Do not give a big trad wall the quick treatment because it is faster.

A wall's area in `pipeline/canyons/<canyon>.json` says how it was made: `"made": "detailed"`, or `"rough": true` for the quick way.

## The detailed way

Who does what: **Claude** prepares, runs the tools and judges numbers; **the owner** clicks point pairs (nobody else
can: picking them by eye from renders has failed on both walls) and judges pictures. All commands run from the repo
root with `.venv/bin/python`. `<photo>` is the image's path under `data/photos/`, `<id>` a name you choose
(`magic-mountain-003`); everything about the photo is then kept in `pipeline/photos/<id>*.json`. Photos stay out of
git and off the site; lines traced from the trip-report topos may be shown (owner has the author's permission); the
site never names where a position comes from (`src` in the canyon file is our record).

In a worktree, link what git does not carry first: `data/*.tif`, `data/naip`, `data/photos`, `data/rrb`, `.venv`.

| Step | Who | Magic Mountain | Ginger Buttress |
|---|---|---|---|
| 1 Choose the photo | Claude | 2 min | not timed |
| 2 Prepare: traces, lens data, first view | Claude | 8 min | the picking page was built that day |
| 3 First pairs and the standpoint | owner 4 pairs, then Claude | 25 min, of which 23 were spent finding out how | several tries over hours; 3 pairs then a hand-made grid |
| 4 Remaining pairs, solve, held-out error | owner ~11 pairs, then Claude | 11 min | 10 and 7 pairs |
| 5 Cast the lines, pitch lengths, checks | Claude | 2 min | scratch script, split by hand |
| 6 Face from routes, front view, phone | Claude, owner looks | 4 min | several rounds on the look |
| 7 Numbers, map, checks, staged check | Claude, owner approves | 10 min | — |

Done as written below, steps 2 and 3 should take about 5 minutes together, and a wall about half an hour, with 10
minutes of the owner's clicking.

### 1. Choose the photo (Claude)
From `pipeline/photos/trip-reports.json` (`areas.<canyon>[].best`): one topo that shows the whole line with its start
(`start_in_frame: yes`), the whole wall, and preferably sky and some distant rock behind. One photo is enough if it
shows every route you want; a second is only needed for routes the first does not show. Check the route database
(`data/rrb/bundle.json`) for the routes' pitch counts, lengths and start descriptions while you are there, and note
which other routes the photo draws: they come almost free (Magic Mountain: three routes from one photo).

### 2. Prepare (Claude, about 5 minutes)
1. **Traces.** `tools/route_match/autotrace.py <photo> <id> "Route A=red" "Route B=magenta" [--box x0,y0,x1,y1]`
   proposes each route's line and belays from the colours drawn on the topo and writes a check picture. Look at it.
   Fix what it missed by adding points to `traces` in `<id>.json` (dotted stretches are not bridged; where a line forks
   it takes the shorter branch; a rappel line can stand in for a route nobody drew, marked rough). The owner judges the
   traces on the page in the next step and can redo any in the mode "trace a route line".
2. **Lens data.** The tools read the photo's 35 mm focal length if it has one and use it as the largest possible zoom.
   A GPS tag would give the standpoint outright, but check it on a map: Magic Mountain's was 9 km off.
3. **First view.** Start the picking page from a rough camera: a few hundred metres out in front of the wall, looking
   at it. `tools/route_match/pick.py <photo> <id> <port> --cam x,y,yaw,pitch,roll,vfov` (add a launch entry like
   `pick-mm`). It need not be right: step 3 fixes it. Do not spend time here. The page opens plain-shaded, which is far
   easier to read than the aerial colour on steep rock.
   `tools/route_match/guess.py` fits a camera to the skyline alone; on both walls so far that found look-alike
   positions, not the camera. Use it only when the owner cannot find anything to click.

Never write `<id>.json` while the picking page is running: the page overwrites it on its next save. Stop the page,
run the tool, start the page.

### 3. First pairs and the standpoint (owner 2–4 pairs, then Claude, about 5 minutes)
1. **Owner:** on the page, click two to four features you are sure of, in the photo and in the lidar view. They do not
   need to be spread out, and distant cliffs behind the wall are fine: far points are the most useful ones here.
2. **Claude:** stop the page and run `tools/route_match/posgrid.py <photo> <id> --box x0,y0,x1,y1 --step 15 --roll 15 --save`
   over the ground where the photographer could have stood. At each position it fits aim, tilt, roll and zoom to the
   pairs and scores the skyline; the near ridge moves against the far pairs as the position changes, which picks the
   position out (25 s for 1,200 positions). Look at its picture: the yellow lidar skyline should follow the photo's
   ridge across the whole width. Allow roll: Magic Mountain's photo is 9° off level, and nothing fitted while roll was
   held within 6°. Restart the page.

### 4. Remaining pairs and the solve (owner about 10 pairs, then Claude)
1. **Owner:** with "lidar edges on photo" on, add pairs until there are 12–15, then Solve camera. Where to put them,
   in order of value: across the whole width of the ridge (tower tips, notches); on the wall the routes are on; at the
   foot of the wall; on rock at different distances. Avoid varnish patches and anything under a label. Clusters are
   the natural failure: after the first ten on Magic Mountain none was on the half of the photo that held the routes.
2. **Claude:** read the page's fit, then `tools/route_match/holdout.py <photo> <id>` (solves again without each pair
   in turn; about 20 s a pair). **Good enough: leave-one-out about 3 m root mean square and no pair worse than about
   5 m**, with pairs on the routes' part of the wall. Draw the lidar edges over the whole photo and look at the parts
   with no pairs. Magic Mountain: 15 pairs, 2.9 m fit, 3.1 m leave-one-out, worst 5.0 m. Ginger Buttress: 10 pairs
   3.0 m; 7 pairs 3.2 m leave-one-out.
3. If the foot of the wall has no pairs (it had none on either wall: boulders and bushes are hard to match), say so
   in the route's `src`: the first pitch is the least certain part of every line so far.

### 5. Cast the lines (Claude, 2 minutes)
`tools/route_match/cast.py <photo> <id> --check "<name>=<x>,<y>"` puts every trace on the rock and writes
`pipeline/photos/<id>-lines.json`. It reports each line's length along the rock, its foot and top, pitch lengths
measured between the belays marked on the photo, rays that slipped past an edge, and how far each `--check` point is
from the line. A line that steps more than 30 m at once (the route goes out of sight) is ended there.
Checks to make and report: the line's length against the rope length for the pitches it covers (a line 15 % short means
the trace stops early: on Community Pillar the dotted finish above the last belay had been left off, and the owner
caught it); an independent start
if one exists (a hand-set point from the route database); and, in step 6, that the line follows the feature the
route's description names. Pitch marks come from the photo's belays, not from published pitch lengths: the route
database had no lengths for seven of Community Pillar's eight pitches.

### 6. The face and its front view (Claude builds, owner looks)
In `pipeline/canyons/<canyon>.json`, on the area: `"made": "detailed"`; each route with `n`, `g`, `fit` (`traced`, or
`approx` for a rough line), `pitches` (from cast.py) and `line` (`pipeline/photos/<id>-lines.json#<route>`), and a `src`
note; one face with `"from_routes": {"margin": 20, "near": 9}` and a `view`. Then
`pipeline/build_walls.py <canyon>/<face>` and `pipeline/build_overview.py <canyon>`.
- **The view's camera:** `view.bearing` and `view.dist` default to 650 m out along the face's direction. Check the first
  build's picture: if it is a flat grey, the camera is behind other terrain. Putting it where the photo was taken from
  (bearing and distance of the solved camera from the face) always works and gives the picture climbers know.
- **Show the owner the selected rock** (the coloured part of the front view) before quoting numbers from it, at a
  moment when it is part in sun and part in shade, and at phone width (375 px: no sideways scrolling).

### 7. Numbers, checks and the owner's check (Claude)
Before and after for the wall (hours and energy on Jun 21 and Dec 21) and per route; `git status` must show only this
wall's files, `index.json`, the canyon's `overview.json` and `data/build_stats.json` changed; "Validating changes" in
`CLAUDE.md`; then finish as the worklist skill says (How to check, pictures, staged check, the owner's approval).

## Upgrading a rough draft to detailed
Keep the area's `id` (the address stays). Replace each route's `lat`/`lon` start with a traced `line`, set `fit` to
`traced`, drop `"rough": true`, add `"made": "detailed"`, give the face a `view`. Routes with no line on any photo can
stay as rough lines (`fit: approx`) beside traced ones: the page draws them as a soft band.

## What would make the next wall faster
See the ranked list in [tasks/photo-registration.md](tasks/photo-registration.md), review notes of 2026-12-09.
