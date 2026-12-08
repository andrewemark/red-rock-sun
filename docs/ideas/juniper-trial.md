# Juniper Canyon trial: what it takes to put one area on solid footing

Findings of [juniper-trial](../tasks/juniper-trial.md) (2026-12-08), for the
[red-rock-wide](../tasks/initiatives/red-rock-wide.md) initiative. Nothing on the site changed. Walls were built in
scratch space from a scratch copy of the configuration (given in full under "Scratch configuration"). Figures are in
[juniper-trial/](juniper-trial/): our own renders of USGS lidar and USDA aerial imagery, both public domain. Photos
were looked at and are not in the repo.

"Verified" below means the proposal in [verification-standard](../tasks/verification-standard.md): two independent
sources within 20 m on the lidar, at the foot of steep rock. Coordinates are UTM 11N metres (EPSG:26911), shortened
to the last four digits of easting and northing in the text (636106, 3997364 is written 6106, 7364).

## In short
- **Four areas pass: Ginger Buttress (as two faces), Jackrabbit Buttress, Cloud Tower and Rainbow Wall.** Two do not
  pass on the route start: Brownstone Wall and Rose Tower. For those the photo topos exist but matching them by eye
  leaves ±25–30 m; they need a proper photo registration. All six walls could be drawn and checked against an aerial
  image.
- **The work was done twice, which is itself a result.** First without photos, because the trip-report photos
  ([topo-photos-from-trip-reports](../tasks/topo-photos-from-trip-reports.md)) did not exist yet: three starts
  passed on lidar and aerial features alone. The photos arrived during the session and were then used as a private
  reference, matched by eye to lidar renders from the photo's side. They confirmed all three, lifted Cloud Tower
  from "by the letter" to a clear pass, and corrected the first answer for Rainbow Wall.
- **Features that are unmistakable in the lidar or the aerial image are a real source**: a buttress toe, a black
  water streak, a 12 m boulder, the col at the top of a ramp, a ledge under a great corner. Each was tied to a route
  by someone's written description.
- **Hand-set coordinates held up.** Four of Red Rock Beta's (RRB's) hand-set starts could be tested against a
  feature: they were 5, 5, 7 and 12 m off. The fifth, on Rainbow Wall, is 24–27 m from where the photo topo and the
  text put the start: just outside the bar, on a wall that is in shadow in most imagery.
- **Weak sources are weak.** Of 14 published route pages read, 2 have a GPS point 16–18 km away, 5 repeat the area
  point, and of the 4 route-specific points that could be tested, none is within 20 m (27, 30, 56 and 191 m).
- **An area is not a wall.** Ginger Buttress is two faces: on Dec 21 the east face gets 2.3 h of sun and the
  north-east face 0.4 h; Unimpeachable Groping's line gets 3.2 h and Ginger Cracks' 0.1 h. The automatic selection
  with default settings takes in the whole mountainside there (34,000 cells, 424 m high). Every face needed its
  anchor, width, height and aspect tolerance set by hand.
- **The aerial image the tools fetch is the wrong one for Juniper.** It is a single flight from an afternoon in June
  2022, and every east- and north-facing wall is black shadow in it. Six other flights exist; 2024 has morning light.
- **Rainbow Wall's distance from the lidar edge does not matter.** With 860 m more 1 m terrain to the south, no
  point's sun hours change (0.00 h).
- **The model agrees with every independent sun statement found**, including two that are specific: RRB's verified
  note for Rainbow Wall, and two photos time-stamped 12:30 pm on Sept 1 that show Brownstone Wall in full sun (ours:
  96 % of the face lit then).
- **Cost:** about 40 minutes of machine time for six areas, most of it on the first area and on tooling. What is slow
  is not the computing (all seven faces build in 30 s) but finding the right view for each start and choosing each
  face's limits by trial.

## Results

| Area and face | Anchor route | Start: status | Sources, and how far apart | Wall: status | Sun on the face, Dec 21 / Mar 20 / Jun 21 | Sun on the route's line | Photo topo: can the line be traced later? |
|---|---|---|---|---|---|---|---|
| **Ginger Buttress**, north-east face (faces 54°, mean of its rock 43°) | Ginger Cracks (5.9, 7 p, 274 m) | **Verified** | RRB hand-set point 6106, 7364 (2026-11-11). Lidar: the toe, the lowest point of the edge where the buttress's east and north faces meet, 6109, 7360. **5 m.** A climber's published photo topo of the whole formation draws the line from the foot of the prow. | **Checked**: outline over the 2024 aerial, and a lidar render against a CC0 photo of the whole formation | 0.4 / 2.7 / 7.6 h | 0.1 / 2.1–2.9 / 7.4–7.9 h (the route follows the prow, the edge of both faces) | **Yes, the best in the canyon.** Whole formation, foot to skyline, morning light, every belay drawn, and a second viewpoint (`pine-creek/red-rocks-2018/007`, `009`). |
| **Ginger Buttress**, east face (67°) | Unimpeachable Groping (5.10b, 7 p, 232 m) | **Verified** | RRB hand-set 6114, 7299. A published route page (another author): "halfway between Ginger Cracks and Power Failure"; halfway between the toe and Power Failure's hand-set point is 6111, 7311. **12 m.** A photo topo puts the line a third of the way from the water streak to the toe: 16 m from the point. Also The Life Aquatic: hand-set point 5 m from the foot of the black water streak in the aerial image, which its first ascensionist's text names as the start. | **Checked**: 2024 aerial | 2.3 / 5.0 / 7.7 h | 3.2 / 5.6 / 7.7 h | **Partly.** The foot is in view but the top is out of frame, and the image itself marks its line and belays as approximate (`juniper/red-rocks-2024/005`). |
| **Jackrabbit Buttress**, south face (155°) | Smooth Operator (5.9, 6 p, 213 m) | **Verified** | RRB hand-set 5936, 7679 (2026-11-16). Lidar and aerial: the "huge black boulder in the wash", 12 m across, at 5989, 7679; RRB's text puts the route "about 60 m left" of it, and a published route page puts it 100 ft left of a route RRB puts 30 m left of the boulder. Measured 53 m. **7 m.** A boulder leans on the wall 8 m left of the point and a cleft rises above it, as the text says. No photo topo for this route. | **Checked**: 2024 aerial | 3.1 / 8.7 / 9.1 h | 3.3 / 9.5 / 10.0 h | **No topo.** The area's two topos draw Geronimo and Myster Z, not this route. |
| **Cloud Tower**, north face (20°) | Crimson Chrysalis (5.8+, 9 p, 305 m) | **Verified** | Lidar: the col at the top of the ramp along the tower's base (highest ground at the wall's foot, 1555 m, at 5985, 7485); RRB's text and a route page both put the start at the top of the ramp. A photo topo, set beside a lidar render from across the ramp: the line runs up the rib under the red cap, and that rib's foot is at the col (±15 m). RRB point 5986, 7498, never edited, origin unknown (weak): **13 m.** OpenBeta's area point 16 m, route-page GPS 27 m (on the wall, 60 m up). | **Checked**: 2024 aerial, and the red cap in render and photo; the tower's limits to left and right are a guess | 0.4 / 2.1 / 6.9 h | 0.5 / 3.2 / 7.3 h | **Yes.** Whole tower, boulders at its foot to the summit, nine belays (`pine-creek/red-rocks-2015-2/005`). Taken from below, so the upper pitches are foreshortened. |
| **Rainbow Wall** (31°; an arc from north- to east-facing) | The Original Route (5.12-, 14 p, 305 m) | **Verified at the ledge under the corner; the hand-set point is the outlier** | A photo topo: the line starts under the junction of the dark left wall and the lit right wall. Text (a route page and RRB): "the flat bivy ledge directly below the great central corner". Lidar: that junction's foot at 5374, 7183 (1810 m), and a flat patch of 151 m² 20 m in front of it at 5373, 7203 (1780–1789 m). RRB hand-set point 5397, 7190: **27 m** from the ledge's centre (13 m from its edge), 24 m from the corner's foot. Route-page GPS is the area point (167 m away). | **Checked**: 2015 aerial; RRB's verified sun note matches | 0.2 / 2.2 / 7.1 h | from the ledge 0.0 / 1.0 / 6.8 h; from the hand-set point 0.0 / 0.8 / 6.0 h | **Yes.** The whole line with 13 belays, the traverse out to the terraces and back, and an inset of the whole wall (`juniper/rainbow-wall/004`). Taken from the cirque floor: strongly foreshortened. |
| **Brownstone Wall**, around the Hourglass (110°) | The Nightcrawler (5.10+, 5 p, 168 m) | **Could not verify: ±25–30 m** | A photo topo taken from across the canyon shows the Hourglass as a slim pillar, about 15 m wide, just left of the great cleft. The lidar shows a pillar zone between a groove at 7674 north and the cleft at 7742; matching by eye at 600 m cannot say which 15 m of it. RRB point 5467, 7682, never edited (weak), and a route-page GPS 11 m from it (same lineage) both lie on the low-angle rock below that zone. Missing: a registered photo, or a close photo of the base. | **Checked**: 2024 aerial, and a render against a photo of the whole right half; the face's ends are not known | 2.5 / 7.8 / 8.8 h | at the unverified point 1.2 / 7.0 / 8.0 h | **Yes on the photo, not yet on the rock.** Both lines with belays and bolts, both starts in frame (`juniper/armatron-nightcrawler/004`), but it is a telephoto with no skyline and has to be placed inside the whole-wall photo (`003`) first. |
| **Rose Tower**, south face (200°) | Olive Oil (5.7, 5 p, 183 m) | **Could not verify: ±30 m, one source** | A photo topo from the approach: the line starts at the tower's lower left, where the gully-side face ends near the gully's mouth. Against a render that is 50–90 m down the gully from the area pin, near 6065–6100, 7990–8010. No coordinate (RRB's is the area point, marked approximate). Route-page GPS lands across the gully, 56 m from the tower's nearest rock (wrong). Missing: a registered photo. | **Checked**: 2024 aerial | 5.0 / 6.7 / 7.7 h | not placed; points on the face range 3.6–6.8 / 4.8–8.9 / 5.2–9.9 h (10th–90th percentile) | **Yes, roughly.** Whole tower with six belays (`pine-creek/red-rocks-2012/005`), but one small photo from close below. |

The last column answers whether the route's line up the wall, not only its start, could be traced from the photo
topo later ([route-topo-lines](../tasks/route-topo-lines.md)). File numbers are folders under
`data/photos/trip-reports/`, from the index the photo task made (`pipeline/photos/trip-reports.json` on its branch).
Six of the seven anchor routes have a line that can be traced; tracing it onto the rock needs the photo registered,
and a photo taken from below squeezes the upper pitches.

Sun hours are direct sun on a clear day, steepness as measured, the same test as the viewer's. "Face" is the mean
over the face's points. "Route's line" is the mean over a strip 20 m wide from the start up the route's length (taken
as 0.94 × the rope length, a 70° line). The viewer's present route box (6 m wide, first 30 m) gives different
numbers, sometimes very different: Crimson Chrysalis on Mar 20 is 0.5 h by the box and 3.2 h over the whole line.
That confirms the recommendation already in [route-topo-lines](../tasks/route-topo-lines.md) to score routes over
their full length.

![All seven faces on the 2024 aerial image](juniper-trial/overview.jpg)

*Juniper Canyon, north up, 1.3 km across. The seven faces built for the trial, drawn over the 2024-05-16 flight.*

## What Red Rock Beta lists (Done when: areas)

From the cached bundle (`data/rrb/bundle.json`, fetched 2026-12-08, not fetched again).

| Area | Routes | 3+ pitches | With a written start | Coordinates not marked approximate | Of those, set by hand | Linked trip-report pages | Longest route |
|---|---:|---:|---:|---:|---:|---:|---|
| Ginger Buttress | 25 | 18 | 23 | 7 | 6 | 3 | The Ginger Buttress (full), 518 m |
| Cloud Tower | 17 | 13 | 14 | 1 | 0 | 2 | Laceration Spur, 427 m |
| The Rainbow Wall | 13 | 13 | 10 | 1 | 1 | 2 | Paiute Pillar, 457 m |
| Brownstone Wall | 31 | 24 | 30 | 3 | 0 | 4 | Peanut Brittle and Black Dagger, 244 m |
| Jackrabbit Buttress | 34 | 19 | 27 | 3 | 1 | 2 | Buffon's Needle Problem, 305 m |
| Rose Tower | 12 | 5 | 7 | 0 | 0 | 1 | Rose Tower Original Route, 244 m |

- The full left-to-right lists are in the bundle; they are not repeated here.
- One of Ginger Buttress's seven "precise" points (After Hours, added 2026-12-05) is a copy of the area pin without
  the approximate flag. So a missing flag alone does not make a point a source.
- **Seasonal closures:** none. No Juniper area or route carries an entry in `closures` or `effectiveClosures`
  (90 places elsewhere in the bundle do, such as Pine Creek's raptor closure).
- Anchor routes chosen: Ginger Cracks and Unimpeachable Groping (one per face of Ginger Buttress), Crimson
  Chrysalis, The Original Route, The Nightcrawler, Smooth Operator, Olive Oil. All start from the ground. The
  Nightcrawler was chosen over Armatron because it has coordinates of some kind and a named feature (the Hourglass);
  Smooth Operator over Geronimo and Myster Z because its point was set by hand.

## Where the points come from, and how good each kind is

Every candidate start was put on the lidar (`data/pc_local.tif`) and compared.

**Hand-set coordinates (RRB, `edits` shows a maintainer changing `coordinates`).** Eight in Juniper: six on Ginger
Buttress, The Original Route, Smooth Operator. All sit at the foot of steep rock (0–3 m from rock steeper than 50°)
except the two that start from a notch high on Ginger Buttress.

| Hand-set point | Tested against | Distance |
|---|---|---:|
| Ginger Cracks | the buttress toe in the lidar | 5 m |
| The Life Aquatic | the foot of the black water streak in the aerial image (three flights agree) | 5 m |
| Smooth Operator | 60 m left of the black boulder (written); the boulder is in the lidar and the aerial | 7 m |
| Unimpeachable Groping | halfway between Ginger Cracks and Power Failure (written, another author) | 12 m |
| Power Failure | "just uphill" of The Life Aquatic, "right of the water streak" | 15 m right of the streak, consistent |
| Blade Runner | the notch at the apex of the buttress, where a CC0 photo draws the line's start | 6 m from the edge line at 1713 m |
| The Original Route | the ledge under the central corner (photo topo, text and lidar) | 27 m; 24 m from the corner's foot |

The ±10–15 m that [redrockbeta.md](redrockbeta.md) estimated for hand-set points holds on open, sunlit rock. The
exception is on a wall that is in shadow in most imagery.

**Points that look precise but nobody edited.** The task's notes called these "seed data never edited" and expected
them to be copies of OpenBeta's points. They are not. OpenBeta's API returns only the area point for every one of 16
climbs asked about (query by `uuid`, 2026-12-08). RRB's unedited points are 29–317 m from those: Crimson Chrysalis
29 m, The Nightcrawler 95 m, Time's Up 102 m, Myster Z 127 m, Geronimo 194 m, Birthday Cake 317 m. They are close
to, but not the same as, the GPS on published route pages (Nightcrawler 11 m, Geronimo 11 m, Myster Z 21 m, Crimson
Chrysalis 38 m). Their origin is unknown. Treat them as a weak source, and not as independent of route-page GPS.

**GPS on published route pages** (14 pages read once each):

| What the page's GPS is | Routes |
|---|---|
| Far outside the canyon | Ginger Cracks (18 km away), Armatron (16 km away) |
| The area point, repeated | The Original Route, Time's Up, Smooth Operator, Black Dagger, Birthday Cake |
| Its own point, testable | Crimson Chrysalis: 27 m from the col, on the wall 60 m up. Cloud Tower: about 30 m from where its text puts it. Olive Oil: across the gully, 56 m from the tower. Unimpeachable Groping: 191 m away, above the buttress. |
| Its own point, only comparable with RRB's unedited point | The Nightcrawler 11 m, Geronimo 11 m, Myster Z 21 m |

None of the four testable points is within 20 m. This supports the user's guidance: record them, never lean on them.

**Text on those pages was more useful than their GPS.** "Halfway between Ginger Cracks and Power Failure", "100 ft
left of Ernest Stemmingway", "100–130 ft right and downhill of Crimson Chrysalis", "a bushy ramp angles up and right
to the base" are written by other people than RRB's maintainers, and each ties a route to something that can be
found on the lidar.

**Features in the lidar and the aerial image.** These were the second source in every start that passed before the
photos arrived:
- *Worked:* a buttress toe, as the lowest point of the edge between two faces (computed, not picked by eye); a black
  water streak a few metres wide and about 35 m long, visible in three flights; a boulder 12 m across; the highest
  point of the ground along a wall's foot; a flat ledge of 151 m² under a corner.
- *Did not work from a map:* the foot of a corner in a wall steeper than 80° (Rainbow Wall). Three ways of finding
  it in plan gave answers 25 m apart, and the one taken at first was wrong by 20 m. A render from in front of the
  wall, with ground positions read off its pixels, showed the corner as one clean line and settled it in one step.
- *Did not work at all:* a pillar 15 m wide leaning against a wall (the Hourglass). The lidar shows a zone of ribs
  and grooves 70 m wide there.

**Photo topos** (a climber's published photo topos, on the trip-report site RRB links to; private reference in
`data/photos/trip-reports/`, nothing copied into the repo). Whole-feature photos with the line drawn exist for
Ginger Cracks with Blade Runner, Unimpeachable Groping, Crimson Chrysalis, the Cloud Tower route, The Original
Route, Time's Up with The Nightcrawler, Armatron, Olive Oil and Geronimo. They were used by eye: a lidar render from
about where the photo was taken, draped with an aerial flight, set beside the photo, and the start read where the
line meets a feature both show.
- *Enough when the line starts at a feature the lidar has:* the foot of a prow (Ginger Cracks), a third of the way
  from a water streak to a toe (Unimpeachable Groping), the foot of the rib under a tower's cap (Crimson
  Chrysalis), the junction of a dark wall and a lit wall (The Original Route).
- *Not enough when it does not:* the Hourglass photo is a telephoto from 600 m, and Olive Oil's was taken from close
  below with nothing to fix the camera. Both leave ±25–30 m. These two need the camera solved from control points
  ([photo-registration](../tasks/photo-registration.md)).
- Two of the photos carry a time: "taken from Crimson Chrysalis at 12:30 pm on Sept 1". Both show Brownstone Wall
  in full sun apart from the cleft. Ours for that minute: 96 % of the face lit (80 % at 14:00, 37 % at 15:00).

## Area by area

### Ginger Buttress: passes, as two faces
![Ginger Buttress](juniper-trial/ginger-buttress.jpg)

*Left: 2024 aerial, east face in cyan and north-east face in magenta, with the hand-set starts and the toe found in
the lidar. Right: facing direction (yellow-green faces east, pink faces north) with 5 m contours.*

- **Faces.** The buttress is a triangular tower with a prow. Left of the prow is the pale east face (rock facing
  about 72°), with Unimpeachable Groping, Power Failure and The Life Aquatic. Right of the prow the rock faces north
  to north-east (about 43°), with Ginger Cracks, Spice and Sugar. The hand-set points agree: Ginger Cracks' is on
  rock facing 17°, the others on rock facing 73–81°.
- **Starts.** The toe was found by taking steep rock facing east and steep rock facing north and following the line
  where they touch: one continuous edge from 1532 m at 6109, 7360 up to 1685 m, then on to the notch. Its lowest
  point is 5 m from the hand-set Ginger Cracks point. The water streak is the grey band in the aerial image that
  ends at The Life Aquatic's point.
- **Independence.** Before the photos, the link "Ginger Cracks starts at the toe" was RRB's own area text, written
  by the people who set the coordinate: a weakly independent pair. A photo topo of the whole formation now shows the
  line beginning at the foot of the prow, and another shows Unimpeachable Groping beginning on the pale slab a third
  of the way from the water streak to the toe (16 m from its hand-set point). Both starts now rest on three kinds
  of source.
- **Where Ginger Cracks runs.** The photo topo draws it up the prow itself, on the edge of the sunlit east face,
  to the notch where Blade Runner begins. Its sun is therefore between the two faces' numbers. A strip on the
  north-east face gives 0.1 / 2.1 / 7.9 h and one on the east face's right edge 0.1 / 2.9 / 7.4 h: the same in
  December, 0.8 h apart in March. A route on an edge needs its line drawn, not a strip on one face.
- **Wall.** With default settings the selection around either start is the whole mountainside: 34,028 cells, 424 m
  high, 240 m wide, facing anything from 300° to 120°. With radius 70 m, height 260 m and aspect tolerance 45° the
  east face comes out as the pale slab from just left of the water streak to the toe (4,167 cells, 1530–1797 m).
  The north-east face needed its anchor moved 22 m right of the toe along the base and radius 55 m (3,282 cells,
  1527–1780 m). It is 253 m high against Ginger Cracks' 274 m of rope, which is about 250 m of height: the top 10–20
  m of the route may be outside it.
- **Compared with a photo.** RRB has a CC0 photo of the whole formation from the east with Blade Runner's line on it
  (`data/photos/rrb/juniper-canyon/ginger-buttress/04.jpg`, not committed). A lidar render from the north-east shows
  the same pale triangle, prow, dark face to its right and the arête above, and the north-east face's cells fall on
  the dark face right of the prow.

  ![Ginger Buttress from the north-east, lidar render](juniper-trial/ginger-buttress-from-northeast.jpg)

  *Lidar from 1.1 km north-east: plain, with the north-east face tinted blue, and draped with the 2024 aerial.*
- **Sun, against other statements.** RRB's note (modelled, unverified) says east-facing, mostly shaded in December
  and January, and shade around 11:30 from February to April. Ours for the east face: at least half lit 06:55–09:50
  on Dec 21 and until 12:40 daylight time (11:40 standard) on Mar 20. They agree. Their note has no north-east face.

### Jackrabbit Buttress: passes
![Jackrabbit Buttress](juniper-trial/jackrabbit-buttress.jpg)

*Left: 2024 aerial with the south face. Right: the foot of the face with 2 m contours; the closed contours right of
centre are the black boulder.*

- **Faces.** Three, as RRB's text says: the south face above the wash (155°), the east face with Geronimo (about
  120°), and Cottontail Tower. Only the south face was built. Aquarium Wall, the north face, is its own RRB area.
- **Start.** The black boulder is about 12 m across (140 m² in plan), stands clear of the wall at its foot and is
  dark in the aerial image. A second boulder, about 7 m across, lies 8 m left of the hand-set point: the "giant
  boulder that leans against the wall" of the route's own text. A CC0 photo of the first pitch
  (`data/photos/rrb/juniper-canyon/jackrabbit-buttress/01.jpg`) shows a chimney between a leaning block and the
  wall; it was not matched to the lidar.
- **Wall.** Anchor at the start, radius 125 m, height 230 m: 15,396 cells, 1386–1607 m, 250 m wide, from the left
  end of the face to Myster Z's gully. It takes in a strip along an overlap high on the left that is not part of
  the climbing face, and the selection stops where the dome lies back below 50°, so the low-angle top of the routes
  is not in it. Height 221 m against 213 m of rope.
- **Sun.** RRB's note (modelled): south-facing, shade around 1 pm from October to April. Ours: on Dec 21 the last
  sun leaves the face at 12:50, and half of it is already in shade by 10:25 (Rainbow Mountain's ridge to the
  south). On Mar 20 half is lit until 15:50 daylight time (14:50 standard), later than their note.

### Cloud Tower: passes
![Cloud Tower](juniper-trial/cloud-tower.jpg)

*Left: 2024 aerial with the north face; the ramp is the vegetated strip along its foot. Right: 2 m contours at the
top of the ramp, with every point found for Crimson Chrysalis.*

- **Start.** The ground at the foot of the north wall rises from 1477 m at the ramp's east end to 1555 m at
  5980–5990 and falls again to the west (1541 m at 5950, 1530 m at 5930). That high point is "the col at the top of
  the ramp". RRB's unedited point is on it, 13 m out from the wall. The text adds "the corner crack, first bolt 30 ft
  up", which the lidar cannot show, and the col is broad (within 6 m of its top for 30 m along the wall). So the
  start is known to about ±15 m along the wall.
- **With the photo.** Before the photos this passed only by the letter of the standard: a feature tied to the
  route by text, confirmed by a coordinate of unknown origin. The photo topo shows the line running straight up the
  rib beneath the tower's red cap from behind the blocks at its foot. A render from across the ramp shows the same
  red-capped pillar; the rib is at 5964, 7473 at 1650 m, 95 m above the col and 20 m west of it, and comes down to
  the wall's foot there. Read by eye, so ±15–20 m.
- **Wall.** Radius 45 m, height 310 m, aspect tolerance 60°: 6,524 cells, 1533–1838 m, 304 m against 305 m of rope.
  Where the tower ends to the left and right among the neighbouring pillars was not checked against anything.
- **Sun.** RRB's text: "in the shade most of the day, cold in winter". A route page: almost entirely in shade most
  of the year. Ours agrees for winter and spring (0.4 h on Dec 21; on Mar 20 half lit only until 08:15). For Jun 21
  ours gives 6.9 h, half lit until 13:25. Part of that is the lidar's softened steepness: with the rock forced
  vertical it is 4.8 h and half lit until 11:05. A face turned 20° east of north does get the early sun in June, so
  this may not be a disagreement, but it is the place where a climber's timed observation would tell
  ([calibrate-with-climbers](../tasks/calibrate-with-climbers.md)).

### Rainbow Wall: passes, with the hand-set point as the outlier
![Rainbow Wall](juniper-trial/rainbow-wall.jpg)

*Left: 2015 aerial (midday light) with the wall. Right: 5 m contours at the centre of the wall. Pink rock faces
north, yellow faces north-east. The dense band is the steepest rock.*

- **Wall.** An amphitheatre: a north-facing left wall and an east-facing right wall, 455 m along the base and 350 m
  high (1736–2085 m), built as one face with radius 230 m. Checked over the 2015 flight, where its top edge and foot
  are visible.
- **Start, first answer (wrong).** The text puts the start on "the flat bivy ledge directly below the great central
  corner". From plan views the corner's foot was put at 5357, 7196 (the deepest point of the 1795–1805 m contours)
  and the hand-set point 39–46 m from it, so the start was reported as not verifiable.
- **Start, with the photo.** The photo topo shows the line starting under the junction of the dark north-facing
  left wall and the sunlit right wall. A render from the cirque floor shows that junction as one line: north-facing
  rock (facing 0–10°) gives way to rock facing 35–60° at 5374, 7183 at 1810 m and at 5371, 7174 at 1890 m. Twenty
  metres in front of its foot, at the same easting, is the flat patch of 151 m² at 5373, 7203 (1780–1789 m): the
  bivy ledge. The first pitch climbs "5.6 ledges and face" from there into the corner. So the start is at 5373,
  7203, ±10 m, on two sources that agree (the photo topo and the text) and a feature found in the lidar.

  ![Rainbow Wall from the cirque floor, lidar render](juniper-trial/rainbow-wall-from-cirque.jpg)

  *Lidar from the cirque floor, plain and draped with the 2015 aerial. The corner is the edge between the dark wall
  and the pale one; the ledge is on the ground in front of its foot, and the hand-set point is under the dark wall.*
- **The hand-set point** is 27 m from the ledge's centre, 13 m from its edge and 24 m from the corner's foot, at the
  foot of the north-facing wall left of the corner. That is one of the standard's "sources that disagree", by a
  little. It may be worth telling RRB (the user's call).
- **Does it matter for the sun?** Hardly: from the ledge 0.0 / 1.0 / 6.8 h, from the hand-set point 0.0 / 0.8 /
  6.0 h on Dec 21 / Mar 20 / Jun 21.
- **Sun, against the one verified note in Juniper.** RRB (verified by a maintainer, 2026-11-06): October to March,
  "a little morning sun on the mid and upper wall, then shade all day"; April, shade around 11:30. Ours by thirds of
  the wall's height, low / middle / top: Dec 21 0.0 / 0.1 / 0.7 h, Mar 20 1.0 / 2.2 / 3.4 h, and the wall is never
  half lit on either date. This is the best independent check in the trial and it agrees.
- **Edge of the terrain.** See below: no effect.

### Brownstone Wall: needs a registered photo
![Brownstone Wall](juniper-trial/brownstone-wall.jpg)

*Left: 2024 aerial with the steep band around the unedited points. Right: 5 m contours of the middle of the wall;
the pink band running left to right is the north side of the big gully.*

- **What is there.** A steep band 580 m long facing about 127°, with a deep gully through it at 7740 north. RRB's
  text puts the Hourglass, a 150 m pillar, just left of that gully, with Time's Up on its left and The Nightcrawler
  on its right. Two unedited points sit 13 m apart on low-angle rock in front of the band, the right way round.
- **With the photos.** One photo topo shows Time's Up and The Nightcrawler on the Hourglass, taken from Crimson
  Chrysalis 600 m away. The Hourglass is slimmer than the text suggests: about 15 m wide between the two lines, with
  The Nightcrawler's deep chimney on its right. The two starts are on pale low-angle rock below it, about 35 m
  apart, Time's Up left and lower, The Nightcrawler right. A second photo from the same place shows the whole right
  half of the wall with Armatron.

  ![Brownstone Wall from Cloud Tower, lidar render](juniper-trial/brownstone-wall-from-cloud-tower.jpg)

  *Lidar from 1780 m on Crimson Chrysalis, plain and draped with the 2024 aerial. Yellow marks are the face's foot
  every 50 m; red marks are RRB's unedited points.*
- **What the render settles.** The great cleft, the steep left side and the rounded right-hand summit match the
  photo, so the Hourglass is in the 70 m between a groove at 7674 north and the cleft at 7742, and RRB's two points
  lie on the low-angle rock below that stretch. It does not settle which 15 m is the pillar: at this range the
  lidar's ribs are too soft to tell apart. RRB's points are 13 m apart where the photo has about 35 m, so at least
  one is off by 10–20 m. The start stays at ±25–30 m.
- **Armatron**, placed roughly from the wide photo by scaling between the cleft and the summit: near 5660, 7830 on
  the slabs at the right, ±30 m. Its page's GPS is 16 km away. Not verified.
- **Wall.** Radius 150 m, height 230 m: 20,989 cells, 1617–1823 m. It crosses the gully into the broken right half,
  so it is "the steep band near the Hourglass", not a face with known ends.
- **Sun.** The best match after Rainbow Wall. RRB's text for Time's Up: morning and early-afternoon sun most of the
  year, but from late fall through winter "at most an hour of sun on the upper pitches". Ours at the unverified
  point: Dec 21 0.9 h on the line (lower half 0.5, upper half 1.7), Mar 20 7.2 h with half the line lit until 14:00.

### Rose Tower: needs a registered photo
![Rose Tower](juniper-trial/rose-tower.jpg)

*Left: 2024 aerial with the south face along the gully. Right: facing direction; blue faces south-west, magenta
faces west.*

- **What is there.** The tower's south side is a band 180 m long above the approach gully, facing about 192°. RRB's
  area pin is at its foot. The text gives "a low-angle ramp in the gully left of the tower, easy to walk past" and
  "a rounded buttress just up and left of a deep recess".
- **With the photo.** The photo topo was taken from the approach, below and south-east of the tower. The line
  starts at the tower's lower left in a dark recess, where the gully-side face ends near the gully's mouth, and
  follows the left side to the summit.

  ![Rose Tower from the approach, lidar render](juniper-trial/rose-tower-from-approach.jpg)

  *Lidar from the approach, plain and draped. Yellow marks are the lowest points of the south face 40 and 60 m right
  of the area pin; the marks further up the gully are hidden behind the tower's edge, as the start is not.*
- **What the render settles.** The start is at the lower, eastern end of the gully-side face, not near the area pin:
  about 50–90 m down the gully from it, near 6065–6100, 7990–8010. The camera's place is a guess and nothing in the
  photo fixes it, so ±30 m, and it is one source.
- **Wall.** Radius 90 m, height 220 m: 5,774 cells, 1427–1587 m, 160 m high against 183 m of rope; the dome lies back
  above.
- **Sun.** RRB's note (modelled): morning sun, shade around 2 pm. Ours: on Dec 21 half lit 06:55–12:25 and the last
  sun at 13:45. Without a start, the honest route answer is a range: 3.6–6.8 h on Dec 21 across the face.

## The aerial image (a finding of its own)
![Seven flights over Ginger Buttress](juniper-trial/aerial-flights-ginger-buttress.jpg)

*Ginger Buttress, 350 m across, in each flight: 2010, 2013, 2015, 2017 (top), 2019, 2022, 2024 (bottom).*

`tools/route_match/fetch_naip.py` asks a USGS service that serves one mosaic. For this canyon it is the flight of
2022-06-11, flown late in the day: Ginger Buttress, Cloud Tower, Rainbow Wall and Brownstone Wall are in shadow, and
nothing can be checked on them. A public catalogue lists seven flights of the same public-domain imagery. The
2024-05-16 flight (0.6 m) has morning light and was used for every east- and south-facing wall; 2015-05-29 (1 m) is
under a high sun and was used for Rainbow Wall. Tall walls lean or smear in these images (the 2019 flight most of all),
so positions were read at the foot of the rock only.

Kept as a tool: `tools/route_match/fetch_naip_flights.py <name> <xmin> <ymin> <xmax> <ymax>`. The Juniper images are
cached in `data/naip/juniper_<year>.jpg` (gitignored).

## Edge of the terrain (Done when: edge)
Rainbow Wall's hand-set point is 735 m from the south edge of `data/pc_local.tif`. A second 1 m grid was fetched,
3.2 km square and centred on the wall, so its south edge is 860 m further away
(`pipeline/fetch_dem.py 36.109937 -115.495683 1600 …`, 15 s). Rainbow Wall was built on both with the same far
terrain and the same 9,065 points.

| Direction from the wall | Mean skyline | Largest difference between the two builds |
|---|---:|---:|
| East to south-east (90–150°) | 40° | 0.0° |
| South (150–210°) | 66° | 0.0° |
| South-west to west (210–270°) | 67° | 0.4° (one storage step) |
| North-west to north-east (270–90°) | 19° | 1.2°, in 873 of 1.6 million point-directions |

Sun hours on Dec 21, Mar 20 and Jun 21 are identical at every point (largest change 0.00 h). To the south the wall's
skyline is its own rim, 66° up and a few hundred metres away; the lidar's edge is far beyond anything that sets it.
The small differences to the north come from the second grid being smaller on that side, not from the south edge.
The same will hold for any north-facing wall. It should be asked again for a south-facing wall near an edge.

## Cost (Done when: cost)
Machine time, from the session's own clock, and approximate counts; a person doing the same by hand would take
many times longer.

| Step | Time | Tool calls | Views looked at | What was slow |
|---|---:|---:|---:|---|
| Setup, bundle, canyon overview | 5 min | 14 | 3 | nothing |
| Ginger Buttress | 7 min | 22 | 9 | finding out the aerial was in shadow and getting other flights; defining "toe"; seeing that it is two faces |
| Rainbow Wall (with the edge check) | 7 min | 14 | 5 | the corner: three ways of locating it in plan, none clean, and the one chosen was wrong |
| Jackrabbit Buttress | 2 min | 4 | 2 | nothing; the boulder was obvious |
| Cloud Tower | 2 min | 4 | 2 | nothing once "top of the ramp" was read as a profile along the wall's foot |
| Brownstone Wall | 1 min | 3 | 2 | stopped early: no feature to find |
| Rose Tower | 1 min | 2 | 1 | stopped early: no coordinate and no feature |
| Faces, builds, sun numbers for all | 5 min | 12 | 4 | choosing each face's anchor, radius, height and tolerance by trial |
| Route pages (two batches, 15 loads) | 1 min | 2 | – | nothing |
| Photo topos, five areas | 8 min | 15 | 13 | writing a renderer with a free camera; guessing where each photo was taken from |

- **Not possible by eye:** the Hourglass and Olive Oil's start to better than ±25–30 m, even with the photos.
- **Slow because no tool exists:** nine throwaway scripts were written (a map with points and face cells over the
  aerial or a facing-direction map, a contour plan, the edge between two faces, flat patches, the selection's
  facts, sun hours per face and route line, the two-build comparison, aerial flights, a render from any camera
  with positions read off its pixels). The first and the last are the ones every area needed.
- **Cheap:** building. Seven faces, 23,000 points, 30 s on this machine. Sizes 0.13–1.09 MB gzipped per face.
- **What a mistake cost:** Rainbow Wall's start was first reported as unverifiable, from a plan-view reading that was
  20 m wrong. One render from the photo's side took a minute and reversed it. Look from in front before measuring
  from above.
- A second canyon like this one, with the tools and the photos in hand, looks like 5–10 minutes of machine time per
  area plus the user's look at each outline.

## Recommendation

**Which areas to publish** ([juniper-publish](../tasks/juniper-publish.md)):
1. **Ginger Buttress, as two faces**, with Unimpeachable Groping on the east face and Ginger Cracks on the prow
   between them (The Life Aquatic and Power Failure can go on too: their points are as well supported).
2. **Jackrabbit Buttress, south face**, with Smooth Operator.
3. **Cloud Tower, north face**, with Crimson Chrysalis.
4. **Rainbow Wall**, with The Original Route starting at the ledge under the corner (635373, 3997203), not at RRB's
   point. The user should look at this one: it sets a photo topo and a text against a hand-set coordinate 27 m away.
5. **Brownstone Wall and Rose Tower: hold** until [juniper-photo-verify](../tasks/juniper-photo-verify.md). Their
   walls are drawn and their sun numbers agree with what climbers write, so they could be shown as walls with no
   route, if the user wants walls without a verified route on the site at all.

**What to change in the standard** ([verification-standard](../tasks/verification-standard.md)):
1. **Name the feature source properly.** "A feature located by us in the lidar or in a dated aerial flight, tied to
   the route by someone's written description." Record the feature, how it was found, and whose text ties it.
   List what works (toes, boulders over about 8 m, cols, water streaks, ledges) and what does not (pillars and
   corners on rock steeper than about 80°, unless seen in a render from in front).
2. **Say what "a photo matched to the lidar" means.** Two grades came out of the trial: read by eye against a render
   (good to ±10–15 m only where the line starts at a feature the lidar has; otherwise ±25–30 m and not a pass), and
   registered with a solved camera (not done here). Record which, and the error bar.
3. **Three kinds of RRB coordinate, not two:** set by hand (strong, ±15 m on sunlit rock, up to 27 m here on a wall
   in shadow); not marked approximate but never edited (weak, origin unknown, not OpenBeta's); and a copy of the
   area pin, flagged or not (not a source). The test for the last is equality with the pin, not the flag.
4. **Route-page GPS:** weak, and not independent of RRB's unedited points. Check first that it is inside the canyon
   and is not the area point.
5. **Say what happens when a third source disagrees.** Rainbow Wall has two that agree and a strong one 27 m away.
   Proposed: verified, with the outlier recorded in the evidence and the route's sun computed at both places (here
   they differ by 0.2 h in March and nothing in December).
6. **Independence:** when the text and the coordinate come from the same people (Ginger Cracks before the photo),
   allow it, label it "weakly independent", and replace it when a photo arrives.
7. **Walls are faces.** An area can have several, and a wall is verified per face. Replace "height at least the
   longest route's length" with "covers the anchor route from its start to its top": rope length is not height, and
   several areas list routes that carry on to a summit 500 m above. A route on the edge of two faces (Ginger
   Cracks) needs a line, not a face.
8. **The aerial check needs a flight in which the face is lit.** Record the flight's date in the evidence.

**Which tool to build first:** [area-check-tool](../tasks/area-check-tool.md): the map-and-measure view that every
area needed several times, and the render from a chosen viewpoint with ground positions read off it, which is what
settled Rainbow Wall and Cloud Tower. Second, [face-outline-control](../tasks/face-outline-control.md), because the
automatic selection cannot be trusted to stop at the wall and Ginger Buttress cannot be published without two
faces. Third, [photo-registration](../tasks/photo-registration.md): Brownstone Wall and Rose Tower wait on it, and
so will every start that is not at a feature the lidar shows.

**For other tasks** (to apply on main at merge):
- [topo-photos-from-trip-reports](../tasks/topo-photos-from-trip-reports.md): its photos were used here as soon as
  they appeared. Best for registration in Juniper: the Armatron photo (whole right half of Brownstone Wall with
  skyline, viewpoint and time stated), the Unimpeachable Groping and Ginger Cracks photos (whole east side of the
  mountain). The Hourglass photo is a telephoto with no skyline; the Olive Oil photo has little to fix the camera.
- [canyon-data-model](../tasks/canyon-data-model.md): a face needs its own anchor that is not a route's start, and
  routes need a position in the world, not only `u` on one face: Ginger Cracks runs up the edge between two faces.
- [route-topo-lines](../tasks/route-topo-lines.md): the first-30 m box differs from the full line by up to 2.7 h
  here (Crimson Chrysalis, Mar 20).
- [calibrate-with-climbers](../tasks/calibrate-with-climbers.md): photos with a stated time are observations. Two
  here (Brownstone Wall, 12:30 pm on Sept 1) agree with the model. Ask for a June morning on Crimson Chrysalis; it
  separates "as measured" (half lit until 13:25) from "vertical" (11:05).
- [juniper-local-knowledge](../tasks/juniper-local-knowledge.md): the most useful things the user could add are
  where The Nightcrawler and Olive Oil start, and a look at the Rainbow Wall answer.
- `tools/route_match/fetch_naip.py`: point its users to `fetch_naip_flights.py` when the wall is in shadow.
- Giving back to RRB (the user's call): the toe, streak and boulder checks support their hand-set points; their
  Original Route point looks 24–27 m left of the start; their unedited points for Time's Up and The Nightcrawler
  are closer together than the photo shows.

## Not verified, and limits
- No photo was registered. Every photo match is by eye against a render from a guessed viewpoint.
- Nobody has stood at these places for this trial.
- Feature positions in the aerial image were read by eye (the water streak's foot to about ±3 m).
- Route lines are straight strips up from the start. Ginger Cracks follows the prow; The Original Route leaves the
  corner for terraces to the right halfway up.
- Face limits to left and right are choices. Ginger Buttress's were compared with photos of the whole formation;
  Brownstone Wall's and Rose Tower's are first guesses.
- Sun numbers are direct sun, clear sky, steepness as measured (median 62–75° on these faces). In June the forced
  vertical variant is 1–2 h lower on every face; in December it makes no difference.
- RRB's sun notes for Juniper are modelled except Rainbow Wall's, so agreement with them is weak evidence.
- Jackrabbit Buttress's start has no photo behind it (no topo of Smooth Operator was found); it rests on the
  hand-set point and the boulder.

## Scratch configuration
The walls of the scratch copy of `walls.json` (region and defaults as in `pipeline/walls.json`, same terrain files).
Anchors are face anchors, not route starts.

```json
[
 {"id": "gb-east", "name": "Ginger Buttress, east face", "lat": 36.110821, "lon": -115.487699, "radius": 70, "depth": 130, "height": 260, "aspect_tol": 45},
 {"id": "gb-north", "name": "Ginger Buttress, north-east face (right of the prow)", "lat": 36.111474, "lon": -115.48802, "radius": 55, "depth": 150, "height": 280, "aspect_tol": 45},
 {"id": "rw", "name": "Rainbow Wall", "lat": 36.109987, "lon": -115.495947, "radius": 230, "depth": 200, "height": 340, "aspect_tol": 75},
 {"id": "jr-south", "name": "Jackrabbit Buttress, south face", "lat": 36.114288, "lon": -115.48961, "radius": 125, "depth": 250, "height": 230},
 {"id": "ct-north", "name": "Cloud Tower, north face", "lat": 36.112506, "lon": -115.4891, "radius": 45, "depth": 150, "height": 310, "aspect_tol": 60},
 {"id": "bw-hourglass", "name": "Brownstone Wall, around the Hourglass", "lat": 36.114383, "lon": -115.494986, "radius": 150, "depth": 200, "height": 230},
 {"id": "rt-south", "name": "Rose Tower, south face", "lat": 36.117422, "lon": -115.488639, "radius": 90, "depth": 200, "height": 220}
]
```

Build output (`build_walls.py`, 30 s for all seven):

| Face | Faces | Points | Face (m) | Sun Dec 21 | Sun Jun 21 | kWh/m² Dec 21 | kWh/m² Jun 21 | MB gz |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| gb-east | 67° | 1,046 | 141×264 | 2.3 h | 7.7 h | 1.43 | 5.45 | 0.13 |
| gb-north | 54° | 815 | 82×254 | 0.4 | 7.7 | 0.62 | 4.81 | 0.13 |
| rw | 31° | 9,065 | 455×351 | 0.2 | 7.1 | 0.63 | 4.55 | 1.09 |
| jr-south | 155° | 3,838 | 252×222 | 3.0 | 9.1 | 2.40 | 5.96 | 0.51 |
| ct-north | 20° | 1,632 | 92×305 | 0.4 | 6.9 | 0.62 | 4.15 | 0.23 |
| bw-hourglass | 110° | 5,231 | 302×208 | 2.5 | 8.8 | 2.28 | 6.02 | 0.72 |
| rt-south | 200° | 1,441 | 181×161 | 5.0 | 7.7 | 3.76 | 5.29 | 0.24 |

Route starts used for the sun numbers (UTM 11N): Ginger Cracks 636106, 3997364; Unimpeachable Groping 636114,
3997299; Smooth Operator 635936, 3997679; Crimson Chrysalis 635985, 3997485 (the col); The Original Route 635397,
3997190 (hand-set) and 635373, 3997200 (the ledge); The Nightcrawler 635467, 3997682 and Time's Up 635467, 3997669
(both unverified).

## Data and licences
- Terrain: USGS 3DEP lidar and 1/3″ DEM, public domain. The extra Rainbow Wall grid was scratch and is not kept.
- Aerial imagery: USDA NAIP, public domain, seven flights 2010–2024, in `data/naip/juniper_<year>.jpg`.
- Red Rock Beta: the cached bundle, and 16 CC0 photos for Juniper fetched once with 1.5 s spacing into
  `data/photos/rrb/juniper-canyon/` (all checksums match the bundle; 5.9 MB). Useful ones: Ginger Buttress 03 (the
  base right of Ginger Cracks with two lines drawn) and 04 (the whole formation), Jackrabbit Buttress 01. Ginger
  Buttress 05 is a film still labelled CC0: don't reuse it. Credit "Red Rock Beta (CC0)" where their hand-set
  coordinates are evidence.
- OpenBeta: one GraphQL query for 16 climbs, CC0.
- Published route pages: 15 page loads, read for GPS and the start's description; nothing copied but coordinates
  and short paraphrases.
- Trip-report photo topos: fetched by the sibling task, not by this one; read from `data/photos/trip-reports/juniper/`
  as a private reference (eight overlay photos looked at). None is committed, and no author is named here.
