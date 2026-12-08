---
title: Collect the photo topos for our areas from the trip reports Red Rock Beta links to
status: todo        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Collect the photo topos for our areas from the trip reports Red Rock Beta links to

## Why
A verified route start needs two sources ([verification-standard](verification-standard.md)), and the strongest is
a photo of the whole wall with the route drawn on it, matched to the lidar. One climber's trip-report site has
exactly that for many Red Rock routes: beta photos and topos of entire walls (user, 2026-12-08). The site is very
large, so the photos have to be found without crawling all of it. Red Rock Beta's open data already points at the
right pages: its routes carry `links` of type `blog`, 137 of them to this one site.

## Done when
- [ ] The site's robots.txt and any terms about automated access or reuse are read and noted in the work log. If
      they forbid fetching, stop and tell the user.
- [ ] `tools/fetch_topo_photos.py` (usage line at the top) reads the cached Red Rock Beta bundle, takes the `blog`
      links for the canyons asked for, fetches each linked page once with a pause between requests and a generic
      User-Agent, and saves the page and its images under `data/photos/trip-reports/<canyon>/<page>/` (gitignored).
      It never follows links beyond those pages.
- [ ] Done for Pine Creek (18 routes on 9 pages) and Juniper (17 routes on 10 pages).
- [ ] Every downloaded image has been looked at. An index (`pipeline/photos/trip-reports.json`: page address, image
      file name, which area and routes it shows, whether it shows the whole wall with skyline, whether route lines
      are drawn) is committed. The images are not.
- [ ] The work log says, per area in the Juniper trial and per Pine Creek wall, whether a usable whole-wall topo
      exists, and names the best one or two for [photo-registration](photo-registration.md).

## Notes
- The photos are their author's. They are used here as a private reference for placing points on the lidar, as was
  done for Birdland, and stay out of git and the deploy (photo-topos decision, 2026-12-08). Only derived positions
  are published, with a source note that doesn't name the author (repo rule). Red Rock Beta shows some of these
  topos by permission; whether to ask the author for the same is the user's call.
- Juniper routes with a linked page: The Nightcrawler, Armatron, Sweet Thin, Time's Up (Brownstone Wall), Cloud
  Tower, Crimson Chrysalis (Cloud Tower), Ginger Cracks, Unimpeachable Groping, Blade Runner (Ginger Buttress),
  Geronimo, Myster Z (Jackrabbit Buttress), Bird Hunter Buttress, The Original Route (Rainbow Wall), Olive Oil
  (Rose Tower). That is every area in [juniper-trial](juniper-trial.md).
- Other canyons when their turn comes: Black Velvet 24 routes on 14 pages, Oak Creek 12 on 8, Mt. Wilson 6 on 6.
- Be gentle: about 19 pages in all for the two canyons. One fetch each, cached; rerun only for missing pages.
- Precise starts on climbers' route databases are sometimes right but can't be depended on (user, 2026-12-08): they
  don't replace this.

## Work log
