---
title: Narrow Dark Shadows Wall's extent: it spills onto Mescalito on the left and a bit on the right
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done:
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked:            # date the user approved the finished work
---
# Narrow Dark Shadows Wall's extent: it spills onto Mescalito on the left and a bit on the right

## Why
The owner, 2026-12-10: "we should narrow the extent of the dark shaadows area. its on a bunch of mescalito... the left
side is long and the right a bit too. good opportunity for the area crop like we did on other pages."

Dark Shadows Wall's face is still the automatic selection around one point (radius 170 m, `pipeline/canyons/pine-creek.json`),
so it takes in rock that is Mescalito's, not the wall climbers mean. The page's sun hours and energy are then an
average over the wrong rock, and the outline on Pine Creek's map covers too much. The walls done since (Ginger
Buttress, Magic Mountain, Brownstone) have an extent somebody set; this one, the repo's validation wall, does not.

## Done when
- [ ] Dark Shadows Wall's face is cropped to the wall itself: shorter on the left (a lot) and on the right (a little),
      by the same means the other cropped pages use (find which: a face made from its routes, a set outline, or a
      crop of the view; say which and why in the log).
- [ ] The owner has looked at the new extent on Pine Creek's map and on the wall's page and says it is the wall.
- [ ] The five routes placed on 2026-12-09 still sit on the face, at the same places on the rock.
- [ ] The sun numbers move because the rock changed: the new Jun 21 / Dec 21 hours and kWh are in the log with the
      old ones (9.3 / 0.1 h, 4.7 / 0.6 kWh), and CLAUDE.md "Validating changes", README and anything on
      `web/how-it-works.html` that quotes them are updated in the same change. No other wall's files change.
- [ ] Checks from CLAUDE.md "Validating changes" pass; web/how-it-works.html updated if a calculation changed.

## Notes
- Banked by the coordinator from the owner's words; nobody has looked at the rock yet. Start by drawing the current
  extent (`python pipeline/overview_map.py`) and asking the owner where the left and right ends should be.
- Open question for the owner: is the upper face "to the top of Mescalito" (added earlier on purpose, see CLAUDE.md)
  part of what should go, or only the sides?
- Related: [face-outline-control](face-outline-control.md) (a face with a set outline), which this may use or
  partly settle. Whether the cropped wall also earns a front view and the "Detailed" tag is a separate choice.

## How to check
Filled in when the work is finished: see the worklist skill, "Finish".

## Work log
### 2026-12-10
- 06:49 start. Branch `task-dark-shadows-extent` in its own worktree (`../red_rock_sun-dark-shadows-extent`); data and
  `.venv` linked from the main checkout.
- **How the cropped pages were done.** All of them (Ginger Buttress x2, Brownstone, Magic Mountain, Funk Rock, Running
  Man, Great Red Book) are faces made from their routes' lines (`from_routes`: steep rock inside the outline of the
  lines plus 20 m). None has a set outline (`face-outline-control` was never built) and none is a crop of the view.
- **Which means here, and why.** A set outline (`outline` on the face: a closed list of lat/lon; only rock inside it
  counts), added to `select()` in `build_walls.py`. Not `from_routes`: this wall has no lines to make a face from
  (2026-12-09, `dark-shadows-routes`: 0 of 3 photos usable), and fall lines from five starts spaced by guess would
  let guesses set the extent. An outline says directly where the wall ends, which is what the owner asked for. The
  facing direction is still measured within 40 m of the anchor, so it stays 16.3 degrees and the routes' positions
  along the wall (`u`, metres from the anchor) do not move on the rock.
- **What the rock looks like** (`checks/dark-shadows-extent/terrain-proposal-a.jpg`: steep rock by facing direction,
  blue north, green north-east, orange east/south; yellow rulers = metres left/right of Dark Shadows' start). The
  north face of Mescalito is one band 480 m long. A rib comes down to the creek 45 m left of Dark Shadows' start,
  right at Parental Guidance; left of it the face carries on 150 m to the toe of Mescalito, outside the narrow
  canyon. The current face (radius 170) takes all of that on the left and runs 170 m right.
- **Proposal A** (red line in the same picture): left end on the crest of that rib, right end 130 m right of Dark
  Shadows' start (Peyote Power is at 91 m), top unchanged. 6382 cells instead of 10610; Jun 21 10.1 h / 4.79 kWh,
  Dec 21 0.1 h / 0.59 kWh (before: 9.3 / 0.1 h, 4.73 / 0.60 kWh). Pictures: `before-3d.jpg`, `proposal-a-3d.jpg`,
  `plan-before-proposal-a.jpg`. Not accepted yet: questions put to the owner (ends, top, what "routes area" means).
