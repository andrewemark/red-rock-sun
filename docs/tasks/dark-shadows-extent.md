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
