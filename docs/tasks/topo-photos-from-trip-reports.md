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

### 2026-12-08
Plan: read the site's robots.txt and terms; write the fetch tool; fetch the linked pages for Pine Creek and Juniper
and then their images; look at every image and write the index; say per area which topo is best for registration.

**Before fetching: what the site allows**
- `robots.txt` (read 2026-12-08, one request, generic User-Agent): for all agents it disallows only the shop's
  upload folders (`/wp-content/uploads/wc-logs/`, `woocommerce_transient_files/`, `woocommerce_uploads/`),
  `add-to-cart` addresses and `/wp-admin/`. Trip-report pages and `/wp-content/uploads/<year>/<month>/` images are
  allowed. No crawl delay is given. The pages' `robots` meta tag is `follow, index, max-image-preview:large`.
- Terms: the home page (one request) has no terms-of-use, licence or automated-access page or link. The footer of
  every page says "Copyright ©2026 … All rights reserved", followed by a joke disclaimer about armchair
  mountaineering. So: fetching is not forbidden; reuse is not granted by the site. That matches how the photos are
  handled here (private reference, out of git and the deploy, only derived positions published).
- User, 2026-12-08, while this ran: they are happy to use this site, and its author generally gives them permission
  to pull data when they build tools. Recorded as the user's statement; nobody was contacted from this task, and
  the photos stay private as decided. If photos or topo lines are ever to be shown, that needs the author's
  specific yes, which is the user's to get.

**The tool: `tools/fetch_topo_photos.py`**
- `python tools/fetch_topo_photos.py pine-creek juniper [--dry-run] [--pages-only] [--pause 2]`. Reads
  `data/rrb/bundle.json` (never re-fetches it), collects `links` of type `blog` on climbs whose ancestors include the
  canyon (`pine-creek` matches the slug `pine-creek-canyon`), and prints the count: 18 routes on 9 pages and 17
  routes on 10 pages, as the task says. Four yearly round-up pages are linked from both canyons, so there are 15
  distinct pages, not 19.
- Per page: `data/photos/trip-reports/<canyon>/<page>/page.html`, the images numbered in page order
  (`027_overlay-….jpg`), and `page.json` (address, date fetched, every route in the bundle that links to the page,
  and per image the file name, source address, caption, bytes and pixel size). A page already stored under another
  canyon is linked, not fetched again; an image already saved from another page is copied.
- What it fetches, and nothing else: the site's `robots.txt` (obeyed through `urllib.robotparser`; anything but
  200/404 stops the run), the page addresses from the bundle, and the image files those pages show that live on the
  same site. No link to another page is followed. Images inside `<header>`, `<nav>` and `<footer>` are skipped (the
  same 29 menu icons and adverts on every page: the first dry run counted 1,037 images, 639 without them). For each
  image the largest version the page itself names is taken (the linked file, else the widest `srcset` entry, else
  `src`); no address is guessed.
- Generic User-Agent `Mozilla/5.0 (compatible; route-research)`, the same as for the bundle. 2 s between requests
  by default, no retries: a failed file is reported and a rerun picks up only what is missing.
- Checked that nothing is missed: every `/wp-content/uploads/` image address in the 15 saved pages is either
  fetched, a smaller size of a fetched one, the banner background, or one of two superseded overlays that only the
  pages' metadata still names.
