---
title: The Great Red Book area, the quick way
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
checked:            # date the user approved the finished work
---
# The Great Red Book area, the quick way

## Why
After approving Running Man Wall as the sample of the quick way, the owner looked at the batch on hold and said:
"cannibal is really hard because its super overhung. seems like one to skip. maybe Great Red Book next pls". This is
the second Calico Hills area as a rough draft, and the first one done by following the written quick way with
`tools/quick_area.py` from the start.

## Done when
- [x] The area lies inside terrain on disk, with the distance to the edge stated.
- [x] The Great Red Book area has a page in the Calico Hills group and is on its map, labelled as a rough draft,
      with the routes left out named.
- [x] One picture shows the selected rock and the route lines for the owner to judge.
- [x] Checks from CLAUDE.md "Validating changes" pass; every other wall's files are byte-identical; the page and the
      map work at phone width with no console errors. No calculation changed, so `web/how-it-works.html` is untouched.
- [x] What the written steps missed is added to `docs/adding-an-area.md`.

## Notes
- Address: `/calico-hills/great-red-book`. Cannibal Crag is skipped on the owner's word; The Gallery, Panty Wall and
  The Fringe are still on hold.
- This is a slab of two- to four-pitch routes up to 89 m with a classic trad line, not a single-pitch sport crag.
  The owner asked for it as a rough draft; it is a candidate for the detailed way later.

## How to check
About 3 minutes. The viewer is running from this branch on port 8052 (launch entry `viewer-rmw`).

1. Look at the picture. Left: from above, north up. Right: from in front. Is the orange rock the big red slab, with
   Great Red Book (10) at the dihedral, the short routes at the left end (1 to 5) and the corridor routes at the
   right (17 to 19)?
   ![Selected rock in plan and from in front, routes numbered left to right](checks/great-red-book/selected-rock.png)
2. Open [the Great Red Book area today at 1 pm](http://localhost:8052/calico-hills/great-red-book?date=2026-12-09&time=13:00).
   The rough-draft box, "93% in sun", sun on at least a quarter of the wall from 8:20 am to 3:55 pm, and the slab from
   in front with a shaded stripe where the dihedral is and 19 route numbers. Does the dihedral sit where route 10 is?
3. Open [the same wall on Jun 21](http://localhost:8052/calico-hills/great-red-book?date=2027-06-21&time=13:00):
   9.0 h of direct sun, from 9:50 am to 7:25 pm.
4. Open [the Calico Hills map](http://localhost:8052/calico-hills?date=2026-12-09&time=13:00): two walls now, Running
   Man Wall at the upper left and this one at the lower right, both labelled as drafts.

Evidence:
- **Today (Dec 9):** 6.7 h of direct sun on the wall as a whole, 4.3 kWh/m². Great Red Book 6.6 h; the left end
  5.3 to 5.7 h (it loses the morning to the rock on its left); the routes right of the dihedral 6.5 to 7.6 h.
- **Jun 21:** 9.0 h, 6.5 kWh/m²; Great Red Book 9.2 h. **Dec 21:** 6.8 h.
- The wall as selected: faces 237° (west-south-west), 191 m long, 1,691 points. 1,102 m inside the terrain square.
- After a full rebuild no other wall's file changed (Running Man Wall included); the "Validating changes" figures are
  unchanged; `tests/check_sun.py` passes (1.53 W/m²). The Calico Hills map was rebuilt: it is now 1.5 km across.
- At 375 px wide the page and the map do not scroll sideways; no console errors.

What I am unsure of:
- **The left half is solid, the right half is not.** Nine routes carry their own points in the database, and eight
  of them (1 to 5, 7, 8, 10) are used as starts as they are. Routes 6, 9 and 11 are placed between those, within
  about 10 m. Routes 12 to 19 are placed by description from one guess: that the "mushroom boulder" is the 8 m
  boulder the lidar shows 40 m right of the dihedral, and that the "corridor" is the gap behind the rib there.
  They may be 20 to 30 m off along the wall.
- **Route lines are fall lines.** Great Red Book follows a left-leaning dihedral; its line here goes straight up
  the slab from its start. Its numbers are for that strip of slab, not for the inside of the corner, which the
  picture shows is shaded differently.
- **Pitch marks.** From the database's pitch lengths where it has them; Great Red Book has none, so no mark.

Not checked:
- Nobody has stood there. On a phone the route numbers at the left end overlap.
- 17 of the 36 routes are not placed (listed on the page): variations and second-tier routes that start from ledges,
  routes with no description to place them by, and close neighbours of placed routes.

## Work log

### 2026-12-09
Followed "The quick way" in `docs/adding-an-area.md`. Clock times are the machine's.

- **07:02 start.** New branch `task/great-red-book` from main in the same worktree. `quick_area.py routes`: 36 routes,
  11 distinct map points, 1,102 m inside the Calico Basin square. `quick_area.py look`: several south-west-facing
  bands near the area's approximate point, as at Running Man Wall.
- **07:03 the crag.** Nine routes have points not marked approximate. Plotted, they lie in a line along the foot of
  one slab (Compersion at the left end to Great Red Book), which settles which band it is and gives the wall's
  direction (strike 145°, faces about 235°). The area's own point is 25 m in front of the slab.
- **07:04 starts.** 19 routes: 8 from their own points, 11 by distance right of Great Red Book's point with
  `quick_area.py starts --steep 45` (a slab: the default 55° found nothing sensible). First run put routes 13 to 19
  on a rib in front of the slab, 20 to 30 m lower than their neighbours; the descriptions say "in the corridor", so
  they were re-run with `@-6` and came out level with the rest (1,311 to 1,320 m).
  `starts` now takes `--steep` and fills in pitch lengths from the database.
- **07:05 build and picture.** Added the area to `pipeline/canyons/calico-hills.json`. Built in 6 s: 1,691 points,
  faces 237°, Dec 21 6.8 h, Jun 21 9.0 h. `quick_area.py show`: the slab in one piece, lines fanning across it. On
  the page the front view shows the dihedral as a shaded stripe at route 10, an independent sign that Great Red
  Book's point is right. **Built and on its page about 4 minutes after the start (checks done by 07:06)**, with no fault in the build.
- **07:05 to 07:06 checks.** Full rebuild: only this wall's files, `index.json`, the Calico Hills `overview.json` and
  `build_stats.json` changed. Browser checks as under "How to check".
- Docs: `docs/adding-an-area.md` gains three things the steps missed (routes with their own points, slabs, a rib in
  front of the wall); README and CLAUDE.md name the new wall and its figures.
- Not placed, and why: Cromulent Crack and Too School Foor Cool (high on the north-facing left side); Cognitive
  Overload (starts from a ledge two pitches up); Bury the Hatchet and Animal Boy (variations on the dihedral's
  arete); The Curver, G. Dog, Zero Shot, Tomato Amnesia, See Spot Run, Chips Ahoy II, Stone Hammer, Seams Novel, Chips
  Away (close neighbours of placed routes, low stars or slanting lines); Michi's Fear (no description); Sandstone
  Cowboy and Bad Grammer (no stars, beyond the corridor's end).

**Review notes**
- Changed: `pipeline/canyons/calico-hills.json` (a second area); `tools/quick_area.py` (`--steep`, pitch lengths);
  `docs/adding-an-area.md`, README, CLAUDE.md; generated data for one wall, the Calico Hills map and `index.json`;
  this file and its picture. No calculation change.
- Checked: CLAUDE.md validation steps 1, 2 and 4.
- Look at: the picture, and whether routes 12 to 19 are in the right order and about the right place.

**What this changes**
- Question answered: does the written quick way work when followed? Yes: about 4 minutes to a built page with 19 routes
  and no build fault, against 9 for Running Man Wall while the tool was being written. Routes with their own points
  made the left half far more certain than anything on Running Man Wall.
- Makes unnecessary: nothing.
- Worth doing next: the owner's pick from The Gallery, Panty Wall and The Fringe; and this area as a candidate for
  the detailed way, since its routes are long and the classic follows a corner the fall line cannot.
