---
title: Birdland on Brass Wall, the detailed way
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
# Birdland on Brass Wall, the detailed way

## Why
Birdland is Brass Wall's most climbed route and one of the most climbed in Red Rock, and the wall is a winter wall:
when it loses the sun is the question people open the page with. Brass Wall is on the site as one of the first walls,
made before the detailed way existed: one anchor point, the rock selected round it, and Birdland as a single start
placed by eye "±50 ft" with no line and no belays. The owner asked for Birdland the detailed way on 2026-12-10
("yeah we can do birdland! spawn it. hopefully goes better than before").

## Done when
- [ ] The log says what "before" was and what is done differently.
- [ ] The topo photo is chosen on evidence (the lidar drawn from where it was taken, beside it) and registered, with
      an error bar and independent checks.
- [ ] Birdland is a traced line with its belays in `pipeline/canyons/pine-creek.json`; cast pitch lengths are compared
      with the published ones.
- [ ] Decided with evidence: whether Brass Wall's face is now made from its routes with a front view, or stays as it is.
- [ ] `/pine-creek/brass-wall` and Pine Creek's map rebuilt; CLAUDE.md "Validating changes" passes with no other
      wall's files changed.
- [ ] Timings and lessons added to `docs/adding-an-area.md` and the add-area skill.

## Notes
- Photos (under `data/photos/trip-reports/pine-creek/`, not in git, never on the site): `red-rocks-2018/010` the left
  end of the wall from the approach with Birdland and six belays; `community-pillar/029` the whole hillside from high
  on Magic Mountain, no lines; `brass-wall/004` the wall from the approach, no lines; `brass-wall/003` the right end
  with five other routes.
- Published pitch lengths (the topo's own page): 110, 110, 85, 95, 95, 75 ft = 33.5, 33.5, 25.9, 29.0, 29.0, 22.9 m,
  570 ft in all (the topo's title says 560 ft). The route database gives 183 m and no pitch lengths.
- `src` in the canyon file is our record; the site names no source.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
### 2026-12-10
Started 07:25 (machine's clock). Branch `task/birdland`, in the worktree `vibrant-antonelli-717c4b`, with `data/*.tif`,
`data/naip`, `data/photos`, `data/rrb` and `.venv` linked from the main checkout.

**What "before" was** (2026-12-07 log, "Birdland on Brass Wall", commit `9770032`; `docs/ideas/redrockbeta.md`):
- Birdland was placed by eye on 2026-12-07: the same topo photo beside a lidar picture drawn from in front of the
  wall, two features picked to scale the photo's x to the picture's, and the start read off metre ticks: `u = -38 m`,
  "expect ±50 ft". No camera was solved, so nothing measured the error; the ±50 ft is a guess.
- Only a start: no line, no belays, no pitch lengths. The page shows a fall line from that point.
- Nothing independent agreed with it. The route database's point for Birdland is 43 m away (u +5), and that point is
  the wall pin handed down, not a survey, so the disagreement was left open (`redrockbeta-explore`, "the Birdland
  disagreement").
- `photo-registration` meant to prove itself on Birdland and dropped it ("it is on Brass Wall, a third wall").
- The wall itself is the old kind: a 241 x 318 m selection round one point that takes in the upper tier the route
  database calls Out of Control Area (`pine-creek-to-standard`), no front view, 5,814 points, facing 132 degrees,
  8.4 h on Jun 21 and 6.5 h on Dec 21.

**What is done differently:** the photo gets a solved camera with an error bar; the line and its six belays are cast
onto the rock; pitch lengths are compared with the published ones; the route's own features (the chimney beside
pitch 2, the big corner right of the buttress) are checked against the lidar; and the old start is reported against
the new one rather than trusted.
