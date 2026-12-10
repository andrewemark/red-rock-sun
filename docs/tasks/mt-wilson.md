---
title: Mt. Wilson (Inti Watana, then Resolution Arete), the detailed way, on new terrain
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done: 2026-12-10
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-10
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
- [x] The owner has the report and has said go or no-go.

Stage 2 (on the owner's go)
- [x] Inti Watana is a traced line with its belays; cast pitch lengths are compared with the published ones; the fit
      has an error bar and independent checks; the log says what is not checked.
- [x] The face is made from the route, with a front view; `/mt-wilson/...` and the canyon's map are built.
- [x] CLAUDE.md "Validating changes" passes; no other wall's files change. README, CLAUDE.md's validation list and
      `web/how-it-works.html` say what changed (a third terrain square at least).
- [x] Timings and lessons are in `docs/adding-an-area.md` and the add-area skill.
- [x] Resolution Arete: left out. Its only overlay (015) is marked approximate by its author and drew Inti Watana 15 to
      37 m from the route's own overlay; for the owner to decide after this check (a follow-up task if wanted).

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
About 4 minutes, on a phone. Have the Inti Watana topo (the sunrise one with the twelve pitch labels) open beside it.
Branch `task/mt-wilson`; the page is served from the worktree on port 8001.
1. [Aeolian Wall, Apr 15 at 9:30 am, flat view](http://localhost:8001/mt-wilson/aeolian-wall?date=2027-04-15&time=09:30&3d=0):
   the view is from where the topo was taken. Inti Watana (1) should run up the pillar right of the lower towers of
   Resolution Arete and left of the dark chimney, and end at the notch where the pillar meets the arete. Is the line
   where the topo draws it, and is the coloured rock the pillar?
2. The proof pictures in the conversation (two, private, not in git; one line only, yellow): the topo, the topo with the lidar's skyline
   (magenta) and rock edges (cyan) laid on it and the cast line drawn back in yellow, and the lidar alone with the same
   line; once for the whole frame and once cut to the route. Do the cyan rims beside the
   route sit on the photo's rock, and does the yellow line in the lidar panel run up the rock you expect?
3. Same page, the twelve dots: the topo marks no belays on its line, so these are the published pitch lengths, shrunk
   to the line's length and laid along it, not places anyone saw. Keep them, or should a route without marked belays show none?
4. [1 pm the same day](http://localhost:8001/mt-wilson/aeolian-wall?date=2027-04-15&time=13:00&3d=0): the pillar is in
   shade; "sun on at least a quarter of the wall" 6:15 am to 12:40 pm. Does shade from about 12:40 in mid April match
   what you know of the route?
5. [Mt. Wilson's map](http://localhost:8001/mt-wilson?date=2027-04-15&time=09:30) and the [front page](http://localhost:8001/):
   a new group "Mt. Wilson" with one wall, "Aeolian Wall". The page covers the route's pillar only, as Brass Wall's
   covers the Birdland buttress. Is "Aeolian Wall" the right name for a page that is one pillar of it?

Evidence:
- **The fit** (no clicked pairs; `farfit.py`; camera 1.98 km out, looking up 17 degrees): skyline 2.3 px median over
  72 columns, 80 % within 5 px; 2,771 lidar rock-edge points a median 2.8 px from a photo edge (0.23 m a pixel at the
  route; a camera 1 degree off scores 6.0). The rim of the lower Resolution Arete towers beside the route sits on the
  photo's and ends at the route's top anchor in both. The private proof picture is in the conversation, not in git.
- **Error bar:** the line moves 0.5 to 2.8 m (mean) between the six best cameras, 3.2 m at most.
- **A second, independent camera** (photo 015, 2.9 km out on the other side, fitted the same way): each photo's cast
  line, projected into the other photo, lands on the same rock it sits on in its own, and this line's top lands 3.5 m
  from where 015 marks the junction with Resolution Arete. Both tops are at 1957 m.
- **Length:** 298 m along the rock from the topo's lowest point to the top anchor (286 m as the page draws it), against
  347 m (the topo's own pitch lengths) and 349 m (route database): 14 to 18 % short, more than on any wall so far. The
  foot (1686 m) is level with the head of the gully in the lidar and the top (1957 m) is where the second photo and
  Resolution Arete's fifteenth belay put it, so the published lengths are taken to run long. Not explained further.
- **The wall:** 945 points, 46 x 317 m, facing 51 degrees; 7.3 h of sun and 4.81 kWh/m2 on Jun 21, 0.8 h and
  0.70 kWh/m2 on Dec 21.
- Checks: `tests/check_sun.py` passes (1.53 W/m2). Every wall rebuilt: no other wall's file changed (`git status` shows
  only the new `web/walls/mt-wilson/`, `index.json` and `data/build_stats.json`), and the validation numbers hold (Dark
  Shadows 10.1 / 0.1 h, 4.79 / 0.59 kWh, 6382; Challenger 355 degrees, 0.0 h; Ginger 7.8 / 2.7 and 6.8 / 0.6; Brownstone
  8.8 / 4.3, 4407, 131; Magic Mountain 6.9 / 0.1, 1614; Funk Rock 10.7 / 0.1; Running Man 8.9 / 7.1, 1907, 218; Great
  Red Book 9.0 / 6.7, 1669, 237). Front page (Dark Shadows 0.1 h today, Aeolian Wall listed as Detailed), Mt. Wilson's
  map, the wall page flat and in 3D (twelve dots, the line on coloured rock), `/dark-shadows` and `#dark-shadows`
  redirecting, 375 px wide with no sideways scroll, no console errors; the front page, the map and the wall with
  `3d=0` load no `wall3d.js` or `.3d.json`.

Not checked:
- **Which drawing is right.** Photo 015 draws Inti Watana 15 to 37 m further right, on the far side of the dark chimney.
  It says its lines are approximate and 014 is the route's own overlay, so 014 is used; only someone who has climbed
  it can confirm the route is on the pillar left of the chimney.
- **Why the line is 14 to 18 % shorter than the published pitch lengths** (see Length).
- **Every belay.** None is marked on the topo.
- **The lens.** A crop off the frame's centre would be shared by every camera tried.
- Nothing of the rest of the Aeolian Wall, and not Resolution Arete: its only overlay is the approximate one.
- A real phone; not deployed. After the rebuild without the extension only the wall page (flat) was looked at again.
  No pictures are committed under `docs/tasks/checks/`: the useful ones show the private photo.
- `web/how-it-works.html`: read, nothing on it became wrong (it does not count terrain squares), so not edited.

Accepted along the way (owner, 2026-12-10): "Go: Inti Watana" on the stage 1 report (photo 014, with 015 as the cross-check).
On the first staged check: "it's awesome but i really need more proof with lidar/photo overlay or lines co drawn for each
of these kinds of tasks to feel confident. it needs to be part of the prep in the last step". Done, see the log.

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

**Stage 2, on the owner's go** (08:44 to 08:56).
- **Trace** (08:44 to 08:46). `autotrace.py ... "Inti Watana=green" --bridge 40` on the copy with the title painted out
  kept the shaded lower third only (green on sunlit orange rock is not its "green"); the rest by hand from 3x crops,
  within 3 px of the automatic part where they overlap. 40 points, starting 12 px above the line's lowest point.
  **The topo marks no belays on the line**: its pitch numbers and lengths are laid out beside it, and their spacing
  does not follow the printed lengths (pitch 9, 50 ft, gets 88 px; pitch 7, 125 ft, gets 70).
- **Fit** (08:46 to 08:49). New tool `tools/route_match/farfit.py` (skyline plus the lidar's occluding edges against
  the photo's edges; `gullyfit.py`'s windows are sized for a near camera and `edgefit.py` carries Brownstone's
  numbers). 50 m grid, then 25 m with sparser photo edges: 637775, 3997100, yaw 215.62, pitch 17.01, roll -0.40, field
  of view 15.88; skyline 2.3 px, edges 2.8 px. Six best within 150 m along the line of sight.
- **Fault found:** `spread.py` and `control.py` ignored the terrain square and ran over Pine Creek's far grid without
  complaint (a "spread" of 5 to 17 m). Both take `--terrain` now; real spread 0.5 to 2.8 m. Noted as a trap in CLAUDE.md.
- **Cast** (08:49 to 08:52). 298 m against 347 m published. Not a short trace: below the cast foot (636697, 3995442,
  1686 m) the lidar's wall carries on at 70 degrees to a slot floor at 1655 m, with rock 1690 to 1697 m high 25 to
  40 m out in front, which is what hides it; the route database says the route starts behind a chockstone at the head
  of the gully. `cast.py --foot-down` (new, general) carries the line down the fall line: 32 m, foot 636705, 3995448,
  1655 m; 330 m raw, 318 m as drawn. `control.py`: on rock all the way, pillar's rim 3 to 8 m left, nothing to turn.
- **Second photo** (08:50 to 08:53). 015 fitted with `farfit.py` (639300, 3996950, field of view 14.67; skyline 2.7 px;
  edges weakly held) and Inti Watana cast from it: 15 to 37 m from 014's line at the same heights. Each line projected
  into the other photo shows the dark chimney between the two in both: the registrations agree, the drawings differ.
  014's top in 015 is 10 px from Resolution Arete's belay 15. 014 is used. Resolution Arete is left out for the same
  reason: its only line is 015's.
- **Face and page** (08:52 to 08:54). As Brass Wall: the route's rock, margin 20. `pipeline/canyons/mt-wilson.json`
  (area `aeolian-wall`, `"made": "detailed"`, view from the photo's standpoint: bearing 33, 1977 m), `mt-wilson` added
  to `canyons`. `pitches` are the published lengths times 0.91 (25, 27, 31, 34, 26, 31, 35, 29, 14, 31, 16, 19).
  Built in 5 s; map 792 m square.
- **Docs** (08:54 to 08:56). README (current state, the third fetch line, `farfit.py`), CLAUDE.md (validation line,
  shared-square note, the `--terrain` trap), `docs/adding-an-area.md` (section "From far away", timing table),
  the add-area skill. `web/how-it-works.html` not edited: nothing on it became wrong.
- Files: the above, `pipeline/photos/mw-014*.json`, `mw-015*.json` (second camera, used by no wall),
  `tools/route_match/{farfit,cast,control,spread,pick,standpoint}.py`, `web/walls/mt-wilson/*`, `web/walls/index.json`,
  `data/build_stats.json` (generated data is committed: rebuild rather than hand-merge). `data/mw_local.tif` and
  `mw_far.tif` exist only in the main checkout's `data/` (gitignored): a fresh clone needs the README's fetch line.

**Review notes.** What changed: a third terrain square and a fifth group, Mt. Wilson, with one wall page: the pillar
Inti Watana climbs, the route as a traced line. Tools can now work from a camera kilometres away and outside the
square. How it was checked: see "How to check". Look at: the line against the topo, the foot in the slot, whether to
keep belay dots nobody marked. Left as follow-ups: Resolution Arete (needs a better overlay or the owner's word on
`approx`); the rest of the Aeolian Wall; `--terrain` on the tools that still lack it (`edgefit.py`, `posgrid.py`,
`holdout.py`, `photo2photo.py` not checked); `more-canyons` (proposal above).
**What this changes**
- Answered: does the detailed way hold on new terrain, at three times the height, from a photo 2 km away? Yes: 0.5 to
  2.8 m between cameras, 0.23 m a pixel, and a second camera agreeing on the rock. What limits accuracy here is the
  drawing, not the registration: two overlays by the same author differ by 15 to 37 m.
- Makes unnecessary: `more-canyons` as written (terrain for a new place is one fetch and one entry); the worry that a
  tall wall is heavy (a face made from routes is small).
- Worth doing next: Black Velvet (Frogland, Refried Brains) the same way; a rule for routes whose topo marks no
  belays; asking the topos' author which Inti Watana line is right, if the owner cannot say.

**After the owner's word on the first staged check** (09:00 to 09:15). They asked for proof pictures, lidar on photo
and lines drawn together, as a standing part of the last step.
- New tool `tools/route_match/proof.py`: per registered photo, three panels (the photo; the photo with the lidar's
  skyline, rock edges and the cast lines drawn back from the world; the lidar alone with the lines), whole frame and
  cut to the routes, `--lines` for a second photo's line. Written into `docs/adding-an-area.md` step 7 and the skill
  as a step before the check is staged, with the owner's words.
- **The first proof picture showed a mistake of mine.** The 32 m "hidden foot" I had added below the topo's line is
  in plain view in the photo: the rock in front lies below it in the frame. In the lidar the gully floor climbs to
  1682 to 1690 m 12 to 15 m south-east of the topo's foot: its head, which is where the route is said to start. So
  the author drew the start where she meant it. Extension removed, `cast.py --foot-down` removed (a tool for adding
  what no photo shows should not exist), records corrected. The line is 298 m (286 as drawn) against 347 to 349 m
  published and that gap is now stated as unexplained instead of explained away.
- Rebuilt: 945 points (1,011), 46 x 317 m, facing 51, 7.3 / 0.8 h, 4.81 / 0.70 kWh/m2. `pitches` now the published
  lengths times 0.82. CLAUDE.md's validation line changed to match. Only `web/walls/mt-wilson/*`, `index.json` and
  `data/build_stats.json` changed.
- Resolution Arete (the owner asked): no good line in hand. The index holds only 015 and 013 for it, both marked
  approximate, and 015 misdrew Inti Watana by 15 to 37 m. The route database links the route's own trip-report page,
  which was never fetched and is where a proper overlay would be if there is one.
- The first proof pictures drew photo 015's version of the route in green beside the yellow. The owner: "honestly so
  confused by what the green line and yellow line is in the lidar. i thought we only have one route in". Remade with
  the one line; the rule (only the page's lines in the owner's proof) is in the procedure, the skill and the tool.
- **Approved by the owner in the conversation, 09:20:** "really awesome work. this is a great validation and im super
  happy with the result. put it in your process for these things as a final step and then merge and deploy!"

