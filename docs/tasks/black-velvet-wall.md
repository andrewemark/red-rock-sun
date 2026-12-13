---
title: Black Velvet Canyon on its own terrain: Black Velvet Wall and Whiskey Peak from the photo topos, the detailed way
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Black Velvet Canyon on its own terrain: Black Velvet Wall and Whiskey Peak from the photo topos, the detailed way

## Why
Black Velvet Wall is one of Red Rock's great walls (Epinephrine, Dream of Wild Turkeys, Prince of Darkness, Sour Mash)
and faces north-east: when it has sun, and how cold it is in the shoulder season, is the question for a day on it. It
is not on the site: the canyon lies 4 km south of Mt. Wilson's terrain square. The owner, 2026-12-11: "we've done lots
of fits now against stephs topos. i'd love to start on black velvet wall and see how far we can get. if prepping a good
fit is taking more than 10 min, just stop your work." Also: a few Opus subagents may work on different walls at once;
"epinephrine will be hard due to chimneys!".

Stage 1 (this session): the terrain square, the view check and a first fit of each of the four photos we hold. It ends
with what registered and what did not, for the owner. Stage 2, on their go: lines cast, faces, pages.

## Done when
Stage 1
- [x] A terrain square for Black Velvet Canyon is fetched and named in `pipeline/region.json` (`black-velvet`).
- [ ] Each of the four photos (Sour Mash 006, Epinephrine 007, Refried Brains 016, Frogland 011) has a view check and
      either a fitted camera with its proof picture or the reason it does not register.
- [ ] The owner has the fits' proof pictures and says which walls to build.
Stage 2 (on the owner's go)
- [ ] Routes cast, canyon file `pipeline/canyons/black-velvet.json`, faces built, map, pages; proof pictures; the owner's check.
- [ ] Checks from CLAUDE.md "Validating changes" pass; web/how-it-works.html updated if a calculation changed.

## Notes
- Terrain: `fetch_dem.py 36.0350 -115.4680 2300 data/bv_local.tif data/bv_far.tif` (73 s). Centre UTM 638020, 3988916.
  The wall's map point (638040, 3989042) is 126 m from the centre; Whiskey Peak is inside the square.
- Photos (all in `data/photos/trip-reports/pine-creek/`): `red-rocks-2015-2/006` Sour Mash, `red-rocks-2019/007`
  Epinephrine, `red-rocks-2018/016` Refried Brains, `red-rocks-2018/011` Frogland. Ids `bv-sm-006`, `bv-epi-007`,
  `bv-rb-016`, `wp-frog-011`. No photo we hold draws Dream of Wild Turkeys or Prince of Darkness.
- The two Canon photos (006, 007) carry the same GPS tag (638164, 3989008) though taken six hours apart: not a standpoint.
- Open: the canyon's id and name on the site (`black-velvet`, "Black Velvet Canyon"), one face or several for the wall.

## How to check
Stage 2, Epinephrine's upper pitches only (the task is not finished: three photos are not registered). About 3 minutes.
1. [The page, flat, Jun 21 10:30](http://localhost:8005/black-velvet/epinephrine?date=2026-06-21&time=10:30&3d=0): a strip
   of rock up the dome above the Black Tower, the line on it with seven dots (belays 6 to 12), 99 % in sun.
2. [The same in 3D](http://localhost:8005/black-velvet/epinephrine?date=2026-06-21&time=10:30): the line climbs from the
   Black Tower's top to the last belay under the summit ridge; turn it and compare with the topo.
3. [The canyon's map](http://localhost:8005/black-velvet?date=2026-06-21&time=10:30): one wall, on the upper north-east
   face of Black Velvet Peak.
- Proof pictures shown in the conversation (they show the photo, so they are not in git): `data/quick/bv-epi-007-proof-route.jpg`
  and `-whole.jpg`.
- Numbers: 634 cells, facing 54 degrees; 8.0 h of sun on Jun 21, 1.4 h on Dec 21.
- Accepted by the owner along the way: three pairs clicked, "the last one was really good!" (14:25); "Build upper pitches" (14:30).
- Not checked: each belay; why pitches 9 to 12 measure 13 to 21 % short of the lengths printed on the topo; the page on a
  phone; the name and id of the page ("Epinephrine, upper pitches", `black-velvet/epinephrine`) are my choice.
- Not placed: pitch 1 and the chimney pitches 2 to 6; Sour Mash, Refried Brains (photos not registered).
- Epinephrine is merged and live (the owner, 14:50: "we could even deploy epi first"): https://red-rock-sun.vercel.app/black-velvet/epinephrine

Refried Brains (2026-12-13). About 3 minutes.
1. [The page, flat, Jun 21 09:30](http://localhost:8005/black-velvet/refried-brains?date=2026-06-21&time=09:30&3d=0): a strip
   at the wall's left edge, the line on it with four dots, 85 % in sun.
2. [The same in 3D](http://localhost:8005/black-velvet/refried-brains?date=2026-06-21&time=09:30): below belay 2 the line
   runs in the corner behind the leaning pillar; above, left of the crack.
- Proof pictures shown in the conversation: `data/quick/bv-rb-016-proof-route.jpg`, `bv-rb-016-side.jpg`.
- Numbers: 473 cells, facing 24 degrees; 6.1 h of sun on Jun 21, 0.0 h on Dec 21.
- Accepted by the owner: three pairs; "goes on a pillar ... a little corner" and "slightly left of an obvious crack"
  (both acted on); "Refried Brains looks good, I think"; "Publish as Refried Brains".
- Not checked: each belay; the hidden lowest 26 m of pitch 1; why pitch 4 is 37 m against 55; a phone.
- Sour Mash: not registered, not on the site.

Frogland (merged and live 2026-12-11). About 3 minutes.
1. [The page, flat, Jun 21 10:30](http://localhost:8005/black-velvet/frogland-buttress?date=2026-06-21&time=10:30&3d=0): a
   strip up the left side of Frogland Buttress, the line on it with six dots, 96 % in sun.
2. [The same in 3D](http://localhost:8005/black-velvet/frogland-buttress?date=2026-06-21&time=10:30): the line from the
   foot of the buttress to the summit block; compare with the topo.
3. [The canyon's map](http://localhost:8005/black-velvet?date=2026-06-21&time=10:30): two walls.
- Proof pictures shown in the conversation: `data/quick/wp-frog-011-proof-whole.jpg` and `-route.jpg`.
- Numbers: 846 cells, facing 30 degrees; 8.7 h of sun on Jun 21, 0.3 h on Dec 21.
- Not checked: each belay (the topo prints no pitch lengths); a phone; the page's name and id ("Frogland Buttress",
  `black-velvet/frogland-buttress`) are my choice.

## Work log

### 2026-12-11
Plan: terrain square; view check and first fit of the four photos, three of them by Opus subagents in this worktree
(each writes only its own `pipeline/photos/<id>*.json`); stop any fit that runs past about 10 minutes.
- 13:47 start. 13:48 to 13:49 terrain fetched (73 s); `black-velvet` added to `pipeline/region.json`.
- `quick_area.py look black-velvet 36.036133 -115.467755 400`: the map point is on the wall's foot; the steep band
  there is 584 m from lowest to highest and faces 32 to 41 degrees.
- Sour Mash 006, view check: fails. Canon ELPH 160 at 5.479 mm, uncropped 3:4 upright, so 61 degrees top to bottom,
  taken from the boulders at the wall's foot looking up; the sky is a washed-out strip and `standpoint.py` read 0
  skyline columns. Same case as The Original Route's topo and Dark Shadows Wall. Not fitted. Next for it: two or three
  of the owner's pairs on `pick.py --colour`, with the lidar drawn from the Epinephrine photo's camera once that is fitted.

- Epinephrine 007 (subagent, 13:55 to 14:04, no pairs): a rough camera, not a registration. 638330, 3989015, yaw 250.8,
  pitch 34.1, roll -3.7, vfov 44.9 (held 44 to 47 from the lens data; frame uncropped). Skyline 1.7 px on 50 columns,
  edges 2.8 px; position settled to about 30 m; `spread.py` 5 to 8 m on pitches 7 to 12; `localshift.py` flat in all
  three boxes; pitches 7 to 12 cast 217 m against 256 m published. Only the solid line above belay 6 is traced;
  pitches 2 to 6 are in the chimneys behind the Black Tower and are not placed (the owner said so beforehand).
  Proof: `data/quick/bv-epi-007-proof-whole.jpg`, looked at: skyline and the Black Tower's edge sit on the photo's.
- Refried Brains 016 (subagent, 13:55 to 14:05): look-alikes, not registered. The sky is blown out white (painted blue
  on a copy); skyline 6 px on 41 columns with the next 13 cameras at 9 to 13 px; vfov pressed against the 75 degree
  ceiling; the six best cameras move the line 10 to 47 m; the lidar shows no leaning pillar or corner from that close.
  Trace and five belays are in `pipeline/photos/bv-rb-016.json`; its lines file must not be used.
- The owner, 14:08: "can we keep working on epi?" Picking page started (launch entry `pick-epi`, port 8015, `--colour
  --terrain black-velvet`) from the rough camera, for two or three pairs spread in height; then a grid of positions
  with the field of view held (`posgrid.py --fov`), ranked by pairs plus skyline, as on The Original Route.
- Frogland 011 (subagent, 13:53 to 14:05): not registered, stopped on time; 11 of its minutes were one coarse
  `standpoint.py` run on a CPU shared with the other two fits. View check passes (summit pyramid, skyline notch, Black
  Velvet Peak's dome, the foreground band, Lazy Buttress). Best rough camera 638650, 3989050, yaw 233.4, pitch 31.3,
  roll -5.0 (at the search limit), vfov 37.7; skyline 8 to 13 px; cast 116 m against 213 m published: wrong. Trace
  (dark red, by a scratch retrace) and six belays are in `pipeline/photos/wp-frog-011.json`; its lines file must not be used.
  14:20: fine pass started with the CPU free (`standpoint.py`, 10 m, `--roll 10`).
- Epinephrine 007 registered with three of the owner's pairs (14:25; "the last one was really good": the right-hand
  skyline tower). Page stopped; `posgrid.py --fov 44,47` on a 10 m grid: one winner at 638330, 3989020 (skyline 4 px,
  pairs 5 px; the next cluster 18 and 24 px). Then `scratch/pairs_grid.py` (rw004_pairs_grid.py made general) at 3 m:
  best 638321, 3989017, yaw 250.12, pitch 34.73, roll -3.88, vfov 45.07; pairs 1.5, 1.9, 2.1 px, skyline 2.6 px; the
  six best within 9 m; grid median 29.6. The no-pairs camera was 9 m from it: the pairs confirmed it and tightened it.
  `spread.py` over the six: 0.1 to 1.8 m along the line (was 5 to 8 m without pairs); only the very top point flips
  (8 m, 43 m from one camera): the last metres at belay 12 are on a rim.
  `cast.py`: 246 m from 1507 m (just below belay 6) to 1726 m, 2 points slipped. Pitches 7 to 12: 35, 40, 40, 39, 34,
  41 m (229 m) against 55, 24, 37, 49, 43, 49 published (256 m): 89 %. 7 and 8 together 75 against 79; 9 to 12 are
  154 against 178 (87 %), not explained (the dome lies back above belay 9; published lengths are round rope lengths).
  Proof `data/quick/bv-epi-007-proof-route.jpg`, looked at: skyline on the photo's, the dome's rims on its edges, the
  Black Tower's edge beside the dotted chimney line, the yellow line on the drawn line.
  Not placed: pitch 1 (out of frame), pitches 2 to 6 (chimneys).
- 14:27 the owner: "spawn another task on frogland to continue". A second subagent picked up from the fine standpoint
  pass (10 m, roll to 10: best 638680, 3989020, skyline 3 px, score 4.3; a ridge of similar scores east-west, zoom
  trading against distance).
- 14:30 the owner: "Build upper pitches". `pipeline/canyons/black-velvet.json` (new canyon `black-velvet`, "Black Velvet
  Canyon", last in `region.json`), one area `epinephrine`, "Epinephrine, upper pitches": a page of its own, as
  Resolution Arete, because the rest of Black Velvet Wall faces its own way and is not placed. `pitches` measured
  along the smoothed line between the topo's belay marks (11.5, 29.6, 39.5, 39.0, 37.6, 34.2, 31.3, 7.7: the first is
  the stub below belay 6, the last the few metres past belay 12), so the seven dots are belays 6 to 12.
- First build: 741 cells, face 43 x 336 m, 7.8 h Jun 21, 1.2 h Dec 21. The picture showed the coloured rock running
  130 m down the Black Tower's front below the line's foot: `from_routes` takes rock within 20 m of the line in plan,
  and on a vertical wall 20 m in plan is the whole wall below. Added `from_routes.below` (optional: metres under the
  lowest route point that still count; `select_routes` in `build_walls.py`, README "Layout"), set to 15 here.
  Rebuilt: 634 cells, 43 x 259 m, facing 54, 8.0 h Jun 21, 1.4 h Dec 21, kWh 5.26 and 0.97. No other face sets it.
- Page looked at flat and 3D (Jun 21 10:30, 99 % in sun), the canyon's map, the front page's wall list: no console
  errors; the line is on coloured rock from foot to top with its dots. Launch entries `pick-epi` (8015) and
  `viewer-bv` (8005) added to `.claude/launch.json` in the main checkout (uncommitted there).

- Frogland 011 registered with no pairs (second subagent, 14:10 to 14:14 of fitting). `farfit.py --each --crop --cliffs`
  on a 10 m grid from the fine standpoint pass: 638670, 3989020, yaw 237.97, pitch 31.12, roll -8.97, vfov 34.38
  (image centre fitted at about 0: not a crop). Skyline 2.9 px on 69 columns, edges 3.6 px; `gullyfit.py` chose the
  same ground position (aim within 0.5 degrees). About 0.17 m a pixel on the route.
  `pathcast.py` (the line runs on the left edge of Frogland Buttress: `cast.py` slipped 90 points and stopped at
  1501 m): 248 m raw, 211 m smoothed, against 213 m in the database and 235 m (770 ft) on the topo. Foot 638507,
  3988894, 1388 m: 2 m from the database's start, which the fit did not use. Top 1574 m, 13 m from the summit point.
  `spread.py` over farfit's six: 1.1 to 4.3 m on average, up to 10 m at pitches 3 to 4 and at the top (the edge).
  `localshift.py` said nothing either way (few edges, flat scores). No gully was held out of the gully fit.
  Proof `data/quick/wp-frog-011-proof-whole.jpg` and `-route.jpg`, looked at: skyline on the summit pyramid, the notch
  and Black Velvet Peak; edges on Ixtlan Buttress and the foreground band; the line up the buttress's left side.
  Not built yet: waits for the owner's look at the proof.
- Full rebuild of every wall and map (14:40): only this wall's files, `web/walls/index.json` and `data/build_stats.json`
  changed; every other wall byte-identical (Dark Shadows 10.1 / 0.1 h, 6382 cells; the rest as in CLAUDE.md).
  `tasks.py check` OK. Committed on the branch; `bv-rb-016-lines.json` (a cast from a camera that is not registered)
  is left out of git on purpose.
- 14:50 the owner: "i def want to commit epi. and then yes build frogland. we could even deploy epi first". Branch merged
  into main (`890d22a`), board and daily log, deployed from main, live files byte-identical to main, the live page
  loads in 3D with no console errors. The task stays open on the branch (fast-forwarded to main).
- Frogland built: area `frogland-buttress`, "Frogland Buttress", in `pipeline/canyons/black-velvet.json`; `pitches`
  along the smoothed line between the six belay marks (34.4, 47.9, 33.9, 31.7, 21.6, 41.6), `top_belay`. 846 cells,
  59 x 204 m, facing 30, 8.7 h Jun 21, 0.3 h Dec 21, kWh 4.63 and 0.58. Epinephrine's files did not change. Page
  looked at flat and 3D: line on coloured rock, foot to top, six dots, no console errors. No full rebuild after this
  (no code changed since the last one).


### 2026-12-13
- The owner: "I think I could help with Sour Mash and Refried Brains, both of which would be great to do if possible."
  Picking pages `pick-rb` (8017) and `pick-sm` (8016). `pick.py` takes the saved `p` over `--cam`: to change the lidar
  view of a photo that has a file, write `p` (page stopped), and reload the browser page (it keeps the old picture).
- Refried Brains 016 registered with three of the owner's pairs ("feeling pretty good about"). No lens data, so the
  field of view was free: `scratch/pairs_grid.py` (now with `--roll`) on a 10 m then a 3 m grid: best 638363, 3989065,
  yaw 219.5, pitch 33.1, roll -9.5, vfov 38.7; pairs 7, 6, 2.5 px, skyline 8 px; the pairs alone fit to 0.5 px 21 m
  away with the skyline at 16 px. About 0.13 m a pixel. The no-pairs camera of 12-11 was 100 m off with a 74 degree
  field of view. `cast.py` slipped 242 points; `pathcast.py --width 6` gave one path with a 66 m jump at the foot: the
  trace's lowest 12 px land on the rock in front of the wall. Trace cut at py 1045: 155 m, foot 638207, 3988896 at
  1409 m, top 1543 m, no jump. Pitches 19, 47, 51, 21 + 16 m against 46, 46, 46, 55 published: 2 and 3 agree; under
  the cast foot the lidar is steep for 26 m down to a ledge at about 1383 m, so pitch 1's hidden part makes up its
  46 m (19 + 26); pitch 4 is 37 against 55, not explained. `spread.py` over the six best and the pairs-only camera:
  2 to 3 m along the line above the foot (single rays at the foot still flip onto the rock in front). `control.py`:
  a corner 0.5 m from the line; rays stop passing a rim 1.6 m to the right. Proof `data/quick/bv-rb-016-proof-whole.jpg`.
- Sour Mash 006: the owner could not use the lidar view from the wash ("too far off"), nor a raised one ("doesn't look
  good at all ... Sour Mash starts up on a rock shelf that you have to scramble up, and it feels like the photo was
  taken from on top of that"). Views drawn from 20 to 125 m in front of the route's base (found by casting the arch
  out of the Epinephrine photo: about 638145, 3988934, 1413 m) are a smooth lump: the arch is a roof, which a height
  grid cannot hold. New tool `tools/route_match/photopairs.py`: pairs clicked between the photo and the registered
  Epinephrine photo, each click on that photo cast through its camera to the ground. Launch entry `pairs-sm` (8018).
- Refried Brains, the owner on the first proof: "the area near the pitch 2 belay looks a little off to my eye? ... it
  looks like it goes on a pillar, whereas it seems to go into a little corner in the photo." Right. Between belays 1
  and 2 the cast points lay on rock facing 326 to 360 degrees (the leaning pillar's flank), 8 to 10 m nearer the camera
  than the wall, and stepped back at the belay; seen from the north the line bulged 10 m out and back (side views:
  `data/quick/bv-rb-016-side.jpg`, a scratch script). Both the skyline-best and the pairs-only camera did it. With the
  trace moved right by 14 px (1.8 m) or more the path runs smoothly from 234 to 244 m range with no step over 2 m;
  `control.py` had already put the rim 12 px right. Aim turned +0.35 degrees (14 px), `pathcast.py --width 4`:
  153 m, pitches 19, 41, 52, 25 + 16 against 46, 46, 46, 55. The owner's pairs then read 2, 15 and 12 px (0.3 to 2 m).
  Lesson: a line beside a pillar that lands on rock facing a different way from the wall, with a step back at a belay,
  is on the pillar; check aspect and range along the line, and look from the side, before showing a proof.
- Refried Brains, the owner again: "on the upper pitches, we're always slightly left of an obvious crack, whereas in
  the lidar, it almost looks like we're teetering closer to the edge of it." Right again: measured row by row (photo
  rows 220 to 400), the lidar's groove beside pitch 4 falls on the photo's dark crack within 5 px with the camera as
  fitted (median +2) and 5 to 15 px off (median -9) after the 14 px turn. The turn was undone. The pillar is a lidar
  matter, not a camera one (a leaning block comes out about 1.8 m fat): for casting only, the trace between belays 1
  and 2 is moved up to 14 px right (tapered over 31 px above belay 1 and 6 px below belay 2), which puts the path in
  the corner behind the pillar with no step (range 233 to 244 m). 158 m raw, 139 m smoothed; pitches (smoothed) 18,
  38, 49, 34. Lesson: one sideways miss is not a reason to turn the whole camera; check a second feature first.
- Sour Mash 006 registered. The owner clicked three pairs on `photopairs.py` ("the first two ... pretty good, the last
  ... less perfect"; zooming was awkward). The third is on the skyline and does not cast (1859 m, a ray grazing the
  rim): held out (`pairs_held`). Two pairs alone fit an arc of positions 75 to 125 m out, so the skyline was needed:
  the washed-out sky painted (70, 110, 200) on `data/photos/scratch/bv-sm-006-notitle.jpg` (title side left as rock),
  read with `scratch/pairs_grid.py --thin-sky` (pick.py's sky mask gives up under 2 % of the frame; the copy's top
  rows must be painted too). 4 m then 1.5 m grid, field of view held 59.5 to 62: best 638182, 3989038 (on a steep
  outcrop above the wash, ground 1345 m), yaw 218.4, pitch 33.2, roll +4.1, vfov 62.0; pairs 3 px, skyline 12 to 20 px
  on 42 columns; six best within 8 m. The owner's sense that it was taken "from on top of" a rock shelf fits; it is
  about 110 m from the route's foot, not at it.
  Trace by hand: 34 waypoints read off a 900 px view, snapped sideways to the green band's centre, belays at the
  topo's marks. `pathcast.py --width 8`: 230 m raw, 219 m smoothed, against 212 m published; no jumps, nothing
  slipped; foot 638127, 3988969 at 1358 m, top 1547 m. Pitches (smoothed) 15, 31, 49, 19, 42, 28, 35 against 30, 21,
  52, 18, 40, 27, 23: 1 + 2 and 3 to 6 agree, 7 is long. `spread.py`: 0.1 to 3 m, 8 m at the top.
  Proof `data/quick/bv-sm-006-proof-whole.jpg`: the line on the band; the lidar's skyline near the photo's but tens
  of px off in the dip left of the dome.
- Built on the branch: area `black-velvet-wall`, "Black Velvet Wall", both routes, one face from them: 2467 cells,
  164 x 306 m, facing 29, 7.5 h of sun on Jun 21 and 0.0 h on Dec 21. Epinephrine's and Frogland's files unchanged.
  Flat page looked at (Jun 21 09:30, 97 % in sun): both lines on coloured rock with their dots, no console errors.
  3D loaded without errors, not looked at closely. No full rebuild yet.
- The owner on the Sour Mash proof: "Refried Brains looks good, I think. However, Sour Mash honestly looks completely
  wrong, and the skyline matching doesn't look that great in the overlay photo you drew." Not deployed; the wall page
  on the branch still holds both routes and must not be merged as it is. Checks made: the camera casts the owner's
  three clicked pixels back to their own ground points (0, 1 and 34 m, the last at 550 m range), so the fit is true
  to the pairs; whether the pairs name the same features in both photos is what is open. The cast line drawn into
  the Epinephrine photo (`data/quick/bv-sm-006-in-epi-photo.jpg`, with the pairs marked; the pairs on the Sour Mash
  photo: `data/quick/bv-sm-006-pairs-on-photo.jpg`) starts right of the arch, passes above its right end and runs up
  and left over it. Put to the owner as the question: is that where the route goes? The skyline is weak evidence
  here and I leaned on it: 12 to 20 px on a painted sky, tens of px off left of the dome.
- The owner on the line drawn into the Epinephrine photo: "the Sour Mash line at the bottom needs to shift left, and also
  the belay locations don't seem to be right. I think you are confused because in the Sour Mash topo, there is a faint
  green line painted over the route rather than a distinct line like before. Maybe we can do some image processing to
  identify that green shading ... The belay location should be pretty clear." Then: "there are two options for the
  line on the first pitch, so we should probably just pick one or allow both options to be painted!"
  Done by image processing (`tools/route_match/scratch/sm_band_trace.py`, a scratch script with this photo's numbers in
  it): greenness g - (r + b) / 2 against its local median (41 px on a quarter-size copy), over 14 = the band, text
  colours masked, pieces over 1500 px kept; the centre followed by a shortest path through the band (cost falls with
  distance from its edge) from the foot through each belay mark in turn; belays = the magenta mark nearest each red
  numeral (belay 1's is a single dot, found by position). The band is found along the whole route, both starts.
  Recast (same camera), `pathcast.py --width 8`: left-hand start 259 m raw, 223 m smoothed, pitches (smoothed) 22, 30,
  50, 19, 41, 35, 27 against 30, 21, 52, 18, 40, 27, 23; pitch 1 raw 31 m = the printed 100 ft, so the left loop is
  the route's line and the direct start (16 m raw) a second entry, "Sour Mash (direct start)", foot to belay 1.
  Wall rebuilt on the branch: 2465 cells, 7.5 h and 0.0 h; three lines on the page, both starts drawn; no console
  errors. The camera is unchanged: still two pairs, a weak skyline and the pitch lengths. Not merged.
  Lesson: a see-through band is traced by its colour against the rock beside it, and belays by their marks, not by
  eye from a reduced picture; my first belays were up to 40 px from the marks.
- The owner on the retraced line: "it still seems to be about 10 m to the right of where it should be at the bottom.
  That 10 m is quite approximate." And: "we can get rid of the direct start" (removed; the wall rebuilt, 2465 cells).
  The trace is now the band's centre, so the 10 m is the camera. Both pairs that hold it are mid-height (1424 and
  1511 m) and the foot is at 1358 m: nothing holds the bottom, and positions along the arc that fits the two pairs
  move the foot only 3 m, so it is the pairs' own accuracy (clicked without a working zoom) carried down a lever arm.
  Same lesson as The Original Route: pairs must be spread in height. `photopairs.py` now zooms at the pointer (wheel
  or pinch), pans by drag, and a drag does not count as a click; tested in the pane. Asked the owner for two or three
  more pairs low on the wall. Sour Mash stays off main until then.
- Sour Mash not registered; stopped. The owner added three pairs low on the wall with the new zoom (five in all, one
  more held). They do not agree with each other: best camera for all five 23 to 177 px (rms 109 px, about 5 m), no
  four better than 44 px, three-pair fits 30 m apart with roll at the +-15 limit (a subset search on a 5 m grid,
  field of view held). Likely cause: clicks on the Epinephrine photo around the arch are cast onto a height grid
  that does not hold the roof, so their ground points are metres off in depth; the Epinephrine camera itself is good
  to 1 to 2 m. `photopairs.py` works as a tool; it needs features on plain rock, not at roofs. Sour Mash taken out of
  the canyon file, its lines file deleted, `pipeline/photos/bv-sm-006.json` marked NOT REGISTERED with the trace kept.
  What would place it: a photo of the wall's right side from farther out (as Epinephrine's), or pairs away from the arch.
- The wall rebuilt with Refried Brains alone: 473 cells, 44 x 218 m, facing 24, 6.1 h of sun on Jun 21 and 0.0 h on
  Dec 21 (with Sour Mash in: 2465 cells, 7.5 h). A strip at the left edge under the name "Black Velvet Wall": put to
  the owner before anything is merged (publish as a page named for the route, or hold).
- The owner: "Publish as Refried Brains". Area renamed `refried-brains`, "Refried Brains" (address
  `/black-velvet/refried-brains`); the `black-velvet-wall` files removed. Full rebuild of every wall and map: only this
  page's files, `index.json`, the canyon's `overview.json` and `data/build_stats.json` changed. Page looked at flat
  and 3D (85 % in sun at 09:30 on Jun 21, 6.1 h that day): line on coloured rock, four dots, no console errors.

