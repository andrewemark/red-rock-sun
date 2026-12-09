---
title: Running Man Wall, the quick way: a sample area before a batch
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-09
done: 2026-12-09
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-09 # date the user approved the finished work
---
# Running Man Wall, the quick way: a sample area before a batch

## Why
The owner chose quick areas as the project's main line on 2026-12-09, then said: "just do one, like running man, to
start; we can decide on the others to quickly add if we like the result." Funk Rock, the only quick area so far, was
an easy case: nine routes on one slab with nothing like it nearby. Running Man Wall is the harder one: 24 routes, one
approximate map point for all of them, in hills made of parallel cliffs that face the same way. This is the sample
the owner judges before a batch of five more is started, and the occasion to write the quick way down as steps.

## Done when
- [x] The wall lies inside terrain already on disk, with the distance to the edge stated, before anything is built.
- [x] The owner has said where the wall sits on the site.
- [x] Running Man Wall has a page and its group a map, labelled as a rough draft, with the routes that mark the
      wall's extent and the best-known ones, and the routes left out are named with the reason.
- [x] One picture shows the selected rock and the route lines, for the owner to judge.
- [x] The quick way is written in `docs/adding-an-area.md` as numbered steps with commands, who does what, times, what
      goes wrong and how a rough draft is upgraded; the matching boxes in `area-procedure` are ticked.
- [x] The work log has the clock time of each step and the total.
- [x] Checks from CLAUDE.md "Validating changes" pass; every other wall's files are byte-identical; the new page and
      its map work at phone width with no console errors; `web/how-it-works.html` updated where the build changed.

## Notes
- Address: `/calico-hills/running-man-wall`, in a new group "Calico Hills" (`pipeline/canyons/calico-hills.json`) that
  shares Calico Basin's terrain square. The five areas on hold are Calico Hills crags and would join it; whether
  they fit the square on disk has not been checked (Running Man Wall is 414 m from its west edge).
- Where the positions come from is in the canyon file's `src` fields, not on the site.
- `tools/quick_area.py` (new) does the quick way's four hand steps: `routes`, `look`, `starts`, `show`.

## How to check
About 3 minutes. The viewer is running from this branch on port 8052 (launch entry `viewer-rmw`).

1. Look at the picture. Left: from above, north up. Right: from in front. Is the orange rock Running Man Wall: the
   main wall (routes 3 to 10), the gully and upper tier right of Running Man (11 to 13), the prow (14) and the slabby
   wall at the right (15)? Are the left-end slabs (1, 2) about where Frictiony Face and Eat My Shorts are?
   ![Selected rock in plan and from in front, routes numbered left to right](checks/running-man-wall/selected-rock.png)
2. Open [Running Man Wall today at 1 pm](http://localhost:8052/calico-hills/running-man-wall?date=2026-12-09&time=13:00).
   Under the title, the dashed "ROUGH DRAFT" box. Then "98% in sun", sun on at least a quarter of the wall from
   7:45 am to 3:45 pm, and the wall from in front with all 15 route numbers inside the picture. Does a December day
   there feel like that: sun from soon after you arrive until about 40 minutes before sunset?
3. Open [the same wall on Jun 21](http://localhost:8052/calico-hills/running-man-wall?date=2027-06-21&time=13:00):
   8.9 h of direct sun, on at least a quarter of the wall from 9:30 am to 7:25 pm. Believable for a wall nobody climbs
   in summer?
4. Open [the Calico Hills map](http://localhost:8052/calico-hills?date=2026-12-09&time=13:00): one wall, with a dashed
   label "Running Man Wall · draft". Is "Calico Hills" the right name and the right place for it?
5. Open [the front page](http://localhost:8052/?date=2026-12-09): "Calico Hills" as a fourth group under Calico Basin,
   with Running Man Wall marked "ROUGH DRAFT", SW 218°, 7.1 h.

Evidence:
- **Today (Dec 9):** 7.1 h of direct sun on the wall as a whole, 5.1 kWh/m². Routes on the main wall 7.4 to 8.1 h
  (Running Man 7.8 h); the gully, prow and right-hand wall 6.0 to 6.8 h; the left-end slabs 6.9 to 7.0 h.
- **Jun 21:** 8.9 h, 5.9 kWh/m². Running Man 9.2 h; the gully's routes 6.8 to 7.3 h. **Dec 21:** 7.1 h.
- The wall as selected: faces 218° (south-west), 230 m long, 1,907 points. The band in the lidar is 280 m long and
  about 70 m tall, at the contact of the red rock and the white.
- Two outside statements agree with the model, both unchecked by anyone here: the area's page elsewhere says the
  wall is almost always in the sun except the last half hour, when the sun goes behind the mountains (the model: sun
  leaves at 3:45 pm today, sunset is 4:26 pm); the route database's own estimate is sun from about 8:30 am to 4:30 pm in
  winter (the model: 7:45 am to 3:45 pm).
- After a full rebuild, `git status` shows no other wall's file changed; the figures in CLAUDE.md "Validating changes"
  are unchanged (Dark Shadows 9.3 / 0.1 / 4.73 / 0.6, Challenger 355° and 0.0, Ginger Buttress 2.7 / 7.8 and 0.6 / 6.8,
  Magic Mountain 6.9 / 0.1 and 1614 cells, Funk Rock 10.7 / 0.1); `tests/check_sun.py` passes (1.53 W/m²).
- At 375 px wide the wall page, the Calico Hills map and the front page do not scroll sideways. No console errors on
  `/`, `/calico-hills`, `/calico-hills/running-man-wall`, `/calico-basin`, `/how-it-works`. Old addresses
  `/dark-shadows` and `#dark-shadows` end at `/pine-creek/dark-shadows` with the query kept; `/running-man-wall` ends
  at `/calico-hills/running-man-wall`.

What I am unsure of:
- **That this band is the crag.** It rests on one map point that sits exactly at the foot of the band, the facing,
  the height, and features that match the descriptions (a gully at the west end, a cleft with an upper tier, a prow,
  a 60 m slabby wall to the right). No photo of the whole wall with route lines was found to confirm it.
- **Where along the wall each route is.** Running Man is put at the map point; the routes described relative to it
  (3 to 9) should be within 15 m. The left-end slabs (1, 2) and Yodritch (15) have no fixed feature and may be 30 m
  off. Vile Pile (10) is a guess. On this wall that moves a route's hours by a few tenths, not more.
- **The gully routes (11 to 13).** They are on a tier set back above the main wall and on the gully's west-facing
  side. Their lines are fall lines on the right rock, but these are the starts most likely to be on the wrong ledge.
- **The wall average includes rock above the anchors.** The band is 70 m tall and most routes are 25 to 40 m, so
  the orange reaches higher than anyone climbs. The route rows use only rock beside each line.

Not checked:
- Nobody has stood there. The summer number is from the same model as everywhere else.
- On a phone the route numbers 6 to 9 overlap in the picture (starts 3 to 4 m apart on a 230 m wall).
- Whether the five areas on hold fit the terrain square on disk.
- `overview_map.py calico-hills 1300` was run but its picture not studied: the picture above shows the same thing closer.

## Work log

### 2026-12-09
Plan: check the terrain, ask the owner where it sits, then Funk Rock's recipe (routes, starts by eye, fall lines, face
from routes, a picture of the selected rock, rough draft), writing the steps down as they are done. Clock times are
the machine's.

- **06:24 start.** Read the notes, Funk Rock's task, the area doc. Linked `data/*.tif`, `data/naip`, `data/photos`,
  `data/rrb` and `.venv` from the main checkout.
- **06:25 terrain.** The route database has the area with 24 routes, all carrying one approximate point (36.16016,
  -115.4423); the area's own point is 9 m from it. Both are inside the Calico Basin square, 414 m from its west edge
  (985 m from the north). Nothing to fetch.
- **06:25 to 06:30 finding the crag and reading where routes start.** Drew steep rock coloured by facing round the
  point: a dozen south-west-facing bands within 250 m, so the point alone does not pick the wall. Fetched a
  public-domain aerial of the same box and drew the lidar from in front. The point sits exactly on the foot of the
  largest band: 280 m long, about 70 m tall, base 1,310 to 1,330 m (the database says 1,335 m), on the contact of
  red and white rock. Looked at the area's page and three photos on another site in the browser (nothing saved): its
  description, approach and facing agree; none of the photos shows the whole wall with lines. Tabled the band every
  8 m along its length (foot, top, steepness): a gully going back at the west end, the steepest rock (71 to 76° in
  the lidar, which reads low on vertical rock) where Running Man should be, the cliff splitting 15 m right of the
  point into a cleft with an upper tier, a prow, then a 55 to 70 m wall. That is the order the descriptions give.
  The scratch scripts for these pictures became `tools/quick_area.py` (`routes`, `look`, `starts`, `show`).
- **06:31 starts.** 15 routes given a distance along the wall from the point and dropped on the cliff foot by
  `quick_area.py starts`. Left out, and why: Brain Damage (60 m up the west-end gully, other rock), Boschton Marathon
  (on a detached block), True Lies (short, starts in a gully), Calico Terror (no feature to place it by), Predator
  (a diagonal crack crossing three placed routes), Funk Flex (joins Red Heat), Fibonacci Wall and Northern Lights (new,
  no stars, placed only relative to Falstaff), Falstaff (shares Yodritch's start). They are listed on the page as not
  placed.
- **06:31 the owner's answer.** Asked where the wall sits (my pick: a new group, Calico Hills). Answer: "New group:
  Calico Hills". `pipeline/canyons/calico-hills.json`, on Calico Basin's terrain square; `region.json` lists it fourth.
- **06:32 build.** First build stopped with an error: the plan view takes 800 m round the wall and the wall is 414 m
  from the square's edge. `plan_grid()` in `build_walls.py` now fills what lies beyond the 1 m square from the far
  grid; walls further in take the old path. Built in 7 s: 1,907 points, faces 218°, Dec 21 7.1 h, Jun 21 8.9 h.
  One face: the main wall, the gully's west-facing side and the right-hand wall are all within the 60° the selection
  allows, and the per-route numbers show the difference (gully routes about an hour less).
- **06:33 picture and page.** `quick_area.py show` wrote `checks/running-man-wall/selected-rock.png`. On the page the
  front view cut off both ends of the wall (routes 1, 2 and 15 outside the picture): the picture's shape was capped
  at 1.25 wide to 1 high. `front_view()` now widens the picture up to 2:1 for a face that does not fit, then steps
  back. Rebuilt; all 15 routes in the picture. **Built and on its page 9 minutes after the start.**
- **06:34 to 06:36 checks and docs.** Full rebuild of every wall and map: no other wall's file changed, so neither
  build change touches an existing wall. `check_sun.py` passes. Browser checks as listed under "How to check".
  Wrote "The quick way" in `docs/adding-an-area.md`; ticked two boxes in `area-procedure` (with the coordinator's
  leave) and logged there; README (four groups, the new tool, addresses), `web/how-it-works.html` (the square covers
  the near end of the Calico Hills; the front view's shape for a wide crag), CLAUDE.md (validation figures for the
  new wall, the shared square, the pointer to the written quick way).
- Generated data committed: `web/walls/calico-hills/` (wall, plan, overview), `web/walls/index.json` (one row added),
  `data/build_stats.json`. On merge, rebuild rather than hand-merge.
- **06:37 the board could not see this task.** `scripts/tasks.py` read task files from main only, so a task created on
  its own branch never reached "Awaiting review" or the review page. `load()` now also takes a task file that exists
  only on the branch claiming it. Until this is merged, the review page shows this task only when run from this
  worktree (it is: port 8020).
- Not committed: the `viewer-rmw` entry in `.claude/launch.json` (this worktree only).

**Review notes**
- Changed: new `pipeline/canyons/calico-hills.json`; `pipeline/region.json` (fourth canyon); `pipeline/build_walls.py`
  (`plan_grid()` for a wall near its square's edge; the front view widens for a long crag); new `tools/quick_area.py`;
  `docs/adding-an-area.md` (the quick way); README, CLAUDE.md, `web/how-it-works.html`; `.gitignore` (`data/quick/`);
  `scripts/tasks.py` (a task created on its own branch shows on the board);
  generated data for one wall and one map; this file and its picture; `area-procedure` (boxes and a log line).
- Checked: CLAUDE.md validation steps 1, 2 and 4 in full; step 3 run for the new group only.
- Look at: the picture first. Then whether a 15-route crag on a phone needs the route numbers thinned.
- Tool fixes made (small): the four `quick_area.py` commands; the two build fixes above.
- Bigger ones, not made, with what each would save per area:
  1. `quick_area.py starts` writing the routes straight into the canyon's file, with `src` notes from a template:
     about 1 minute, and no hand-copying of coordinates.
  2. A check, per route, that the fall line reaches the route's length, with the start nudged along the foot when it
     does not (routes 1 and 2 here stop early): about 1 minute, and fewer odd-looking lines.
  3. A batch command: one area's `routes`, `look` and terrain check for a list of areas at once, so the hand step is
     only the reading: about 2 minutes per area in a batch.
  4. Route numbers that do not overlap on a wide crag at phone width (viewer): no time saved, but every sport crag
     with 15 routes will look like this one.
  5. A second terrain square (or a wider one) for the Calico Hills: 20 s to fetch, needed before any area more than
     about 1 km west or north of this wall.

**What this changes**
- Question answered: is a quick area good enough to batch, on a crag with 24 routes? The recipe held on the hard
  case: 9 minutes from start to a built page with 15 routes, about 12 with checks, one question to the owner, and
  sun numbers that agree with what two outside sources say about the wall. What it cannot give is certainty about
  individual starts (15 to 30 m), and it needed route descriptions to work: without them it would have been the map
  point and even spacing. Whether the result is good enough is the owner's judgement on the picture.
- Makes unnecessary: writing the quick way as a separate job (done here; `area-procedure` is left with the trial of
  the detailed steps by a fresh session). Funk Rock's scratch scripts.
- Worth doing next: if the owner likes it, the batch of five, about 10 minutes each with the tool (under an hour in
  all, one session, one at a time since they share `calico-hills.json` and `index.json`). For a batch I would do
  differently: check all five against the terrain square first and fetch once; ask the owner one question for the
  whole batch, not one per area; make fixes 1 to 3 above before starting; show all five pictures on one review page.
- **Approved.** Asked "Is the orange rock Running Man Wall, and may it go live as a rough draft?", the owner answered in the conversation: "Yes, publish it". Merge and deploy follow on main.
