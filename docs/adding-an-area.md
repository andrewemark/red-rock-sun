# Adding an area

Two ways, decided by the owner on 2026-12-08 ([initiative](tasks/initiatives/photo-topos.md)):

- **Detailed**, for big, popular multi-pitch trad walls and anything on the confirmed shortlist
  ([ideas/redrockbeta.md](ideas/redrockbeta.md)): a photo registered to the lidar, route lines traced from it with
  pitch marks, the face made from those lines, a front view, the owner's check. Published without a label.
  Done on Ginger Buttress (Juniper, 2026-12-08, hours), Magic Mountain's north face (Pine Creek, 2026-12-09, 53 minutes) and
  Brownstone Wall (Juniper, 2026-12-09, 41 minutes to a built page, three routes from two photos, 6 of the owner's pairs).
  Birdland on Brass Wall (Pine Creek, 2026-12-10, 26 minutes to a built page, one route, no pairs at all).
  Inti Watana on Mt. Wilson's Aeolian Wall (2026-12-10, on a new terrain square, 26 minutes for the terrain and the view check and
  10 more to a built page, one route, no pairs, a photo taken 2 km away).
  Crimson Chrysalis on Cloud Tower (Juniper, 2026-12-11, 56 minutes, one route, no pairs, a cropped photo taken from rock).
  Bird Hunter Buttress on the Rainbow Wall (Juniper, 2026-12-11, 37 minutes to a first line and three rounds with the owner on it;
  one route, no pairs, belays from a second topo; The Original Route's topo from below would not register).
  Tried and stopped on Dark Shadows Wall (2026-12-09): its topos look up from the creek bed and cannot be registered.
  Frigid Air Buttress (Icebox Canyon, 2026-12-16, on a new terrain square, about 10 minutes to a built page, one route, no pairs).
  La Cierta Edad (same canyon and day, about 50 minutes by the clock with the owner's clicking, one route, three of the owner's four pairs, a photo looking up 45 degrees).
- **Quick**, for sport crags, single-pitch areas and "I need an answer today": starts by eye, fall lines, published as a
  rough draft. Done on Funk Rock (Calico Basin, 2026-12-08, about eleven minutes), Running Man Wall (Calico Hills,
  2026-12-09, 15 routes) and the Great Red Book area (Calico Hills, 2026-12-09, 19 routes, about 4 minutes to a built page) and Cactus Massacre (Calico Hills, 2026-12-13, 19 routes, 5 minutes to a built page). Steps: [The quick way](#the-quick-way) below.
- Unsure which a wall is: ask the owner. Do not give a big trad wall the quick treatment because it is faster.

A wall's area in `pipeline/canyons/<canyon>.json` says how it was made: `"made": "detailed"`, or `"rough": true` for the quick way.

## The quick way

For a sport crag or a single-pitch area: route starts placed by eye to about 20 m along the wall, fall lines for the
route lines, the face made from its routes, published as a rough draft, which the site labels. The page shows each route
as its start only, with no line and no numbers of its own (owner, 2026-12-10: lines nobody has cross-checked are not
shown); the fall lines only make the face, so they need to climb the right rock to its top, nothing more. An area whose
lines the owner judges good enough gets `"show_lines": true` (Funk Rock: straight up a slab); a route traced beside a
corner (below, "What goes wrong") keeps its line and numbers. **Claude** does all of
it; **the owner** answers at most two questions (where the area sits on the site, if it is the first in its group; and
"is the orange rock the crag?") and approves. No photo is registered and nothing is downloaded: photos and topos on other
sites are looked at in the browser, not saved. Commands run from the repo root with `.venv/bin/python`; in a worktree,
link `data/*.tif`, `data/naip`, `data/rrb` and `.venv` first.

| Step | Who | Running Man Wall (24 routes, 15 placed) | Funk Rock (9 routes) |
|---|---|---|---|
| 1 Routes, the map point, terrain | Claude | 1.5 min | 1 min (plus 18 s to fetch a new square) |
| 2 Find the crag from the point | Claude | 5 min for 2 and 3 together, with the pictures made by hand | 1 min |
| 3 Place the starts | Claude | and the tool below written on the way | 1 min |
| 4 Canyon file, build, map | Claude, owner if a new group | 1 min, with one build fault fixed (see "What goes wrong") | 1 min |
| 5 Look at the selected rock | Claude, then the owner | 2 min, with the front view's framing fixed | 1 min |
| 6 Checks, staged check | Claude, owner approves | see [tasks/running-man-wall.md](tasks/running-man-wall.md) | about 5 min |

Times are by the machine's clock. Running Man Wall was built and on its page 9 minutes after the start. With
`tools/quick_area.py` (written during it) steps 1 to 5 should take 5 to 10 minutes for a crag whose routes have
descriptions; the checks and the write-up in step 6 take about as long again.

### 1. The area's routes, its map point and the terrain (1 minute)
`tools/quick_area.py routes <area>` (the last word of its Red Rock Beta path, or the whole path) prints the routes left
to right with grade, type, length, stars and where the text says each starts; the one map point; and how far that point
is from the edge of each terrain square.
- **Terrain.** The point should be well inside a square: the build needs 1 m terrain for the wall itself and uses the
  coarser far grid beyond the edge, so 200 m of room is enough for the sun answer. If it is outside every square, fetch
  a new one (README "Quick start", 20 s) and name it in `pipeline/region.json`: ask the owner first if that means a
  new group on the site.
- **Which canyon.** A canyon is a group with its own map; canyons can share a terrain square. Use the name climbers
  use for the place (Running Man Wall went into a new "Calico Hills" on Calico Basin's square). A new group is the
  owner's call: ask once, with your pick.
- **The map point is usually all there is.** Every route of Running Man Wall carried the same approximate point; Funk
  Rock had no point in the database at all, and one came from the area's page on another site.
- **Look for routes with their own points first.** `routes` says how many distinct points the routes carry. In the
  Great Red Book area 9 of 36 routes had a point not marked approximate, and they lay in a line along the foot of
  the slab: that fixed the crag and the wall's direction at once, and the rest were placed between them. Use such a
  point as the route's start as it is, and one of them as the origin for `starts`.

### 2. Find the crag from the point (1 to 5 minutes)
`tools/quick_area.py look <terrain> <lat> <lon> [half_m] --name <area>` writes `data/quick/<area>-plan.png` (steep rock
coloured by the way it faces, beside the aerial photo) and `data/quick/<area>-front.png` (the terrain from in front,
with metres along the wall and elevation), and lists the steep bands near the point. Look at both.
The crag is the band that agrees with everything known: the facing the area's page gives, the route lengths (the
band is at least as tall as the longest route), the elevation, and the features the descriptions name (a gully at one
end, a cleft, a block, a slab). The point is normally at the foot of the wall or on the approach's last metres.
If two bands fit equally, do not pick: show the owner the plan picture with both marked and ask.

### 3. Place the starts (1 to 5 minutes)
1. **Choose the routes.** Not all of them: the ones that mark the two ends of the wall, the well-known ones (stars,
   and the other site's "classics"), and one for each distinct part (a gully, an upper tier, a slab). Leave out routes that
   share a start with one already in, cross others on a diagonal, start high in a gully or on a detached block, or have
   no description to place them by; list them in the area's `unplaced`.
2. **Give each a distance along the wall**, in metres to the right of the map point for someone facing the wall, from
   the descriptions ("9 m left of ...", "at the right edge of the cleft") and the left-to-right order. Anchor on a
   feature you can see in both the text and the lidar (where a cliff splits, a prow, a corner); spread the rest between
   anchors. Routes on a tier set back above the main wall get `@d`, the distance behind the point to start looking.
3. `tools/quick_area.py starts <terrain> <lat> <lon> <bearing> --rrb <area> --name <area> "Route=u" "Route=u@d" ...`
   with the bearing that `look` printed (or the wall's strike as you read it). It drops each start on the foot of the
   cliff, prints the route lines for the canyon's file with grade and length filled in, and writes
   `data/quick/<area>-starts.png`. Look at it: every number should sit on the foot of the band, in order.
4. Add a `src` note to each route: what the distance was read from and how far off it may be. That is our record;
   the site never shows it.

### 4. The canyon's file, the build and the map (1 minute)
In `pipeline/canyons/<canyon>.json` (a new canyon also goes in `pipeline/region.json` `canyons`; its id must not be an
existing wall's id): an area with `id`, `name`, `"rough": true`, `rrb`, `unplaced`, the `routes` from step 3, and one face
`{"from_routes": {"margin": 20, "near": 9}, "view": {"dist": 300}, "src": "..."}`. Then
`pipeline/build_walls.py <canyon>/<area>` and `pipeline/build_overview.py <canyon>` (7 s and 2 s).
- **One face or two.** One, when the rock the routes are on faces within about 60 degrees of one direction, even if
  it has a gully or a set-back tier (Running Man Wall: main wall, a west-facing gully wall and an upper tier, one
  face at 218 degrees). Two, with ids and names, when the crag turns a corner so that one part is in sun while the
  other is in shade for hours: then each face lists its routes, as Ginger Buttress does.

### 5. Look at the selected rock (1 minute, then the owner)
`tools/quick_area.py show <canyon>/<area> docs/tasks/checks/<task>/selected-rock.png` draws the selected rock in orange
in plan on the aerial and from in front, with the route lines numbered. Check: the orange covers the band and nothing
in front of or behind it; each line climbs rock; no line stops after a few metres (a fall line ends where the rock
drops away: move that start). Then the page (`python3 scripts/serve.py <port>`, `/<canyon>/<area>`): every route number
inside the front view, the rough-draft banner under the title, phone width.
This picture is what the owner is asked about: "is the orange rock the crag, and do the route starts sit about where
they should?"

### 6. Checks and the owner's check
`git status` must show only this wall's files, `index.json`, the canyon's `overview.json` and `data/build_stats.json`
changed after a full rebuild; "Validating changes" in `CLAUDE.md`; then finish as the worklist skill says. In "How to
check", give the sun numbers for today and Jun 21 and say plainly what is a guess.

### What goes wrong
- **A slab.** Lidar reads slabs at 45 to 65 degrees, under the 55 the foot-finder wants: `starts --steep 45`. The face
  selection (steeper than 50) still took the Great Red Book slab in one piece; check the picture for holes.
- **A rib or boulders in front of the wall.** `starts` stops at the first steep rock it meets, which may be a rib in
  front with a corridor behind it (the right half of the Great Red Book area). The foot heights it prints give it away:
  a start 20 m lower than its neighbours is on the wrong rock. Give those routes `@d` to start looking further in.
- **A route beside a corner or an arete.** A fall line wanders off the feature, and the feature's shade is the point.
  Where the lidar shows the corner (a line of steep rock facing across the wall), draw that one route's line beside
  it and give the route a `line` (Great Red Book: `pipeline/photos/great-red-book-corner-lines.json`, 3 m left of the
  crease, `width` 3.5). The other routes stay fall lines.
- **One approximate point for everything.** Normal. The crag is then found from the lidar (step 2), and the point is
  only an anchor for distances. If the point is 50 m or more from any band that fits, stop and ask.
- **Many similar bands.** The Calico Hills are rows of parallel cliffs facing the same way. Height, features named in
  the descriptions and the aerial's rock colour told them apart on Running Man Wall; where they do not, ask the owner.
- **Starts that cannot be told apart.** Routes described only relative to each other get even spacing between two
  anchors; say so in `src`. On a wall that faces one way their sun numbers barely differ (Running Man Wall's main-wall
  routes: 7.7 to 8.1 h on the same day), so the order matters more than the metres.
- **No topo to check the order against.** Then the left-to-right order in the database is the only evidence; say so.
- **A wall near the edge of its terrain square.** The plan view wants 800 m round the wall; the build now fills what
  lies beyond the square from the far grid (it used to stop with an error).
- **A long crag.** The front view was cut off at the sides for a wall much wider than tall; it now widens to 2:1 and
  then steps back, so every route is in the picture.
- **The band does not run across the bearing `look` prints.** `look` takes the facing of all the rock near the point. On
  Cactus Massacre that was 211 and the band itself faces 242: starts along bearing 31 fell off its left half. Read the
  band's own direction off the plan picture and give `starts` that; a route with its own point makes the best origin.
- **A wall within 300 m of its terrain square's edge.** The front view's camera must stand inside the square, or the build
  stops with an IndexError in `front_view` (Cactus Massacre, 155 m from the edge). Give the face a smaller `"dist"`, and
  try several: a near camera can stand among ribs that hide the wall (50 to 200 m showed a third to two thirds of it, 270 m all of it; 250 m after the outline was set).
- **A taller cliff above the crag, the top and back of the formation, or rock beyond the end routes.** The 20 m margin takes
  them in (Cactus Massacre: 441 points, of which 160 were the crag, after four rounds with the owner). A smaller margin does
  not help: lidar leans a steep wall back, so the tier above is in the same plan strip. In the face:
  `"from_routes": {..., "above": 2}` keeps no rock more than 2 m higher than the nearby routes' tops, and
  `"outline": [[lat, lon], ...]` keeps only rock inside it. Draw the outline's back edge along the wall's crest, read from
  cross-sections of the lidar (elevation against distance into the wall, every few metres along it), not a round number
  behind the foot: where the next tier rises straight off the top, a height limit alone leaves a jagged edge.
  Changing the outline moves the face's centre, and so the front view's camera (see the line on the square's edge).
- **A sport crag the owner takes out of draft.** `"starts_only": true` on the area in place of `"rough": true`: no label,
  routes still shown as starts only (Cactus Massacre, owner 2026-12-13).
- **The selection is taller than the routes.** The face is the steep rock round the route lines plus 20 m, so on a
  70 m band with 35 m routes the wall's average includes rock above the anchors. Route rows use only the rock beside
  each line.

### Later: from rough draft to detailed
See "Upgrading a rough draft to detailed" below. The area's id and address stay; routes are upgraded one at a time.

## The detailed way

Who does what: **Claude** prepares, runs the tools and judges numbers; **the owner** clicks point pairs (nobody else
can: picking them by eye from renders has failed on both walls) and judges pictures. All commands run from the repo
root with `.venv/bin/python`. `<photo>` is the image's path under `data/photos/`, `<id>` a name you choose
(`magic-mountain-003`); everything about the photo is then kept in `pipeline/photos/<id>*.json`. Photos stay out of
git and off the site; lines traced from the trip-report topos may be shown (owner has the author's permission); the
site never names where a position comes from (`src` in the canyon file is our record).

In a worktree, link what git does not carry first: `data/*.tif`, `data/naip`, `data/photos`, `data/rrb`, `.venv`.

| Step (with clicked pairs) | Who | Magic Mountain | Ginger Buttress |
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

**Check the view before preparing anything (2 minutes).** A photo registers only if the lidar, seen from where the
photo was taken, shows things to match. The lidar holds one height per square metre, so it reads well from across a
valley, square on to the wall, and as a smooth lump from the foot of a steep wall looking up: no corners, roofs or
ledges. In between is fine: Brass Wall's topo is taken from the approach, 215 m out and looking up 28 degrees, and
the lidar from there shows the skyline's blocks and the gullies either side of the buttress. Looking up at 70 degrees or more also turns 2 m of lidar error into 8 to 10 m along the route. So: draw the
lidar from the photo's rough standpoint first (`tools/quick_area.py look <terrain> <lat> <lon> 70`, or the picking
page's first view) and put it beside the photo. If you cannot name four features that appear in both, the photo is
not usable, however good its line is. Dark Shadows Wall stands in a narrow canyon and all three close topos of it
failed this ([tasks/dark-shadows-routes.md](tasks/dark-shadows-routes.md)); Brownstone Wall's, taken from Cloud Tower
across the canyon, passed at a glance. A photo that shows more of a wall than its lens can see in one frame is
stitched, and the solver assumes a single frame.

### 2. Prepare (Claude, about 5 minutes)
1. **Traces.** `tools/route_match/autotrace.py <photo> <id> "Route A=red" "Route B=magenta" [--box x0,y0,x1,y1]`
   proposes each route's line and belays from the colours drawn on the topo and writes a check picture. Look at it.
   Fix what it missed by adding points to `traces` in `<id>.json` (dotted stretches are not bridged; where a line forks
   it takes the shorter branch; a rappel line can stand in for a route nobody drew, marked rough). Title lettering in the
   line's colour beats the line: run it on a copy of the photo with the lettering painted out, then set `photo` back.
   Belay marks it finds include bolts and rappel anchors: set the belays by hand. Purple is not one of its colours. The owner judges the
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
**Proof pictures first, every time** (owner, 2026-12-10: "i really need more proof with lidar/photo overlay or lines co
drawn for each of these kinds of tasks to feel confident. it needs to be part of the prep in the last step").
`tools/route_match/proof.py <photo> <id> data/quick/<wall>-<id>-proof [--terrain <square>] [--lines <other id>]` for every
registered photo a line was cast from: the photo, the photo with the lidar's skyline and rock edges and the cast lines
drawn back on it, and the lidar alone with the same lines; whole frame and cut to the routes. Look at them yourself
before the owner does (on Mt. Wilson the first one showed a mistake of mine), then put them in the conversation with
the check. **Only the lines that are on the page**, one colour: a second photo's line drawn beside it (`--lines`) read
to the owner as a second route ("so confused by what the green line and yellow line is"). A comparison of two
drawings is its own picture, shown separately with a sentence saying what each line is. The owner on the single-line
pictures: "this is a great validation"; they approved on them. This is the final step of every detailed wall. They show the photo, so they stay in `data/quick/` and out of git; "How to check" says they were shown.
Before and after for the wall (hours and energy on Jun 21 and Dec 21) and per route; `git status` must show only this
wall's files, `index.json`, the canyon's `overview.json` and `data/build_stats.json` changed; "Validating changes" in
`CLAUDE.md`; then finish as the worklist skill says (How to check, pictures, staged check, the owner's approval).

### When clicking pairs is too hard: fit the edges instead (Brownstone Wall, 2026-12-09)
The owner found pairs "so hard" on Brownstone Wall, and the eight they clicked disagreed with each other by 40 to 70 px:
at full zoom the lidar on steep rock is a smear, and a clicked point is good to 5 m at best. What worked, with the
owner's part cut to three pairs:
1. **Two or three sure pairs**, on the page started with `--colour` (the aerial colour on the lidar: the owner, "super
   helpful for picking points"). The page now draws the far terrain beyond the detailed square: before, a distant ridge
   in the photo was simply missing from the lidar view, and the owner matched it to the nearest thing that looked like it.
2. `posgrid.py ... --cliffs --roll 6` over the rock the photo could have been taken from. A photo "taken from" a
   route is taken from a cliff, which the search used to skip.
3. `edgefit.py` from that camera: no pairs. It lays the lidar's occluding edges on the photo's edges, the far skyline
   on the photo's sky boundary and the aerial photo's bushes on the photo's bushes, with the camera held 1.6 m above
   the rock at each position it tries. Look at its three pictures: slot rims, wall top, wall sides and the skyline
   should all sit on the photo's.
4. `spread.py` with edgefit's best six cameras: how far each route line moves between them is the error bar
   (Brownstone: 2.3 to 6 m, about 5 m at most along Armatron's first four pitches). **This is weaker evidence than
   leave-one-out on good pairs**, and it says nothing about an error all six cameras share: add an independent check.
5. Independent checks that exist without pairs: cast pitch lengths against published ones (The Nightcrawler 45, 34,
   29, 16, 27 m cast against 46, 37, 30, 20, 24 published), and the line following the feature its description names.
   A hand-set start from the route database was 27 to 32 m from both Hourglass routes' feet, lower on the apron: such
   points mark where the scramble begins, not where the topo's line does.
6. **Check every route against a feature it follows, before showing the owner**: `control.py <photo> <id> "<route>"
   [--from <belay> --to <belay>]`. For a corner or chimney it reads the rock's depth across the line and says how far
   from the line the corner's step sits; for an arete it counts the sight lines that pass the rim into the air as the
   trace is moved sideways. A steady offset is the registration's sideways error at that route: `--turn <px>` turns
   the photo's aim by it, then `cast.py` and the build again. Brownstone: The Nightcrawler's corner was a steady 4.5 m
   right of its line, Armatron's arete 2.6 m left; the owner had seen both on the page ("a hair off", "goes out of the
   area where we do the computation"). A route with no such feature (Time's Up) moves with its photo: say so in `src`.
7. **Look at the page as the owner will.** Each line should run on coloured rock with rock on both sides, and end in
   a dot (`"top_belay": true` on a route whose line ends at the last belay the topo marks: without it the page draws
   no dot there, and the last pitch reads as something else).
What did not work: fitting edges with the camera's height free (it sinks into the rock or lifts off until fewer edges
are in view); matching photo patches to the coloured lidar (20 of 213 matched, and inconsistently); my own pairs from
zoomed crops.

### With no pairs at all: skyline and gullies (Brass Wall, 2026-12-10)
For a topo taken from in front of the wall, where edgefit.py has few rims to hold on to. Twelve minutes of machine
time, none of the owner's.
1. **Paint the title out** of a copy of the photo (`data/photos/scratch/<id>-notitle.jpg`) if anything is drawn on the
   sky. With Birdland's title in the sky the same camera read 25 px off instead of 2.
2. `standpoint.py <copy> <id> <box> 20 --foot <px,py> --near <x,y>`: the skyline fitted from every ground position, with
   the sight line through the route's foot held within 60 m of the wall's map point. That condition is what works:
   `guess.py` and the same search without it gave look-alikes (19 px everywhere, no winner); with it, one cluster
   30 m across at 2 to 3 px. Then again at 10 m round the best. If the best positions sit on the edge of the box, widen it.
3. **Draw the lidar from there beside the photo** before going on: this is also the view check done properly.
4. `gullyfit.py <photo> <id> <out> <rough camera> <box> 5 "<gully>=x0,y0,x1,y1" ... --sky <copy>`: the lidar's gully
   bottoms (rock further away than the rock either side, along each row) against the photo's dark lines, with the
   skyline. Give it every chimney or corner that runs a long way down the wall, either side of the routes. Brass Wall:
   skyline 2 px median and 80 % within 4 px, the chimney left of the Birdland buttress and the corner right of it both
   under 1 px. Look at `<out>-proof.jpg` and show it to the owner.
5. `spread.py` with `<out>.json`: Birdland 0.9 to 3.5 m. A second fit made a different way gave the same line to
   0.5 m on average and 1.9 m at most.
- **The skyline will not be perfect and need not be.** The 1 m lidar rounds off overhung blocks and fills slots
  narrower than a few metres: Brass Wall's worst columns (11 to 40 px at the summit block's corner, 88 px in a slot
  between towers) are those, not the camera. Judge by the median, by whether the misses are at such features, and by
  whether the error has the same sign right across the frame (a tilt) or not. The owner saw the misses at once.
- **Gullies used in the fit are not an independent check.** With three, keep one out. What stays independent: pitch
  lengths, and the spread.
- **A face route has nothing along it to check** (`control.py` finds no corner or rim). Say so in `src`.
- **The foot.** A topo's line starts at the ground, and the ray through its lowest pixels meets the talus or a boulder
  in front of the wall. One camera then cast a 90 m line with 304 points "slipped" where another, 7 m away, cast
  185 m. Start the trace 10 to 15 px above the lowest point, and expect the foot to be the loosest part (10 m along
  the line of sight here).
- **Count the belay dots on the page.** The page draws a smoothed line and places dots by `pitches`; `cast.py` measures
  the raw line, which the 1 m lidar's steps make longer (Birdland 185 m against 173 m smoothed and 174 m published).
  With the raw lengths the dots crept up the line and the fifth fell off its end. Measure `pitches` along the
  smoothed line between the belays in `<id>-lines.json` (smooth as `route_line()` in build_walls.py does) until
  `cast.py` prints them itself.
- **A see-through line.** `autotrace.py "<route>=softred"` for a translucent red line, `--bridge 16` where belay labels
  cover it.
- **One route makes a narrow face.** See the skill: ask the owner what the page should be.

| Step, Birdland on Brass Wall | Who | Time |
|---|---|---|
| What was done before, task file, view check (lidar drawn from several standpoints) | Claude | 9 min |
| Trace and belays; standpoint search; edge fit tried; gully fit; spread | Claude | 10 min |
| Cast, pitch lengths, control | Claude | 2 min |
| Face decision put to the owner, canyon file, build, map, page | Claude, owner one choice | 5 min |
| Proof picture, tools written from the scratch scripts, second fit, checks | Claude, owner looks | 15 min |
With `standpoint.py` and `gullyfit.py` as they are now, a wall with a topo from in front should take about 15 minutes.

### From far away: skyline and rock edges (Mt. Wilson, 2026-12-10)
For a telephoto of a big wall from a kilometre or more: the best view there is. At 2 to 3 km a 120 mm lens puts a pixel
at 0.25 to 0.4 m on the rock, the camera looks up only 10 to 18 degrees, and towers and ribs stand in front of one another
all over the frame. No pairs, none of the owner's time. Every tool below needs `--terrain <square>` off Pine Creek's square.
1. **Terrain first if the wall is outside every square** (50 s): `fetch_dem.py`, a `terrain` entry in `region.json`. Check
   the square against the route database's map points for the neighbouring canyons before fixing its centre: sun positions
   are taken there, and moving it later changes every number.
2. **Paint labels out of the sky** on a copy, as for any skyline fit.
3. `standpoint.py ... --fov <lo>,<lens data's largest> --pitch 9,14 --near x,y,150`, on a 300 m grid along the bearing the
   photo suggests, then 150 and 100 m round the best. About 1.6 s a position (six times Birdland's: the rays are long).
   The camera may stand outside the 1 m square, on the far grid. If the best is on the box's edge, move the box.
   Expect a line of equally good positions towards the wall: a telephoto cannot tell distance from zoom, and for casting
   it hardly matters. Hold the zoom inside what the lens data allows (120 mm equivalent, upright frame: 16.4 degrees).
4. **Draw the lidar's edges on the photo from the rough camera** before going on (the view check). Rough cameras put a
   marked point 10 to 30 m apart: they are a start, not a registration.
5. `farfit.py <photo> <id> <out> <rough camera> <box> 25 --sky <copy> --fov lo,hi`: skyline plus the lidar's occluding
   edges against the photo's edges, two rounds. Mt. Wilson: skyline 2.3 px, edges 2.8 px (a camera 1 degree off: 6.0),
   55 s for 45 positions. Look at `<out>-proof.jpg` beside the route: the rims near the line should sit on the photo's.
6. `spread.py ... --terrain <square>`: Inti Watana 0.5 to 2.8 m between the six best cameras.
- **A cast line shorter than published: look before explaining it.** Inti Watana cast 298 m against 347 m. The lidar
  showed the wall going on 32 m below the cast foot to a gully floor, and I took the foot to be hidden behind rock in
  front and carried the line down. The proof picture (below) showed that rock in plain view under the topo's line: the
  author had drawn the start where she meant it, level with the head of the gully. The extension was taken out. Both
  ends had support (the gully head's height; the second photo's top), so the published lengths were taken to run long,
  and the record says the 14 to 18 % is not explained. Never add to a line what no photo shows.
- **Look for belay marks before promising them.** Pitch numbers and lengths written beside a line are laid out to be
  read, not placed: on Inti Watana's topo their spacing has nothing to do with the pitch lengths printed next to them
  (a 50 ft pitch gets more of the line than a 125 ft one). With no marks on the line, `pitches` are the published
  lengths scaled to the drawn line, and the record says the dots are not seen.
- **A second photo from another place is the best check there is, and it checks the drawing too.** Fit it the same
  way, cast the same route, and project each cast line into the other photo. **Compare along the whole line, not at
  one end.** On Mt. Wilson the two agreed at the top (3.5 m) and were 15 to 37 m apart lower down, and that was first
  written up, and published in the route's record, as "the registrations agree, the drawings differ". It was the
  second camera: 300 m out of place sideways, right at the skyline and 30 m off on the towers at the wall's foot.
  Refitted, the first photo's line lies on the second photo's drawing within 5 px (1.5 m) from foot to top. A
  disagreement that grows down the wall is a camera, not a drawing. Never average two drawings.
- **A skyline fit does not hold the camera's place sideways.** The skyline is all at one distance; only rock in front
  of other rock (the towers at the foot against the wall behind) says where the camera stands across the line of sight:
  100 m sideways moved the foot 35 px against the skyline from 3 km. `farfit.py` scored every position on the edges
  seen from the rough camera, which favours the rough camera: use `--each` (edges read afresh at each position; 11 min
  for 130 positions) on a grid of 30 m, not 150. Then `localshift.py` on boxes low, middle and high: the best shift
  must be near zero in each, with a score clearly under the rest. Look at the lidar edges drawn on the photo at the
  wall's foot yourself (`localshift.py --out`).
- **An arete or a ridge of towers seen from below: `cast.py --steps 8`.** The route keeps stepping onto rock further
  back. Without it `cast.py` took every step for a slip past a rim and "put back" 569 of 600 points, up to 190 m in
  front of the rock (Resolution Arete). Where the line runs on the very edge, equally good cameras put it on the edge
  or 30 to 80 m behind: say so in the record; `spread.py` shows which stretches.
- **Trace along the centre of the drawn line.** `autotrace.py` cuts the corners of a wiggly line by up to 6 px (a click
  every 25 px, smoothed): move each point to the centre of the paint within 7 px, every 8 px along (done by hand for
  Resolution Arete; not yet in the tool). Dotted stretches by hand from 4x crops. A line drawn along the skyline cannot
  be placed: end the route where the solid line ends.
- **The same photograph is often on several pages at different crops.** Check the date and time in the photo's data
  before counting a newly fetched overlay as a second viewpoint (three of Mt. Wilson's overlays are one phone shot).
- **Two routes on rock facing different ways get a page each.** One face over Resolution Arete and Inti Watana gave
  Inti Watana 2.7 h of December sun where its own rock gets 0.8.
- **Autotrace loses a thin green line on sunlit orange rock** (it kept the shaded third). Trace the rest by hand from
  3x crops; the two agreed to 3 px where they overlapped. `--bridge 40` where labels sit on the line.
- **Size.** A whole face 460 m tall is about 21,000 points and a 6.7 MB file at the usual 2 m (twice the largest so
  far; builds in 34 s, draws without trouble on a desktop; a phone was not tried). A face made from one route is
  small whatever the wall's height (1,011 points here). An anchor-made face this tall needs its own `height`.

| Step, Inti Watana on Mt. Wilson | Who | Time |
|---|---|---|
| Terrain square fetched and checked; where the wall sits in the data | Claude | 3 min |
| Size trial (whole wall built, viewer, phone width) | Claude | 4 min |
| View check of four photos: three standpoint searches each for two of them, edges drawn on both | Claude | 20 min |
| Trace (auto, then by hand), `farfit.py` written and run twice, spread | Claude | 7 min |
| Cast; the short line looked into; second photo fitted and cast; the two drawings compared | Claude | 6 min |
| Canyon file, build, map, page flat and 3D, phone width, full rebuild and checks | Claude | 6 min |
| Proof pictures (`proof.py` written), a wrong extension of the foot found in them and taken out, rebuilt | Claude, owner asked for them | 12 min |
With the tools as they are now, a wall seen from a kilometre or more should take about 20 minutes, half of it
standpoint searches.

### A pale sky, and a corner that a topo from below follows (Icebox Canyon, 2026-12-16)
- **"0 skyline columns": the sky is too pale for the tools, and `standpoint.py` still runs, for nine minutes, and prints nan.** Stop at that
  line. Repaint the sky plain blue on a copy (`scratch/ib_fab_prep.py`) and pass the copy: Frigid Air Buttress went from nan to a 4 px skyline.
- **Pass `--terrain <square>` as two words.** In zsh a variable holding both is one word, and the tool loads Pine Creek and prints numbers
  (the first cast here: 193 m, void). Read the "terrain ... loaded" line of every run.
- **`cast.py` on a stepped buttress pulled 124 points onto the pillar in front** (221 m, the line cut short at 1538 m); `pathcast.py --width 4`
  gave one path on the drawn line, 269 m to the summit at 1599 m.
- **`farfit.py` ignores rock edges nearer than 150 m** (`sweep.py`): on a topo taken 50 to 80 m from the wall it fits only what lies behind.
- **Printed pitch lengths between marked belays rule cameras out fast.** La Cierta Edad's best skyline fits made every pitch twice too
  long. Lengths alone left two places 60 m apart; the owner's "a lot of this route is a crack in a corner", scored as a groove in the lidar
  along the line, picked one. It found the part of the wall, not the camera: the best positions still stood 70 m apart, skyline 15 to 25 px off.
- **A photo from 45 m out looking up 45 degrees did register, with the owner's three pairs on the skyline** (La Cierta Edad). What made it work: sky
  across most of the frame, with far towers at one edge beside the near summit. Their offset is what fixes the standpoint.
- **Do not cap the skyline error low when a standpoint is in doubt.** Capped at 60 px, cameras with the far towers 80 to 150 px off scored as well as any,
  and one of them gave pitch lengths close to the printed ones. Counted up to 200 px, one camera fitted everything (4 px) except one pair.
- **One pair that disagrees with everything else is the wrong one, also when it was clicked first.** The base of a steep wall is the hardest thing to
  find in the lidar: that click was 8 m off along the ledge and 330 px in the photo, and it held the fit at a wrong standpoint until it was left out. Fit
  with each pair left out before trusting any.
- **The picking view decides what the owner can click.** From a view level with the canyon floor they found only the base; moved closer and tilted up like the
  photo ("the angle is steep and looks up the wall"), they clicked three skyline points good to 0 to 8 px.

### A cropped photo, taken from rock across a canyon (Crimson Chrysalis, 2026-12-11)
Cloud Tower's north side from 380 m, looking up 21 degrees. 56 minutes, 40 of them on the camera; no pairs.
- **Cast early.** The skyline fitted (12 px) and the edges fitted (3 px) from ground positions that were wrong: the
  wall's foot was 10 m low. `cast.py` showed it at once (180 m against 287 m published, the line held on a bench in
  front of the wall and running towards the camera in the air). A cast takes 10 seconds: do it after the first fit,
  before refining.
- **A frame that is not the sensor's shape is a crop: `farfit.py --crop`.** It fits the image centre too. Check the
  photo's size against the lens data's (1743 x 2560 against 3 : 4 here).
- **A photo "looking over at" a wall is taken from rock: `farfit.py --cliffs`.** `standpoint.py` and `farfit.py` skip
  ground steeper than 45 degrees. With both options the camera moved 30 to 40 m and the cast had no slipped points.
- **A bench or boulders in front hide the wall's foot.** The line then starts where the topo's line meets them
  (pitch 1: 26 m cast against 43 m published). Say so; add nothing below.
- **`localshift.py` on a wall of parallel pillars** does not hold a vertical shift (every edge is vertical), and at a
  boulder field its answer changed sign between runs. Look at the overlay there.
- **Do not reformat a canyon file** by loading and dumping it: the files are laid out by hand, one route a line.
- A photo from the boulders below looking up 45 to 57 degrees, with clouds over the skyline, gave look-alikes 130 m
  apart (the route Cloud Tower): the view check fails, as on Dark Shadows Wall.

### A line along a pillar's edge and up a crest; belays from a second topo (Bird Hunter Buttress, 2026-12-11)
The Rainbow Wall's right-end buttress from 440 m, looking up 21 degrees. The registration took 6 minutes with no pairs
(`standpoint.py`, then `farfit.py --each --cliffs`: skyline 2.5 px on 71 columns). The line took three rounds with the owner.
- **Trace the centre of the drawn line, pixel by pixel: `pathcast.py --retrace <colour> <box>`.** `autotrace.py` leaves a
  click every 25 px and can run along the band's edge; cast and drawn back, that cut the line's bends and sat beside
  it. The owner: "we seem to be off her line quite a lot in many spots".
- **Run the line from its foot to its top as the topo draws it.** A line cut short at the last belay, or started above a
  hard foot, reads as wrong. The owner: "not super happy with the line not going to the top".
- **A line beside a pillar's edge or along a crest: `pathcast.py`, not `cast.py`.** Single sight lines flip between the
  near rock and rock 35 to 55 m behind. `pathcast.py` takes every pixel across the line within `--width` and chooses one
  continuous path on the rock. Keep `--width` at about the drawn line's own width (5 px here).
- **When the line still breaks at an edge, try the other equally good cameras before moving the line.** `farfit.py`
  writes its best six (`top`); they lay within 15 m here and scored 23.7 to 25.0. From the best, the line's lowest
  18 px passed the pillar's edge and landed 35 m behind; from the third, 5 m west, the whole line was continuous on
  its own centre and pitches 1 to 3 measured 39, 14, 35 m against 40, 15, 34 published. Widening `--width` to 20 px
  instead made a continuous path too, 4 m beside the drawn line with pitches of 26, 10, 43 m, and the owner saw it:
  "the lines dont match one another". Write the choice and its reason into the photo file's `error`.
- **Belays from a second topo that will not register: `line2line.py`.** The closer topo with the belay marks had a pale
  sky the tools do not read, and its rock did not match the first photo's patch by patch (other light). Its drawn line
  was laid on the registered photo's drawn line by a turn, a zoom and a shift, and the belays went with it (2.8 px
  median, 15 px at the last belay). Hold the size near a guess: free, the line shrinks onto a straight piece (0.27).
- **`farfit.py` on a photo with no readable sky** now fits the rock edges alone and says so. Edges did not fix that
  camera: the best positions lay across the whole box.
- **`localshift.py` gave shifts of tens of pixels in different directions** on this photo: a hard shadow edge crosses
  the wall and its boxes held 120 to 680 lidar edge pixels. The overlay was right by eye; the pitch lengths settled it.

### A topo from below a big wall: check the foot against the wall's base (The Original Route, not placed, 2026-12-11)
The Rainbow Wall from the slabs below, looking up 45 to 50 degrees; 22 skyline columns, few rock edges.
- **A fit can pass every check on the line and be 45 m high at the foot.** With the field of view free, `farfit.py`
  settled 240 m out at 26 degrees: `control.py` found the corner of pitches 2 to 6 a steady 0.5 m from the line, those
  pitches matched the published lengths, the proof picture looked right. Two things showed it was wrong: the line
  drawn into the wall's other registered photo (`proof.py --lines`) started 50 m above the wall's base, and the lidar
  under the cast foot was vertical for another 45 m (ground heights along a line out from the foot: a bench at 1797 m,
  the rim at 2095 m, the published 1000 ft; the cast spanned 243 m). **Do both checks before trusting a camera fitted
  from below.**
- **An uncropped frame has its lens data's field of view: hold it** (`--fov 32.8,33.4`; `standpoint.py` now takes a
  narrow range). Held, with the traced foot held on the base bench (`standpoint.py --near`), the cameras stood 170 to
  200 m out, the top four pitches measured 89 m against 90, and the cast still changed wildly between positions 3 m
  apart: from that close the upper wall lies back out of the lidar's sight. Not registered; the reason is in
  `pipeline/photos/rw-004.json`. Next: the owner's two or three pairs.
- **Three pairs then placed it (same day, 25 minutes).** What worked: the owner's pairs clicked on a lidar view drawn from
  somewhere else. A pair is a photo pixel and a point on the ground, so the lidar side need not be the photo's view: from
  the photo's own standpoint the near ground hid the lower wall ("lower down was obstructed on the lidar"); from the
  whole-wall photo's standpoint, 440 m out, the wall showed from rim to base (set `p` in `<id>.json` to that camera
  before starting `pick.py`; the page's "farther" and "closer" buttons move the saved camera itself). Then a grid of
  positions with the field of view held, aim, tilt and roll fitted to the pairs, ranked by pairs plus skyline in pixels
  (`scratch/rw004_pairs_grid.py`; `posgrid.py --fov` holds the field of view too): one cluster 15 m across, foot on the
  bench at 1800 m, line moving 1 to 2 m between the six best cameras.
- **Pairs must be spread in height.** Two pairs 26 m apart at the top fitted 389 of 600 positions; the third, 80 m lower
  and 30 m nearer, picked the cluster. Fit each subset and look at the left-out pair: one of the owner's four was 200 px
  or more off from every position (they had said they were not sure of it) and was held out.
- **Know the pixel's size before judging a fit.** This photo is 5472 px tall: a pixel is 4 cm on the wall, so 30 px on a
  pair is 1 m and a 100 px skyline is 4 m.

**A closer photo from the same standpoint** (a telephoto of part of the wall): `photo2photo.py` finds it inside the
registered photo and solves its aim and zoom from matched patches (Brownstone's Hourglass strip: 61 patches, 5 px).
No pairs, two minutes. Its routes then cast like any others.

**Low-angle rock seen edge-on.** Where a route tops out onto slabs level with the camera, rays skim the rock and slip
past rims onto rock 15 to 25 m behind. `cast.py` now puts such a point back on its own ray at the distance the line
was running at (it used to keep it, which made Armatron 279 m long against 207 m published; now 227 m). Position along
the line of sight stays the least certain part there: say so in `src`.

| Step, Brownstone Wall | Who | Time |
|---|---|---|
| View check, task file, Armatron's trace, picking page | Claude | 7 min |
| First four pairs; standpoint search fails; the far ridge is found missing from the page and added | owner 4 pairs, Claude | 10 min |
| Two more pairs, standpoint found on the tower's rock | owner 2 pairs, Claude | 4 min |
| Owner's solve does not agree with itself; edge fit written and run; error bar | Claude | 12 min |
| Second photo placed inside the first; three lines cast; wall and map built; page looked at | Claude | 8 min |
With the tools as they are now a wall seen from across a valley should take about 20 minutes and three of the
owner's pairs.

## Upgrading a rough draft to detailed
Keep the area's `id` (the address stays). Replace each route's `lat`/`lon` start with a traced `line`, set `fit` to
`traced`, drop `"rough": true`, add `"made": "detailed"`, give the face a `view`. Routes with no line on any photo can
stay as rough lines (`fit: approx`) beside traced ones: the page draws them as a soft band.

## What would make the next wall faster
The detailed way: the ranked list in [tasks/photo-registration.md](tasks/photo-registration.md), review notes of 2026-12-09.
The quick way: the list in [tasks/running-man-wall.md](tasks/running-man-wall.md), review notes of 2026-12-09.
