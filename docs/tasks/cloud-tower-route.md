---
title: The route Cloud Tower (5.12a) on its tower: place it from more photos and descriptions
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done: 2026-12-11
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-11 # date the user approved the finished work
---
# The route Cloud Tower (5.12a) on its tower: place it from more photos and descriptions

## Why
The route Cloud Tower (5.12a, seven pitches) was left off the Cloud Tower page on 2026-12-11 because its one photo topo,
taken from the boulders below with clouds over the skyline, gave look-alike cameras 130 m apart
([cloud-tower](cloud-tower.md)). Owner, the same day: "It would be nice to work on the other route cloud tower more.
We can look at more Internet photos to refine and read descriptions".

## Done when
- [x] Every photo of the route in the trip-report index and on the route's Mountain Project page has been looked at for
      a view that registers, and the descriptions read for facts that place the route.
- [x] The route is on the Cloud Tower page as far as a photo shows it, with the evidence for the line in its `src`, or
      the reason it cannot be placed is written here.
- [x] Proof pictures shown to the owner; "Validating changes" passes.
- [x] The owner has checked the line.

## Notes
- Photo `juniper/red-rocks-2024/003`, id `ct-003`. Mountain Project's "Route Overlay Cloud Tower" is the same picture.
- The page's face is now made from two routes and is wider: its numbers changed (below).

## How to check
About 4 minutes. Branch `task/cloud-tower-route`, served from the worktree on port 8031.
1. [Cloud Tower, Jun 21, 7:30 am, flat](http://localhost:8031/juniper/cloud-tower?date=2026-06-21&time=07:30&3d=0):
   a second line right of Crimson Chrysalis, five dots, ending half-way up the wall at the fifth belay.
2. [The same in 3D](http://localhost:8031/juniper/cloud-tower?date=2026-06-21&time=07:30): the right-hand line climbs
   the face right of Crimson Chrysalis's buttress and stops below the tower's notch.
3. The route table under the picture lists Cloud Tower 5.12a with its own sun numbers.

- Proof pictures (the photo, the lidar on it, the lidar alone, with the cast line; and the line drawn into Crimson
  Chrysalis's photo) were shown in the conversation; they hold the photos and are not in git.
- The line moves 3 to 8 m between equally good cameras. The first line was 2 to 3.4 m too far left (owner); corrected. The foot is 41 m west of and 18 m below Crimson
  Chrysalis's (descriptions: 100 to 130 ft right and downhill). Along the trace a groove in the lidar lies within 0.5 m on every pitch; on pitch 3 the corner is 1.6 m left of the line.
- The wall's numbers with the wider face: 943 points (was 545), facing 356 degrees (was 8), Jun 21 6.3 h (was 6.5),
  Dec 21 0.1 h (was 0.2).

Not checked: pitches 6 and 7 are not drawn (out of sight on the topo: the tunnel and the west face, the part that gets
afternoon sun). The lowest 20 m or so is hidden by trees and not drawn. The camera fit is weak on its own (rock edges
4.2 px against 5.7 for a camera 1 degree off); the line rests on the three checks above. Phone width not looked at.

## Work log

### 2026-12-11
- Started 08:27, on the cloud-tower worktree, new branch from main.
- Read: the route database's pitch descriptions and Mountain Project's (start "100-130 feet right and downhill of CC,
  at an obvious chimney that leads to a left facing dihedral"; north facing until the last pitch, which faces west;
  pitch 2 traverses "up and way left, past a tree"). Looked at: the 60 Cloud Tower images in the index, the approach
  photos of both trip reports (no clean view of this face from in front), Mountain Project's overlay (the same
  picture as `ct-003`) and its whole-formation photo (no line). `red-rocks-2024/008` is a clean telephoto of the whole
  north side from the approach: not used, it could be registered with `farfit.py` if a second view is wanted.
- What changed the result from the morning's look-alikes: the photo's lens data (8.0 mm on a 1/2.3 inch sensor, frame
  not cropped) fixes the field of view at 42.1 degrees; `farfit.py --each --cliffs --fov 41.2,43`, 10 m grid, two
  boxes. Best cluster 635890..635910, 3997640..3997670 (about 180 m north of the foot, looking up 41 to 44 degrees):
  skyline 7.5 px on 20 columns, edges 4.2 to 5.8 px (1 degree off: 5.7). Weak.
- `cast.py` without `--steps` gave six different lines (53 to 182 m): the route steps 12 to 19 m back onto a higher
  tier at about 1607 m, between belays 2 and 3, which was read as a slip. With `--steps 8` all six cameras agree:
  belays within 3.2 to 6.3 m of their mean, at 1556, 1581, 1625, 1660, 1697 m.
- Trace: `autotrace.py --bridge 40`, cut at belay 5 (it had bridged the dotted pitches) and started at y 1440 (below
  that the rays meet trees and boulders 45 m in front of the wall). Five belays set by hand.
- Checks: foot 635923, 3997494, 1543 m against Crimson Chrysalis's 635963, 3997491, 1561 m. `control.py` belays 2 to
  3: a 13 m step in depth 0.4 m from the line, quartiles 0 to 0.7 m. Belays 0 to 2: no steady corner. Belays 3 to 5: a
  step 13 m right of the line (the tower's edge, not the route's corner). Crimson Chrysalis's cast line drawn into
  this photo: 149 of 156 points in view, on the buttress left of this route.
- Raw pitches 13, 27, 57, 39, 40 against published 37, 37, 46, 30, 43; smoothed 13, 27, 48, 37, 38 (163 m) used for
  the dots.
- Canyon file: the route added to `cloud-tower` (`fit: traced`, `top_belay`), `unplaced` and the face's `src`
  rewritten. Full `juniper` rebuild: the other three walls unchanged. Page looked at flat at 900 px: two lines, no
  console errors.
- **Sent back by the owner on the proof picture:** "it route looks like it should be further right. Esp obvious around
  first pitch which clibs a crack". Measured: with the first camera (635900, 3997670) `gullyfit.py`'s reading of the
  pitch 1 corner put the photo's dark line 27 px left of the lidar's groove; a nearest-groove measure along the trace
  gave 10 px on pitch 1 and 0 on pitch 3. Pitch 1 is on a tier about 30 m nearer the camera than pitch 3, so a
  camera further west moves the lower line right and leaves the upper line. `farfit.py` on a 5 m grid west of the
  first: cameras at x 635890 to 635895 put a groove within 5 px of the trace on all five pitches. Taken: 635890,
  3997665. (635895, 3997665 scored a little better but stands behind a boulder in the lidar.) The line moved 3.4 m
  west at the foot, 2.3 m at belay 2, 2 m at belays 3 and 4, 1.1 m at belay 5. Pitch 3's corner is now 1.6 m left
  of the line by `control.py`: the two corners cannot both be met to better than about 1.5 m.
- Tried and dropped: `gullyfit.py` on the pitch 1 and pitch 3 corners and a chimney (it lost the pitch 1 corner in
  its later rounds and put pitch 3 5.5 m off).
- Smoothed pitches now 13, 29, 43, 36, 35; face 943 points, facing 356 degrees, 6.3 h and 0.1 h. Proofs redrawn.
- Owner, on the corrected proof picture: "Looks right".
