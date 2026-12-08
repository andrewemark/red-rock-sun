---
title: Settle the two Juniper starts that matching by eye could not
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: [topo-photos-from-trip-reports, photo-registration]   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Settle the two Juniper starts that matching by eye could not

## Why
The Juniper trial ([findings](../ideas/juniper-trial.md)) used the photo topos by eye, set beside lidar renders.
That settled Rainbow Wall and Cloud Tower, where the line starts at something the lidar shows. It left two of the
canyon's best-known routes at ±25–30 m: The Nightcrawler on Brownstone Wall (the Hourglass is a pillar 15 m wide,
photographed from 600 m) and Olive Oil on Rose Tower (one photo from close below, nothing to fix the camera). Two
whole areas wait on them, and Armatron, the most climbed route on Brownstone Wall, has no usable point at all.

## Done when
- [ ] The Nightcrawler's and Time's Up's starts as points on the lidar with an error bar, from a photo whose camera
      was solved from control points, or from a close photo of the base matched to the lidar. The Hourglass
      identified in the lidar. Verified or not, by the standard in force.
- [ ] Olive Oil's start the same way, and Rose Tower's south face given ends that were checked against the photo.
- [ ] Armatron's start, from the photo of the whole right half of the wall (it has skyline, and its viewpoint and
      time are stated on it).
- [ ] Brownstone Wall given faces with ends: at least the steep left half with the Hourglass, and the right half
      with Armatron, either side of the great cleft.
- [ ] The Rainbow Wall answer looked at by the user: the start at the ledge under the corner (635373, 3997203)
      against Red Rock Beta's hand-set point 27 m away.
- [ ] The table in the findings updated, and [juniper-publish](juniper-publish.md) told which areas now pass.

## Notes
- Photos: `data/photos/trip-reports/juniper/` (from
  [topo-photos-from-trip-reports](topo-photos-from-trip-reports.md)); files named `*overlay*` have the lines drawn.
  The page for The Nightcrawler and Armatron also has photos of the approach and the base that the trial did not
  use.
- Method that worked in the trial for the easy cases: render the lidar from about where the photo was taken, drape
  an aerial flight in which the wall is lit (`tools/route_match/fetch_naip_flights.py`), read ground positions off
  the render. For these two the camera has to be solved: [photo-registration](photo-registration.md).
- What the trial left (UTM 11N): Hourglass somewhere between a groove at 3997674 north and the cleft at 3997742,
  along the wall's foot near 635440 east; Red Rock Beta's unedited points The Nightcrawler 635467, 3997682 and
  Time's Up 635467, 3997669 (13 m apart where the photo shows about 35 m); Armatron near 635660, 3997830, ±30 m;
  Olive Oil near 636065–636100, 3997990–3998010, 50–90 m down the gully from the area pin at 636018, 3998030.
- The user may know these starts first-hand ([juniper-local-knowledge](juniper-local-knowledge.md)): that counts as
  a source too.
- Photos stay local; only derived positions are published, with a source note that names no one.

## Work log
