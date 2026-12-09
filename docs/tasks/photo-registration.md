---
title: Register a photo of a wall to the lidar, so anything drawn on it lands on the rock
status: done
priority: 1
depends: []
area: routes
initiative: photo-topos
created: 2026-12-08
done: 2026-12-09
waiting:
user: hands-on
checked: 2026-12-09
---
# Register a photo of a wall to the lidar, so anything drawn on it lands on the rock

## Why
Route starts are placed today by scaling a photo's x against a lidar render with two shared features
(2026-12-07 log, "Place a route start from a photo topo"). That only gives distance along the wall, only for the start,
and only when the photo is taken nearly straight on. Wall outlines and topo lines both need the same thing: a point
drawn on a photo turned into a point on the rock. Solving the photo's camera does that for every pixel at once.

## Done when
- [x] A tool takes a photo and 6+ control points (photo pixel ↔ a point on the lidar, picked on the picking page),
      solves the camera (position, direction, roll, focal length, image centre, eye height) and saves it to
      `pipeline/photos/<photo-id>.json`. (`tools/route_match/pick.py`, not the `register.py` first named here. The
      lens-distortion term was dropped: two walls register to 3 m without it; see the 2026-12-09 review notes.)
- [x] It reports the error: pixels per control point, and metres on the rock for check points left out of the solve
      ("hold out" on the page; `holdout.py` leaves each pair out in turn).
- [x] Given a polyline on the photo, it returns the points on the rock as UTM x, y, elevation (`cast.py`). (Face `u`/`v`
      output was dropped: the wall build works out `u` from the world position, so nothing needs it.)
- [x] It writes a check image: the lidar's edges drawn over the photo, a blend and a checkerboard on the page.
- [x] Tried on photos of 2 walls with check points within ~5 m: Ginger Buttress (3.2 m leave-one-out) and Magic
      Mountain (3.1 m, worst 5.0 m). Community Pillar's start does NOT come out inside the old hand placement's ±15 m:
      it is 31 m from it, and the evidence says the old placement was wrong (2026-12-09 log). (Birdland was dropped
      from this box: it is on Brass Wall, a third wall, and belongs to `place-more-routes`.)

## Notes
- Solve with `scipy.optimize.least_squares` (6 pose + focal + k1); initial guess from the lidar: camera on the ground
  in front of the wall, looking at the control points' centroid. Phone and guidebook photos have unknown focal length.
- Good control points: summit notches, gully tops and bottoms, buttress edges against the sky, big boulders; spread
  them across the frame and in depth. Varnish streaks show on the draped render.
- Control points can be picked by hand, by Claude looking at both images, or in the trace tool
  ([photo-trace-tool](photo-trace-tool.md)); the JSON format is the contract.
- Photos themselves (guidebook scans, web photos) stay out of git and out of the deploy: `data/photos/`, gitignored.
  `pipeline/photos/<id>.json` keeps only the source (book/page or URL), licence note, control points and camera.

- Photos to register first (Juniper trial, [findings](../ideas/juniper-trial.md); index `pipeline/photos/trip-reports.json`, images in
  `data/photos/trip-reports/`, not in git): the whole right half of Brownstone Wall with skyline
  (`juniper/armatron-nightcrawler/003`), and the whole east side of Ginger Buttress (`pine-creek/red-rocks-2018/007`,
  `009`). Reading topos by eye left The Nightcrawler and Olive Oil at ±25–30 m:
  [juniper-photo-verify](juniper-photo-verify.md) waits on this task.

- 2026-12-08 (user): this is not a one-off. It is the first step of the detailed way of adding an area, which big
  trad walls get (decision in the [initiative](initiatives/photo-topos.md)). The open boxes here (a second wall,
  held-out points, Birdland and Community Pillar) are the proof that it repeats; steps go in
  [area-procedure](area-procedure.md).

## How to check
About 3 minutes. Branch `task-photo-registration`; the viewer on this branch is at http://localhost:8001.

1. [Magic Mountain North Face, Jun 21 at 11:30 am](http://localhost:8001/pine-creek/magic-mountain-north?date=2027-06-21&time=11:30):
   the wall is drawn from in front with three routes. About half is in sun: Honeycomb Chimney (1) mostly lit, Community
   Pillar (2) part lit, Chocolate Flakes (3) in its shaded gully, drawn as a soft band because it is a rough line.
   Does the coloured rock look like the tower the three routes are on, and do the lines sit where you would expect?
2. [The same wall at 5:00 pm](http://localhost:8001/pine-creek/magic-mountain-north?date=2027-06-21&time=17:00): most of
   the tower lit from the west, the gully right of Community Pillar still dark.
3. [Dec 21 at noon](http://localhost:8001/pine-creek/magic-mountain-north?date=2027-12-21&time=12:00): all shade, 0.1 h
   of sun in the day, as before.
4. [Pine Creek's map](http://localhost:8001/pine-creek?date=2027-06-21&time=11:30): Magic Mountain's outline is now the
   tower alone, and the other seven walls are as they were.
5. [The procedure](../adding-an-area.md): the detailed way as seven steps. Is this how you want the third wall done?

Evidence:
- Before, Jun 21 5 pm: ![before](checks/photo-registration/before-jun21-1700.jpg)
- After, same moment: ![after](checks/photo-registration/after-jun21-1700.jpg)
- After, on a phone (375 px wide, no sideways scrolling), Jun 21 11:30 am: ![phone](checks/photo-registration/after-phone-jun21-1130.jpg)
- After, Dec 21 noon: ![dec](checks/photo-registration/after-dec21-1200.jpg)

| | Before | After |
|---|---|---|
| Wall | unrolled silhouette, 3,712 points, faces 329° | the tower the routes are on, 1,614 points, faces 335° |
| Wall, Jun 21 | 7.0 h, 4.43 kWh/m² | 6.9 h, 4.39 kWh/m² |
| Wall, Dec 21 | 0.1 h, 0.58 kWh/m² | 0.1 h, 0.58 kWh/m² |
| Community Pillar, Jun 21 | first ~100 ft from a hand-placed start: 4.1 h, 3.6 kWh/m² | whole line (207 m to the crest of the pillar, 6 pitch marks): 7.9 h, 4.4 kWh/m² |
| Community Pillar, Dec 21 | 0.0 h, 0.6 kWh/m² | 0.0 h, 0.5 kWh/m² |
| Honeycomb Chimney, Jun 21 / Dec 21 | not on the site | 7.4 h, 4.3 kWh/m² / 0.0 h, 0.5 kWh/m² (lower 216 m) |
| Chocolate Flakes, Jun 21 / Dec 21 | not on the site | 4.2 h, 3.7 kWh/m² / 0.1 h, 0.6 kWh/m² (rough line) |

- Registration: 15 pairs, 2.9 m fit; leaving each pair out in turn, it lands 3.1 m off (root mean square), worst 5.0 m.
- Community Pillar's line is 207 m along the rock, from its foot to the crest of the pillar (1543 m), against 213 m of rope.
- Only this wall's files, `index.json`, Pine Creek's `overview.json` and `build_stats.json` changed. Dark Shadows still
  builds to 9.3 / 0.1 h; `tests/check_sun.py` 1.53 W/m²; no console errors.

Not checked:
- **The foot of the wall has no pairs.** The first pitch of each line is the least certain part; by the lidar edges
  drawn on the photo it is within roughly 3–5 m, not measured.
- **Community Pillar's start is 31 m east of the old hand placement, outside that placement's ±15 m.** I believe the
  new one: the cast line runs up a groove in the lidar for its whole length, the old point was matched by eye from a
  different topo (the method that failed three times on Ginger Buttress), and Chocolate Flakes lands in the gully to
  its right as its description says. Nobody has confirmed it on the ground.
- Chocolate Flakes is the photo's rappel line, straight between anchors; its marks are anchors, not belays.
- Saucerful of Secrets was left out: nothing places its start to 20 m (it starts up Cartwright Corner, in the same
  gully, which no photo here draws).
- Hours-of-sun and Sun-energy modes of the front view were not looked at for this wall.
- The steps in `docs/adding-an-area.md` have not been followed by a fresh session.

Accepted along the way (owner):
- 05:14 "by doing community pillar we get honeycomb and chocolate flakes almost for free. might as well get those annotated too"
- 05:22 "your line traces on the photo are spot on"
- 05:44 picked four pairs on the far cliffs; 05:53 six more; 05:58 five more on the ridge ("still struggling with main tower and foot").

## Work log
### 2026-12-08
- Started on main, uncommitted, from the one-area-well session. `tools/route_match/register.py` written: `solve` fits
  a ground-level camera (position, yaw, pitch, roll, field of view) to the photo's skyline, optionally with control
  points; `check` draws the photo beside the lidar render with both skylines; `line` picks the red route line off
  the photo and casts it onto the lidar.
- Result so far: not registered. Tried on Ginger Buttress photos `pine-creek/red-rocks-2018/009` and `007`.
  - Skyline alone is not enough. It fits to 0.9–1.9 % of image height and still gives a wrong camera: on 009 the
    route line landed 130–200 m from Ginger Cracks' and Blade Runner's hand-set points.
  - 007 with two control points (line's foot = Ginger Cracks' hand-set start, belay 5 = Blade Runner's hand-set
    start): both fit to 1 px, but The Life Aquatic's point, left out as a check, projects about 170 px from the
    foot of the water streak. With the streak's foot as a third control point the three cannot be fitted together
    (8, 62 and 241 px off on a 1796 px photo). Either the streak pixel was picked wrongly or the camera model (on the
    ground, eye height) is wrong for this photo.
  - All solves put the photographer north-north-east of the buttress (bearing about 25–30°), 300–400 m out.
- Next: control points picked properly (6+, on a draped render beside the photo, spread over the frame), which is
  what this task's Done when asks for; keep the skyline as a check, not as the fit.
- Later the same day: `007` (Ginger Buttress, whole formation) now has a camera that holds up by eye.
  - Method that worked: on a grid of ground positions, fit direction, roll and field of view to control points at
    each position, then rank positions by control error plus skyline error. `check` now drapes an aerial flight
    (`check <photo> <cam> <out> juniper_2024`) and saves the hit map, which is what made features recognisable.
  - Camera: 636270, 3997650 (ground 1365 m), 380 m from the buttress on a bearing of 29°, looking 206° and 35° up,
    27° vertical field of view. Four control points fit to 20 px on a 1796 px photo (about 4 m on the rock);
    skyline 3.3 % of image height. A search out to bearing 110° found nothing better.
  - Control points: Ginger Cracks' hand-set start at the line's foot, Blade Runner's hand-set start at belay 5, and
    the top and bottom of the water streak (positions read off a draped render). The earlier failure was my
    mistake: The Life Aquatic starts below the ledge system, not at the streak's foot on the slab.
  - Ginger Cracks' line cast from the photo: from 1572 m upward it lands on the buttress, tops out at 636058,
    3997283, 1798 m, and is a median 7.5 m (max 11.5 m) from the mock's edge-following line. Below 1572 m the photo's
    line falls on foreground rock in the lidar, so pitch 1 is not placed from this photo.
  - Not done: check points left out of the solve (none yet, so no measured error in metres); the grid search is a
    scratch script, not yet a mode of `register.py`; a lens-distortion term; photo `009`; Unimpeachable Groping.
  - Weak spots: two control points are the hand-set starts this was meant to verify, and the streak points were
    picked on a render from a nearby viewpoint. Treat the line as traced to roughly ±10 m, not verified.
- User looked at a shadow-free comparison of that camera: not aligned (upper wall and skyline clearly off). Correct.
- Refit letting the image centre move (the photo looks cropped from a page layout, so the lens axis is not the
  middle of the image) and scoring control points and skyline together over a fan of positions (scratch `fit2.py`).
  Best: camera 636280, 3997759 (bearing 24°, 480 m), yaw 203.2°, pitch 32.0°, roll 1.3°, vertical field of view
  24.3°, image centre shifted +0.041 (x) and +0.059 (y) of the image height. Skyline error 0.75 % of image height
  (was 3.3 %). Edge overlay: skyline, the pillar tops and the boulder pile at the base follow the photo.
  Control points: belay 5 and the streak's foot land on their marks; the streak's top is about 35 px off; Ginger
  Cracks' hand-set start projects about 80 px (roughly 15 m) left of the foot of the photo's line.
  The control-heavy alternative (bearing 32°) fits the four points to 13 px but misses the skyline by 4.5 %, so my
  hand-picked points and the skyline disagree and the skyline is the more trustworthy of the two.
- `register.py` does not have the image-centre terms yet (`check` and `line` assume a centred lens); the overlay was
  drawn by scratch `overlay.py`. Both need folding into the tool before this is repeatable.
- User: skyline close, other formations still pretty off. Picking control points by eye from small renders was the
  weak link (three wrong or loose picks in one day), so the picking page was built: `tools/route_match/pick.py`
  (`python tools/route_match/pick.py <photo> <id> [port] --cam …`, or the `pick` entry in `.claude/launch.json`).
  Photo and lidar side by side, click matching features, Solve: fits position, direction, roll, field of view,
  image centre (6+ pairs) and eye height (8+ pairs) from 40 starts, shows the error per pair in pixels and metres,
  redraws the lidar from the new camera and can draw the lidar's edges on the photo. Saves pairs and camera to
  `pipeline/photos/<id>.json`.
- Tested: 8 synthetic pairs made from a known camera solve back to it at 0.01 px. A first version read each
  point's height from the grid cell and was 11.6 px off on the same test: on steep rock the cell's height is
  metres from the point the ray hit, so the page now stores the hit point itself.
- Not done: real pairs for `007` (the user's to click), check points held out of the solve, lens distortion,
  tracing lines on the page, and moving `register.py`'s `check`/`line` onto this camera model.
- The user picked 6 pairs on the page for `007` and solved: camera 636284, 3997751 (475 m from the buttress, bearing
  25°), yaw 203.2°, pitch 31.7°, roll 1.3°, field of view 24.8°, image centre +0.04, +0.07. Pairs fit to 15 px
  (2.7 m on the rock) root mean square, worst 24 px (4.0 m). Saved in `pipeline/photos/ginger-buttress-007.json`.
  It is within 8 m and 0.5° of the skyline-based guess, so that guess was right and the edge overlay was misleading.
- Checks not used in the solve: Blade Runner's hand-set start is 3.1 m from the cast line (at belay 5); Ginger
  Cracks' hand-set start is 8.1 m from it, and the foot of the photo's line lands at 636099, 3997370, 1529 m.
  The cast line from its foot to belay 5 is 212 m along the rock, against 203 m of rope for pitches 1–5.
- Lines cast and saved in `pipeline/photos/ginger-buttress-007-lines.json`: Ginger Cracks (157 points, 261 m, to
  1751 m by the left-hand finish) and Blade Runner (38 points, 74 m, 1715–1786 m). Not for display until
  [topo-photo-permission](topo-photo-permission.md) is answered.
- Fixed in `pick.py`: rays now ignore the first 25 m (the ground at the photographer's feet was caught by the
  lower half of the view, which blanked the bottom of the lidar picture and drew long straight false edges).
- Still scratch: the line casting (`cast.py`), and splitting the line's branches by hand at belay 5.
- User: overlay close, but the skyline is now worse than with the skyline-based camera. Measured on 57 skyline
  columns of the 1796 px photo: the user's pairs-only solve has pairs 15.0 px / skyline 24.4 px; the skyline-based
  guess has pairs 37.2 px / skyline 9.2 px. `pick.py` now fits both together when the photo has blue sky
  (`--no-skyline` turns it off) and shows the skyline error. Joint solve on the same six pairs: pairs 14.2 px
  (2.5 m), skyline 22.1 px, so the six pairs and the skyline still disagree by about 4–5 m at the skyline's distance.
- Reading: six pairs give 12 equations for 8 unknowns, which is thin, and there is no lens-distortion term. More
  pairs (10–12, some on skyline notches and in the bottom corners) is the next thing to try before adding distortion.
  The user's saved solve was left as it is; the joint result is not saved.
- The user added four pairs (ten in all) and solved on the page: pairs 17.9 px (3.5 m), skyline 16.4 px. A grid of
  positions around that camera (direction, zoom and centre re-fitted at each) showed the position is well fixed
  (60 m either way triples the cost) but the page's solver had stopped short: at the same spot 14.0 px / 8.6 px was
  reachable. `pick.py`'s solver now polishes its best start twice (direction, zoom and centre first, then all).
- Re-solved the same ten pairs with it and saved over the user's solve: camera 636291, 3997751, eye 0.5 m above the
  ground, yaw 206.0°, pitch 32.9°, roll 0.4°, field of view 24.7°, image centre +0.10, +0.02.
  **Pairs 16.0 px (3.0 m) root mean square, worst 23.7 px (4.5 m); skyline 8.0 px mean over 57 columns.**
- Checks not used in the solve: Blade Runner's hand-set start 2.0 m from the cast line; Ginger Cracks' hand-set
  start 8.2 m; cast line foot to belay 5 is 199 m along the rock against 203 m of rope for pitches 1–5.
- Lines re-cast and saved (`ginger-buttress-007-lines.json`): Ginger Cracks 149 points, 259 m, foot at 636098,
  3997363, 1541 m, top at 1761 m; Blade Runner 38 points, 75 m, 1716–1787 m.
- User (after seeing photo, lidar, blend and checkerboard from the solved camera): "really pretty good", go with
  this registration for now; the comparison tools can use improvement. Added to the page: "Photo shows" (photo only,
  blended with the lidar, checkerboard of the two, lidar only), drawn from the lidar at the photo's own framing.
- Known flaw of this solve: the eye is 0.5 m above the ground and the lidar's foreground slope hides the boulder
  pile at the lower left, which the photo shows. The foot of pitch 1 is the least certain part of the line.

### Where this stands, for whoever picks it up
- Everything is on main and uncommitted (the user has not asked for a commit). No branch `task/photo-registration`
  exists; make one before more work, or ask the user.
- Done against this task's boxes: a tool takes a photo and 6+ control points and solves the camera (`pick.py`, not
  the `register.py` the first box names); it reports pixel error per point and metres on the rock; a polyline on the
  photo becomes points on the rock (scratch `tools/route_match/scratch/cast.py`); a check picture exists (edges,
  blend, checkerboard). Not done: check points held out of the solve; a lens-distortion term; a second wall;
  Birdland and Community Pillar; face `u`/`v` output.
- Files: `tools/route_match/pick.py` (the page and the solver; camera model in its docstring),
  `tools/route_match/register.py` (the earlier skyline-only solver: superseded, its `check` and `line` modes assume
  a centred lens and should not be trusted), `tools/route_match/scratch/` (casting and position grid),
  `pipeline/photos/ginger-buttress-007.json` (camera, error, the user's ten pairs),
  `pipeline/photos/ginger-buttress-007-lines.json` (Ginger Cracks and Blade Runner on the rock),
  `.claude/launch.json` entry `pick` (starts the page for this photo on port 8011).
- To reopen the page: start `pick` from the launch config, or
  `.venv/bin/python tools/route_match/pick.py data/photos/trip-reports/pine-creek/red-rocks-2018/007_route-overlay-blade-runner.jpg ginger-buttress-007`.
  A saved `<id>.json` supplies the camera; a new photo needs `--cam x,y,yaw,pitch,roll,vfov`. For a first guess,
  `register.py solve` (skyline) got within 8 m and 0.5° on this photo once the image centre was allowed to move, but
  it gave wrong cameras for the close-up photo `009`: treat its answer as a guess to start the page from.
- Next photos for Ginger Buttress: `juniper/red-rocks-2024/005` (Unimpeachable Groping; almost no sky, so pairs
  only) and `pine-creek/red-rocks-2018/009` (Ginger Cracks close-up). The user clicks the pairs; picking them by eye
  from renders failed three times.
- Lessons: a skyline alone fits a wrong camera; cropped photos need the image-centre terms; read a control point's
  height from the ray's hit point, not the grid cell; ignore the first 25 m in front of the camera; six pairs is too
  few (ten plus the skyline worked); check the solver by moving the position on a grid.
- Second photo, `juniper/red-rocks-2024/005` (Unimpeachable Groping; id `ginger-buttress-ug-005`, launch entry
  `pick-ug`, port 8012). No sky in it, so no skyline fit. My first guesses (1.4–1.5 km east to north-east) left the
  lidar view too unlike the photo for the user to match features: three pairs after several tries. Added to the page:
  buttons to turn, tilt, zoom, move and swing the lidar camera round the wall; solving from two pairs up (2 = aim and
  zoom, 3 = + roll, 4 = + position, 6 = + image centre, 8 = + eye height); plain shading outside the aerial image.
- With the user's three pairs, a grid of positions (aim, roll and zoom fitted at each) put the camera about 900 m out
  on a bearing of 40° (6 px), not 60–75°. Camera set there (636668, 3997989, yaw 222.8°, pitch 21.4°, field of
  view 17.3°); the blended view now looks like the photo. Waiting for the user's remaining pairs. Not committed:
  `pipeline/photos/ginger-buttress-ug-005.json` (in progress).
- The user picked seven pairs on `ginger-buttress-ug-005` and solved (free: position, aim, roll, zoom, image centre):
  camera 636683, 3998076 (964 m from the buttress, bearing 38°), yaw 220.4°, pitch 10.1°, roll -1.8°, field of view
  16.8°, image centre +0.04, +0.60. Pairs 8.4 px (1.7 m) root mean square.
  **Leave-one-out** (solve without each pair, see where it lands): 0.7–5.1 m, 3.2 m root mean square. That is the
  first held-out error for any photo here.
- Caution: the vertical image-centre shift is at its limit (0.6 of the image height) with a pitch of 10°. Pitch and
  that shift trade off for a long lens, so the picture fits, but the number says the solve wants more freedom or
  more pairs; widen the limit or add pairs before relying on this camera far from the pairs.
- Check not used in the solve: Unimpeachable Groping's hand-set start is 4.1 m from the cast line (8.1 m from its
  foot, which lands at 636114, 3997307, 1582 m). Cast line 129 points, 192 m, to 1757 m, against 223 m of rope: the
  top of the photo's line is short of the route's top, and the photo itself calls its line approximate.
  Saved in `pipeline/photos/ginger-buttress-ug-005-lines.json`.
- Mock with both traced lines: `docs/ideas/ginger-buttress-mock/slices-traced-gc-ug-mar20-0930.jpg`
  (`TRACED='{"route name": "file.json"}'` on `mock.py`).
- Followed up the caution: the same seven pairs re-solved with the image-centre limit widened (shift 0.76, pitch
  7.5°, 7.6 px / 1.55 m). The two cameras put the same photo pixel within 1.0 m on the rock at the median and 2.4 m
  at the 90th percentile over a grid of the frame (larger only at silhouette edges, where a ray slips to the rock
  behind). So the limit did not matter here and more pairs are not needed. Limit widened to 1.2 in `pick.py`; the
  saved camera was left as the user solved it.
- Face outlines (user: move on to them). The page has a second mode, "draw a face outline": click round a face on a
  registered photo, name it, Close outline. The lidar cells seen inside the polygon (closed up in plan) are tinted in
  the lidar views, listed with area in plan, elevation range, facing direction and share steeper than 50°, and saved
  as UTM cell centres to `pipeline/photos/<id>-faces.json`; the polygon in photo pixels goes in `<id>.json`
  (`outlines`). Tested with a rough polygon on the pale slab of `ginger-buttress-ug-005`: 1,773 m² in plan,
  1563–1801 m, facing 77°, 96 % steeper than 50°; then removed. This is the photo half of
  [wall-outline-from-photos](wall-outline-from-photos.md) / [face-outline-control](face-outline-control.md);
  `build_walls.py` does not read these files yet.
- While testing, a broken edit (the lock's definition swallowed into a comment) made the page fail to load; fixed.
  The user's own later clicks on the second photo ("messed it up") were discarded by restoring the committed file.
- Merged to main with [wall-front-view](wall-front-view.md) on 2026-12-08 while still open: the tool works and two
  photos are registered, but this task's own boxes are not all met (see "Where this stands"). Left as todo.

### 2026-12-09
Second wall: Community Pillar on Magic Mountain's north face, the detailed way, with the owner (branch `task-photo-registration`). Times are the clock's.
- Plan: one topo (`community-pillar/003`), registered on the picking page with held-out check points; cast the line with
  pitch marks; the face from its routes with a front view; numbers before and after; the steps written into
  `docs/adding-an-area.md` as they happen.
- **Step 1, photos (05:09–05:11, owner: nothing).** `pine-creek/community-pillar/003` only: the whole north face nearly
  straight on from the slope in front, foot to summit skyline, Community Pillar drawn with six numbered belays and an
  arrow at its start (2560 × 1890). `007` is the clean photo from the same side, closer and looking up more steeply; kept
  as the spare. No second topo of the route exists in the index.
- **Step 2, set-up (05:11–05:16, owner: nothing).** Stumbles, all in the tools:
  - `pick.py` no longer started: since the data model, `build_walls.py` loads no terrain on import. It now calls
    `use_terrain` (`--terrain`, default `pine-creek`).
  - It only knew the Juniper aerial images. It now takes the smallest image in `data/naip/` that covers the rock in
    front of the camera (`--aerial` to name one); `magic-mountain-north` was already on disk.
  - No way to hold a pair out: each pair now has a "hold out" tick; held-out pairs are left out of the solve and their
    error is shown apart (`held_px`, `held_m` in the saved `error`).
  - Lines were picked by colour in a scratch script: the page has a third mode, "trace a route line" (clicks saved as
    `traces` in `<id>.json`).
  - First camera guess: new `tools/route_match/guess.py` (skyline fit over a fan of positions, 37 s). Its best was 73 px
    off on the skyline (labels and far cliffs spoil this photo's skyline) but showed the right side of the wall; three
    hand-made candidates nearer in were wrong, and 350 m out on a bearing of about 355° looked like the photo.
    Start: `--cam 635840,3998800,175,19,0,31`, launch entry `pick-mm`, port 8013.
- Owner (05:14, while the page was being set up): Community Pillar gives Honeycomb Chimney and Chocolate Flakes almost
  for free; annotate those too. Both are on photo 003: Honeycomb Chimney as a drawn line with belays (traced), Chocolate
  Flakes as its rappel line with anchors (the database says the descent rappels the route; goes in as a rough line).
- Coordinator (05:15, the owner's words): "the goal will be to streamline the process by what we learn via this 2nd
  one." Each step below says what was slow, what needed the owner and whether it had to, and what a tool could do; small
  clear fixes are made as they come up.
- **While the owner picks (05:15–05:18, owner: nothing).**
  - The route database has almost no pitch lengths for this wall (Community Pillar: none of 8), so "pitch marks from the
    pitch lengths" cannot be done as on Ginger Buttress. The photo marks its belays, so pitch lengths are measured along
    the cast line between the belays instead. Better anyway: the marks sit where the photo's author put them.
  - New `tools/route_match/autotrace.py`: proposes each route's trace and belays from the colours drawn on the topo
    (shortest way through the paint, lowest to highest point; cyan dots on it are belays). On 003: Honeycomb Chimney
    whole (7 belays), Community Pillar to belay 5 (it does not bridge the dotted top; five clicks added by hand, and it
    took the right-hand wide crack where the line forks), Chocolate Flakes failed (green text) and was set by hand from
    the rappel anchors. The owner sees them on the page in cyan and can redo any in "trace a route line".
  - New `tools/route_match/cast.py` (replaces scratch `cast.py`): traces onto the rock, slipped rays dropped, pitch lengths
    from belays, `--check name=x,y` distances. New `tools/route_match/holdout.py`: leave-one-out for a saved camera.
  - Stumble: autotrace wrote `<id>.json` while the page was running, which would have been overwritten by the page's
    next save. Restarted the page (no pairs yet). To fix properly: the page should re-read the file, or take traces by POST.
- **Before** (main's data, `checks/photo-registration/before-jun21-1700.jpg`): 3,712 points, faces 329°, an unrolled
  silhouette 242 × 280 m. Jun 21: 7.0 h, 4.43 kWh/m²; Dec 21: 0.1 h, 0.58 kWh/m². Community Pillar, first ~100 ft from a
  start placed by hand at `u` = −20 (about 635885, 3998463): Jun 21 4.1 h and 3.6 kWh/m²; Dec 21 0.0 h and 0.6 kWh/m².
- **Owner (05:22): the traces are spot on; the lidar camera is too far off to start from.** Asked for a way to estimate
  it better, "maybe by trying to align peaks or features". 05:23–05:46 went on that, and it is not solved:
  - Found: `pick.py` read this photo's skyline wrongly (a pale sky failed its blue test, so it latched onto labels). The
    first guess and any joint solve were being fitted to rubbish. Rewritten (`sky_mask`: smooth, bluer than red, joined
    to the top edge, labels filled; columns ending on a white legend box or at the very top dropped). The ridge with
    its towers and notches is now read correctly on 85 of 160 columns.
  - Found: the photo carries lens data (Sony RX100, 47 mm equivalent, so at most 28.6° high; a crop shows less). Its GPS
    tag is 9 km from the wall: unusable. `guess.py` holds the zoom to the lens when there is one (`--no-exif` frees it).
  - `guess.py` rewritten: lidar skyline as a 0.1° panorama from ~440 ground positions, aim/tilt/roll/zoom fitted to the
    photo's skyline at each, then a 12 m grid round the best five. About 1–3 minutes. **It does not find the camera on
    this photo:** the best fits stay 20–25 px off and look-alike positions from 100 m to 1,100 m score the same, with
    the zoom free or held. A one-dimensional ridge line does not pin six numbers; same lesson as Ginger Buttress.
  - Tried matching named towers by eye (tower tops from the lidar, the Triangle's apex, the old hand-placed start):
    no assignment solved better than 60–80 px, so at least one of my identifications is wrong. Picking by eye from
    renders failed again, as the Ginger Buttress log warned.
  - What did help: a plain-shaded lidar view (no aerial colour) from 450 m north reads far better than the draped one,
    whose aerial image smears into streaks on steep rock. By proportions the photo is from roughly north, 400–500 m
    out, zoom near the lens's 28°, which is about where the first start was. So the start may have been near enough
    and the picture unreadable. The page now opens plain-shaded and wider (camera 635850, 3998850, looking 175°).
  - Not solved, to list for the tools: a first guess that can be trusted. Ideas, cheapest first: the owner clicks two
    obvious features (apex, summit) and the page solves aim and zoom (exists); a known standpoint (a GPS tag that is
    right, or the owner pointing at a map); matching the photo against lidar views by image features.
- **Owner (05:44): four pairs, all on the far cliffs behind the wall** ("clustered so not sure how helpful"). They were
  what unlocked it (05:45–05:52):
  - The page's own solve on them was poor (121 px): four clustered pairs cannot fix a position.
  - New `tools/route_match/posgrid.py`: at each ground position on a grid, fit aim, tilt, roll and zoom to the pairs,
    then score the skyline. Far pairs fix aim and zoom whatever the position; the near wall's ridge then moves against
    them as the position changes, and that parallax picks the position out. 25 s for 1,200 positions.
  - With roll held within 6° nothing fitted (best 42–47 px, roll at its limit). With roll free to 15°: one clear answer,
    camera 635911, 3998750 (about 300 m north of the wall's foot), looking 184°, 26° up, **roll −9°**, 25.9° high (the
    lens says at most 28.6°, so a modest crop). Pairs 11–16 px, skyline median 24 px, and the lidar's edges drawn on the
    photo follow the tower's sides, the Triangle's edges and the foot of the wall.
  - Why the earlier search failed: `guess.py` held roll within 3°. A hand-held photo of a wall can be 9° off level.
    Roll limit in `guess.py` to be widened; not rerun.
  - Lesson for the procedure: the owner's first pairs do not need to be spread out. Two to four on anything they
    recognise (far skyline included), then `posgrid.py`, gives a start good enough to pick the rest.
- **Owner (05:53): six more pairs "I was confident in... still not across cliff".** Ten in all: four on the far cliffs,
  four on the Magic Triangle, one far, one on the pillar right of Community Pillar. None left of photo x = 1244 (of
  2560), where both traced routes are, and none at the foot of the wall.
  - The page's solve on them: 12.7 px, 1.9 m; camera within 3 m of the posgrid answer; roll −8.1°. Leave-one-out
    (`holdout.py`): 2.2 m root mean square, worst 2.8 m. That measures the right half only.
  - The left half is extrapolated. Lidar edges drawn on the photo there look right to perhaps 20–30 px (3–5 m): the
    recess left of the tower, the ledge at Honeycomb Chimney's start and the blocks at Community Pillar's start all sit
    close. The skyline does not confirm it (30 px median, with errors of both signs; labels sit on the ridge there).
  - Found: the skyline never pulled on `pick.py`'s solver. It is read to about 2 px and the solver's derivative step was
    far smaller, so its gradient was zero; it only ever chose between starts. Step sizes set (`DSTEP`).
  - Asked the owner for four or five pairs on the left half and at the foot, now that the views are lined up.
- **Owner (05:58): five more pairs, on the ridge left of and on the main tower; "still struggling with main tower and
  foot".** Fifteen in all. Page solve: 20.6 px, 2.9 m; camera 635908.5, 3998751.3, eye 1.4 m, looking 184.3°, 26.4° up,
  roll −8.8°, 25.9° high, image centre +0.02, −0.01. The five new pairs fit to 28–35 px (3.5–4.7 m), the others to
  8–19 px: the two halves of the frame pull slightly against each other, which a lens or warp term might take up.
  **Leave-one-out: 3.1 m root mean square, median 2.3 m, worst 5.0 m** (the summit of the main tower).
  Lidar edges over the whole photo sit on the tower's sides, the Triangle, the ledges at the foot and the small tower
  at the right. No pairs at the foot of the wall. Went on with it: the aim was about 5 m.
- **Step 3, cast (05:58–06:00, owner: nothing).** `cast.py`, no rays missed or slipped:
  - Community Pillar: 99 points, 182 m, foot 635914, 3998451, 1365 m; top 1523 m; pitches 16, 40, 25, 36, 27, 37 m.
  - Honeycomb Chimney: the photo's line steps 58 m onto the summit behind at 1520 m (its pitch 7 is "out of view");
    `cast.py` now ends a line at a step over 30 m. Kept: 96 points, 216 m, foot 635949, 3998470, 1375 m; pitches 17, 61,
    36, 68, 24, 8 m.
  - Chocolate Flakes (rappel line): 94 points, 200 m, foot 635899, 3998445, 1362 m, top 1522 m.
  - Check against what we had: the hand-placed Community Pillar start (about 635885, 3998463) is **31 m from the cast
    foot**, outside its ±15 m. Not a pass. See "Not checked" in How to check for why the new one is believed.
  - Length: 182 m to belay 6 plus the photo's 49 m of fourth class = 231 m, against 213 m of rope.
- **Step 4 and 5, face and front view (06:00–06:02, owner: to look).** `pipeline/canyons/pine-creek.json`: the area is
  `"made": "detailed"`, three routes with lines, one face `from_routes`. Stumble: with the default view (650 m out along
  the face's direction) the picture was a flat grey: the camera was behind the hill across the wash. Put where the
  photo was taken from (`bearing` 358, `dist` 330): picture 584 × 600, the tower with its three lines. Phone (375 px):
  no sideways scrolling, figure 338 × 347.
- **Step 6, numbers:** in How to check. `build_overview.py pine-creek` rerun. Generated data is committed
  (`web/walls/pine-creek/magic-mountain-north*.json`, `index.json`, `overview.json`, `data/build_stats.json`): a merge
  can rebuild instead of hand-merging.
- `docs/adding-an-area.md` written (opening, the detailed way, upgrading a rough draft); README and CLAUDE.md point to
  it and CLAUDE.md's validation list has this wall's numbers. `web/how-it-works.html` not changed: no calculation,
  parameter, data source or check changed, and the page must not say how a line was placed.
- `guess.py`'s roll limit widened from 3° to 12° (not rerun).

**Review notes (2026-12-09).**
What changed: Magic Mountain's north face is now the tower its routes are on, drawn from in front, with Community
Pillar and Honeycomb Chimney traced from a registered photo and Chocolate Flakes as a rough line. Tools: `pick.py`
(works again after the data model; held-out pairs; line tracing; skyline read as a region, and now actually used by
the solver; plain shading), new `autotrace.py`, `cast.py`, `holdout.py`, `posgrid.py`, `guess.py`. Procedure:
`docs/adding-an-area.md`. How it was checked: leave-one-out, lidar edges over the photo, route length, the page at
three moments and phone width, other walls' files unchanged. Look at: `posgrid.py` (the step that made this wall
possible), `sky_mask` in `pick.py`, the `src` notes in `pine-creek.json`.
Left as new work: the quick way's steps in `adding-an-area.md` (task `area-procedure`); Saucerful of Secrets.

Time: 05:09 to 06:02, 53 minutes, against hours for Ginger Buttress. The owner clicked 15 pairs in three rounds
(roughly 10 minutes) and judged the traces. 23 of the 53 minutes went on finding the photographer's standpoint.

What was slow, and whether the owner had to be in it:
- Standpoint (25 min). The owner could not start from my first view; skyline-only fitting and my own peak matching
  both failed; four of the owner's pairs plus a position grid solved it in under a minute. The owner had to click
  those four; nothing else in that half hour needed them.
- Pairs in three rounds (11 min). Each round went through me (read the file, run a tool, report). The owner had to
  click; they did not have to wait for me between rounds.
- By hand that a tool could do: finishing a trace across a dotted stretch; restarting the page after every tool run;
  moving the front view's camera; reading leave-one-out off the terminal.

Changes, ranked by minutes saved per wall (estimates from this wall's clock):
1. **"Find standpoint" on the picking page** (about 20 min here, 5 on a wall where the procedure is followed): after
   2–4 pairs, run the position grid with roll free from the page and show its picture; no stop, run, restart.
2. **Coverage and held-out error on the page** (about 8 min): shade the parts of the photo with no pair within a
   quarter of its width, and show leave-one-out beside the fit, so the owner does the rounds without me in between.
3. **Tools talk to the running page** (about 4 min, and removes a way to lose pairs): traces and cameras sent to the
   page, or the page re-reads its file; today every tool run needs the page stopped.
4. **Autotrace bridges dotted stretches and offers both branches of a fork** (about 3 min a wall, more with many routes).
5. **Front view starts from the photo's camera and warns when its picture is mostly one tone** (about 2 min).
6. **A lens or warp term in the solver** (no minutes; accuracy): the left and right halves of this photo disagree by
   about 3 m.
7. **Foot-of-wall helper** (no minutes; accuracy on pitch 1): draw the lidar's wall-foot line on the photo so the
   owner can place two pairs on it.
8. **A first view from image matching** (saves the owner's first four clicks, about 2 min; a large build): not worth
   it while four clicks and a grid do the job.
Before the third wall I would make 1, 2 and 3.

**What this changes**
- Did the detailed way repeat on a second wall? Yes: 3.1 m held-out on Magic Mountain against 3.2 m on Ginger
  Buttress, in 53 minutes instead of hours, three routes from one photo.
- Makes unnecessary: `photo-registration` itself; the skyline-only first guess as a step; published pitch lengths as
  the source of pitch marks. `area-procedure` shrinks to the quick way's steps and a fresh session's trial.
- Worth doing next: the three page changes above, then the third wall by the written steps. Cost per wall from here:
  about half an hour and ten minutes of the owner's clicking for each photo, where a topo with the start in frame exists.

- **Owner (06:08), on the staged check: "the topo line doesn't go to the top for community, which is a bit unexpected."**
  Right, and my omission: the photo continues above belay 6 as dots (its "4th, 160'" finish) to the crest of the pillar,
  and I had ended the hand-added part of the trace at the belay. Five points added along the dots to the crest; recast:
  Community Pillar 108 points, **207 m along the rock** (rope 213 m), top 635916, 3998387, 1543 m; pitches 16, 40, 25, 36,
  27, 42, 20. Rebuilt the wall and the map: 1,614 points, faces 335°, Jun 21 6.9 h and 4.39 kWh/m², Dec 21 0.1 h and
  0.58; Community Pillar's whole line Jun 21 7.9 h and 4.4 kWh/m² (was 7.0 h and 4.1 for the line cut at belay 6: the
  top of the pillar is the sunniest part). The other two routes unchanged. Numbers in How to check, the after picture
  and CLAUDE.md updated. The length check now passes on its own, without adding the photo's 160 ft.
  For the tools: autotrace should bridge dotted stretches (change 4 in the list), and cast.py's length against the
  rope length would have flagged this before the owner did, had I compared 182 with 213 instead of explaining it away.
- **Approved by the owner on the review page, 06:12, at b39d0da**, with the note: "pretty good! hopefully we ended up with
  a good procedure we can further refine as we go with each wall." Read as a comment, not a condition: merged and deployed.
