# Board

Generated on main by `python3 scripts/tasks.py board --write` (2026-12-08). Don't edit by hand: edit the task files. How this works: [README.md](README.md).

## Initiatives
- [photo-topos](initiatives/photo-topos.md) Walls and routes placed from photos — 1/11 done, 3 ready, 5 blocked, 2 waiting on the user; next: photo-registration

## Ready
- P1 [inline-sun-check](inline-sun-check.md) Test the inline sun code in index.html, not just sun.js
- P1 [photo-registration](photo-registration.md) Register a photo of a wall to the lidar, so anything drawn on it lands on the rock [photo-topos](initiatives/photo-topos.md)
- P1 [wall-sun-pattern-icons](wall-sun-pattern-icons.md) Sun-pattern icons in the canyon map's wall list (all day, morning, afternoon, none)
- P1 [world-anchored-routes](world-anchored-routes.md) Store route positions on the ground, not as distance from the wall anchor [photo-topos](initiatives/photo-topos.md)
- P2 [energy-on-canyon-map](energy-on-canyon-map.md) Show sun strength and daily energy on the canyon map
- P2 [lit-terrain-reflection](lit-terrain-reflection.md) Reflected light only from terrain in view that is lit
- P2 [true-rock-steepness](true-rock-steepness.md) Get rock steepness right (lidar makes cliffs look too gentle)
- P3 [clouds-forecast](clouds-forecast.md) Use the weather forecast for sun strength
- P3 [energy-year-calendar](energy-year-calendar.md) Year calendar can show energy, not just share lit
- P3 [offline-pwa](offline-pwa.md) Use the site offline at the crag
- P3 [rrb-route-import](rrb-route-import.md) Import Red Rock Beta route lists for our walls [photo-topos](initiatives/photo-topos.md)
- P3 [rrb-sun-check](rrb-sun-check.md) Check our sun model against Red Rock Beta's exposure notes
- P4 [calibrate-with-climbers](calibrate-with-climbers.md) Check the model against what climbers report
- P4 [more-canyons](more-canyons.md) Add a second canyon
- P5 [region-skyline-sweep](region-skyline-sweep.md) Compute skylines for the whole region in one pass
- P5 [trees-surface-model](trees-surface-model.md) Include trees in shade

## Blocked
- [wall-sort-filter](wall-sort-filter.md) Sort and filter walls to find ones that fit the day (sun pattern, aspect, hours, approach) — needs wall-sun-pattern-icons
- [photo-trace-tool](photo-trace-tool.md) Local tool to match a photo to the lidar and draw outlines and topo lines on it [photo-topos](initiatives/photo-topos.md) — needs photo-registration
- [place-more-routes](place-more-routes.md) Place the popular routes as topo lines [photo-topos](initiatives/photo-topos.md) — needs route-topo-lines, photo-registration, redrockbeta-explore
- [route-topo-lines](route-topo-lines.md) Routes as topo lines on the wall, traced or broad-brush, with sun numbers for the whole route [photo-topos](initiatives/photo-topos.md) — needs world-anchored-routes
- [wall-outline-from-photos](wall-outline-from-photos.md) Define each wall's extent with an outline traced from photos [photo-topos](initiatives/photo-topos.md) — needs photo-registration, world-anchored-routes
- [shortlist-walls](shortlist-walls.md) Add walls for shortlist routes outside our 8 walls [photo-topos](initiatives/photo-topos.md) — needs confirm-trad-shortlist
- [comfort-estimate](comfort-estimate.md) Crude comfort band per route — needs clouds-forecast

## Parked (waiting on the user)
- [confirm-trad-shortlist](confirm-trad-shortlist.md) Confirm the big multi-pitch trad shortlist [photo-topos](initiatives/photo-topos.md) — the user to confirm or edit the proposed list
- [wall-photos-from-user](wall-photos-from-user.md) Guidebook and personal photos of the walls [photo-topos](initiatives/photo-topos.md) — User shares photos (guidebook pages or their own) of Brass Wall, Magic Mountain/Magic Triangle, Mescalito, Straight Shooter and Challenger, ideally with topo lines drawn; also which big multi-pitch trad routes matter most.
- [custom-domain](custom-domain.md) Connect a custom domain — Choose and register a domain, then point it at Vercel.
- [how-it-works-md](how-it-works-md.md) Decide what to do with docs/HOW_IT_WORKS.md — Keep, merge into web/how-it-works.html, or drop the engineer tour in docs/HOW_IT_WORKS.md (held uncommitted since 2026-12-07).

## Done
- [how-it-works-page](how-it-works-page.md) Public How it works page (2026-12-08)
- [redrockbeta-explore](redrockbeta-explore.md) (explore) Explore Red Rock Beta's open data as the source for routes, starts and wall photos [photo-topos](initiatives/photo-topos.md) (2026-12-08)
- [sun-strength](sun-strength.md) Clear-sky sun strength on the rock (W/m²) (2026-12-08)
