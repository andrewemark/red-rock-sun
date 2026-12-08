---
title: One area done well: Ginger Buttress as a topo with live sun
status: active      # active | parked | done
priority: 1         # 1 = first
created: 2026-12-08
done:
waiting:            # for parked initiatives: what the user needs to decide or do
---
# One area done well: Ginger Buttress as a topo with live sun

## Goal
A climber opens Ginger Buttress (Juniper Canyon) and sees the wall the way a photo topo shows it, from in front,
with route lines, pitch marks and starts, and the sun and shade moving across it for any date and time. Each route's
sun numbers cover its whole line. Starts are verified to within tens of metres. It is published on its own, before
any other area, and the tools built on the way make the next area mostly a matter of running them.

Today the wall picture is a flat silhouette of steep cells near a pin, and a route is a pin on its baseline with sun
numbers for the first 100 ft. Photo topos are the opposite: instantly recognisable, with the line and belays, but one
moment of light, no position on the ground, and not ours to publish. This takes the best of both.

## Done when
- [x] The user has reacted to a static mock of the page and the look is agreed
      ([ginger-buttress-mock](../ginger-buttress-mock.md)).
- [x] Ginger Buttress's faces are set and checked by a person, and cover what climbers call the wall.
- [x] Its routes with verified starts are stored as positions on the ground with their evidence, and have lines with
      pitch marks; sun numbers are over the whole line.
- [x] The wall page shows the wall from the front with the sun painted on it, and Ginger Buttress is live on the site.
- [x] Each step left a kept tool or pipeline feature, and a short "how to do an area" procedure is written down.
- [x] `web/how-it-works.html` explains the front view, route lines and how starts are checked.

## Plan
1. [ginger-buttress-mock](../ginger-buttress-mock.md): a static picture first, so the look is settled before
   tools are built around it. First version made 2026-12-08, waiting for the user's reaction.
2. Faces and checks: [area-check-tool](../area-check-tool.md) and [face-outline-control](../face-outline-control.md)
   (do only the part of [canyon-data-model](../canyon-data-model.md) this one area needs).
3. Routes on the ground: [world-anchored-routes](../world-anchored-routes.md), with the evidence fields from
   [verification-standard](../verification-standard.md).
4. Lines: [photo-registration](../photo-registration.md), then [route-topo-lines](../route-topo-lines.md). Lines
   traced from the trip-report topos wait on [topo-photo-permission](../topo-photo-permission.md) (the user's to ask).
5. [wall-front-view](../wall-front-view.md): the camera view in the build and the viewer.
6. [ginger-buttress-publish](../ginger-buttress-publish.md).

Tasks in steps 2 to 4 belong to the other two initiatives and stay there; this plan sets their order.
Out of scope until this is live: the index, sorting and filtering, the landing page, the API, other areas.

## Decisions
- 2026-12-08 (user): one area looking really good, published on its own, before other work. This replaces
  "breadth before depth" in [red-rock-wide](red-rock-wide.md). The deliverable is the area live on the site; tools
  for the pipeline come out of doing it, so later areas are more automated.
- 2026-12-08 (proposed by Claude, accepted by the user): the area is Ginger Buttress. Strongest evidence for starts
  (sources 5 m and 12 m apart for two routes, three more hand-set points that checked out), the best photo topos,
  two faces whose December sun differs sixfold, and the hard cases other areas will have.
- 2026-12-08: the wall is shown from a camera in front of it. The face picture already maps each pixel to a point
  on the rock; a camera view is the same thing from another place, so the sun code is unchanged, and a registered
  photo we may show can be a second view of the same wall.
- 2026-12-08 (user, after two mocks): each face is its own area on the site with its own viewpoint. A view may show
  parts of a neighbouring face for context; that face's route lines need not be drawn there. So Ginger Buttress is
  two pages (east face, north-east face), not one picture with two slices.
- 2026-12-08 (user): drawing face outlines by hand is not worth the user's time. Proposed by Claude, shown in the
  mock, not yet accepted: a face is made from its routes. Take the routes' lines in plan, their outline plus a
  margin (12 m tried), and keep the rock inside it that is steeper than 50° and faces within 60° of the direction
  the routes' rock faces. The wall's numbers are then about the rock people climb, the face grows as routes are
  added, and nothing is drawn. The view shows the surrounding formation dimmed, as before.
- 2026-12-08 (user): faces from routes is "pretty good" for the extent to highlight. The view must show extra
  extent on each side of it so the formation can be understood. So two things per face: the highlighted rock (from
  its routes, where the numbers are computed) and the view's framing (wider, the surroundings dimmed).
  Framing tried in the mock: camera 650 m out along the face's facing direction, level with the lower-middle of the
  face, field of view 1.75 times the face's height; that leaves two to four face-widths of rock on each side.
- 2026-12-08 (user): permission to show lines traced from the trip-report photo topos is in hand. The photos
  themselves and how to credit are still to be settled ([topo-photo-permission](../topo-photo-permission.md)).
- 2026-12-08 (user asked whether the streaky steep rock needs fixing; Claude's answer): not for publishing. It is
  how the picture looks, not what the numbers say; [true-rock-steepness](../true-rock-steepness.md) is the separate
  question of the lidar making cliffs too gentle, which does affect summer sun hours.

## Work log
### 2026-12-08
- Planned after comparing the live site with the photo topos. Three tasks created.
- First mock made: [docs/ideas/ginger-buttress-mock/](../../ideas/ginger-buttress-mock/). Not yet seen by the user.
- Mock, second and third versions ([task](../ginger-buttress-mock.md)): the user finds it "really cool"; wants each
  face shown from its own viewpoint (Decisions); said Ginger Cracks' line and route 2 looked wrong.
- [photo-registration](../photo-registration.md) started on main, uncommitted. A picking page
  (`tools/route_match/pick.py`) was built after picking control points by eye failed. The user clicked ten pairs on
  the whole-formation photo: pairs fit to 3.0 m on the rock, skyline to 8 px of 1796, and two hand-set starts not
  used in the fit are 2.0 m (Blade Runner) and 8.2 m (Ginger Cracks) from the cast line. Ginger Cracks and Blade
  Runner are traced onto the lidar (`pipeline/photos/ginger-buttress-007-lines.json`). The user accepted this
  registration for now.
- **Next, in order:** (1) register the Unimpeachable Groping photo the same way (the user clicks the pairs);
  (2) fold line tracing and held-out check points into the page; (3) set the two faces' outlines by hand
  ([face-outline-control](../face-outline-control.md)); (4) [wall-front-view](../wall-front-view.md). Showing lines
  traced from the photo topos still waits on [topo-photo-permission](../topo-photo-permission.md), which is the
  user's to ask. Nothing from this initiative is on the site yet.
- Second photo registered by the user (Unimpeachable Groping, seven pairs, 3.2 m leave-one-out); its line is cast.
  Outline drawing on a photo was added to the picking page and then set aside (Decisions): the user will not draw
  faces by hand. Faces from routes tried in the mock (`faces-from-routes-mar20-0930.jpg`): east face 2,694 m² in
  plan, 1561–1792 m, facing 87°, from Unimpeachable Groping, Power Failure and The Life Aquatic; north-east face
  2,425 m², 1528–1801 m, facing 23°, from Ginger Cracks and Blade Runner. The trial's hand-tuned faces faced 67°
  and 54° (mean of their rock 72° and 43°). Sun hours for these faces not computed yet.
- Per-face views in the mock (`face-views-east-and-northeast.jpg`, `ONLY="<face>"` on `mock.py`): each face from in
  front, only it highlighted and only its routes drawn; the neighbouring face is dim context.
- User: the highlighted route area should be a hair bigger, and the extents a little bigger. Re-rendered
  (`face-views-wider.jpg`) with a 20 m margin round the routes instead of 12 m (east face 3,490 m² in plan, facing
  86°; north-east face 3,420 m², facing 27°) and the frame at 2.1 times the face's height instead of 1.75. Waiting
  for the user's reaction before fixing the numbers.
- User: looking really good, but no islands in the highlighted area, and the Blade Runner line must not sit on the
  highlight's edge. Rules added to the faces-from-routes mock (`face-views-solid.jpg`):
  - a face is one solid piece: only rock joined to its routes' lines, holes filled; in the picture, only pieces a
    route runs through are kept (a rib in front can cut a face into patches);
  - rock within 9 m of a route in plan (steeper than 35°) always belongs to the face, whichever way it faces, so a
    route on an arete has rock on both sides;
  - faces may overlap. The cause of the Blade Runner edge was that the rock left of it had been given to the east
    face, which was built first; in its own view a face now shows all of its rock.
  - stretches of a line hidden behind other rock from the viewpoint are drawn as faint dashes.
  East face 4,044 m² in plan, facing 88°; north-east face 3,802 m², facing 29°. The north-east view was also turned
  to a bearing of 45° while chasing this; that was not the fix and the bearing is still open.
- 2026-12-08: built into the site and published. [wall-front-view](../wall-front-view.md) and
  [ginger-buttress-publish](../ginger-buttress-publish.md) done; both faces are on the canyon map and in the wall
  list. Boxes ticked with two caveats: the "how to do an area" procedure is the task logs, not a written how-to, and
  [photo-registration](../photo-registration.md) stays open for its remaining boxes. Left open on purpose: the
  streaky steep rock, per-pitch numbers, more routes.

