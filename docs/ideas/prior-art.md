# Prior art: other sun and shade tools for climbers

What else exists, what it does differently, and what to take from it. Add to this when you find another one.

## Shadō: Climbing Conditions (iOS, 2026)
- [App Store](https://apps.apple.com/us/app/shad%C5%8D-climbing-conditions/id6748621552), Desert Hollow Ventures
  LLC, contact in Nevada. Free. v1.0 Feb 2026, v1.1 Jul 2026 added weather and wind. 5 ratings when checked
  (2026-12-08).
- Sun and shade by time of day for boulders and crags, from 3D models of the climbing areas and terrain-cast shadows.
  Users can upload 3D scans of boulders or terrain (privacy policy), so models look at least partly crowd-scanned.
- Not stated: where the terrain comes from, accuracy, which areas are covered (Red Rock unknown), whether it handles
  multi-pitch walls, how routes are placed.
- The user's read: probably boulders only.
- **Where this project differs:** big multi-pitch walls, so sun numbers per route need the route's line up the wall
  (not a boulder face). It uses public 1 m lidar and DEMs out to ~21 km for distant skylines, clear-sky sun strength on
  the rock (W/m²), and a year calendar. It's a website, with no app or scans needed.
- Worth a look if it can be installed: how it shows when a route is in sun, how it handles routes that are only partly
  lit, and what weather it adds (see [clouds-forecast](../tasks/clouds-forecast.md)).

## Red Rock Beta (redrockbeta.com)
- Community guide to Red Rock and the Spring Mountains run by Route Commons, a small group of local climbers and route
  developers. Free, no account, no ads. Route facts are CC0; a few pages carry beta used with its author's permission,
  marked with their name and left out of the downloads and API.
- **Shade feature (found 2026-12-08):** the "Sun & shade" section of every area page (`/area/…#sun-shade`): a
  hand-written exposure note per month range, plus a lidar shade map with a date and time slider and a per-wall bar
  ("Sun until 3:00 PM, then shade"). Computed in the browser from ~3.9 m DEM tiles at the route pins, terrain
  shadows only (no face direction, no far skyline, no energy). It agrees with ours on all 8 walls; details in
  [redrockbeta.md](redrockbeta.md). Say what's different about ours (the face itself, far skylines, energy, per
  route), not "first".
- **As a data source it's a goldmine** (checked 2026-12-08 on Pine Creek):
  - Open JSON, no key: `/data/directory.json`, `/data/beta/<area path>.json` (e.g.
    `red-rock/pine-creek-canyon/brass-wall`, `red-rock/pine-creek-canyon/mescalito/dark-shadows-wall`),
    `/data/bundle.json` (everything). The site asks users to "please be gentle": fetch the bundle once and cache it.
    robots.txt allows everything but `/api/` and `/admin/`, and signals AI input and training are fine.
  - Per route: `leftRightIndex` (order along the wall, fractional for squeezed-in routes), grade, stars,
    `length.totalM` and `pitchCount`, per-pitch lengths and descriptions, a written start `location`, descent.
    Brass Wall has 50 routes, Dark Shadows Wall 17.
  - Coordinates are mostly wall-level and marked `approx`, but some routes have precise starts: Dark Shadows, Slot
    Machine, Excellent Adventure, Risky Business, Parental Guidance, and Birdland at 36.125272, −115.491092.
  - Wall photos under `media/…/<n>.jpg`, 1200×1600, CC0, credited to a contributor (5 for Brass Wall, 1 for Dark
    Shadows Wall). Whether any have route lines drawn is not known yet.
- Its order mostly agrees with ours: Risky Business, Excellent Adventure and Sandstone Sandwich are left of Dark Shadows,
  and Peyote Power is right of it. It has no topo lines and no rock model, so it complements this project. Precise
  starts placed here could be given back to it, since its route facts are CC0.
- Exploration task: [redrockbeta-explore](../tasks/redrockbeta-explore.md).
