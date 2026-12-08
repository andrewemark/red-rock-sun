---
title: Collect the photo topos for our areas from the trip reports Red Rock Beta links to
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done: 2026-12-08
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
- [x] The site's robots.txt and any terms about automated access or reuse are read and noted in the work log. If
      they forbid fetching, stop and tell the user.
- [x] `tools/fetch_topo_photos.py` (usage line at the top) reads the cached Red Rock Beta bundle, takes the `blog`
      links for the canyons asked for, fetches each linked page once with a pause between requests and a generic
      User-Agent, and saves the page and its images under `data/photos/trip-reports/<canyon>/<page>/` (gitignored).
      It never follows links beyond those pages.
- [x] Done for Pine Creek (18 routes on 9 pages) and Juniper (17 routes on 10 pages).
- [x] Every downloaded image has been looked at. An index (`pipeline/photos/trip-reports.json`: page address, image
      file name, which area and routes it shows, whether it shows the whole wall with skyline, whether route lines
      are drawn) is committed. The images are not.
- [x] The work log says, per area in the Juniper trial and per Pine Creek wall, whether a usable whole-wall topo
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

**The fetch**
- `python tools/fetch_topo_photos.py pine-creek juniper --pages-only --pause 3`: 15 pages, 16 requests with
  robots.txt. Then the same without `--pages-only`: 600 requests (robots.txt plus 599 image files; 40 further
  images were copies of ones already saved from another page). With the two requests for the terms check, 618
  requests to the site in all, the fetch itself taking 25 minutes (07:04 to 07:29). Nothing failed; `--dry-run` now reports 0 missing.
- Result: 639 images, 456 MB, in the main checkout's `data/photos/trip-reports/` (this worktree writes through a
  link). `pine-creek/` holds 9 page folders; `juniper/` holds 6 and links to the 4 yearly round-up pages stored
  under `pine-creek/`. All 639 open as images.
- Not committed and not deployed: `data/photos/` is gitignored, and nothing under `web/` changed.

**Looking at every image, and the index**
- Every image was looked at: contact sheets of each page (24 or 40 thumbnails a sheet, made in scratch space with
  Pillow), then every overlay and every whole-wall photo of the two canyons at 1000 px or more, and the overlays of
  other canyons on the yearly pages (Black Velvet, Oak Creek, Mt. Wilson, Icebox, Calico) at 640 px.
- `pipeline/photos/trip-reports.json` (187 KB): per page its address, folder, the folders that link to it and the
  Red Rock Beta routes that link to the page; per image the file name, a kind, canyon, area, routes, `whole_wall`,
  `skyline`, `lines`, and one line on what it shows; per topo also `start_in_frame` (see "Starts and lines" below). Kinds: 48 `topo` (route line drawn; 44 distinct files, 30 of
  them of Pine Creek or Juniper), 23 `wall` (no lines), 24 `base`, 5 `map` (GPS track or descent on a map), 64
  `approach`, 340 `pitch`, 94 `other`, 41 `site` (the site's own advert and icons that sit inside the page body).
  An `areas` section at the top carries the per-area verdict below, with `best` and `also` pointing at images.
- The descriptions are ours. Captions were read to tell which route a photo belongs to, but are not copied into the
  index, and no person is named in it. Two image file names on the Blade Runner page contain the author's name, as
  the page addresses do; they are kept as they are because the file name is how the image is found.
- The index was assembled from a hand-written classification with a scratch script that refuses to write unless
  every image in every `page.json` is classified exactly once and every `best`/`also` reference exists. For another
  canyon, run the tool and add its pages to the JSON by hand in the same shape.

**What the photos are like**
- The pages are of two kinds. A report on one route has one overlay at the top (often 2560 px on the long side)
  and 30 to 90 photos taken on the route. A yearly round-up is almost nothing but overlays, one per route climbed
  that year, smaller (1000 to 1900 px), some since replaced by a 2026 version that sits beside the old one.
- An overlay names the route, grade and wall, and marks every belay and rappel anchor, so pitch lengths printed on
  it give a scale. Several say on the image that the line is approximate or the view foreshortened.
- Viewpoints differ a lot, and that decides how useful a photo is for [photo-registration](photo-registration.md).
  The best are taken across a canyon from another climb: Brownstone Wall from Cloud Tower, Rainbow Wall from
  Brownstone Wall and from Cloud Tower. The weakest look straight up from the foot of a wall in a narrow canyon
  (Dark Shadows Wall).
- Clean photos (no lines) of the same walls are on the route pages, sometimes from the overlay's own viewpoint.
  They are useful for picking control points without text in the way.
- Three pages include a GPS track of the approach on a satellite image, ending at the route. By the standard it is
  the same source as the topo on that page (two things read off one page are one source), but it is a check on it.

**Juniper trial areas: is there a usable whole-wall topo, and which to register first**
(image = folder/number under `data/photos/trip-reports/`; the index has the full file names)

| Area | Usable | Register first | Notes |
| --- | --- | --- | --- |
| Ginger Buttress | yes | `pine-creek/red-rocks-2018/007`, then `009` | Ginger Cracks from the ground, Blade Runner above it; two viewpoints, both foot to skyline. `008` is the same photo as `007` with only Ginger Cracks. Unimpeachable Groping: `juniper/red-rocks-2024/005`, straight on, top cropped, marked approximate. Clean: `juniper/blade-runner/012`. |
| Cloud Tower | yes | `pine-creek/red-rocks-2015-2/005`, then `juniper/red-rocks-2024/003` | Crimson Chrysalis from in front, foot to summit, with an arrow at the base; the route Cloud Tower from the boulders below. Clean: `juniper/crimson-chrysalis/010`. GPS track: `juniper/crimson-chrysalis/004`. |
| Rainbow Wall | yes | `juniper/rainbow-wall/004`, then `pine-creek/red-rocks-2019/010` | The Original Route at 3648x5472 with an inset of the whole wall; Bird Hunter Buttress on the whole wall (closer on `009`, which also names the Original Route on the face). Clean whole-wall photos taken across at the wall: `juniper/armatron-nightcrawler/030`, `juniper/crimson-chrysalis/036`, `juniper/rainbow-wall/077`. |
| Brownstone Wall | yes | `juniper/armatron-nightcrawler/003`, then `004` | The whole wall from across the canyon with Armatron; a telephoto strip from the same place with Time's Up and The Nightcrawler down to both starts, to be placed inside `003` by the Hourglass pillar. Clean, same viewpoint: `juniper/crimson-chrysalis/031`. From below: `juniper/times-up/008`. Sweet Thin: `pine-creek/red-rocks-2019/003`. |
| Jackrabbit Buttress | yes, thin | `pine-creek/red-rocks-2012/004`, `pine-creek/red-rocks-2018/003` | Two faces, one small photo each: Geronimo on the south face (1333x1000), Myster Z on a distant photo of all of Juniper Peak (1236x943, the photo credited to someone other than the site's author). No second viewpoint for either. |
| Rose Tower | yes, thin | `pine-creek/red-rocks-2012/005` | Olive Oil on the whole tower from the wash, start to summit, 1024x1365. One photo, one viewpoint, no clean partner. Enough to find the start by the tower's outline. |

So every one of the six areas has at least one topo with the start on the ground, the skyline in frame and the
route line drawn, including the three where no hand-set coordinate exists (Cloud Tower, Rose Tower, Brownstone
Wall). `pine-creek/red-rocks-2012/003` (the skyline from the trailhead with five formations named) tells them apart.

**Pine Creek walls**

| Wall | Usable | Register first | Notes |
| --- | --- | --- | --- |
| Brass Wall | yes | `pine-creek/brass-wall/003`, `pine-creek/red-rocks-2018/010` | Right end with five routes (steep view from the boulders); left end with Birdland (already used). Clean and better for the camera solve: `pine-creek/community-pillar/029` (the hillside from Magic Mountain across the canyon), `pine-creek/brass-wall/004`. |
| Dark Shadows Wall | topos yes, registration weak | `pine-creek/peyotepower/004`, `pine-creek/risky-business/003` | Peyote Power, Risky Business and Dark Shadows (`red-rocks-2015-2/008`) all look steeply up from the creek bed: foreshortened, starts at the bottom edge or behind trees. No photo of the wall from in front. Good for the order of routes along the base. `red-rocks-2018/004` is a distant view with an approximate line. |
| Mescalito East Face | yes, one buttress | `pine-creek/peyotepower/003` with `008` | Y2K with its start in frame but no skyline; `008` is the same buttress, clean, up to the skyline. |
| Magic Mountain North Face | yes | `pine-creek/community-pillar/003` with `007` | The best pair in Pine Creek: Honeycomb Chimney and Community Pillar with arrows at both starts, nearly straight on (same file as `red-rocks-2019/008`), and a clean photo. GPS track: `004`. |
| Challenger Wall | yes | `pine-creek/red-rocks-2019/005`, `pine-creek/red-rocks-2015-2/004` | Enterprise (widest view, wall parts named), Adventure Punks, and Challenger on `red-rocks-2019/006`: three photos looking up, none with all three routes. |
| Flight Path Area, Stick Gully, Straight Shooter Wall | no | | No route there has a linked page. They may be inside the hillside photo `community-pillar/029`, unnamed. |

Not walls on the site yet: Jet Stream Wall has one topo (Drifting, `pine-creek/drifting/003`, foreshortened) and a
GPS track; Cat in the Hat on Mescalito's Southeast Buttress is only a short line on a distant photo (`red-rocks-2012/006`).

**Also on these pages** (already downloaded, for [more-canyons](more-canyons.md)): overlays for Frogland, Refried
Brains, Sour Mash and Epinephrine (Black Velvet), Levitation 29 and two Solar Slab routes (Oak Creek), Inti Watana
(Mt. Wilson), La Cierta Edad (Icebox) and one Calico Basin route.

**Not verified / limits**
- No photo was registered to the lidar here; "usable" means the start, the skyline and the line are in frame, not
  that a camera solve has been tried. Steep upward views may solve badly.
- Which face of a formation a photo shows was read from the image's own labels and the page, not checked against
  the lidar. The three unnamed Pine Creek walls were not looked for in `community-pillar/029`.
**Starts and lines, per route** (added after a note relayed from the user the same day)
- The user pointed at the 2018 round-up page as the model of what is wanted, and said what the topos are for:
  identifying route starts, and route lines up the wall. That page was already fetched and indexed (17 images, 12
  of them topos, for four canyons).
- So each topo in the index now says exactly which routes have a line drawn (`routes`) and, per route, whether the
  start of the line can be seen (`start_in_frame`): `yes` (lower end in frame and in the clear, on the ground or on
  the ledge the route starts from), `hidden` (behind trees), `no` (cut off by the frame), `upper` (the line begins
  where another route on the photo ends), `far` (in frame but too distant to place within about 20 m).
- Counts over the 44 distinct topo files, a route counted once per photo it is drawn on: 40 yes, 7 far, 5 upper,
  3 hidden, 3 no.
- Juniper: every route with a line has its start in the clear on at least one photo (Armatron, Sweet Thin, Time's
  Up, The Nightcrawler, Myster Z, Geronimo, Cloud Tower, Crimson Chrysalis, Ginger Cracks on three photos,
  Unimpeachable Groping, Olive Oil, Bird Hunter Buttress on two, The Original Route), except Blade Runner, which
  starts from the top of Ginger Cracks.
- Pine Creek: in the clear for Birdland, Mushroom People, Rogue Fungus, Enterprise, Challenger, Adventure Punks
  (only on the very foreshortened photo; behind trees on the wider one), Honeycomb Chimney, Community Pillar, Y2K
  and Drifting. Not for any route on Dark Shadows Wall (Dark Shadows: distant or behind trees; Peyote Power: off
  the bottom edge; Risky Business: behind leaves), nor for Cat in the Hat (distant). No Laughing Matter,
  Alternative Facts and Shifting Narratives start from the route below them.
- Topos of other canyons on the shared pages are indexed the same way, with their area: after looking at them
  larger, eight entries were corrected (Epinephrine's first pitch is out of view; Refried Brains' photo does not
  reach the top of the wall; two Mt. Wilson photos carry two routes, not one; Sour Mash, La Cierta Edad and the
  close Adventure Punks photo do reach the skyline).
- For lines up the wall: every topo marks the belays, and most print pitch lengths beside them, so a traced line
  comes with its pitch breaks. Lines the images themselves call approximate: Dark Shadows (full), Unimpeachable
  Groping, Risky Business, and the Mt. Wilson routes.

**Review notes**
- Changed: `tools/fetch_topo_photos.py` (new), `pipeline/photos/trip-reports.json` (new), this file, and a new
  parked task [topo-photo-permission](topo-photo-permission.md) (waiting on the user: whether the author should be
  asked before route lines traced from the topos, or the photos, are ever shown). Nothing in `web/`, no other file
  in `pipeline/`, no calculation: `web/how-it-works.html` and the "Validating changes" checks are not affected.
- Checked: the dry run prints the task's counts (18 routes on 9 pages, 17 on 10); robots.txt allows what was
  fetched; every image address in the saved pages is accounted for; all 639 files open; the index has one entry
  per image and loads as JSON; `python3 scripts/tasks.py check` passes; `git status` shows no image.
- Look at: the per-area tables above against a few of the photos (start with
  `juniper/armatron-nightcrawler/003_…` and `juniper/rainbow-wall/004_…`); the tool's rule for which images
  belong to a page (`CHROME`, `SKIP`, same host only); the wording of the parked task.
- The worktree has three untracked links (`.venv`, `data/rrb`, `data/photos`) to the main checkout. They are not
  committed; remove them with the worktree.
- Left for others: registering these photos is [photo-registration](photo-registration.md) and the Juniper trial;
  other canyons' pages (Black Velvet 14, Oak Creek 8, Mt. Wilson 6) when their turn comes, with the same command.
