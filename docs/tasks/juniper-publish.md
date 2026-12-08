---
title: Publish Juniper Canyon's verified walls
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: [juniper-trial, canyon-data-model, verification-standard, face-outline-control]   # task slugs that must be done first
area: walls
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Publish Juniper Canyon's verified walls

## Why
The trial ([juniper-trial](juniper-trial.md)) says which Juniper areas can be put on solid footing. This task puts
those, and only those, on the site as the second canyon ([red-rock-wide](initiatives/red-rock-wide.md)).

## Done when
- [ ] Each area the trial passed is in the configuration under Juniper with its faces, its verified anchor route as
      a point on the ground, and its evidence. Areas and routes that didn't pass are left out: nothing
      unverified goes on the site, and the site says nothing about verification (user, 2026-12-08).
- [ ] Each wall covers the whole of what climbers call that wall, and the user has looked at each one before it goes
      live. In a preview of the trial's faces (2026-12-08) the user found that some did not capture the wall's full
      scope, so the trial's hand-set selections are not publishable as they are.
- [ ] Built, and live in the viewer under the canyon's address with its own canyon map.
      `python pipeline/overview_map.py`: each colour sits on the named face.
- [ ] Each face's and route's numbers match the trial's findings, or the difference is explained.
- [ ] `web/how-it-works.html` (which canyons, data sources), README and CLAUDE.md "Validating changes" (a Juniper
      wall to check, with its expected numbers) updated.

## Notes
- Depends on the canyon structure ([canyon-data-model](canyon-data-model.md)) and the status fields
  ([verification-standard](verification-standard.md)).
- Credit Red Rock Beta where its hand-set coordinates are part of the evidence.
- Seasonal closures on these areas: show them if the trial found any.

- Trial result ([findings](../ideas/juniper-trial.md)): starts verified for Ginger Buttress (two faces: Ginger Cracks, Unimpeachable Groping),
  Jackrabbit Buttress (Smooth Operator), Cloud Tower (Crimson Chrysalis) and Rainbow Wall (The Original Route, at
  the ledge; the user should look at this one). Brownstone Wall and Rose Tower wait on
  [juniper-photo-verify](juniper-photo-verify.md). The trial's face extents are not publishable as they are (see
  Done when), which is why this now depends on [face-outline-control](face-outline-control.md).

## Work log
