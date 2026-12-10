---
title: Add a canyon that needs new terrain (Black Velvet or Oak Creek)
status: todo
priority: 3
depends: [juniper-publish]
area: pipeline
initiative: red-rock-wide
created: 2026-12-08
done:
waiting: 
---
# Add a canyon that needs new terrain (Black Velvet or Oak Creek)

## Why
Juniper, the second canyon, lies inside Pine Creek's lidar square, so it doesn't test fetching terrain for a new place ([red-rock-wide](initiatives/red-rock-wide.md)). The third canyon does: Black Velvet and Oak Creek hold many of Red Rock's best-known long routes and need their own 1 m terrain.

## Done when
- [ ] The canyon is chosen with the user, and its 1 m terrain is fetched with `fetch_dem.py` without code changes specific to it (or the changes are made general).
- [ ] The far terrain's margin is checked for a canyon at the south end of Red Rock, and extended if needed.
- [ ] Its areas go through the same steps as Juniper: photo topos collected, one verified route start and a checked wall per area ([verification-standard](verification-standard.md)), then published under the canyon's address.
- [ ] What had to change is written in the work log and README.

## Notes
- Retitled 2026-12-08 from "Add a second canyon": that is now [juniper-trial](juniper-trial.md), [canyon-data-model](canyon-data-model.md) and [juniper-publish](juniper-publish.md).
- Checkable starts in Red Rock Beta's data: Black Velvet 5 precise (1 set by hand), Oak Creek 4 (1). Linked trip-report pages with photo topos: Black Velvet 24 routes on 14 pages, Oak Creek 12 on 8 ([topo-photos-from-trip-reports](topo-photos-from-trip-reports.md)). On that count Black Velvet is the better third canyon.
- See the code walkthrough session's modularity notes when they exist.

- **A page to work through (owner, 2026-12-10: "this page has AMAZING route topos we can use"):**
  https://stephabegg.com/trip-reports/nevada/red-rocks-2018/ . Already fetched and indexed on 2026-12-08
  (`pipeline/photos/trip-reports.json`, folder `pine-creek/red-rocks-2018`, 12 topos). Used so far: Ginger Cracks and
  Blade Runner (Ginger Buttress), Armatron (Brownstone Wall), Dark Shadows. Not yet used: Birdland (Brass Wall),
  Myster Z (Jackrabbit Buttress), and outside our terrain Frogland (Whiskey Peak) and Refried Brains (Black Velvet
  Wall) in Black Velvet Canyon, Inti Watana and Resolution Arete on Mt. Wilson. Our index holds 17 images from the
  page; if the owner sees more there than that, the fetch missed some and should be rerun. Permission to extract
  routes and co-register is given (2026-12-09); the photos themselves stay private.

## Work log
