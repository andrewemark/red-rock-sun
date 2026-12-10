---
title: Mt. Wilson (Inti Watana, then Resolution Arete), the detailed way, on new terrain
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Mt. Wilson (Inti Watana, then Resolution Arete), the detailed way, on new terrain

## Why
Mt. Wilson's east face holds two of Red Rock's best-known long routes, Inti Watana (12 pitches, about 350 m) and
Resolution Arete (24 pitches to the summit), and when the face loses the sun is the question for an all-day route on
it. It is not on the site: it lies south of both terrain squares. The owner, 2026-12-10, after Birdland: "that
birdland placement went so well, maybe we should do mt wilson since we have some great photo topos of it too", then
"Start it". It is the first wall on new terrain since Calico Basin and three times as tall as anything built so far.

Two stages with a stop between them. Stage 1: the terrain, where Mt. Wilson sits in the data, the view check on the
four topos, what the size does. It ends with a go or no-go for the owner. Stage 2, on their go: Inti Watana the
detailed way; Resolution Arete only if that lands well and the owner says so.

## Done when
Stage 1
- [x] A terrain square for Mt. Wilson is in `pipeline/region.json`, fetched with `fetch_dem.py` with no code specific
      to the place; the far terrain's margin is checked.
- [x] Decided with reasons: where Mt. Wilson sits in the data (its own group or with a neighbour).
- [x] The lidar is drawn from where each of the four topos (012 to 015) was taken, beside the photo, and the log says
      which register and how well.
- [x] The log says what the size does: cells, file size, build time, the front view, the 3D view, phone width, and how
      far a pixel of each photo is on the rock high on the wall, against the 3 m standard.
- [x] The log says whether this does what `more-canyons` asks, and proposes the change to that task.
- [ ] The owner has the report and has said go or no-go.

Stage 2 (on the owner's go)
- [ ] Inti Watana is a traced line with its belays; cast pitch lengths are compared with the published ones; the fit
      has an error bar and independent checks; the log says what is not checked.
- [ ] The face is made from the route, with a front view; `/mt-wilson/...` and the canyon's map are built.
- [ ] CLAUDE.md "Validating changes" passes; no other wall's files change. README, CLAUDE.md's validation list and
      `web/how-it-works.html` say what changed (a third terrain square at least).
- [ ] Timings and lessons are in `docs/adding-an-area.md` and the add-area skill.
- [ ] Resolution Arete: done, or left out with the reason, as the owner decides after Inti Watana.

## Notes
- Photos (under `data/photos/trip-reports/pine-creek/red-rocks-2018/`, not in git, never on the site): `012` the
  whole massif from the desert floor, both routes small; `013` the east face, both routes, an older overlay; `014` a
  telephoto of the upper face at sunrise with Inti Watana and its twelve belays and pitch lengths (the newest
  overlay); `015` the face from the approach gullies to the summit with both routes, Resolution Arete's belays 1, 7,
  10, 15, 20, 24 marked. 013 and 015 say their lines are approximate. 014 and 015 carry lens data (120 mm equivalent).
- Published pitch lengths. Inti Watana, on its topo: 90, 100, 110, 120, 90, 110, 125, 105, 50, 110, 60, 70 ft (1140 ft,
  347 m); the route database: 27, 30, 34, 37, 29, 34, 38, 32, 15, 34, 18, 21 m (349 m). Resolution Arete, the route
  database: 24 pitches, 926 m summed with the scrambles.
- The route database has one approximate point for the whole Aeolian Wall (36.094256, -115.482767, 1677 m), shared by
  every route. No hand-set start.
- `src` in the canyon file is our record; the site names no source.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log

### 2026-12-10
Started 08:16 (machine's clock). Branch `task/mt-wilson` in the worktree `amazing-cerf-b02c5e`, with `data/*.tif`,
`data/naip`, `data/photos`, `data/rrb` and `.venv` linked from the main checkout. Stage 1 only; it ends at the owner's
go or no-go.

**Terrain** (08:18 to 08:19, 50 s to fetch).
- `python pipeline/fetch_dem.py 36.0935 -115.4800 2300 data/mw_local.tif data/mw_far.tif`: a 4.6 km square of 1 m lidar
  (61 MB) and the far grid (8 MB), both kept in the main checkout's `data/` (gitignored). No code change to
  `fetch_dem.py`. Filled from two surveys: NV_Southern_D23 96.9 %, Las Vegas Region 2016 the rest. No holes in either file.
- `pipeline/region.json`: terrain `mt-wilson` (centre 36.0935, -115.48, half-width 2300). Not yet in `canyons`:
  nothing is built for the site in stage 1.
- **Why this centre and size.** The centre is 360 m east of the summit (636478, 3995398, 2154.9 m in the lidar), on the
  east face, so the sun positions (taken at the centre) are the face's. The summit ridge is 1.9 km inside the west
  edge. Checked against the route database's map points: the square holds all 10 Mt. Wilson areas, all 18 Oak Creek
  Canyon areas and 16 of 17 First Creek Canyon areas with 200 m to spare, so those two canyons can later share it the
  way Juniper shares Pine Creek's. It overlaps Pine Creek's square by 1.2 km in the north, which costs nothing.
- **Far terrain's margin.** The far grid is cut per square, 23 km each way from this centre (613837 to 659827 east,
  3972398 to 4018388 north), so being further south changes nothing: Potosi (17 km south-south-west) and the Spring
  Mountains are inside, both elevation tiles filled it completely, and it reaches the same distance as Pine Creek's.
  Nothing to extend.

**Where Mt. Wilson sits in the data: its own group, `mt-wilson`, on its own square.** Reasons: climbers and the route
database treat it as its own place ("Red Rock > Mt. Wilson > Aeolian Wall", beside Oak Creek Canyon and First Creek
Canyon, not inside either); the face stands above the desert, not in a canyon; a group is a list with a map, and the
map of "Mt. Wilson" is the thing a climber would open. Oak Creek and First Creek become their own groups on this same
square when they come. Black Velvet is 6 km further south and gets its own square. The id `mt-wilson` is no wall's id.
The area would be `aeolian-wall` (the route database's name for the face both routes are on), address
`/mt-wilson/aeolian-wall`. The viewer needed no change: with a trial canyon file the group, its menu entries and the
wall page appeared by themselves.

**General changes the distance forced** (both photos are taken 1.9 to 2.9 km from the wall, one from outside the square):
- `tools/route_match/pick.py` `ground()`: a camera outside the 1 m square stands on the far grid (it used to be put on
  the square's edge cell). `hits()` with the new `enters()`: a ray that starts outside the square crosses the far grid
  and then comes into the square (it used to stay on the far grid for good, so a camera outside saw no detail at all).
  Cameras inside the square take the same path as before.
- `tools/route_match/standpoint.py`: searches ground outside the square too.

**The view check, all four topos** (08:20 to 08:40; pictures in the session's scratch folder and shown to the owner, not
in git).
- Labels painted out of the sky on copies (`data/photos/scratch/mw-014-notitle.jpg`, `mw-015-notitle.jpg`); the sky
  detection is clean on both, 72 of 72 columns.
- **014** (Inti Watana alone, twelve belays, pitch lengths; 1920 x 2560, 120 mm lens data): `standpoint.py` three times
  (300 m, 150 m, 100 m grids; about 3 min each for 100 to 120 positions, six times Birdland's cost a position because
  of the range). Best: 637750, 3996950, yaw 217.5, pitch 17.9, roll -0.5, field of view 16.8 (the lens allows 16.4 at
  most uncropped): skyline 2 px median. Look-alikes lie along the line of sight only (637750, 3997150 to 3997450 with
  the lens narrowing to 13.5, 3 to 8 px): a telephoto cannot tell distance from zoom, and for casting it hardly matters.
  1.9 km from the wall, looking up 18 degrees, from the north-north-east. The lidar's skyline and its rock edges drawn
  on the photo from that camera sit on the photo's: the towers of the lower Resolution Arete left of the route, the
  pinnacle crests below the wall, the pyramid at the right, the summit. **Passes.**
- **015** (both routes, Resolution Arete's belays 1, 7, 10, 15, 20, 24; 2011 x 2560, 120 mm): best 639150, 3996850, yaw
  241.6, pitch 10.8, roll -0.7, field of view 15.5: skyline 3 px median, and ten more positions within 150 to 300 m at
  3 to 5 px. 2.9 km out, looking up 11 degrees, from the east-north-east, 13 m outside the square's east edge. Edges
  on the photo: skyline across the whole width, the tower at the right edge, the crest of the hill in the foreground,
  the lower arete's edge beside belays 1 and 7. **Passes.**
- **013** (both routes, older overlay, 1024 x 1482, white sky so no skyline search): the lidar from 015's standpoint
  shows the same face the same way round. Usable as a view; not needed: its lines are the older ones and its pixels
  are 1.7 times coarser than 015's.
- **012** (whole massif from the desert floor, 2054 x 1000): one guessed standpoint 5.7 km east was behind a rise; not
  searched further. A pixel is 2 m or more on the wall and the starts are too small to read. Not needed.
- Four features and more can be named in both lidar and photo for 014 and 015. Neither looks up from the foot.

**How far a pixel is on the rock** (cast from the cameras above): 014: 0.23 to 0.26 m across and 0.35 to 0.6 m up the
wall, from the middle of the route to the summit; 015: 0.31 to 0.37 m across, 0.3 to 0.5 m up, at every marked belay
from the first to the summit. So 3 m is 6 to 12 pixels: the photos' sharpness is not what limits accuracy, high on
the wall or low. Where a sight line skims a ledge or a tower top a pixel is 2 to 2.6 m along the line of sight
(Inti Watana's foot in 014, its top belay in 015).

**What the rough cameras say, and do not say.** These are standpoint cameras, the starting point for the fit, not
the registration (Birdland's went from here to 1 to 3 m with `gullyfit.py`).
- Between each photo's six best rough cameras a marked point moves 7 to 30 m (015) and 8 to 21 m (014, the summit and
  the middle of the route). That is the size of what the fine fit has to remove.
- Inti Watana from the two photos' best rough cameras, read off by eye: foot at 636730, 3995478, 1666 m (014) and
  636690, 3995470, 1673 m (015): 41 m apart, at the same height. Top belay: 1996 m (014) and 1957 m (015), and 110 m
  apart in plan: in 014 the six cameras put it on different rock (spread 67 m), because the last belay sits on a tower
  top with rock 50 to 100 m behind it. The route's height comes out at 290 to 330 m against 349 m of rope: plausible.
- **Not shown yet:** that either photo fits to 3 m. Two cameras that are independent of each other is a check no wall
  so far has had: stage 2 can require the two photos to put the line on the same rock.

**What the size does.** A trial build of the whole Aeolian Wall from the route database's point (radius 350, depth 700,
height 700; removed again, nothing of it is committed):
- 21,398 points at the usual 2 m, 700 x 461 m, facing 48 degrees; 8.5 h of sun on Jun 21 and 1.5 h on Dec 21 (a
  trial selection, not a number to quote). The wall file is 6.7 MB (2.3 MB compressed), the plan 0.43 MB, the 3D file
  1.7 MB. The largest wall so far is 3.7 MB (Running Man) and the most points 6,382 (Dark Shadows).
- Build: 34 s (horizons 13.9 s, year 13.5 s). Nothing in the build broke or hit a limit.
- The default `height` of 450 would cut the top 11 m off (the face is 461 m from the point to the summit): a face
  here sets its own `height`, which the configuration already allows.
- Viewer on this Mac: page, flat view and 3D view load and draw with no console errors; moving the time slider costs
  the same frame time as Brownstone Wall (both inside two frames); 375 px wide: no sideways scroll.
- Not measured: a real phone. 6.7 MB is a lot on a phone connection and `slider-speed-on-phone` is an open task; at
  `"cell": 3` the same face would be about 9,500 points and 3 MB.
- **A face made from Inti Watana alone is not big.** Rock within 20 m of a 350 m line is a strip about 45 m wide: of
  the order of 1,200 points, like Brass Wall's 703. Its front view would be about 1 wide to 7 tall, a sliver on a
  phone at the usual 600 px height. So the size question in stage 2 is the same one Brass Wall raised: the route's
  strip, or the whole face with one route on it. To put to the owner with numbers when the line exists.

**`more-canyons`.** Stage 1 does its first two boxes for Mt. Wilson (terrain fetched with no place-specific code; the
far margin checked for the south end) and writes down what changed, short of the README. Its third box asks for the
whole of a canyon, each area with a verified start and a checked wall under `verification-standard`; that way of
working was replaced on 2026-12-08 by the two ways of adding an area, and its dependency `juniper-publish` rests on
the same replaced plan. Proposed, not made: drop `depends: [juniper-publish]`; retitle to "Black Velvet Canyon on its
own terrain square"; replace the third box with "its first wall is added the detailed way" (Frogland and Refried
Brains have topos in the same folder); note that the terrain mechanics were proven by `mt-wilson`. Or close it
outright and let the Black Velvet wall's own task carry the square, as this one did.

**Timings so far.** Reading and task file 08:16 to 08:18; terrain 1 min; size trial with the viewer 4 min; view check
of four photos 20 min, of which 13 were three standpoint searches for each of two photos. Stage 1 in 26 minutes.
For the procedure (to add after the owner's word, as on Birdland): at 2 to 3 km a standpoint search costs about 1.6 s
a position; start with a 300 m grid along the bearing the photo suggests; if the best is on the box's edge, move the
box; hold the lens within the lens data's largest field of view.

**Recommendation: go on, with 014 as Inti Watana's photo and 015 as the second, independent camera.** Risks left:
the fine fit has to take 10 to 30 m down to 3 m (gullies and tower edges are plentiful, but `gullyfit.py`'s windows
were sized for a 1,500 px photo at 200 m, and edge fitting at this range is untried); the last belay's tower top;
015's lines are marked approximate by their author, so Resolution Arete would be `approx` at best unless another
photo turns up.

