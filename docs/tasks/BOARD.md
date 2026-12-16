# Board

Generated on main by `python3 scripts/tasks.py board --write` (2026-12-16). Don't edit by hand: edit the task files. How this works: [README.md](README.md).

## Initiatives
- [one-area-well](initiatives/one-area-well.md) One area done well: Ginger Buttress as a topo with live sun — 3/3 done
- [photo-topos](initiatives/photo-topos.md) Walls and routes placed from photos — 12/24 done, 1 in progress, 4 ready, 4 blocked, 3 waiting on the user; next: world-anchored-routes
- [red-rock-wide](initiatives/red-rock-wide.md) All of Red Rock: canyons, verified walls, and finding a wall or route by its sun — 8/23 done, 8 ready, 6 blocked, 1 waiting on the user; next: red-rock-index

## In progress
- [true-rock-steepness](true-rock-steepness.md) Get rock steepness right (lidar makes cliffs look too gentle) — branch task/true-rock-steepness, 5 commits ahead of main, 1/5 done-when ticked, last log 2026-12-08
- [black-velvet-wall](black-velvet-wall.md) (hands-on) Black Velvet Canyon on its own terrain: Black Velvet Wall and Whiskey Peak from the photo topos, the detailed way [photo-topos](initiatives/photo-topos.md) — branch task/black-velvet-wall, 0 commits ahead of main, 1/5 done-when ticked, last log 2026-12-13

## Awaiting review
- [route-base-coordinates](route-base-coordinates.md) (explore) How to get good coordinates for route bases when GPS near the wall is bad — branch task/route-base-coordinates, 2 commits ahead of main, 6/6 done-when ticked, last log 2026-12-09; waiting for the user's check

## Ready
- P1 [red-rock-index](red-rock-index.md) One compact index of every wall and route, for sorting and filtering across canyons [red-rock-wide](initiatives/red-rock-wide.md)
- P1 [world-anchored-routes](world-anchored-routes.md) Store route positions on the ground, not as distance from the wall anchor [photo-topos](initiatives/photo-topos.md)
- P2 [area-check-tool](area-check-tool.md) One command that draws an area's maps and measures its sources [red-rock-wide](initiatives/red-rock-wide.md)
- P2 [area-procedure](area-procedure.md) Write down the two ways to add an area: quick, and detailed for big trad walls [photo-topos](initiatives/photo-topos.md)
- P2 [energy-on-canyon-map](energy-on-canyon-map.md) Show sun strength on the canyon map
- P2 [face-outline-control](face-outline-control.md) Let an area hold several faces, each with a set facing direction and outline [red-rock-wide](initiatives/red-rock-wide.md)
- P2 [inline-sun-check](inline-sun-check.md) Test the inline sun code in index.html, not just sun.js
- P2 [juniper-photo-verify](juniper-photo-verify.md) Settle the two Juniper starts that matching by eye could not [red-rock-wide](initiatives/red-rock-wide.md)
- P2 [lit-terrain-reflection](lit-terrain-reflection.md) Reflected light only from terrain in view that is lit
- P2 [photo-trace-tool](photo-trace-tool.md) Local tool to match a photo to the lidar and draw outlines and topo lines on it [photo-topos](initiatives/photo-topos.md)
- P2 [slider-speed-on-phone](slider-speed-on-phone.md) Make the time slider fast on a phone
- P3 [clouds-forecast](clouds-forecast.md) Use the weather forecast for sun strength
- P3 [offline-pwa](offline-pwa.md) Use the site offline at the crag
- P3 [rrb-route-import](rrb-route-import.md) Import Red Rock Beta route lists for our walls [photo-topos](initiatives/photo-topos.md)
- P3 [rrb-sun-check](rrb-sun-check.md) Check our sun model against Red Rock Beta's exposure notes
- P3 [verification-standard](verification-standard.md) Write the evidence standard for walls and route starts, and carry it in the data [red-rock-wide](initiatives/red-rock-wide.md)
- P3 [wall-sun-pattern-icons](wall-sun-pattern-icons.md) Sun-pattern icons in the canyon map's wall list (all day, morning, afternoon, none) [red-rock-wide](initiatives/red-rock-wide.md)
- P3 [wall-3d-out-of-beta](wall-3d-out-of-beta.md) Take the 3D view out of beta
- P4 [calibrate-with-climbers](calibrate-with-climbers.md) Check the model against what climbers report
- P4 [sport-crag-out-of-draft](sport-crag-out-of-draft.md) (hands-on) (explore) What takes a sport crag out of rough draft [red-rock-wide](initiatives/red-rock-wide.md)
- P5 [region-skyline-sweep](region-skyline-sweep.md) Compute skylines for the whole region in one pass [red-rock-wide](initiatives/red-rock-wide.md)
- P5 [trees-surface-model](trees-surface-model.md) Include trees in shade

## Blocked
- [wall-sort-filter](wall-sort-filter.md) Sort and filter walls to find ones that fit the day (sun pattern, aspect, hours, approach) [red-rock-wide](initiatives/red-rock-wide.md) — needs wall-sun-pattern-icons, red-rock-index
- [juniper-publish](juniper-publish.md) Publish Juniper Canyon's verified walls [red-rock-wide](initiatives/red-rock-wide.md) — needs juniper-trial, canyon-data-model, verification-standard, face-outline-control
- [pine-creek-to-standard](pine-creek-to-standard.md) Bring Pine Creek's walls and routes up to the evidence standard [red-rock-wide](initiatives/red-rock-wide.md) — needs verification-standard, world-anchored-routes
- [place-more-routes](place-more-routes.md) Place the popular routes as topo lines [photo-topos](initiatives/photo-topos.md) — needs route-topo-lines, photo-registration, redrockbeta-explore
- [red-rock-landing](red-rock-landing.md) Landing page for all of Red Rock, with a page per canyon [red-rock-wide](initiatives/red-rock-wide.md) — needs red-rock-index
- [route-topo-lines](route-topo-lines.md) Routes as topo lines on the wall, traced or broad-brush, with sun numbers for the whole route [photo-topos](initiatives/photo-topos.md) — needs world-anchored-routes
- [sun-query-api](sun-query-api.md) An API that AI assistants (and scripts) can ask: which walls and routes suit this day's sun [red-rock-wide](initiatives/red-rock-wide.md) — needs red-rock-index
- [wall-outline-from-photos](wall-outline-from-photos.md) Define each wall's extent with an outline traced from photos [photo-topos](initiatives/photo-topos.md) — needs photo-registration, world-anchored-routes
- [more-canyons](more-canyons.md) Add a canyon that needs new terrain (Black Velvet or Oak Creek) [red-rock-wide](initiatives/red-rock-wide.md) — needs juniper-publish
- [shortlist-walls](shortlist-walls.md) Add walls for shortlist routes outside our 8 walls [photo-topos](initiatives/photo-topos.md) — needs confirm-trad-shortlist
- [comfort-estimate](comfort-estimate.md) Crude comfort band per route — needs clouds-forecast

## Parked (waiting on the user)
- [confirm-trad-shortlist](confirm-trad-shortlist.md) Confirm the big multi-pitch trad shortlist [photo-topos](initiatives/photo-topos.md) — the user to confirm or edit the proposed list
- [juniper-local-knowledge](juniper-local-knowledge.md) Your knowledge of Juniper Canyon: which areas matter, starts you know, photos [red-rock-wide](initiatives/red-rock-wide.md) — User says which Juniper areas and routes matter most, and shares anything they know first-hand: where a route starts, GPS points, their own photos, when a wall is in sun or shade.
- [wall-photos-from-user](wall-photos-from-user.md) Guidebook and personal photos of the walls [photo-topos](initiatives/photo-topos.md) — User shares photos (guidebook pages or their own) of Brass Wall, Magic Mountain/Magic Triangle, Mescalito, Straight Shooter and Challenger, ideally with topo lines drawn; also which big multi-pitch trad routes matter most.
- [custom-domain](custom-domain.md) Connect a custom domain — Choose and register a domain, then point it at Vercel.
- [how-it-works-md](how-it-works-md.md) Decide what to do with docs/HOW_IT_WORKS.md — Keep, merge into web/how-it-works.html, or drop the engineer tour in docs/HOW_IT_WORKS.md (held uncommitted since 2026-12-07).
- [topo-photo-permission](topo-photo-permission.md) Ask the trip-report site's author before showing anything traced from their topos [photo-topos](initiatives/photo-topos.md) — User to say whether the permission also covers showing the photos themselves, and how the author wants to be credited (lines traced from the topos are cleared, 2026-12-08).

## Done
- [icebox-canyon](icebox-canyon.md) (hands-on) Ice Box Canyon on its own terrain: Frigid Air Buttress and La Cierta Edad from the photo topos, the detailed way [photo-topos](initiatives/photo-topos.md) (2026-12-16)
- [cactus-massacre](cactus-massacre.md) Cactus Massacre (Calico Hills, First Pullout), the quick way [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-13)
- [cloud-tower](cloud-tower.md) (hands-on) Cloud Tower (Crimson Chrysalis, then the route Cloud Tower), the detailed way [photo-topos](initiatives/photo-topos.md) (2026-12-11)
- [cloud-tower-route](cloud-tower-route.md) (hands-on) The route Cloud Tower (5.12a) on its tower: place it from more photos and descriptions [photo-topos](initiatives/photo-topos.md) (2026-12-11)
- [rainbow-wall-original-route](rainbow-wall-original-route.md) (hands-on) The Original Route on the Rainbow Wall: register its topo with two or three clicked pairs [photo-topos](initiatives/photo-topos.md) (2026-12-11)
- [sun-strength-scale](sun-strength-scale.md) Sun strength as 0 to 10, with W/m² behind a switch; drop kWh/m² (2026-12-11)
- [today-button](today-button.md) A Today button that resets the date (2026-12-11)
- [energy-year-calendar](energy-year-calendar.md) Year calendar can show energy, not just share lit (2026-12-11)
- [fast-fit](fast-fit.md) Fit tools read the lidar once per ground position (about 20 times faster) (2026-12-11)
- [rainbow-wall](rainbow-wall.md) (hands-on) The Rainbow Wall (Original Route and Bird Hunter Buttress), the detailed way [photo-topos](initiatives/photo-topos.md) (2026-12-11)
- [birdland](birdland.md) (hands-on) Birdland on Brass Wall, the detailed way [photo-topos](initiatives/photo-topos.md) (2026-12-10)
- [mt-wilson](mt-wilson.md) (hands-on) Mt. Wilson (Inti Watana, then Resolution Arete), the detailed way, on new terrain [photo-topos](initiatives/photo-topos.md) (2026-12-10)
- [resolution-arete](resolution-arete.md) (hands-on) Resolution Arete on Mt. Wilson, from the two-route photo topo [photo-topos](initiatives/photo-topos.md) (2026-12-10)
- [rough-draft-routes](rough-draft-routes.md) (hands-on) Rough-draft areas: what to show for routes, so the page earns trust [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-10)
- [dark-shadows-extent](dark-shadows-extent.md) (hands-on) Narrow Dark Shadows Wall's extent: it spills onto Mescalito on the left and a bit on the right [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-10)
- [wall-3d-view](wall-3d-view.md) (hands-on) A 3D view of a wall you can turn, with its sun and shade (2026-12-10)
- [photo-registration](photo-registration.md) (hands-on) Register a photo of a wall to the lidar, so anything drawn on it lands on the rock [photo-topos](initiatives/photo-topos.md) (2026-12-09)
- [brownstone-wall](brownstone-wall.md) (hands-on) Brownstone Wall, the detailed way [photo-topos](initiatives/photo-topos.md) (2026-12-09)
- [dark-shadows-routes](dark-shadows-routes.md) (hands-on) Dark Shadows Wall's routes, the detailed way [photo-topos](initiatives/photo-topos.md) (2026-12-09)
- [great-red-book](great-red-book.md) The Great Red Book area, the quick way [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-09)
- [running-man-wall](running-man-wall.md) Running Man Wall, the quick way: a sample area before a batch [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-09)
- [detailed-wall-mark](detailed-wall-mark.md) Mark the detailed walls in the wall lists (2026-12-09)
- [canyon-data-model](canyon-data-model.md) (hands-on) Canyons, areas, faces and routes in the pipeline, the data and the addresses [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-08)
- [funk-wall](funk-wall.md) (hands-on) Funk Wall, the quick way: sun or shade this afternoon, timed (2026-12-08)
- [ginger-buttress-mock](ginger-buttress-mock.md) (explore) Static mock of the Ginger Buttress page: the wall from the front with sun and route lines [one-area-well](initiatives/one-area-well.md) (2026-12-08)
- [ginger-buttress-publish](ginger-buttress-publish.md) Publish Ginger Buttress on its own, with its faces, routes and front view [one-area-well](initiatives/one-area-well.md) (2026-12-08)
- [how-it-works-page](how-it-works-page.md) Public How it works page (2026-12-08)
- [juniper-trial](juniper-trial.md) (explore) Trial Juniper Canyon: one verified route start and a checked wall per area [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-08)
- [redrockbeta-explore](redrockbeta-explore.md) (explore) Explore Red Rock Beta's open data as the source for routes, starts and wall photos [photo-topos](initiatives/photo-topos.md) (2026-12-08)
- [sun-strength](sun-strength.md) Clear-sky sun strength on the rock (W/m²) (2026-12-08)
- [topo-photos-from-trip-reports](topo-photos-from-trip-reports.md) Collect the photo topos for our areas from the trip reports Red Rock Beta links to [red-rock-wide](initiatives/red-rock-wide.md) (2026-12-08)
- [wall-front-view](wall-front-view.md) Show a wall from where climbers see it: camera views in the build and the viewer [one-area-well](initiatives/one-area-well.md) (2026-12-08)
- [viewer-layout-shift](viewer-layout-shift.md) Stop page elements shifting when sliders move and buttons are clicked (2026-12-08)
