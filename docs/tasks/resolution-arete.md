---
title: Resolution Arete on Mt. Wilson, from the two-route photo topo
status: done        # todo | parked | done
priority: 1         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-10
done: 2026-12-10
waiting:            # for parked tasks: what the user needs to decide or do
user: hands-on      # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-10
---

# Resolution Arete on Mt. Wilson, from the two-route photo topo

## Why
The owner, 2026-12-10, after approving Inti Watana ([mt-wilson](mt-wilson.md)): "i do think putting resolution arete on
could be great. we dont need individual pitches and the approx lines steph has are more than fine if we trace them
accurately, which should be easy now." Then: "we should comb for other mt wilson routes on her site that we can add too
btw". Resolution Arete is the 24-pitch route to the summit beside Inti Watana; when it has sun is the question for an
all-day route.

## Done when
- [x] Resolution Arete's line is traced along the centre of the drawn line and cast onto the lidar; no pitch marks.
- [x] The photo's camera is checked low, middle and high on the wall, and against the other photo.
- [x] The route has a page; Inti Watana's page and numbers do not change; no other wall's files change.
- [x] Proof pictures with the one line; the record says what is not checked.
- [x] The site is combed for other Mt. Wilson overlays and the log says what is there.
- [x] Lessons are in `docs/adding-an-area.md`, the add-area skill, CLAUDE.md and README.
- [x] The owner has checked it.

## Notes
- Photo: `data/photos/trip-reports/pine-creek/red-rocks-2018/015_overlay-resolution-arete-plus-scaled.jpg` (not in git,
  never on the site), a phone telephoto of the whole east face from 3.1 km with both routes; it says "Route lines are
  approximate". Camera and trace: `pipeline/photos/mw-015.json`; cast line: `mw-015-lines.json`.
- Published: 24 pitches, 2500 ft (762 m) with 600 ft of 4th class at the top; 5.11d or 5.10c C1.

## How to check
About 2 minutes.
1. `python3 scripts/serve.py 8001`, then open `/mt-wilson/resolution-arete?date=2027-04-15&time=09:30&3d=0`.
   You should see one line from the foot of the red-banded tower, across to the left behind the tower's top (pitch 7),
   up the arete past where Inti Watana joins, to the skyline; "Wall faces 81°". No pitch dots.
2. Open the proof picture `data/quick/resolution-arete-015-proof-route.jpg` (private; not in git). Left: the topo.
   Middle: the same photo with the lidar's skyline (magenta) and rock edges (cyan) and the cast line drawn back (yellow,
   on the red line). Right: the lidar alone with the line. The question is whether the yellow line in the right-hand
   panel runs up the same rock as the red line in the left-hand one.
3. `/mt-wilson/aeolian-wall` is as it was (945 points, 7.3 h on Jun 21, 0.8 h on Dec 21).
4. `/mt-wilson` shows two outlines.

Not checked, and for you to judge:
- Three stretches on the very edge of the arete (near 1775, 1900 and 2090 m elevation), where the line lands either
  on the edge or on rock 30 to 80 m behind it depending on which of the equally good cameras is used. The line steps
  back there.
- The line against anything but this topo. Its author calls it approximate.
- The walk along the summit ridge (dotted on the topo) is not drawn: it runs along the skyline and cannot be placed.
- The page is the rock within 20 m of the line and inside its bends, 5,139 points, not "the arete" as a formation.

## Work log

### 2026-12-10
Plan: trace the red line on photo 015, cast it with the camera fitted for the mt-wilson task, a face from the route,
proof pictures, check.

- **Trace** (10:35 to 10:40). `autotrace.py ... "Resolution Arete=red"` in two pieces (the dotted traverse at pitch 7
  splits the paint), joined by hand through the dots from 4x crops. Autotrace's clicks cut corners by up to 6 px, so
  every point was moved to the centre of the red paint within 7 px, every 8 px along (217 points, moved 2.2 px median).
  The line ends where the solid line meets the skyline; the dotted 4th-class walk to the summit is left out. 015's own
  Inti Watana trace is taken out of the file (it is in git history).
- **Fault found in `cast.py`.** The first cast put the line at 2044 m, 190 m in front of where Inti Watana tops out:
  569 of 600 points "slipped past an edge and put back on the near rock". An arete seen from below keeps stepping onto
  rock further back, and the slip rule never lets the line follow. New option `--steps <n>`: a run of n or more points
  that stays behind, each a small move from the last, is the route. With it: 0 slips.
- **The camera was wrong, and so was what I wrote in the mt-wilson task.** Drawn into each other's photos, the two
  routes crossed low on the wall. `localshift.py` (new: slides the lidar's edges over the photo's inside a box) and the
  lidar edges drawn on the photo showed 015's camera 85 px (30 m) off on the towers at the foot, though right at the
  skyline. The mt-wilson task and Inti Watana's `src` said "the registrations agree, the drawings differ by 15 to 37 m":
  that was checked only at the top. It was this camera.
- **Refit** (three runs, 1, 7.5 and 11 min). `farfit.py` as it was kept the old camera (it scores every position on
  the edges seen from the rough camera); on a 150 m grid with new `--each` (edges read afresh per position) the surface
  was flat. The parallax between the towers and the skyline said 250 m sideways; a 30 m grid there with `--each
  --jump 8` gave 639540, 3996770, field of view 14.19, skyline 2.5 px (80 % within 5), edges 2.8 px. `linefit.py`
  (new: a camera from the skyline plus the route both photos draw) was tried before that and found no camera holding
  both from the old position: kept as a test.
- **Checks the fit did not use.** Inti Watana's line from photo 014, projected into 015, lies on 015's drawing of it:
  5 px (1.5 m) median, 4 px at the top, 4 px sideways at the foot (64 px median before). `localshift.py`: best shift
  0, -4 px in the lower wall, 5.6 against 10.1 over all shifts. So the two drawings agree and Inti Watana, placed from
  014, stands. Its `src`, `mw-014.json` and the procedure are corrected.
- **Cast** with `--steps 8`: 298 points, 858 m along the line with about 180 m of steps (31 m at 1775 m, 79 m at
  1897 m, 74 m at 2090 m), foot 636769, 3995481, 1607 m, top 2135 m. `spread.py` over the six best cameras: 1.3 to 3 m,
  except 30 to 60 m at those steps.
- **A page of its own.** One face over both routes: 5,179 points facing 77, and 2.7 h on Dec 21, where Inti Watana's
  own rock gets 0.8. So a second area, `resolution-arete`: 5,139 points, 144 x 566 m, facing 78, 8.0 h on Jun 21,
  2.8 h on Dec 21, 5.43 / 1.92 kWh/m2. Front view from the photo's direction at 2.7 km (the photo's 3.1 km is outside
  the terrain square and the build failed there). Not labelled "Detailed": the label needs pitch marks.
  Aeolian Wall: 945 points, 51, 7.3 / 0.8 as before; only its `unplaced` text changed.
- **The site combed** (the owner's permission to download: "yes!"). Fetched to `data/photos/trip-reports/mt-wilson/`:
  - `resolution-arete/001` the route's own overlay: the same phone photograph as 015 (same second), a larger crop
    (2801 x 3565 of 3024 x 4032), same red line, belays 1, 7, 10, 20, 24. Not a second viewpoint. Its crop says the
    field of view is about 14.5 degrees if it was not resampled.
  - `resolution-arete/002` both routes on a 2017 photo of the whole mountain from the desert (52 mm, no position in
    the file): broad lines, "approximate". The same photo is `dogma/002`.
  - `woman-of-mountain-dreams/001`: again the same phone photograph, cropped as 015. Its camera is now fitted, so
    this route (Aeolian Wall, 14 pitches, pitch lengths on its page) can be traced and cast the same way.
  - `dogma/001` Dogma on the Horseshoe Wall (15 pitches), a different photo with no lens data: needs its own view
    check and fit.
  - The site's index page did not list its reports to a reader, so other Mt. Wilson pages may exist. Not found:
    overlays for Gift of the Wind Gods, Lady Wilson's Cleavage, Sentimental Journey.
- Docs: README (current state, `localshift.py`, `linefit.py`, `--each`), CLAUDE.md (validation line, a trap),
  `docs/adding-an-area.md` and the add-area skill (compare two photos along the whole line; a skyline fit does not
  hold the camera sideways; `--steps`; trace along the centre; the same photograph on several pages; a page per aspect).
- Not done: Woman of Mountain Dreams and Dogma (proposed as follow-ups); `autotrace.py` still cuts corners (the
  centring was done by a one-off script); `edgefit.py`, `posgrid.py`, `holdout.py`, `photo2photo.py` still unchecked
  for `--terrain`; a real phone.
- Validation: `tests/check_sun.py` passes (1.53 W/m2); every wall and all five maps rebuilt, no other wall's files
  changed (only `web/walls/mt-wilson/*`, `index.json`, `data/build_stats.json`); the page opened flat and in 3D on the
  local viewer, no console errors; `tasks.py check` OK.
- **The owner's first look, before the check was staged:** "yikes, it really looks like it goes on teh side of the
  arete sometimes. i havent climbed the route to know if this is right, but it feels off to me. ill have to look at
  guidebooks". It does: a line cast from a photo lands on the rock the camera sees, so where the route is on the crest
  or round the corner the line sits on the flank facing the camera (east-north-east), and at the three stepped
  stretches it is 30 to 80 m behind the edge. Not merged. Waiting on the owner's reading of a guidebook: which side of
  the crest each section climbs. With that the line can be held to the crest or the right flank, or cut back to what is sure.
- **The owner on the line, and the change** (11:30 to 11:50): "the resolution arete overlay matches where the photo was
  taken but from the left side goes too far off the arete", then "there's specifically a segment where it goes \"back\"
  off the arete in almost a line. this feels very wrong. the climbing shouldl be closer to the features in front".
  Drawn from the left (private picture `data/quick/resolution-arete-left-and-front.jpg`) that was the stretch from 1916
  to 1950 m: a run of 30 points that passed the edge onto rock 79 m behind and came back. `cast.py --steps 60` treats
  runs that short as slips and keeps them on the rock in front. Two more changes to `--steps`: a slipped point with no
  rock in front near it is left out (it was put in the air and made 65 m spikes), and the steps that remain (31 m at
  1775 m, 85 m at 1901 m, 101 m at 2074 m) are joined over the ground, straight in plan, not through the air. Those
  joins are out of the camera's sight and are not from the photo; from the topo's direction they show as short tails
  below the line where the ground dips into the notch behind. The published pitch list has 4th and 3rd class pitches
  (6 and 7, 16, 18) about where they are.
- Rebuilt: 367 points on the line, 915 m; page 5,043 points, 159 x 566 m, facing 82, 8.0 h on Jun 21, 2.9 h on Dec 21.
  Aeolian Wall unchanged (945, 51, 7.3 / 0.8). Proof picture remade; yellow lies on the red line from foot to top.
  The 60 is a choice, not a measurement: 8 follows every step, 60 holds the front. Still for the guidebook: which side
  of the crest each section climbs.
- **Dips** (the owner: "much better but there are a couple weird dips. maybe fine and real. not sure", then "render
  into site for preview"). The straight joins dropped 14, 11 and 14 m into the notches behind the front features. The
  joins now take the way over the ground that loses the least height (`high_way` in `cast.py`: going down costs five
  times its length): dips of 6 m at most, line 871 m. Rebuilt: 5,163 points, 158 x 566 m, facing 81, 8.0 / 2.9 h.
  Aeolian Wall unchanged. Opened in the preview pane, 3D, no console errors. The joins are still a guess at a scramble
  line the photo does not show.
- Full rebuild after the last recast: `check_sun.py` passes (1.53 W/m2), all 16 walls and five maps rebuilt, no file
  outside `web/walls/mt-wilson/` and `index.json` changed.
- **Approved by the owner in the conversation, 11:25:** "Merge and deploy". Accepted along the way: "much better but
  there are a couple weird dips. maybe fine and real. not sure" (before the joins were moved to the high ground).
  The guidebook look (which side of the crest each section climbs) was not done before the approval and stays open.

**Review notes.** Resolution Arete has a page (`/mt-wilson/resolution-arete`): one line from a photo topo 3.1 km away,
kept on the features in front, three hidden stretches joined over the high ground, no pitch marks. Photo 015's camera
was refitted (it was 30 m off at the wall's foot); Inti Watana's record corrected, its page unchanged. Tools:
`cast.py --steps`, `farfit.py --each --jump`, `localshift.py`, `linefit.py`. Left as new work: Woman of Mountain Dreams
(same photograph, camera ready), Dogma (its own photo), centring in `autotrace.py`.

**What this changes**
- Answered: can an arete route be placed from one far photo? Yes along the sight lines (1.3 to 3 m), not in depth where
  it runs on the edge: three joins of 31, 85 and 101 m are guesses.
- Makes unnecessary: nothing.
- Worth doing next: Woman of Mountain Dreams from the same fitted photo; a second viewpoint for Resolution Arete.
