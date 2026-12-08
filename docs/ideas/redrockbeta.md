# Red Rock Beta's open data for Pine Creek: what it gives us

Findings of [redrockbeta-explore](../tasks/redrockbeta-explore.md) (2026-12-08), for the
[photo-topos](../tasks/initiatives/photo-topos.md) initiative. Comparison page with figures and links to check against:
https://claude.ai/artifact/FvTRfoaeXhhAXfpfX2fB3m (private to the user; share from claude.ai if wanted).

## In short
- **Route lists are the useful part.** Every one of our 8 walls maps to a Red Rock Beta (RRB) area. They list 210 routes on
  those walls (Stick Gully's two areas included), each with left-to-right order, grade, stars (climber ratings from published route pages),
  pitches and length, and a written start for most. That replaces piecing lists together from theCrag.
- **Precise starts are few.** 12 of 286 Pine Creek routes with coordinates aren't `approx`. The 5 on Dark Shadows Wall
  were set by hand by an RRB maintainer and sit at the wall's foot, in our order. They make useful second opinions at
  about ±10–15 m, but they're not control points for photo registration. The rest are leftovers from the OpenBeta seed, and
  Birdland's is 43 m from ours and not independent.
- **Photos are a dead end for registration on our walls.** 80 CC0 photos in Pine Creek, nearly all climbers
  mid-pitch. Only Stickler Tower (part of our Stick Gully) is shown whole. The user's guidebook photos and theCrag
  stay the source.
- **Their shade feature exists and agrees with ours.** Each area and route page has a "Sun & shade" section: a
  hand-written note per month range, and a lidar shade map with a time slider. On all 8 walls their notes match our
  hours. Today's timelines end within 0–40 min of ours, except Mescalito East (see below). Their method is coarser,
  so this is a free independent check of our model, not a competitor that does the same thing.

- **It doesn't locate routes** (follow-up analysis, same day; section "How much route position matters"). A route's
  sun hours are only better than the wall average once its position is known to about ±20 m, and the route's full
  height matters as much as its sideways position. RRB's coordinates and left-to-right order can't give ±20 m. Its
  lengths fix the height part, and its text gives zones of about ±30–40 m. So the importer is small and not urgent.
- **Usability: theirs is better for the common task.** Any route in Red Rock is found by name, with a plain-words
  answer beside the rest of the beta. Ours covers 8 walls with 7 routes placed. What ours adds only shows inside a
  wall, so it depends on route positions.

## Access (Done when 1)
- `curl -A "Mozilla/5.0 (compatible; route-research)" https://redrockbeta.com/data/bundle.json`, fetched once into
  `data/rrb/bundle.json` (gitignored), with headers in `data/rrb/headers.txt`. 20,016,304 bytes,
  `generatedAt: 2026-12-08T04:41:41.225Z`, `schemaVersion: 0.1.0`, etag `5e08d9b4b46d277342ae2f70e26cdb0a`.
- Top level: `counts`, `places` (1,123), `climbs` (5,918), `hikes` (398), `peaks` (249), `access` (138 parking or
  trailhead points). The bundle has no licence field of its own. Every `media[]` item carries
  `license: "CC0-1.0"` and a `credit`. The site states that route facts are CC0. Beta used with an author's
  permission is excluded from the downloads; the bundle's `betaBy` names who contributed each page's beta (Red Rock
  Beta itself and three individual climbers).
- Per-area files weren't needed. The bundle has everything, including `exposure`.
- Place fields: `areaType`, `elevationM`, `coordinates` (most `approx`), `description`, `exposure`, `approach`,
  `access`, `closures`/`effectiveClosures` (e.g. the Mescalito raptor closure Feb–Jun), `links` (guidebook pages),
  `media`, `openBetaId`.
- Climb fields beyond those listed in the task: `discipline`, `grade.yds`/`sortKey`, a stars source and an id for the published route page,
  `links` (that route page, guidebooks with page numbers, blogs), `trad.gearFacts.rack`, `descentFacts` (rappels and rope
  length), `edits[]` (who changed which field, when), `provenance` (e.g. `openbeta_seed`), and `exposure` on 59
  routes.

## Coverage (Done when 2)
| Our wall | RRB area (path under `red-rock/pine-creek-canyon/`) | Routes | 3+ pitches | Precise starts | RRB pin → our wall cells |
|---|---|---:|---:|---:|---:|
| dark-shadows | `mescalito/dark-shadows-wall` | 18 | 12 | 5 | 0 m |
| brass-wall | `brass-wall` | 50 | 10 | 1 | 0 m |
| flight-path | `flight-path-area` | 26 | 2 | 0 | 1 m |
| stick-gully | `stick-gully` + `stick-gully/stickler-tower` | 29 + 6 | 8 + 3 | 0 + 1 | 2 m, 6 m |
| mescalito-east | `mescalito/east-face` | 25 | 12 | 1 | 3 m |
| magic-mountain-north | `magic-mountain/north-face` | 27 | 15 | 0 | 16 m |
| straight-shooter | `straight-shooter-wall` | 10 | 1 | 1 | 1 m |
| challenger | `challenger-wall` | 19 | 9 | 0 | 0 m |

Measured with a scratch script that imports `build_walls.select()` and takes each RRB point's distance to the
nearest selected cell. Most of our anchors are the same OpenBeta points as their area pins.

Rock shared across areas (their area pins or precise starts within ~15 m of our cells):
- **Out of Control Area → our Brass Wall.** The precise start of Out of Control lands on our Brass Wall cells at
  u −83, 64 m above the wall's foot: our selection includes that upper tier. Its 10 routes are on rock we call Brass
  Wall.
- **The Hog Wart → both Flight Path and Stick Gully** (0 m from each). Those two walls of ours overlap there.
- **Beer and Ice Gully → Straight Shooter** (9 m); **Little Joe → Magic Mountain North** (13 m); Crabby Appleton is
  60 m off Magic Mountain North.
- **Mescalito Southeast Buttress / South Face** pins are 14 m and 32 m from our Mescalito East cells. Cat in the
  Hat's precise start is 38 m away, up its gully, so it's on another face.
- The reverse case: RRB's Mescalito area pin lands on our Dark Shadows and Mescalito East cells. The Dark Shadows
  Wall page covers routes that top out on Mescalito's summit (Heart of Darkness, Dark Shadows (Full)), above our
  wall's cells.

## Routes per wall and the big trad shortlist (Done when 3)
Full left-to-right tables per wall (index, grade, discipline, stars, pitches, length, per-pitch lengths, precise flag)
are in the appendix [redrockbeta-routes.md](redrockbeta-routes.md), generated from the bundle. Field completeness on our 8 walls (210 routes in the 9 matched areas, Stickler Tower included):
`leftRightIndex` 209, `totalM` 205, `pitchCount` 198, `pitches[]` 83 (all lengths given: 48), `content.location`
174, description 206, descent 161, stars 180. For the 72 routes of 3+ pitches: 62 have `pitches[]`, 32 have all
pitch lengths (30 of those sum to `totalM` within 10 %), and 60 have a written start.

**Proposed shortlist (for the user to confirm).** Rule: Pine Creek trad, 3+ pitches and 100 m or more, at least
3.3 stars, a few per wall, plus Cat in the Hat for popularity.

| # | Route | Grade | Stars | Pitches | Length | Our wall | Order on wall |
|---|---|---|---:|---:|---:|---|---:|
| 1 | Dark Shadows (+ Full, 10 p, 305 m) | 5.8 | 3.6 | 4 | 107 m | dark-shadows | 8 |
| 2 | Risky Business | 5.10c | 3.8 | 4 | 122 m | dark-shadows | 3 |
| 3 | Excellent Adventure | 5.11b | 3.8 | 3 | 122 m | dark-shadows | 4 |
| 4 | Dream Safari (starts high) | 5.11- | 3.6 | 4 | 107 m | dark-shadows | 5 |
| 5 | Birdland | 5.7+ | 3.5 | 6 | 183 m | brass-wall | 9 |
| 6 | Super S | 5.9+ | 3.1 | 5 | 183 m | brass-wall | 39 |
| 7 | Community Pillar | 5.9 | 3.5 | 8 | 213 m | magic-mountain-north | 4 |
| 8 | Saucerful of Secrets | 5.11+ | 3.5 | 5 | 140 m | magic-mountain-north | 6 |
| 9 | Chocolate Flakes | 5.10+ | 3.3 | 4 | 137 m | magic-mountain-north | 7 |
| 10 | Challenger | 5.10d | 3.6 | 4 | 171 m | challenger | 3 |
| 11 | Adventure Punks | 5.10d | 3.6 | 5 | 168 m | challenger | 9 |
| 12 | Jupiter II | 5.11+ | 3.5 | 5 | 152 m | challenger | 5 |
| 13 | The Walker Spur | 5.10b/c | 3.3 | 3 | 168 m | mescalito-east | 5 |
| 14 | Bloodline | 5.10+ | 3.3 | 4 | 146 m | mescalito-east | 19 |
| 15 | Cat in the Hat | 5.6 | 3.1 | 6 | 160 m | none (Mescalito SE Buttress) | – |

Super S (3.1) is in place of a third Brass Wall route because it's the wall's only other 5-pitch classic. Routes
that rank higher but aren't on our walls: Jet Stream (5.13a, 4.0) and Drifting (5.11c, 4.0) on Jet Stream Wall,
Fear and Loathing (5.10d, 3.7) in Gemstone Gully. Stars are averages of climber ratings without vote counts, so "most climbed" is a
guess. Tick counts on the published route pages would settle popularity. The biggest Red Rock classics (Crimson Chrysalis, Cloud
Tower, Ginger Cracks, Olive Oil) are in Juniper Canyon, not Pine Creek.

## Precise starts (Done when 4)
Projected with `tools/route_match/facade.py` plus a scratch `pts.py` (DEM slope at the point, height above the wall's
foot at that `u`, distance to the nearest wall cell):

| Route (wall) | Source of point | u (theirs) | u (ours) | Height vs wall foot | To wall cell | Where |
|---|---|---:|---:|---:|---:|---|
| Parental Guidance (DS) | maintainer, 2026-12-02 | −43 | – | −4 m | 10 m | base |
| Risky Business (DS) | maintainer, 2026-12-02 | −32 | −15 | −1 m | 6 m | base |
| Excellent Adventure (DS) | maintainer, 2026-12-02 | −21 | −10 | +1 m | 1 m | base |
| Dark Shadows (DS) | maintainer, 2026-12-02 | −8 | 0 | +1 m | 10 m, 16 m in front | base (on "the big boulder at the base") |
| Slot Machine (DS) | maintainer, 2026-12-02 | −3 | (shares DS start) | +6 m | 0 m | base / first metres of slab |
| Birdland (Brass) | OpenBeta seed | +5 | −38 | +4 m | 0 m | base, but 7 m from the OpenBeta wall pin |
| Out of Control (Brass) | OpenBeta seed | −83 | – | +64 m | 0 m | base of the upper tier |
| Cookie Monster (Mesc. East) | OpenBeta seed | −64 | – | +43 m | 0 m | raised start ("scramble up toward the middle") |
| Cat in the Hat (+ Full) (SE Buttress) | OpenBeta seed | −80 | – | +37 m | 38 m | off our wall, top of its gully |
| Straight Shooter | OpenBeta seed | −1 | – | +1 m | 2 m | base, at our anchor |
| River Styx (Stickler Tower) | maintainer, 2026-10-28 | −56 | – | +25 m | 9 m | base of the tower |

- **Order agrees.** Along Dark Shadows Wall, `leftRightIndex` 1, 3, 4, 8, 12 maps to u −43, −32, −21, −8, −3:
  monotonic, and the same order as ours.
- **Spacing doesn't.** Their Risky Business is 24 m left of their Dark Shadows. Their own text says "about 50 ft
  left" (15 m), which is our placement. Their coordinates look picked from imagery at roughly ±10 m.
- **Birdland:** their point is inherited from the OpenBeta seed and is essentially the OpenBeta wall pin (7 m away,
  which is our anchor). Ours came from matching a published photo topo. Treat theirs as not evidence.
- **Good enough to anchor routes?** Only the five maintainer-set Dark Shadows Wall points, as a second source at
  ±15 m. They sit on gravel or boulders at the foot, not on distinctive rock, so they're poor control points for
  [photo-registration](../tasks/photo-registration.md), which needs features visible in a photo (notches, gully
  tops, edges). No precise start exists on Magic Mountain North, Challenger or Flight Path.
- **Giving ours back:** worthwhile for Dark Shadows Wall (our Risky Business, Excellent Adventure and Sandstone
  Sandwich spacing matches their own written distances better than their points do) and Birdland. It's the user's
  call.

## Order and lengths as constraints (Done when 5)
- `leftRightIndex` is an order, not a spacing. Fractional values (8.5, 13.5, 5.9375) mark routes squeezed in later.
  On Dark Shadows Wall it agrees with ours and with the lidar (monotonic in u). On Brass Wall, Birdland is 9 and
  Spectrum 12, which fits our note "Spectrum starts just right of Birdland", but Tinkerbellfusse and Bird Cage sit
  between them. On Magic Mountain North, Community Pillar is 4 of 24.
- What text gives: of the 72 routes of 3+ pitches on our walls, 38 have a written start that names a neighbouring
  route, 15 give a distance ("about 50 ft left of…"), and 21 start raised or after a scramble. 69 of 72 descriptions
  mention left, right or a traverse, so straight-up lines are rare.
- **Broad-brush lines with little hand work: partly.** Place a few anchor routes per wall from photos. Interpolate
  the others' start `u` by order between anchors, refined by written distances. Run the line up the fall line for
  `totalM`, with pitch ticks from `pitches[].lengthM` where given (32 of 72). That gives an `approx` band (±20 m),
  which is fine on open face such as Dark Shadows' lower wall or Brass Wall's slabs.
- **Where it fails:** routes that start high or link others (Dream Safari, Heart of Darkness, Extra Credit, Dark
  Shadows (Full) to the summit), shared starts (Dark Shadows, Chasing Shadows, Edge Dressing, Slot Machine), traverses,
  routes in corners and chimneys (Community Pillar, Honeycomb Chimney: one side lit, one not), long walls with only
  one anchor (spacing errors grow with distance: their own DS spacing is 2× ours), and walls where the RRB area spans
  more than our wall (Out of Control on Brass Wall).

## Photos (Done when 6)
80 Pine Creek media items (11 on areas, 69 on routes), downloaded with 1.5 s spacing into `data/photos/rrb/<area>/`.
All 80 sha256 match the bundle, 31 MB in total. Mostly 1200×1600 or 1125×1500 phone photos, all `CC0-1.0`, credited
to RRB contributors. Every one was looked at on contact sheets:
- **Area photos of our walls:** Brass Wall 21–25 (climbers in cracks, a tree, an overhang), Straight Shooter 01–02
  (crack close-ups), Dark Shadows Wall 03 (climber in the corner), Stickler Tower 01 (the tower from the approach).
  Only Stickler Tower shows a whole formation with skyline.
- **Whole-formation photos elsewhere:** Jet Stream Wall 05 and 06 (whole wall from across the canyon, labelled lines
  for 20% and Airhead: the best registration candidates in the set), Mescalito South Face 01 and 05.
- **Route lines or labels drawn (12):** Brass Wall 01, 08, 10, 11, 17, 20 (yellow dashed, single pitches, from the
  base); Mescalito East 07 (Ebony Way); Mescalito South Face 03 (labels) and 04 (Flight of Floki, two lines); Jet
  Stream Wall 04, 05, 06. Approach lines: South Face 02 and Gemstone Gully 01.
- **Don't reuse:** `challenger-wall/01.jpg` is a still from a TV series and `gemstone-gully/01.jpg` is a Google
  Earth screenshot, both labelled CC0.
- **Usable for registration on our walls:** Stickler Tower 01 only (part of stick-gully). Close-range route photos
  with lines (Ebony Way, Table Greens) might place one pitch each after a hard solve; not worth it.

## Their shade feature (Done when 7)
- **Where:** not on `/map`. That page has Satellite/Topo/Terrain, a 3D view, USGS lidar contours and a "Shade"
  toggle that colours ground steeper than 30°. The sun feature is the **"Sun & shade" section of every area page**
  (`/area/…#sun-shade`) and a summary on route pages. It shows:
  1. A written "typical exposure" (`exposure` in the data): pattern per month range ("morning-sun: Shade arrives
     early afternoon", Oct–Apr), some with clock times ("Sun about 7 AM–3 PM") and aspect. The source is `original`
     (hand-written, `verified` by one maintainer) or `modeled` / `modeled-community` (terrain estimate, unverified;
     the page says "Terrain estimate with community context").
  2. A shade map: Today / Midwinter / Spring-fall / Midsummer or any date, a time-of-day slider, shadows drawn on
     satellite imagery, a 3D toggle, sunrise and sunset, and a bar per wall: "Sun until 3:00 PM, then shade",
     "Shade all day".
- **How it's computed** (read from `/assets/shade.worker-*.js` and `ShadeMap-*.js`): Terrain-RGB DEM tiles from their
  own `/dem/{z}/{x}/{y}.webp` at zoom 15 (about 3.9 m per pixel here), plus a "far" grid two zooms coarser over a
  `ridgeBounds` box. For each sample point, ray-march toward the sun; shaded if terrain rises above the ray. Sample
  points are the area's route coordinates (mostly one approx pin), lifted 2 m above the ground. The bar is the share
  of points lit. No face normal, no sky-view or energy, no skyline beyond the loaded tiles. Their own caveat is that
  overhangs, roofs, corners and trees aren't modelled. Their sun position is a short low-precision formula.
- **Compared with ours today (2026-12-08):**

  | Wall | Theirs | Ours (≥50 % of wall lit) | Ours at their pin |
  |---|---|---|---|
  | Dark Shadows | shade all day | shade all day | shade all day |
  | Brass Wall | sun until 2:05 PM | 6:45 AM–1:55 PM | to 2:00 PM |
  | Flight Path | sun until 12:45 PM | to 12:45 PM | to 12:50 PM |
  | Stick Gully | 8:35 AM–12:40 PM | 8:10 AM–1:10 PM | 9:05 AM–12:40 PM |
  | Stickler Tower | 7:55 AM–12:40 PM | (part of stick-gully) | – |
  | Mescalito East | 9:40–10:15 AM | shade all day | shade all day |
  | Magic Mtn North | shade all day | shade all day | shade all day |
  | Straight Shooter | sun until 3:00 PM | to 2:20 PM | to 2:55 PM |
  | Challenger | shade all day | shade all day | shade all day |

  The one disagreement, Mescalito East, is a mid-morning window at their pin. Our upper third gets about 2.8 h of
  early sun in December, but the wall as a whole stays under half lit. Worth a timestamped photo.
- **Their written notes vs our month hours** (15th, Oct–Apr, whole wall; scratch `oursun.py`): Brass Wall 6.6–8.5 h,
  sun to about 14:00 ("morning sun, shade early afternoon"); Flight Path to 12:40–14:10 (same); Stick Gully /
  Stickler Tower 8–9 AM to 1–3 PM ("9:30 AM–1 PM", "10 AM–2 PM"); Mescalito East 1.3–1.8 h Nov–Jan rising to 6.2 h in
  April, sun until about noon ("mostly shade, morning sun in Mar–Apr, shade around midday"); Magic Mountain North
  ≤1 h Oct–Feb ("mostly shade"; we add about 4 h of late-afternoon sun in April that their note doesn't mention);
  Challenger ≤0.8 h to March ("mostly shade"); Dark Shadows ≤1 h Oct–Feb with the upper third sunnier ("lower
  pitches reliably shaded, upper pitches more sun"). All 8 agree.
- **What ours does that theirs doesn't:** cells of the face itself at 1 m, face orientation, 21 km skylines with earth
  curvature, sun energy, a whole year at 10-minute steps, and per-route boxes (lines soon). **What theirs does that
  ours doesn't:** all of Red Rock and the Spring Mountains, a map you can scrub through the day, written notes checked
  by locals.

## How much route position matters, and whether RRB can supply it (follow-up, 2026-12-08)
The user asked two things after reading the findings: is our model and usability better, and can RRB's data place
routes with broad brushstrokes. The sun calculator is only useful per route if the route's area on the wall is
roughly right, so the first step was to measure what "roughly" has to mean.

**Method.** From `web/walls/<id>.json` (skylines, normals, face raster), direct sun per cell at 5-minute steps on six
clear-sky dates in the season (Dec 21, Feb 15, Mar 20, Apr 15, Oct 15, Nov 15), same test as `litCells()` in the
viewer, sun from pvlib. A "route" is a strip 20 m wide from the wall's foot to 150 m, slid along the wall every 2 m.
Its answer is the mean direct-sun hours of its cells. Errors are RMS over all positions and dates. "±s" is a uniform
error within s metres along the wall. Scratch scripts, not kept.

| Wall | Use the wall average | ±80 m | ±40 m | ±20 m | ±10 m | ±5 m | Right spot, first 30 m only (today's box) |
|---|---:|---:|---:|---:|---:|---:|---:|
| dark-shadows | 0.79 h | 0.85 | 0.62 | 0.40 | 0.24 | 0.11 | 0.83 |
| brass-wall | 0.66 | 0.64 | 0.53 | 0.33 | 0.19 | 0.10 | 0.80 |
| flight-path | 0.95 | 1.10 | 0.72 | 0.50 | 0.28 | 0.16 | 0.43 |
| stick-gully | 1.16 | 1.03 | 0.81 | 0.52 | 0.30 | 0.15 | 0.91 |
| mescalito-east | 1.30 | 1.10 | 0.74 | 0.46 | 0.26 | 0.13 | 0.94 |
| magic-mountain-north | 0.56 | 0.52 | 0.45 | 0.30 | 0.17 | 0.09 | 0.84 |
| straight-shooter | 0.69 | 0.73 | 0.48 | 0.32 | 0.18 | 0.09 | 0.73 |
| challenger | 0.82 | 0.96 | 0.78 | 0.45 | 0.23 | 0.12 | 1.01 |

- **±80 m is worth nothing**: no better than quoting the wall average. **±40 m** takes off a quarter to a third.
  **±20 m halves the error. ±10 m** leaves 0.2–0.3 h, which is below what a climber acts on.
- **Height matters as much as sideways position.** A route in exactly the right place, but scored on its first 30 m
  (the box `prepRoutes()` uses today), is off by 0.4–1.0 h against the whole 150 m strip. That is as large as not
  placing the route at all.
- **Two kinds of variation.** On Brass Wall and Magic Mountain North, a 20 m shift changes the answer about as much as
  an 80 m shift (median 0.4 h either way on Brass): the variation is local roughness (corners, ribs), so only a
  placement of ±20 m or better beats the wall average. On Flight Path, Straight Shooter, Mescalito East and
  Challenger there is a gradient along the wall (Flight Path Dec 21: 0.7 h for 20 m, 3.0 h for 80 m), so a zone is
  already worth having.
- **Where it matters most: shady walls in the shoulder months.** Mid-winter, the north walls are in shade everywhere
  and position is irrelevant (Challenger, Magic Mountain North, Dark Shadows Nov–Feb: 0 h in every strip). In
  mid-April, Challenger's strips range from 0.2 to 6.0 h. By zone (foot to 50 m): left (u −75…−25) 6.4 h, the central
  corner (u −25…35) 0.8 h, right (u 35…110) 3.0 h. Mescalito East on Mar 20: 6.3, 4.6 and 3.2 h left to right.
- Limits of these numbers: strips run straight up from the foot and real routes wander; wall extents are today's
  automatic selection, which takes in rock climbers wouldn't call the wall and so may widen the spread; direct-sun
  hours only, clear sky.

**What RRB gives toward ±20 m**
- **Coordinates: nothing new.** `approx` coordinates are the wall pin (12 of the 13 `approx` routes on Dark Shadows
  Wall carry 36.12399, −115.49506; Lost Shadows has its own point). The useful precise starts are the five on Dark Shadows Wall, where we already have
  placements.
- **Order alone: no.** Routes cluster. With Dark Shadows (order 8, u 0) and Peyote Power (order 13, u 91) as anchors,
  interpolating Slot Machine (order 12) gives u 73; it shares Dark Shadows' start (their point: u −3), 76 m away.
  Order between anchors 35 m apart (their Parental Guidance and Dark Shadows points) puts Risky Business and
  Excellent Adventure within 1–7 m of their points and 18 m of ours, but then the anchors have already done the work. Our own Risky Business, Excellent Adventure, Sandstone Sandwich and Peyote Power
  placements come from the same written distances, so they aren't an independent test.
- **Lengths: yes, and usable now.** `totalM` on 205 of 210 routes. This fixes the "first 30 m only" error for the 7
  routes already placed, without placing anything new.
- **Text: zones.** Area descriptions run left to right by big features (Brass Wall: pillar and chasm, the 250 m
  Birdland buttress, corner and gully with Brass Balls, a run of left-facing corners, "the cliff turns a little east
  and flattens out"; Challenger: "an amphitheater", "Adventure Punks, the big left-curving corner at the right end…
  the next big corner left of it is X-15"; Mescalito East: Cookie Monster's big corner, The Walker Spur's prow, the
  huge leaning block). Route starts add "the deep corner at the back of the amphitheater" (Steep Space), "the huge
  chockstone at the base of the central chimney" (Community Pillar). Features of that size show in the lidar: a map
  of each cell's facing direction relative to the wall shows Challenger's central corner at u ≈ 0–35 and Brass Wall's
  buttress and gully. Matching text to those features should give about ±30–40 m. **Not verified:** no match was
  checked against a photo, so which lidar corner is X-15's is a guess until one is.
- **Photo topos with lines: not CC0.** The topos shown on RRB's area and route pages (Brass Wall, Birdland) are one
  climber's, "used with permission", and left out of the bundle. 8 of the 72 routes of 3+ pitches carry that
  author's beta, including 6 of the 14 shortlist routes on our walls (Dark Shadows, Risky Business, Birdland,
  Community Pillar, Challenger, Adventure Punks). These are the precise source. Using them beyond reading them as a
  reference (as was done for Birdland) needs the author's permission: the user's call.

**Is our model better?** Finer, not shown to be more accurate. Wall-level answers agree (table above, "Their shade
feature"), and neither model is checked against observations
([calibrate-with-climbers](../tasks/calibrate-with-climbers.md)). Everything ours adds is inside a wall: a strip
differs from the wall average by 0.6–1.3 h. Their route pages don't go inside the wall: Birdland's page repeats Brass
Wall's note ("Morning sun… Shade arrives early afternoon") and links to the wall's shade map.

**Is our usability better?** Not for the common task. On RRB a climber finds any route in Red Rock by name and reads
a plain answer ("Sun until 2:05 PM, then shade") beside the description, rack and descent. On ours they must know
which of 8 walls the route is on and where; 7 routes are placed. Ours shows more (the face itself, hours and energy
views, the year calendar, a moment's lit share and W/m² per placed route). The gap is route findability and
coverage, not the sun model.

## What it means for each photo-topos task
- [world-anchored-routes](../tasks/world-anchored-routes.md): RRB stores starts as lat/lon, which supports the plan.
  Keep a `src` per point. Their Dark Shadows Wall starts can be stored as a second source where we have none
  (Parental Guidance, Slot Machine), with a ±15 m note. Use the importer's coordinates as input, not truth.
- [photo-registration](../tasks/photo-registration.md): RRB adds no usable photos for our walls (Stickler Tower aside)
  and no usable control points. No change; the user's guidebook photos stay the input.
- [route-topo-lines](../tasks/route-topo-lines.md): RRB supplies `totalM` and pitch lengths for the `approx` bands and
  pitch ticks. Revised after the follow-up analysis: don't interpolate starts by `leftRightIndex` (76 m off in the
  one test). Do first the part that needs no new placement: score placed routes over their full `totalM`, not the
  first 30 m. For `approx` lines, place by zone from the text and the lidar's big features, and show the route's sun
  numbers as a range over its uncertainty band (e.g. "3–5 h"). A narrow range means placement doesn't matter there;
  a wide one marks the routes worth tracing from a photo.
- [wall-outline-from-photos](../tasks/wall-outline-from-photos.md): RRB area membership is a cheap check on extents.
  Our Brass Wall takes in Out of Control Area's upper tier, and Flight Path and Stick Gully overlap at The Hog Wart.
  Check both when outlining.
- [place-more-routes](../tasks/place-more-routes.md): its route candidates and "unplaced" texts should come from the
  importer, not theCrag. The shortlist above is its first list once the user confirms it.
- [wall-photos-from-user](../tasks/wall-photos-from-user.md): more important now, since RRB doesn't fill the photo gap.
  Ask especially for Brass Wall, Magic Mountain North (Community Pillar, Saucerful) and Challenger.
- [photo-trace-tool](../tasks/photo-trace-tool.md): no change.

## Recommendation
Revised 2026-12-08 after the follow-up analysis above: items 1 and 5 changed, 7–9 added.

1. **Import, but small and not first:** RRB's data doesn't locate routes, so the importer is a convenience for
   names, lengths and start text, starting with the shortlist. Priority 3, not 1. A kept `tools/rrb_import.py` that reads the cached bundle (re-fetching only when asked,
   with a User-Agent) and writes a generated per-wall route list (RRB id and URL, name, grade, stars, order, pitches,
   per-pitch lengths, written start, non-approx coordinates with their provenance) for `walls.json`'s `unplaced`
   text and for route lines. Credit "Red Rock Beta (CC0)" in `src` and on `how-it-works`. Task
   [rrb-route-import](../tasks/rrb-route-import.md).
2. **Confirm the shortlist** with the user before placing routes. Task
   [confirm-trad-shortlist](../tasks/confirm-trad-shortlist.md) (parked).
3. **Use their exposure notes as a regression check** on our sun model: a small test that our monthly hours for each
   wall fall in the band their pattern implies, and a line in `how-it-works` checks. Task
   [rrb-sun-check](../tasks/rrb-sun-check.md).
4. **Walls for shortlist routes off our walls** (Cat in the Hat on Mescalito's Southeast Buttress; Jet Stream Wall if
   the user wants its 4-star routes, which also has the best whole-wall photo in the set). Task
   [shortlist-walls](../tasks/shortlist-walls.md), after the shortlist is confirmed.
5. **Initiative plan:** photo registration stays the route to ±20 m or better; RRB doesn't replace it. Drop the hope (in
   wall-photos-from-user) that RRB photos cover our walls, and slot rrb-route-import before place-more-routes and
   alongside route-topo-lines.
6. **Public claims:** their site already has a lidar shade map. When we describe ours, say what's different (the face
   itself, far skylines, energy, per route) rather than "first".
7. **Use route lengths on the 7 placed routes first** (part of route-topo-lines): score each over its full length.
   It removes an error as large as not placing the route, and needs nothing new from RRB beyond `totalM`.
8. **Place shortlist routes by zone and show a range**, not one number, until a photo places them better. Trace from
   photos only the routes whose range is wide.
9. **The site's gap against RRB is finding a route, not the sun model.** A route-name search and more walls would do
   more for a visitor than more physics. The permission-only photo topos are the precise source for the shortlist;
   whether to ask their author is the user's call.
