---
title: Rough-draft areas: what to show for routes, so the page earns trust
status: done        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-09
done: 2026-12-10
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on        # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-10 # date the user approved the finished work
---
# Rough-draft areas: what to show for routes, so the page earns trust

## Why
Three areas are live as rough drafts: Funk Rock, Running Man Wall and the Great Red Book area. The owner's
judgement after seeing all three (2026-12-09):
- The area outlines are "fantastically useful".
- Funk Rock's route lines were "pretty good" because its routes run straight up a slab.
- On the two bigger areas the route lines "are probably pretty wrong": the areas are larger, good photos were
  used less, and a fall line is a poor guess for a route that wanders.
- So: rough-draft route lines, as opposed to lines put through the photo registration pipeline for trad routes,
  are "pretty bad". They are worth having as drafts, and when we come back to rough-draft areas "we should
  consider what makes for most user trust and best ux".

Today a rough-draft page draws those lines much as a detailed page draws traced ones, and gives each route its
own sun numbers from a band round its line. A climber cannot tell which part of the page to believe. The wall's
outline and its sun are sound; the individual lines and the per-route numbers built on them are not.

The standard, in the owner's words the same morning: "i want this site to have fantastic accuracy, and not just
spray bad info. i love what we've done with the big routes, and we just need to find the right disclaimers or
improvements for the sport crags to get them out of draft, and even the draft areas we should think."

## Done when
- [x] Decided with the owner what a rough-draft area shows for its routes, from options tried on the live drafts and looked
      at on a phone: as now, starts only, thin dashed lines labelled "rough guesses". Owner chose **starts only** for routes
      nobody has cross-checked; Funk Rock keeps its lines, Great Red Book keeps its traced corner line.
      (Owner 2026-12-10. The "wide soft zone" was not tried: the owner chose before it was needed.)
- [x] Decided what numbers a rough-draft route gets: a start-only route has none of its own (dashes in the table, or no
      number columns when no route on the wall has any); the wall's sun is the one to go by. Routes with a line keep theirs.
- [x] The rough-draft banner says what can be trusted ("This wall's outline and its sun are a good guide") and whether the
      routes have lines, without saying how anything was sourced or checked. The Rough draft label stays (owner).
- [x] Built in the build and the viewer, applied to Funk Rock, Running Man Wall and the Great Red Book area, and
      `docs/adding-an-area.md` (the quick way) changed to match.
- [x] README data format updated; `web/how-it-works.html` needed no change (its sentence on approximate routes stays true);
      checks from CLAUDE.md "Validating changes" pass.
- Moved out: "what takes a sport crag out of draft" is now its own task, `sport-crag-out-of-draft`, because the owner wants
  these kept marked rough draft for now.

## Notes
- The face is made from its routes, so the outline depends on roughly where the routes are, not on each line being
  right. Find out how little route placement the outline needs: the two ends of the crag and its height may do.
- A rough draft becomes a detailed area by registering a photo (about half an hour, `docs/adding-an-area.md`).
  The page could say nothing about that, or the route list could simply get lines when they exist.
- Related: the band used for rough lines' numbers stays at 12 m (owner, 2026-12-08); neighbouring routes on a
  crowded crag then share most of their points, which is another reason per-route numbers there mean little.
- Not now: the owner banked this for when we come back to the rough-draft areas. It should be settled before
  many more are added, since each new draft gets lines that this task may remove.

## How to check
About 3 minutes. Branch `task/rough-draft-routes`; served locally at http://localhost:8031 (or `python3 scripts/serve.py`).

1. [Running Man Wall in 3D](http://localhost:8031/calico-hills/running-man-wall?date=2026-12-10&time=11:00): numbered
   start marks only, no lines. The banner says the outline and sun are a good guide and where each route goes is not
   known well enough to draw. The route table is a plain list with no number columns. 95 % in sun, as before.
2. Press **Flat** on the same page: the same marks on the front view, no lines.
3. [Great Red Book area](http://localhost:8031/calico-hills/great-red-book?date=2026-12-10&time=13:00): route 10, Great
   Red Book, keeps its solid line beside the corner and its own numbers (96 %, 5.4 h). The other 18 routes show a start
   mark and dashes in the table.
4. [Funk Rock](http://localhost:8031/calico-basin/funk-rock?date=2026-12-10&time=13:00): unchanged lines and numbers. The
   banner now reads "This wall's outline and its sun are a good guide. Route lines are approximate."

Evidence:
- Running Man Wall before and after, 3D and flat:
  ![before, 3D](checks/rough-draft-routes/rmw-now-3d.jpg) ![after, 3D](checks/rough-draft-routes/rmw-after-3d.jpg)
  ![before, flat](checks/rough-draft-routes/rmw-now-flat.jpg) ![after, flat](checks/rough-draft-routes/rmw-after-flat.jpg)
- ![Great Red Book after, 3D](checks/rough-draft-routes/grb-after-3d.jpg) ![Funk Rock after, 3D](checks/rough-draft-routes/funk-after-3d.jpg)
- The options as shown for the decision: ![now / A / B](checks/rough-draft-routes/rmw-options.jpg)
- Numbers unchanged: Funk Rock 10.7 / 0.1 h; Running Man Wall 8.9 / 7.1 h, 1907 cells, 218°; Great Red Book area 9.0 / 6.7 h,
  1669 cells, 237°; all the other walls as in CLAUDE.md. After full rebuilds of all five canyons and their overviews, only
  the two Calico Hills walls' `.json` and `.3d.json` changed, and in them only `routes`. Every start is where it was.
  Funk Rock's files, `index.json`, every overview and every detailed and plain wall are byte-identical.
- `tests/check_sun.py`: max 0.017°, 1.53 W/m². No console errors; a `3d=0` page fetches no 3D files; old address
  `/dark-shadows` lands on `/pine-creek/dark-shadows` with the query kept; Ginger Buttress east 98 % in sun, 3 routes.
- At phone width (375 px), the Great Red Book table fits with its dashes. Its 19 start marks crowd at the wall's foot in 3D,
  as they did before.

Not checked: on a real phone (only the 375 px browser size).

Accepted along the way (owner, 2026-12-10, about 16:20): "I feel like the Funk Rock Wall is totally good enough … We did a
good line on Great Red Book, but the other ones we haven't cross-checked with anything"; picked "A: starts only";
"I still like keeping these marked as rough draft".

## Work log

### 2026-12-10
- Picked up as the main line (coordinator's pick; owner chose it). Branch `task/rough-draft-routes`, worktree
  `../red_rock_sun-rough-draft-routes`. Plan: one decision with pictures, then a contained change.
- Mocked the options in the viewer (temporary, never committed: `localStorage.rmock`) and photographed Running Man Wall,
  Dec 10 11:00, flat and 3D: as now, A starts only, B thin dashed lines labelled "Route lines: rough guesses"
  (`checks/rough-draft-routes/rmw-options.jpg`); Great Red Book and Funk Rock under A.
- **Owner's decisions (2026-12-10, ~16:20):**
  - "I feel like the Funk Rock Wall is totally good enough, but some of the other walls have overlaps. We did a good
    line on Great Red Book, but the other ones we haven't cross-checked with anything." So Funk Rock keeps its lines and
    Great Red Book's own traced corner line stays.
  - For the rest (all of Running Man Wall, Great Red Book area's other 18 routes): **A, starts only**. No line, no
    per-route sun numbers; the wall's outline and sun unchanged.
  - "I still like keeping these marked as rough draft": all three keep the Rough draft tag and banner.
- Design: the build decides (the wall files carry no line we do not stand behind). In a `rough` area, a route that is not
  `fit: "traced"` is written as a start only, unless the area has `show_lines` (Funk Rock). The face is still made from
  the full fall lines, so outline and sun do not change. The viewer needs no drawing change (a one-point line draws as
  its start mark, flat and 3D); the route table shows no numbers for such routes and the banner says what to trust.
- Built: `pipeline/build_walls.py` `start_only()`. In a `rough` area without `show_lines`, a route that is not traced is
  written with `line: false`, `vl` = its start point, `vt`/`cells` empty, no `len`. The 3D file gets one point and no marks.
  The face is still made from the whole fall line. `pipeline/canyons/calico-basin.json`: Funk Rock gets `show_lines`.
  `pipeline/model.py` docstring, README data format, `docs/adding-an-area.md` quick way updated.
- Viewer (`web/index.html` only): banner text is filled per wall after load (`roughRoutes()`), and the route table shows
  dashes for start-only routes or drops its number columns when every route is start-only (`.rt.nonum`). No drawing
  change: a one-point line already draws as its start mark in `drawView` and in `wall3d.js`. `cellCols`/`drawFace`/
  `drawView` are untouched. `wall3d.js` is unchanged.
- Rebuilt calico-basin, calico-hills, pine-creek, juniper, mt-wilson and all five overviews: only the two Calico Hills
  walls changed (routes only). `data/build_stats.json` changed only in timings, so it was not committed.
- The banner grows by a line on Running Man Wall and Great Red Book once the wall loads (the text depends on the routes).
  A small shift, accepted.
- Follow-up: `sport-crag-out-of-draft` (explore, hands-on): what takes a sport crag out of draft.
- **Review notes.** Changed what the three rough-draft pages show for routes, per the owner's choice: start marks only for
  routes nobody has cross-checked, with no numbers of their own. Funk Rock's lines and Great Red Book's corner line stay.
  Checked by full rebuilds (byte-identical everywhere except the two Calico Hills walls' routes), the sun test, and pages
  in the browser at desktop and phone width. Look at the banner wording and the table on Great Red Book.
  **What this changes**
  - Answered: rough-draft pages show 33 untrusted route lines as start marks only (15 on Running Man Wall, 18 on the Great
    Red Book area, plus their 3D lines); 10 lines stay (Funk Rock's 9, Great Red Book's corner).
  - Makes unnecessary: placing quick-way route lines carefully. Fall lines now only have to make the face.
  - Makes worth doing: `sport-crag-out-of-draft` (what would lift the label), and `world-anchored-routes`/photo
    registration for the two Calico Hills walls if their lines are wanted back.

- Owner approved in the session, 2026-12-10: "Yes, merge it". Merging; deploy waits for the owner's word.
