---
title: Canyons, areas, faces and routes in the pipeline, the data and the addresses
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-08 # date the user approved the finished work
---
# Canyons, areas, faces and routes in the pipeline, the data and the addresses

## Why
Everything assumes one canyon and one terrain square: `pipeline/walls.json` has a single `region` block, wall ids are
global, addresses are `/<wall-id>`, and the landing page is one map. Since 2026-12-08 an area can be added in about
eleven minutes the quick way ([funk-wall](funk-wall.md)), so the limit is no longer making an area but where to put
it. Two areas already strain the shape: Ginger Buttress (Juniper Canyon) sits on Pine Creek's map, and Funk Rock
(Calico Basin) lives in a stop-gap second config and is listed under "Not on this map". The shape chosen now also
decides whether walls and routes can later be sorted and filtered across canyons
([red-rock-wide](initiatives/red-rock-wide.md)).

## Done when
- [x] The pipeline's configuration is organised as region (Red Rock) → canyon → area → face → route. A canyon has a
      name and names its terrain square; an area is what climbers call the place (and can carry its Red Rock Beta
      path, so approach times, grades and route lists can be joined later); a face is one stretch of rock facing one
      way, which is what a "wall" is today. An area can have more than one face. Routes belong to the area.
- [x] Terrain squares are named once and shared: Pine Creek and Juniper use the same one, Calico Basin its own.
- [x] Pine Creek (8 walls), Juniper Canyon (Ginger Buttress, two faces) and Calico Basin (Funk Rock, rough draft)
      are canyons in their own right, each with its own map. Funk Rock is drawn on Calico Basin's map.
- [x] The stop-gap is gone: no `WALLS_CONFIG`, no `pipeline/walls_calico.json` as a separate mechanism, no `offmap`
      flag, no "Not on this map" group.
- [x] Output and addresses carry the canyon: `/pine-creek/dark-shadows`, and `/pine-creek` for the canyon's map.
      Old addresses (`/dark-shadows`, `/ginger-buttress-east`, `/funk-rock`, `#dark-shadows`) still open the right
      wall. `web/vercel.json` and `scripts/serve.py` rewrite the new paths; ids are unique within a canyon.
- [x] Building one canyon doesn't rebuild the others; `build_overview.py` writes one map per canyon.
- [x] The numbers are unchanged: "Validating changes" in CLAUDE.md passes with the same figures for Pine Creek and
      both Ginger Buttress faces, Funk Rock's are the same as before, and every face file is the same apart from
      where it lives.
- [x] The rough-draft state still works where it shows today (wall page, list, menu, map label).
- [x] Nothing here closes off [red-rock-index](red-rock-index.md): every face and route can be given its canyon,
      area, face and route ids.
- [x] README (layout, addresses, data format), CLAUDE.md (conventions, traps, validating) and
      `web/how-it-works.html` (where it names the canyon and the terrain) updated.

## Notes
- This is a restructuring with no new walls and no new page designs. The index, sorting and filtering, the landing
  page beyond what three canyons need, and the API are separate tasks that this one unblocks.
- Places that assume one region: `REG = CFG["region"]` in `build_walls.py` (terrain and the year's sun positions are
  loaded once at import), `build_overview.py`, `overview_map.py`, `openbeta_areas.py`, `tools/route_match/fetch_naip.py`;
  `WALLS`/`wallFromPath()`, `showMap()`, `offRows()` and the fetches of `/walls/...` in `web/index.html`; the rewrite
  in `web/vercel.json` and `SLUG` in `scripts/serve.py`.
- The year maps use sun positions computed at the terrain square's centre, not the wall's. To keep the numbers the
  same, that stays tied to the terrain square (Juniper keeps Pine Creek's).
- Faces made from their routes (Ginger Buttress, Funk Rock) are defined by the routes they name, so "which face a
  route is on" is written down, not worked out. Pine Creek's hand-placed routes are positions along one face (`u`),
  so they name their face too. Working it out from the rock a route crosses (Juniper trial, below) would change
  which routes each face lists, so it is left to [face-outline-control](face-outline-control.md) /
  world-anchored-routes; routes living at the area is what makes that possible later.
- The far terrain (`data/pc_far.tif`, 30 m, 23 km half-width, centred on Pine Creek) covers all of Red Rock; check
  what margin a canyon at the south end (Black Velvet, First Creek) would have before reusing it. Calico Basin has
  its own (`data/cb_far.tif`).
- Gitignored terrain is not in a worktree: read it from the main checkout's `data/` (link, don't copy or refetch).
- Leave room for the status and evidence fields of [verification-standard](verification-standard.md): `rough` and
  `src` are the two that exist; both stay where they are (area, face or route) and `src` never reaches the site.
- From the Juniper trial ([findings](../ideas/juniper-trial.md)): a face needs its own anchor that is not a route's start, and routes need a position in
  the world, not only `u` on one face (Ginger Cracks runs up the edge between two faces). So routes belong to the
  area, not to a face. That keeps routes and walls loosely coupled: a wall can be re-outlined without moving its
  routes (user, 2026-12-08). [face-outline-control](face-outline-control.md) builds on this task.

## Design (2026-12-08, for the owner's answer before building)

**Words.** Region: Red Rock. Canyon: Pine Creek, Juniper, Calico Basin. Area: what climbers call the place (Ginger
Buttress, Dark Shadows Wall, Funk Rock). Face: one stretch of rock facing one way, the thing that has a page today.
Route: belongs to an area. Terrain square: a pair of elevation files; canyons point at one.

**Configuration.** `pipeline/region.json` holds what is shared, one file per canyon holds the rest.
```
pipeline/region.json
  {"name": "Red Rock", "defaults": {radius, depth, ...},
   "terrain": {"pine-creek": {lat, lon, local_half_m, local_dem, far_dem}, "calico-basin": {...}},
   "canyons": ["pine-creek", "juniper", "calico-basin"]}          # the order the site lists them in
pipeline/canyons/juniper.json
  {"id": "juniper", "name": "Juniper Canyon", "terrain": "pine-creek",
   "areas": [{"id": "ginger-buttress", "name": "Ginger Buttress", "rrb": "<path, optional>",
     "routes": [{"n": "Ginger Cracks", "g": "5.9", "fit": "traced", "pitches": [...], "line": "...", "src": "..."}, ...],
     "faces": [{"id": "east", "name": "East Face", "from_routes": {"margin": 20, "near": 9},
                "view": {...}, "routes": ["Unimpeachable Groping", "Power Failure", "The Life Aquatic"]},
               {"id": "northeast", "name": "North-east Face", ..., "routes": ["Ginger Cracks", "Blade Runner"]}]}]}
```
An area with one face (all of Pine Creek, Funk Rock) writes the face without an id. `rough`, `src` and `unplaced`
sit on the area or face as today. A Pine Creek route keeps `u` (metres along its face) and is listed by that face.

**Built data.** `web/walls/index.json` (canyons in order, and one row per face with `canyon`, `area`, `id`, name,
facing, routes, view, `rough`), then per canyon `web/walls/<canyon>/overview.json` (its map),
`<canyon>/<id>.json` and `<canyon>/<id>.plan.json`. A face's id is its area's id, plus `-<face>` when the area has
several: `dark-shadows`, `ginger-buttress-east`, `funk-rock`. These are today's ids, so the files are the same
files in a new folder.

**Building.** `build_walls.py` builds everything; `build_walls.py juniper` one canyon;
`build_walls.py juniper/ginger-buttress-east` or just `dark-shadows` one face. `build_overview.py [canyon]` writes
one map per canyon. Terrain is loaded once per terrain square that the run needs.

**Addresses.** `/` front page, `/<canyon>` its map, `/<canyon>/<face id>` a wall page; the query (`date`, `time`,
`view`) is unchanged. Old addresses are turned into new ones in the browser, keeping the query:
| Old | Opens |
| --- | --- |
| `/dark-shadows`, `#dark-shadows` | `/pine-creek/dark-shadows` |
| `/ginger-buttress-east` | `/juniper/ginger-buttress-east` |
| `/funk-rock` | `/calico-basin/funk-rock` |
| `#map` | `/` |
A single word is a canyon if one has that id, otherwise an old wall id looked up across the canyons.

**Maps and the front page.** Each canyon has its own map, framed on its own walls. A map page keeps today's layout:
the map on the left, the wall list on the right. The list holds every wall, grouped by canyon, the shown canyon's
first (numbered and coloured as now); the other groups' headings are links to their maps. `/` is the first canyon's
map (Pine Creek). So the front page looks as it does today, minus Ginger Buttress on the picture, and "Not on this
map" becomes two canyon groups with maps of their own.

**Adding a quick rough-draft area afterwards.** (1) Only if it is outside every terrain square: one `fetch_dem.py`
run and a line in `region.json`. (2) Add the area to its canyon's file (a new file and one word in `region.json` if
the canyon is new): name, `rough: true`, its routes (start, length), one face with `from_routes`. (3)
`build_walls.py <canyon>/<area>`, `build_overview.py <canyon>`. It is then on its canyon's map, in the list and at
`/<canyon>/<area>`, labelled "Rough draft".

**Choices for the owner** (my pick first):
1. *Wall addresses.* (a) `/juniper/ginger-buttress-east`: always two parts, ids as today, redirects are trivial;
   the area is data, not a level in the address. (b) `/juniper/ginger-buttress/east`: the area is in the address
   and can have a page of its own later, at the cost of a third level everywhere now and new ids for the two faces.
   Pick (a); `/juniper/ginger-buttress` can still open the area's first face.
2. *Front page with three canyons.* (a) As described: `/` is Pine Creek's map with all canyons in the list.
   (b) `/` is only a list of all walls grouped by canyon, maps one tap away. (c) `/` is a canyon chooser (three
   cards). Pick (a): no new page to design, and [red-rock-landing](red-rock-landing.md) replaces `/` properly later.
3. *Configuration files.* (a) One file per canyon plus `region.json`. (b) One file for everything. Pick (a): Funk
   Rock alone is 136 lines, sessions adding areas in different canyons don't collide, and "build one canyon" is
   "read one file".

## How to check
About 4 minutes. The links open this branch's copy of the site on port 8001 (launch entry `viewer-branch`, or
`python3 scripts/serve.py 8001` from this worktree). The live site is the "before".

1. [Front page](http://localhost:8001/?date=2026-12-08&time=13:00): every wall under its canyon (Pine Creek
   Canyon, Juniper Canyon, Calico Basin), with sun bars and hours for the date. Brass Wall should show 3 bars and
   6.6 h, Dark Shadows no bars and 0.1 h. Change the date to June 21: Dark Shadows becomes 3 bars, 9.3 h.
2. Same page: type "jun" in the box. Only Juniper Canyon and its two faces remain. Clear it, then tap "Map →"
   beside Calico Basin.
3. [Calico Basin's map](http://localhost:8001/calico-basin?date=2026-12-08&time=13:00): Funk Rock outlined on a
   map of its own, dashed "draft" label, only Calico Basin's wall in the list. "← All walls" goes back to the
   front page. Tap Funk Rock: its page is `/calico-basin/funk-rock`, banner in place, and its back link is
   "← Calico Basin".
4. Old addresses. Each should end on the new address shown, with the date and time kept:
   [/dark-shadows](http://localhost:8001/dark-shadows?date=2026-06-21&time=12:00&view=energy) →
   `/pine-creek/dark-shadows` (it should read 4.7 kWh/m²);
   [/ginger-buttress-east](http://localhost:8001/ginger-buttress-east?date=2026-06-21&time=09:00&view=hours) →
   `/juniper/ginger-buttress-east`; [/funk-rock](http://localhost:8001/funk-rock?date=2026-12-08&time=14:00) →
   `/calico-basin/funk-rock`; [#dark-shadows](http://localhost:8001/#dark-shadows) → `/pine-creek/dark-shadows`.
5. For contrast, [the live front page](https://red-rock-sun.vercel.app/): one map with Ginger Buttress on it and
   Funk Rock under "Not on this map".

Evidence:
- ![Front page: every wall by canyon, with sun bars](checks/canyon-data-model/front-page.jpg)
- ![Front page at phone width](checks/canyon-data-model/front-page-phone.jpg)
- ![Pine Creek's map with its own walls](checks/canyon-data-model/pine-creek-map.jpg)
- ![Calico Basin's map with Funk Rock on it](checks/canyon-data-model/calico-basin-map.jpg)
- ![Funk Rock's page at its new address, banner in place](checks/canyon-data-model/funk-rock-page.jpg)
- Every face file and plan file (22 files, 11 faces) is byte-identical before and after; only the folder changed.
  A full rebuild from the new configuration leaves `git status` clean for `web/walls/`.
- Numbers, before = after (hours of sun Jun 21 / Dec 21, kWh/m² Jun 21 / Dec 21):

  | Face | Faces | Jun 21 h | Dec 21 h | Jun kWh | Dec kWh |
  | --- | --- | --- | --- | --- | --- |
  | pine-creek/dark-shadows | 16° | 9.3 | 0.1 | 4.73 | 0.60 |
  | pine-creek/brass-wall | 132° | 8.4 | 6.5 | 5.58 | 4.56 |
  | pine-creek/flight-path | 110° | 8.7 | 5.5 | 6.05 | 3.47 |
  | pine-creek/stick-gully | 193° | 5.7 | 4.9 | 4.68 | 3.70 |
  | pine-creek/mescalito-east | 64° | 8.5 | 1.3 | 5.39 | 1.12 |
  | pine-creek/magic-mountain-north | 329° | 7.0 | 0.1 | 4.43 | 0.58 |
  | pine-creek/straight-shooter | 152° | 8.4 | 6.8 | 5.80 | 4.53 |
  | pine-creek/challenger | 355° | 8.2 | 0.0 | 4.43 | 0.55 |
  | juniper/ginger-buttress-east | 87° | 7.8 | 2.7 | 5.76 | 1.77 |
  | juniper/ginger-buttress-northeast | 29° | 6.8 | 0.6 | 4.17 | 0.75 |
  | calico-basin/funk-rock | 19° | 10.7 | 0.1 | 5.22 | 0.48 |
- Building part of it (`build_walls.py calico-basin juniper/ginger-buttress-northeast flight-path`) left the
  index and every other file unchanged. `tests/check_sun.py`: clear-sky max difference 1.53 W/m².
- Also opened without console errors: `/pine-creek`, `/juniper`, `#map` (goes to `/`), the filter with no match,
  and back / forward. Phone width: no sideways scroll on the front page or a map page.

Not checked:
- The bar thresholds (5, 25, 50, 75 % of daylight) are my choice; nobody has judged whether they sort walls the
  way a climber would. `/juniper/ginger-buttress` and `/no-such-wall` were checked before the front page changed
  and not again after.
- The Vercel rewrite for two-word paths (`web/vercel.json`) has not run on Vercel; only `scripts/serve.py`'s copy
  of the rule was exercised. Look at `/pine-creek/dark-shadows` on the live site right after the deploy.
- Wall pages at phone width were not looked at again (their layout was not changed; only the back link's words).
- The maps' pictures changed size (Pine Creek 3008 m → 2144 m square; Juniper and Calico Basin are new, at 2 m
  cells). I looked at each once at one time of day; label placement at other times and widths was not swept.

Accepted along the way (owner, 2026-12-08, in the conversation, before building):
- Wall addresses in two parts: "I think I like this approach. I think it will work for sport climbing crags too,
  even if they're not in the canyons. We would just have to make a decision on how to group those."
- Front page: first "Pine Creek map, all listed"; after the send-back, option B from the mockups: "I kind of like
  B, although we should show some relative indication of total sun on a wall in a given day in this list ...
  kind of like a signal strength indicator, but a relative sun indicator." Map pages: "Only that canyon".
- Configuration: "One per canyon".

## Work log
### 2026-12-08
- Claimed (branch `task-canyon-data-model`), `user: hands-on`. Plan: bring this file up to date, a one-page design
  for the owner, then build in steps that each leave the site working: configuration and pipeline first (old
  output paths kept until the viewer moves), then output folders and addresses, then per-canyon maps and the
  front page, then the docs.
- Brought the file up to date with what landed after it was written, and why:
  - Ginger Buttress is live as two faces made from their routes, with front views. So "an area can have more than
    one face" has a real case to carry over unchanged, and the numbers box now names both faces. The note that
    "which face a route crosses is worked out at build time" is narrowed: these faces are *made from* named routes,
    so the link is written down; working it out is left to face-outline-control.
  - Funk Rock is live from a stop-gap (`WALLS_CONFIG`, `pipeline/walls_calico.json`, its own terrain files,
    `offmap`, "Not on this map"). New boxes: terrain squares named once and shared, three canyons each with a map,
    the stop-gap removed. "No new walls" still holds; "Juniper's walls arrive in juniper-publish" is dropped
    (Ginger Buttress is already there).
  - The rough-draft state exists (owner, 2026-12-08: quick walls are shown and labelled). New box: it keeps
    working. The verification note now says `rough` and `src` are the fields to leave room around.
  - New box for red-rock-index (ids for canyon, area, face, route on every row), since that task is next.
  - Dropped stale notes: the pipeline and viewer line counts, and "another session changed index.html on 12-08".
- Wrote the Design section and put three choices to the owner (wall addresses, the front page, one config file or
  one per canyon).
- Owner's answers (12-08, in the conversation): addresses in two parts, `/juniper/ginger-buttress-east` ("I think I like
  this approach. I think it will work for sport climbing crags too, even if they're not in the canyons. We would
  just have to make a decision on how to group those."); front page = Pine Creek's map with every canyon in the
  list; one configuration file per canyon. Noted for later: the "canyon" level is really "a group with a map of
  its own" (Calico Basin already is not a canyon), so sport crags outside the canyons only need a decision on
  which groups to make.
- Step 1, configuration and pipeline. `pipeline/walls.json` and `pipeline/walls_calico.json` became
  `pipeline/region.json` (defaults, two named terrain squares, canyon order) and `pipeline/canyons/{pine-creek,
  juniper,calico-basin}.json` (converted by script, nothing retyped). New `pipeline/model.py` reads them and hands
  the build one flat record per face. `build_walls.py` loads one terrain square at a time (`use_terrain`), so one
  run builds Pine Creek, Juniper and Calico Basin; `WALLS_CONFIG` is gone. Names on the command line: a canyon,
  `canyon/face`, or a bare face id.
  Check: rebuilt all 11 faces and the map and compared with the committed files: all 22 face and plan files and
  `overview.json` are **byte-identical**. `index.json` differs only by `canyon` now being on every row. Numbers
  (Jun 21 h / Dec 21 h / Jun kWh / Dec kWh): dark-shadows 9.3 / 0.1 / 4.73 / 0.6, challenger 355°, 0.0 h Dec,
  ginger-buttress-east 7.8 / 2.7, northeast 6.8 / 0.6, funk-rock 10.7 / 0.1, same as before. Whole build: 50 s.
  Output folders, the index's shape and the viewer are unchanged in this step (`offmap` is still written, from the
  terrain square, until step 2 gives each canyon a map).
- Step 2, built data, maps and addresses.
  - Built files moved to `web/walls/<canyon>/` (`git mv`, same bytes). `web/walls/index.json` is now
    `{region, canyons: [{id, name}], walls: [...]}`; each row has `canyon` (id), `area` and `id`. `offmap` is gone.
    `data/build_stats.json` rows gained `canyon`. A partial rebuild (`build_walls.py calico-basin
    juniper/ginger-buttress-northeast flight-path`) leaves the index and every other file untouched (compared).
  - `build_overview.py [canyon ...]` writes `web/walls/<canyon>/overview.json`, one map per canyon, framed on that
    canyon's faces and kept inside its terrain square: Pine Creek 2144 m square (8 walls; it was 3008 m with Ginger
    Buttress on it), Juniper 848 m (2), Calico Basin 768 m (1). Boxes under 1.3 km use 2 m cells instead of 4 m, so
    a small canyon's map is not a blur; the scale bar reads 500 ft on those.
  - Viewer (`web/index.html`): a place is `''`, `<canyon>` or `<canyon>/<wall id>`; `placeFromPath()` also takes
    old `/<wall id>` and `/<canyon>/<area>` (first face); old `#<wall id>` and `#map` are rewritten at load. One
    map per canyon (`getOv`, cached), `/` shows the first canyon. The list (`listRows`) holds every wall grouped by
    canyon: the shown canyon first with numbers and colours, the others under a heading with "Open its map →",
    their Sun now / That day read from their own canyon's map data. "Not on this map", `offRows` and the per-wall
    fetch behind it are gone. A wall page's back link names its canyon and opens that canyon's map.
    "0 of 1 walls" now reads "0 of 1 wall".
  - `web/vercel.json` and `scripts/serve.py` send one- and two-word paths to `index.html`.
  - `pipeline/overview_map.py [canyon] [half]` reads the new configuration (and no longer fails on faces without
    their own lat/lon); `data/overview.png` came out identical.
  - Checked in the browser (`viewer-branch`, port 8001), no console errors: `/`, `/pine-creek`, `/juniper`,
    `/calico-basin` (Funk Rock outlined on its own map, dashed "draft" label), `/calico-basin/funk-rock` (banner),
    `/funk-rock`, `/ginger-buttress-east?...&view=hours`, `/dark-shadows?...`, `#dark-shadows`, `#map`,
    `/juniper/ginger-buttress`, `/no-such-wall` (goes to `/`); each old address ends on the new one with its query
    kept. Dark Shadows, Jun 21, Sun energy: 4.7 kWh/m². Phone width (375): no sideways scroll on a map page.
  - Not done on purpose: a single word that is both a canyon id and an old wall id resolves to the canyon (none
    clash today).
- Step 3, docs. README (current state, quick start, addresses, layout, the data format incl. `index.json` and
  `<canyon>/overview.json`, next steps), CLAUDE.md (the data model under Conventions, keep-in-sync, the address
  trap, a new trap on where the year's sun positions are taken, "Validating changes" with the new commands, Funk
  Rock's figures and the byte-identical rule), `web/how-it-works.html` section 1 (two terrain squares, canyons can
  share one, sun positions per square: under 0.05° across a square, from 2.3 km being 0.026° of longitude and
  0.021° of latitude). The worklist skill and `docs/tasks/README.md` each named `walls.json` once: reworded.
- Final run of "Validating changes": `check_sun.py` 1.53 W/m² max; full rebuild, `web/walls/` unchanged; maps
  rebuilt; `data/overview.png` identical; browser steps above. `data/build_stats.json` differs only in timings, so
  the committed one keeps the earlier timings.
- Generated data is committed (`web/walls/<canyon>/`, `index.json`, three `overview.json`). If main has changed
  walls since, rebuild after merging rather than hand-merging: `build_walls.py && build_overview.py`.

**Review notes**
- What changed: the configuration is `pipeline/region.json` + `pipeline/canyons/*.json` read by
  `pipeline/model.py`; `build_walls.py` builds any mix of canyons in one run, one terrain square at a time;
  `build_overview.py` writes a map per canyon; built data lives in `web/walls/<canyon>/`; addresses are
  `/<canyon>` and `/<canyon>/<wall>` with old ones redirected in the browser; the map pages list every wall by
  canyon. The stop-gap (`WALLS_CONFIG`, `walls_calico.json`, `offmap`, "Not on this map") is removed.
- How it was checked: byte comparison of every face and plan file against main's; the figures in CLAUDE.md; the
  browser on port 8001 for each canyon's map, a wall in each canyon and each kind of old address.
- What to look at: the three map pages (steps 1 to 3), since their framing is new, and `pipeline/canyons/juniper.json`
  as the example of an area with two faces whose routes live on the area.
- Left alone on purpose: which face a route belongs to is written down (faces list route names), not worked out
  from the rock it crosses; no area page (`/juniper/ginger-buttress` opens the first face); `/` is still a canyon's
  map, not a landing page. Face files still carry `canyon` (a name) only when they have a front view, as before,
  so that they stay byte-identical; the index is where the viewer reads canyon and area from.
- Not new tasks, but notes for existing ones: [red-rock-index](red-rock-index.md) can take canyon, area and face
  ids from `model.load()` and `index.json`, and should replace the map pages' habit of fetching every canyon's
  `overview.json` for the list (about 4 MB for 11 walls today). [red-rock-landing](red-rock-landing.md) replaces `/`.
  Sport crags outside the canyons need a grouping decision (owner's remark), nothing more.

**What this changes**
- Question answered: can the site hold several canyons and terrain squares, with Funk Rock on a map? Yes: 3
  canyons on 2 terrain squares from one build (50 s for all 11 faces), with 22 of 22 face files byte-identical.
- Makes unnecessary: the stop-gap second config; "a batch of quick areas using the stop-gap" as a separate idea
  (a quick area is now an entry in a canyon file); the data-model half of `more-canyons` and `juniper-publish`.
- Makes worth doing next: `red-rock-index` (unblocked, and the list now loads every canyon's map data), then
  `wall-sort-filter` / `red-rock-landing`; a batch of quick rough-draft areas can run beside it, one canyon file
  per session.

- **Sent back** (owner, review page, 12:15): "I find the Canyon switcher to be highly unintuitive and confusing."
  The switch was a small "Open its map →" link in the wall list beside one canyon's map.
- What followed, in the conversation (owner's words):
  - First try: a row of canyon buttons above the map. Asked what the list should then hold: "Only that canyon".
  - Then: "Let's actually explore some design options with crude mockups. Eventually, we're probably going to land
    on a search page that's going to allow you to filter around Sun or allow you to drill into the canyons. But
    maybe the landing page for now should just have the various subareas and allow you to drill in." Three crude
    mockups shown: A area cards, B one list of everything, C region map with pins.
  - "Would B not work once we add a rapid search filter?" Yes: a filter fixes the length, the canyon headings keep
    the orientation. Then: "I kind of like B, although we should show some relative indication of total sun on a
    wall in a given day in this list ... kind of like a signal strength indicator, but a relative sun indicator."
    Also: "We'll come back to the index later."
  This replaces the earlier answer "Pine Creek map, all listed" for the front page.
- Built (B):
  - `/` is now a front page of its own: every wall under its canyon heading (each heading has "Map →"), a filter
    box (wall or canyon name, as you type), and per wall its facing and **sun bars** for the chosen date. No map,
    no time slider there. `/<canyon>` is the map with only that canyon's walls; its "← All walls" link goes to
    `/`. A wall page's back link still goes to its canyon. The wall menu lists "All walls", then per canyon its
    map and its walls. The row of canyon buttons from the first try is removed; so are the other canyons' rows on
    a map page and the fetching of their map data.
  - Sun bars: `build_walls.py` now writes `sun` on each index row: hours of direct sun (wall average) ×10 for each
    day of the typical year, the row sums of the face's `year` map, 365 bytes per wall (`index.json` is 7.4 KB for
    11 walls). The page divides that day's hours by the day's daylight hours (sun above a flat horizon, from
    `sunPos` at the `lat`/`lon` now in `index.json`) and draws 0 to 4 bars at 5, 25, 50 and 75 %, with the hours
    beside them. No new sun calculation; face files are still byte-identical after the rebuild.
    Example, Dec 8: Dark Shadows 0.1 h, no bars; Brass Wall 6.6 h, 3 bars; Mescalito East 1.3 h, 1 bar. Jun 21:
    Dark Shadows 9.3 h, 3 bars.
  - Docs: `web/how-it-works.html` ("The bars on the front page"), README (addresses, `index.json`), CLAUDE.md
    (keep in sync, validating step 4).
  - Checked on port 8001, no console errors: `/` on Dec 8 and Jun 21; filter "jun" (heading + 2 faces), "brass"
    (1 wall), "zzz" (the no-match line); `/juniper` (2 rows, back link to `/`); list → Funk Rock → back;
    `/dark-shadows?…` still lands on `/pine-creek/dark-shadows`; `#map` lands on `/`.
  - For [red-rock-index](red-rock-index.md): `sun` is a first, coarse piece of its "sun signature" (a day total,
    no time of day). That task should absorb or replace it.
- Review notes above still describe the data and addresses. What changed after them: `/` is the list page, map
  pages hold only their own canyon, and the index carries `sun`. **What this changes**, added: the front page no
  longer loads any map data (index only, 7.4 KB), so the "about 4 MB for the list" note for red-rock-index is
  moot; `red-rock-landing` shrinks to "add sun search on top of this list".
- Owner, in the conversation, on the running front page: "It's looking great, but I don't like that the Canyon or
  area text is very small compared to the rows below it." The headings were 13 px (a rule meant for them lost to
  the map list's). Now 24 px in the heading face, above 15 px rows, with more room above each group. The phone
  picture in the evidence is from before this change.
- After the merge and deploy, owner in the conversation: "Can we do some kind of dial indicator that looks more
  sun-like instead of the service bars? Also, wherever it says "that day" can we put at least the month and day?"
  - The bars became a small sun used as a dial (`sunDial` in `web/index.html`): 8 rays, lit clockwise from the top,
    one per eighth of the day's daylight the wall is in direct sun, none under 5 %. Same number behind it (`sun`
    in `index.json` over daylight hours); the hours stay beside it. Dec 8: Brass Wall 6.6 h lights 5 rays,
    Mescalito East 1.3 h lights 1, Dark Shadows 0.1 h none.
  - "That day" is replaced by the chosen date everywhere: column headings read "Sun on Dec 8" (front page and
    route table) and "Dec 8" (map list); sentences carry the year ("on Sep 30, 2026, for a clear sky", the colour
    key, and the line under the day chart, which said "This date:").
  - `web/how-it-works.html`, README and CLAUDE.md reworded from bars to the dial. Checked on port 8001 at desktop
    width, no console errors; phone width not looked at for this change.
- Owner: "Isn't there another page that says "Sun Now"? Is that kind of confusing?" Yes: the map list's column and
  the route table's first column. Both now carry the slider's time: "Sun at 10:55 am" / "All of Sep 30" on a map
  page, "Sun at 10:55 am, first ~100 ft" (or "whole line") on a wall page, and the map page's explanation reads
  "Sun at 10:55 am = share of the wall in direct sun then". The headings are on fixed lines and the two columns
  were widened (map list 70 → 78 px; route table 112 → 126 px, 84 → 108 px on a phone), so nothing moves as the
  slider goes from 9:55 to 10:55 (measured at 375 px: heading 55 px high and the rows at the same place for both).

