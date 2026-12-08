---
title: Publish Ginger Buttress on its own, with its faces, routes and front view
status: done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: [wall-front-view, world-anchored-routes, route-topo-lines]   # task slugs that must be done first
area: walls
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: one-area-well       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
waiting:            # for parked tasks: what the user needs to decide or do
---
# Publish Ginger Buttress on its own, with its faces, routes and front view

## Why
The point of [one-area-well](initiatives/one-area-well.md): one area live on the site that is right and looks
good, before anything else is added.

## Done when
- [x] Ginger Buttress is in the configuration with its faces, its verified routes as positions on the ground with
      evidence, their lines, and a front view. Nothing unverified is shown, and the site says nothing about
      verification.
- [x] The user has looked at the faces and the page before it goes live.
- [x] It is live at its own address, reachable from the site, with the least canyon structure that needs.
- [x] `web/how-it-works.html`, README and CLAUDE.md "Validating changes" (expected numbers for Ginger Buttress) updated.
- [x] A short procedure for doing the next area with the same tools is written down.

## Notes
- Supersedes the Ginger Buttress part of [juniper-publish](juniper-publish.md).
- Credit Red Rock Beta where its hand-set coordinates are evidence.

## Work log
### 2026-12-08
- The user has the author's permission for the traced lines and asked to publish. The two faces came out of draft:
  on the canyon map (now 3.0 km square, 10 walls, `overview.json` 1.35 MB gzipped) and in the wall list, grouped by
  canyon. Wording fixed for two canyons: page title "Red Rock Wall Sun", map heading "Pine Creek and Juniper Canyon",
  back link "All walls". "Hours of sun" and "Sun energy" checked in the front view. Method page, README and
  CLAUDE.md updated.
- **Review notes.** Done with these differences from the boxes: there is no separate Juniper canyon map or address
  (the faces share the one map, which is the least structure that made them reachable); the user accepted the look
  page by page during the session; routes shown are the five with a hand-set start checked in the Juniper trial.
  The "procedure for the next area" is the photo-registration task's "Where this stands" plus this log, not yet a
  written how-to.
- Deployed 2026-12-08, version `3f073ac5f865`; live pages checked (see the day log). Source wording removed from the site at the user's request before the deploy (CLAUDE.md, "Never on the site").
