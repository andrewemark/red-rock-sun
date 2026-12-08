---
title: Trial Juniper Canyon: one verified route start and a checked wall per area
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: walls
kind: explore         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
waiting:            # for parked tasks: what the user needs to decide or do
---
# Trial Juniper Canyon: one verified route start and a checked wall per area

## Why
Before the site is rebuilt around several canyons ([red-rock-wide](initiatives/red-rock-wide.md)), find out what it
really takes to put one area on solid footing: one route start that is verified, and shading of the rock climbers
actually mean by the area's name. Juniper Canyon is the place to try: it lies inside the lidar already downloaded,
and it has more checkable route starts than any other canyon. The answer decides how many areas are worth
attempting, which tools are missing, and whether the evidence standard is achievable.

This is exploratory (`kind: explore`): answer the questions, write findings, recommend. No site changes.

## Done when
- [x] **Areas:** six areas tried, unless the user names others
      ([juniper-local-knowledge](juniper-local-knowledge.md)): Ginger Buttress, Cloud Tower, Rainbow Wall,
      Brownstone Wall, Jackrabbit Buttress, Rose Tower. For each, the routes Red Rock Beta lists, and the anchor
      route chosen (well known, starts from the ground, distinctive start).
- [x] **Route start, per area:** the anchor route's start as a point on the lidar, with every source found for it
      and how far apart they are. Verified (two independent sources within 20 m, at the foot of steep rock) or
      "couldn't verify", with what is missing. Sources and their ranking:
      [verification-standard](verification-standard.md), Notes.
- [x] **Wall, per area:** how many faces the area has and which way each faces; a proposed extent for the face that
      holds the anchor route, drawn over the aerial image and compared by eye with a photo; its height against the
      longest route's length. Say plainly where the automatic selection (`select()` in `build_walls.py`) takes in
      rock that isn't the wall or misses rock that is.
- [x] **Sun numbers, per area:** built in scratch space with the existing pipeline (a scratch copy of the
      configuration; nothing in `pipeline/` or `web/` changes): hours of sun on Dec 21, Mar 20 and Jun 21, for the
      face and for the anchor route. Compared with any independent statement found (a guidebook line, a trip report
      that mentions sun or shade with a date and time, Red Rock Beta's note for Rainbow Wall, which is the only one
      in Juniper marked verified).
- [x] **Edge of the terrain:** Rainbow Wall is about 740 m from the south edge of the 1 m lidar. Its skyline to the
      south compared with one built from more 1 m terrain, or shown not to matter (the far 30 m terrain takes over
      there).
- [x] **Cost:** time per area, and what was slow or impossible by hand.
- [x] **Findings** in `docs/ideas/juniper-trial.md`: a table (area, anchor route, start status, wall status, sun
      numbers, evidence), images for each area, and a recommendation: which areas to publish
      ([juniper-publish](juniper-publish.md)), what to change in the standard, which tool to build first.
- [x] **Follow-ups** as task files.

## Notes
- First look (2026-12-08, from Red Rock Beta's cached bundle and `data/pc_local.tif`): all 12 Juniper areas are
  inside the lidar square. 15 routes have coordinates not marked `approx`; 8 were set by hand (an edit to
  `coordinates` by a person): six on Ginger Buttress, The Original Route on Rainbow Wall, Smooth Operator on
  Jackrabbit Buttress. All 15 land on or within 10 m of rock steeper than 50°, with 50–245 m of rock above.
- Ginger Buttress agrees with itself: the text puts Power Failure uphill of Ginger Cracks and The Life Aquatic
  uphill of Power Failure, and the points' elevations are 1531, 1607 and 1616 m. Along the base, their order
  (4, 5, 9, 14, 15) runs left to right. But Ginger Cracks' start is on rock facing about 19° and the others on rock
  facing about 75°: the buttress wraps a corner, so it is two faces. Like Tears in Rain and Blade Runner start
  140–190 m above the base (from a notch).
- Weak spots already known: Cloud Tower's only precise start (Crimson Chrysalis) and Brownstone Wall's three are
  seed data never edited by hand, 26 m from the area pin in Crimson Chrysalis's case: treat as a weak source. Rose
  Tower has no precise route start at all. These need a photo
  ([topo-photos-from-trip-reports](topo-photos-from-trip-reports.md) has a linked page for every one of the six
  areas).
- Red Rock Beta's sun notes for Juniper are marked modelled and unverified except Rainbow Wall's, so they are not
  the independent check they were in Pine Creek.
- Tools: `tools/route_match/facade.py` (a point's position along a wall), `persp.py` and `drape.py` (renders to
  compare with photos), `pipeline/overview_map.py`. Procedure used for Birdland: 2026-12-07 log, "Place a route
  start from a photo topo".
- Starts on climbers' route databases are sometimes precise but can't be depended on (user, 2026-12-08): record
  them when found, as a weak source.
- Raptor closures: Red Rock Beta lists seasonal closures per area (`effectiveClosures`); note any on these six, as
  the site will want to show them.

## Work log
### 2026-12-08
Plan (session started 07:02):
- Link terrain, the cached Red Rock Beta (RRB) bundle and the Python environment into the worktree; nothing fetched
  again. `data/photos/trip-reports/` does not exist ([topo-photos-from-trip-reports](topo-photos-from-trip-reports.md)
  has not run), so no photo topos: areas with hand-set coordinates first (Ginger Buttress, Rainbow Wall, Jackrabbit
  Buttress), then the three that need a photo, with every other source recorded.
- Per area: routes from the bundle, anchor route, every source for its start as a point on the lidar, faces and a
  proposed extent over the aerial image, sun numbers from a scratch build, time spent.
- Rainbow Wall's south skyline against more 1 m terrain. Findings in `docs/ideas/juniper-trial.md`.

Done, in the order it happened. Findings: [docs/ideas/juniper-trial.md](../ideas/juniper-trial.md).

- **Setup.** Symlinked `.venv`, `data/pc_local.tif`, `data/pc_far.tif`, `data/naip`, `data/rrb`, `data/photos` from
  the main checkout (not committed). Scratch work in the session's scratch folder: a workspace `ws/` holding a
  scratch `pipeline/walls.json`, links to the two terrain files and a link to the repo's `pipeline/build_walls.py`,
  so `python pipeline/build_walls.py` run from `ws/` writes to `ws/web/walls/` and `ws/data/build_stats.json` and
  touches nothing in the repo. `tools/route_match/facade.py`, `persp.py` and `drape.py` work the same way from
  `ws/` (drape needs `data/naip/<wall-id>.jpg/.json` there).
- **Bundle.** Six areas: 132 routes, 92 of 3+ pitches, 15 coordinates not marked approximate, 8 set by hand (edits
  of `coordinates` by a maintainer on 2026-11-11 and 2026-11-16). One of the 15 (After Hours, Ginger Buttress) is a
  copy of the area pin without the flag. A bulk edit of `coordinates` on 2026-11-27 touched most approximate
  routes and is not a hand placement. No `closures` or `effectiveClosures` on any Juniper place or route.
- **Aerial imagery (dead end, then a fix).** Fetched the canyon from the USGS ImageServer that `fetch_naip.py`
  uses: Ginger Buttress's east face was black. The service holds one flight for this spot (2022-06-11; `query` on
  the ImageServer lists it). A public STAC catalogue lists 7 flights (2010-05-07, 2013-07-31, 2015-05-29,
  2017-06-13, 2019-08-20, 2022-06-11, 2024-05-16). 2024 has morning light, 2015 and 2017 a high sun, 2010 and 2022
  are dark on east faces, 2019 is smeared on steep rock. Kept as `tools/route_match/fetch_naip_flights.py`; cached
  `data/naip/juniper_<year>.jpg` for 2013, 2015, 2017, 2019, 2022, 2024 (box 635150, 3996950 to 636450, 3998350).
- **OpenBeta.** One GraphQL query for 16 climbs by `uuid`: every climb's point equals its area's point. So RRB's
  unedited "precise" points are not OpenBeta's (29-317 m from them). Corrects this task's Notes ("seed data never
  edited").
- **Published route pages.** 15 page loads in two batches through a fetch agent (one address in the first batch was
  my own wrong guess and returned another route; the right one was in the bundle). GPS: Ginger Cracks 18 km away,
  Armatron 16 km away; 5 equal the area point; Crimson Chrysalis, Cloud Tower, Olive Oil, Unimpeachable Groping
  27, about 30, 56 and 191 m from where features put them; The Nightcrawler, Geronimo, Myster Z 11, 11, 21 m from
  RRB's unedited points. Their text was the useful part ("halfway between", "100 ft left of").
- **RRB photos.** 16 CC0 Juniper media fetched once with 1.5 s spacing into `data/photos/rrb/juniper-canyon/`, all
  sha256 equal to the bundle, 5.9 MB. Looked at every one on a contact sheet. Useful: ginger-buttress/03 (base with
  Sugar and Spice drawn), /04 (whole formation, Blade Runner drawn), jackrabbit-buttress/01. ginger-buttress/05 is
  a film still. The rest are climbers mid-pitch.
- **Ginger Buttress.** Hand-set points on the lidar: Ginger Cracks 636106, 3997364 (1531 m, rock facing 17°);
  Unimpeachable Groping 636114, 3997299 (1576 m, 73°); Power Failure 636113, 3997262 (1607 m, 81°); The Life
  Aquatic 636113, 3997247 (1616 m, 77°). Dead end: "lowest steep rock near the point" is not the toe (steep steps
  carry on 100 m downhill to 1460 m). What worked: cells steeper than 50° facing 55-125° and cells facing 325-45°,
  each dilated 3 m; the patches where they overlap. One patch of 393 cells runs from 1532 m at 636109, 3997360 to
  1685 m: the prow. Its low end is 5 m from the hand-set point. The water streak ends at The Life Aquatic's point
  in the 2024, 2019 and 2015 flights (foot read by eye at 636108, 3997246). Default selection at either start:
  34,028 and 33,125 cells, 424 and 467 m high.
- **Rainbow Wall.** Hand-set point 635397, 3997190 (1791 m), 11 m from the area pin. Tries at the corner from
  plan views: (1) eye on a 10 m contour plan: bend at about 635372, 3997181, dismissed at the time because that cell
  is at 1848 m (on rock of 84° a metre sideways is tens of metres up); it was right; (2) the junction of
  north-facing and north-east-facing rock with 3 m dilation: a 522-cell patch from 1782 m at 635368, 3997205 to
  2098 m, whose low end is where a strip of rock touches a flat patch; (3) the same with 1 m dilation and slope
  over 55°: breaks into pieces; (4) the deepest point of each 10 m contour along bearing 35°: 635354-635358,
  3997194-3997208 at 1785-1805 m, 635366-635374, 3997164-3997178 from 1865 to 1975 m, jumping in between. The low
  ones are another re-entrant, not the corner: taking them put the hand-set point 39-46 m off and the start was
  first written up as unverifiable. Corrected in the photo pass below. Flat patches under 30° near the foot: 151 m²
  at 635373, 3997203 (1780-1789 m), centre 27 m and nearest cell 13 m from the hand-set point.
- **Jackrabbit Buttress.** Hand-set Smooth Operator 635936, 3997679 (1423 m, 2 m from steep rock). Boulder: 140 m²
  bump at 635989, 3997679 in the lidar, dark in the 2024 aerial; 53 m from the point against "about 60 m". A 43 m²
  bump 8 m left of the point.
- **Cloud Tower.** Ground at the foot of the north wall, by walking north from the wall every 10 m of easting:
  1477 m at 636120, 1508 at 636070, 1538 at 636020, 1549 at 636000, 1554 at 635990, 1555 at 635980, 1550 at 635970,
  1541 at 635950, 1530 at 635930. Col at 635985, 3997485. RRB's unedited point 635986, 3997498 (1553 m): 13 m.
- **Brownstone Wall, Rose Tower.** Recorded the points and the text; no feature found. Stopped there rather than
  guess. Rose Tower's only route-specific point (a route page's GPS) is across the gully.
- **Faces and builds.** Scratch configuration in the findings. First try for the Ginger Buttress north-east face
  (anchor 636080, 3997372, radius 45) was 235 m high; moved to 636084, 3997371 with radius 55 for 253 m. All seven
  built in 30 s (`build_walls.py`, 83 s of processor time): 23,068 points.
- **Sun numbers.** Scratch script on the built JSON: sun from pvlib at 5-minute steps for 2027-12-21, 03-20, 06-21,
  lit when above the interpolated skyline and facing the sun (as `litCells()`), mean hours per face, per 20 m strip
  up a route's length, and per the viewer's first-30 m box. Face means equal `build_stats.json` to 0.1 h. Also by
  thirds of height and with normals forced to 80° and vertical.
- **Edge check.** `python pipeline/fetch_dem.py 36.109937 -115.495683 1600 data/rw_local.tif …` in a second scratch
  workspace (15 s). Dead end: its origin fell on an odd metre, so the 2 m thinning picked other cells (9,061 points
  against 9,065); cropped one column and one row so both grids thin alike. Then identical points, skylines equal to
  0.0° from 90° to 210°, 0.4° at most to 270°, sun hours identical.
- **Figures.** Nine JPEGs in `docs/ideas/juniper-trial/` (3.1 MB), our renders of public-domain lidar and imagery.
  No photo is committed.
- **Checkpoint.** Committed the findings as they stood without photos (ded51e1), task left open.
- **Photo topos (07:33 on).** `data/photos/trip-reports/juniper/` appeared while the write-up was being finished
  (the sibling task's download; its note in the shared notes folder says where things are). Per this task's
  instructions they were then used. Looked at eight overlay photos, reduced copies only, nothing copied into the
  repo: The Original Route, Time's Up with The Nightcrawler, Armatron, Crimson Chrysalis, Olive Oil, Unimpeachable
  Groping, Ginger Cracks with Blade Runner. Method: a scratch renderer with a free camera (position, target, field
  of view), plain and draped with an aerial flight, points and a face's foot marked, and the ground position of
  any pixel kept in a side file.
  - *Ginger Buttress:* the Ginger Cracks line starts at the foot of the prow and runs up the prow on the sunlit
    side to the notch; Unimpeachable Groping is a third of the way from the water streak to the toe (northing
    about 3997283 against 3997299 hand-set). Ginger Cracks as a strip on the east face's right edge: 0.1 / 2.9 /
    7.4 h against 0.1 / 2.1 / 7.9 h on the north-east face.
  - *Rainbow Wall:* render from 635470, 3997420, 20 m above the ground, toward 635365, 3997185 at 1900 m, field 62°.
    Along the wall's foot the rock faces 349-6° from 635407 to 635377 east and 37-41° from 635373 to 635367: the
    corner's foot is at 635374, 3997183 (1810 m). At 1890 m the same change is at 635371, 3997174. The photo's line
    starts under that junction; the ledge is 20 m in front of it. Hand-set point: 24 m from the corner's foot, 27 m
    from the ledge's centre. Sun from the ledge 0.0 / 1.0 / 6.8 h.
  - *Cloud Tower:* render from 636010, 3997560 toward the tower: red cap in both render and photo; the rib under it
    at 635962-635966, 3997472-3997474 at 1646-1659 m. The col and the points were hidden behind the foreground in
    this view, so the foot was not seen directly.
  - *Brownstone Wall:* render from 635975, 3997455 at 1780 m (on Crimson Chrysalis, where the photos say they were
    taken) toward 635470, 3997790, field 34°: cleft, steep left side and summit match the Armatron photo. Pixels
    read: pillar left of the cleft 635422, 3997702; groove left of it 635425, 3997674; cleft 635424, 3997742. A
    13° telephoto render of the pillar was too soft to pick out the Hourglass (dead end). Armatron's start by
    scaling the photo between cleft and summit: 635663, 3997832, moving 10-15 m for 30 pixels either way; top
    635513, 3997889 at 1837 m. Model at the photos' stated time (Sept 1, 12:30 pm): 96 % of the face lit.
  - *Rose Tower:* first camera too close (foreground blocks); from 636215, 3997905 toward 636040, 3998055 the tower,
    the gully on its left and the dark wall beyond match the photo. Only the face's foot 40 and 60 m right of the
    pin is in view; the photo's start is lower and nearer the mouth than my frame showed. Left at ±30 m.
- **Follow-ups created:** [area-check-tool](area-check-tool.md), [face-outline-control](face-outline-control.md),
  [juniper-photo-verify](juniper-photo-verify.md) (rewritten after the photo pass: two starts, not four).

- **After finishing (same day): lines as well as starts.** The session that started this one passed on the user's
  wish to know whether the topos show each route's line well enough to trace later. Added a column to the results
  table from the eight overlays already looked at and the photo task's finished index
  (`git show amark/task-topo-photos-from-trip-reports-d029fb:pipeline/photos/trip-reports.json`, which lists per
  topo the routes drawn and whether each start is in frame; it agrees with what was seen here). Six of seven anchor
  routes have a traceable line; Smooth Operator has no topo; Unimpeachable Groping's is cropped at the top and
  marked approximate on the image. The photo folders are `data/photos/trip-reports/juniper/` and, for the four
  yearly pages, `pine-creek/` with links from `juniper/`.

Scope notes on the Done when boxes (all ticked; none removed):
- *Route start:* done for all six areas. Verified on four (Ginger Buttress on both faces, Jackrabbit Buttress,
  Cloud Tower, Rainbow Wall), not verified on two (Brownstone Wall, Rose Tower), with what is missing. Photo topos
  were matched by eye, none registered.
- *Wall:* each face drawn over an aerial flight and looked at. Compared with photos of the whole formation for
  Ginger Buttress, Rainbow Wall, Cloud Tower, the right half of Brownstone Wall and Rose Tower, through renders.
  Rainbow Wall was built as one face although it is an arc of two.
- *Sun numbers:* compared with RRB's notes for all six, RRB route text or a route page for Cloud Tower, Rainbow Wall
  and Brownstone Wall, and two time-stamped photos for Brownstone Wall. No guidebook was read.
- *Cost:* machine time and approximate counts; it says nothing about a person's time.

Not verified: listed in the findings under "Not verified, and limits".

**Review notes**
- What changed: `docs/ideas/juniper-trial.md` and its twelve figures, this file, three new task files,
  `tools/route_match/fetch_naip_flights.py`. Nothing in `web/`, `pipeline/` or generated data
  (`git diff main... --stat` shows it).
- How it was checked: every number in the findings comes from a command's output in this session; the figures were
  opened and looked at; `python3 scripts/tasks.py check` passes; the new tool was run once on a small box.
  CLAUDE.md "Validating changes" was not run: no calculation, wall or viewer file changed.
- What to look at first: the Rainbow Wall answer. It was reported one way (unverifiable, 30-45 m), then corrected
  with the photo and a render (verified at the ledge, hand-set point 27 m off). The second is better founded, but it
  is a by-eye match and it overrules a hand-set coordinate; `juniper-trial/rainbow-wall-from-cirque.jpg` shows it.
  Then: the results table and the "Recommendation"; `juniper-trial/ginger-buttress.jpg`; whether a by-eye photo
  match is enough for "verified" where the line starts at a lidar feature.
- For the merge, on main: the recommendations under "For other tasks" in the findings touch other task files, and
  this task's own Notes are out of date on one point (RRB's unedited points are not OpenBeta's). A line for
  `docs/README.md` or the initiative's work log is the merger's to add. [juniper-photo-verify](juniper-photo-verify.md)
  now depends on photo-registration.
- Left as new tasks: the three above. Not made into tasks: giving results back to RRB (the user's call), and a June
  observation on Crimson Chrysalis (belongs in [calibrate-with-climbers](calibrate-with-climbers.md)).
