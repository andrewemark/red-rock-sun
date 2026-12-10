---
title: Birdland on Brass Wall, the detailed way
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
# Birdland on Brass Wall, the detailed way

## Why
Birdland is Brass Wall's most climbed route and one of the most climbed in Red Rock, and the wall is a winter wall:
when it loses the sun is the question people open the page with. Brass Wall is on the site as one of the first walls,
made before the detailed way existed: one anchor point, the rock selected round it, and Birdland as a single start
placed by eye "±50 ft" with no line and no belays. The owner asked for Birdland the detailed way on 2026-12-10
("yeah we can do birdland! spawn it. hopefully goes better than before").

## Done when
- [x] The log says what "before" was and what is done differently.
- [x] The topo photo is chosen on evidence (the lidar drawn from where it was taken, beside it) and registered, with
      an error bar and independent checks.
- [x] Birdland is a traced line with its belays in `pipeline/canyons/pine-creek.json`; cast pitch lengths are compared
      with the published ones.
- [x] Decided with evidence: whether Brass Wall's face is now made from its routes with a front view, or stays as it is.
- [x] Timings and lessons added to `docs/adding-an-area.md` and the add-area skill (after the owner's word on the fit).
- [x] `/pine-creek/brass-wall` and Pine Creek's map rebuilt; CLAUDE.md "Validating changes" passes with no other
      wall's files changed.

## Notes
- Photos (under `data/photos/trip-reports/pine-creek/`, not in git, never on the site): `red-rocks-2018/010` the left
  end of the wall from the approach with Birdland and six belays; `community-pillar/029` the whole hillside from high
  on Magic Mountain, no lines; `brass-wall/004` the wall from the approach, no lines; `brass-wall/003` the right end
  with five other routes.
- Published pitch lengths (the topo's own page): 110, 110, 85, 95, 95, 75 ft = 33.5, 33.5, 25.9, 29.0, 29.0, 22.9 m,
  570 ft in all (the topo's title says 560 ft). The route database gives 183 m and no pitch lengths.
- `src` in the canyon file is our record; the site names no source.

## How to check
About 4 minutes, on a phone. Have the Birdland topo open beside it. Branch `task/birdland`; the page is served from the
worktree on port 8001.
1. [Brass Wall, Nov 15 at 10 am, flat view](http://localhost:8001/pine-creek/brass-wall?date=2027-11-15&time=10:00&3d=0):
   the view is from where the topo was taken. Birdland (1) should start at the foot of the buttress left of centre, go
   straight up two pitches, step left then up to the third belay, slant up and right to the fourth, and finish straight
   up. Is the line where her topo draws it, and is the coloured rock the Birdland buttress?
2. Same page, the belay dots: six, the last one the end of the line (the top of the optional sixth pitch). Do they sit
   at the ledges she marks? Her third and fifth marks come out higher than the guidebook's pitch lengths put them
   (numbers below): say if you know those belays to be lower.
3. [1:30 pm the same day](http://localhost:8001/pine-creek/brass-wall?date=2027-11-15&time=13:30&3d=0): 84 % in sun,
   shade starting in the recesses; "sun on at least a quarter of the wall" until 2:35 pm. Does an early-afternoon
   shade line match what you know of Birdland in November?
4. [Pine Creek's map](http://localhost:8001/pine-creek?date=2027-11-15&time=10:00): Brass Wall (2) is now a small patch
   at the left end of the wall. That is your choice of this morning: the page covers the buttress only.

![The page at 10 am, phone width](checks/birdland/page-nov15-10am.jpg)
![The page at 1:30 pm](checks/birdland/page-nov15-130pm.jpg)

Evidence:
- **The fit** (no clicked pairs; `gullyfit.py`): skyline 2 px median over 67 columns, 80 % within 4 px; the chimney
  left of the buttress and the corner right of it, lidar against photo, both under 1 px (0.1 m). The private picture
  of this is in the conversation, not in git.
- **Where the skyline misses** (the owner saw it): ten columns more than 8 px off. The left corner of the summit block
  (11 to 40 px: an overhung block the 1 m lidar rounds off), the slot between the right-hand towers (88 px: too
  narrow for the lidar), single columns elsewhere. The error does not lean one way across the frame.
- **Error bar:** the line moves 0.9 to 3.5 m (mean) between the six best cameras, at most 4 m above the first 15 m.
  Two fits made differently (7 m apart, 0.2 degrees of roll) give the same line to 0.5 m on average, 1.9 m at most.
  The foot is looser: up to 10 m along the line of sight, where the ray meets the talus.
- **Pitch lengths** between her belays, along the line as drawn, against published: 32, 37, 29, 24, 37, 14 m (173 m)
  against 33.5, 33.5, 26, 29, 29, 23 m (174 m; the route database says 183 m). The total agrees to 1 m. Her fifth
  belay mark is about 8 m higher than the published lengths put it, so pitch 5 reads long and pitch 6 short.
- **Before and after.** Birdland's start: 56 m right of the 2026-12-07 placement (u -38 on the old selection, now
  u +18 there); 14 m from the route database's point. The wall: 5,814 points, 241 x 318 m, facing 132, 8.4 h Jun 21 and
  6.5 h Dec 21 -> 703 points, 47 x 207 m, facing 140, 9.4 h and 5.76 kWh/m2 on Jun 21, 7.4 h and 5.32 kWh/m2 on
  Dec 21. Birdland's whole line on Nov 15: 7.8 h, 5.8 kWh/m2.
- Checks: `tests/check_sun.py` passes (1.53 W/m2); Dark Shadows (10.1 / 0.1 h, 6382 points) and Magic Mountain north
  (6.9 / 0.1 h, 1614 points) rebuilt byte-identical; `git status` shows only Brass Wall's three files, `index.json`,
  Pine Creek's `overview.json`, `data/build_stats.json` and `data/overview.png`; front page, map, wall page flat and 3D,
  the old address `/dark-shadows` and phone width (375 px, no sideways scroll) with no console errors.

Not checked:
- **The lens.** The photo carries no lens data. A crop off the centre of the frame would shift every camera tried the
  same way; the two gullies bound that to a metre or two sideways, nothing bounds it up and down except pitch lengths.
- **Nothing independent sideways.** Both gullies are now used in the fit; before that, with the skyline-only camera,
  they were 0.1 m and 1.3 m off.
- **The line itself, sideways.** Birdland is a face route: the lidar shows no corner or arete along it. The nearest
  checked features are the two gullies, 15 to 40 m either side.
- **The first pitch's foot** (see the error bar), and belays 3 and 5 against the rock.
- The sentence saying the rest of the wall is not placed sits in the note under "* Route positions are approximate",
  not on the page's face. Say if it should be more visible.
- Not deployed; not seen on a real phone.

Accepted along the way (owner, 2026-12-10):
- "Buttress only (Recommended)": the page keeps its address and name and covers the Birdland buttress until more of
  the wall is placed.
- "lets not print this on the page. too much inf for the user": the caption under a front view ("Seen from in front.
  The coloured rock is ...") is removed, for every wall with a front view.
- "the language about '3D view, still being tried out. Drag to turn it; ...' and the similar for flat should go...
  too detailed.": no caption under the wall picture now, in 3D or flat, on any wall (the old flat walls' "Wall seen
  from the creek; left and right as you face it." went with it). Only the "3D view could not be loaded" message is left.
- "once we're done with all this, if the fit is excellent, we should update any of our notes and skills based on what
  we learned. but only if it goes well per my word (and yours!)", then, on the proof picture: "skyline fit is not
  perfect, which you can probably tell, so the camera is probably just barely off. but this is totally good enough i
  think". The skill and `docs/adding-an-area.md` were updated after that.

## Work log
### 2026-12-10
Started 07:25 (machine's clock). Branch `task/birdland`, in the worktree `vibrant-antonelli-717c4b`, with `data/*.tif`,
`data/naip`, `data/photos`, `data/rrb` and `.venv` linked from the main checkout.

**What "before" was** (2026-12-07 log, "Birdland on Brass Wall", commit `9770032`; `docs/ideas/redrockbeta.md`):
- Birdland was placed by eye on 2026-12-07: the same topo photo beside a lidar picture drawn from in front of the
  wall, two features picked to scale the photo's x to the picture's, and the start read off metre ticks: `u = -38 m`,
  "expect ±50 ft". No camera was solved, so nothing measured the error; the ±50 ft is a guess.
- Only a start: no line, no belays, no pitch lengths. The page shows a fall line from that point.
- Nothing independent agreed with it. The route database's point for Birdland is 43 m away (u +5), and that point is
  the wall pin handed down, not a survey, so the disagreement was left open (`redrockbeta-explore`, "the Birdland
  disagreement").
- `photo-registration` meant to prove itself on Birdland and dropped it ("it is on Brass Wall, a third wall").
- The wall itself is the old kind: a 241 x 318 m selection round one point that takes in the upper tier the route
  database calls Out of Control Area (`pine-creek-to-standard`), no front view, 5,814 points, facing 132 degrees,
  8.4 h on Jun 21 and 6.5 h on Dec 21.

**What is done differently:** the photo gets a solved camera with an error bar; the line and its six belays are cast
onto the rock; pitch lengths are compared with the published ones; the route's own features (the chimney beside
pitch 2, the big corner right of the buttress) are checked against the lidar; and the old start is reported against
the new one rather than trusted.

**The view check** (07:27 to 07:36). `guess.py` (skyline, any lens) gave four look-alikes, none the photo. Drawing the
lidar from standpoints 200 to 300 m out showed the buttress, the gullies either side and the summit block: the photo
is taken from the approach, looking up about 29 degrees, not from the foot. It passes. `brass-wall/003` (the right
end, five other routes) is a different photo from a different place and was not tried: those routes are left out.

**Registration without pairs** (07:36 to 07:46).
- Skyline fit at every ground position with a sensible lens (30 to 75 degrees) and the route's foot held within 60 m
  of the wall's map point: a tight cluster at 635950 to 635970, 3998770 to 3998790, skyline 2 to 3 px. Without the
  foot constraint the same search had no clear winner (19 px everywhere).
- `edgefit.py` agreed on the place (635950, 3998780) but its six best differed by 4 degrees of roll and two had the
  skyline 24 to 30 px off: from here the wall shows few occluding edges, so edges alone do not hold the roll.
- What held it: the lidar's gully bottoms (rock further away than the rock either side, along each row of the view)
  drawn on the photo land on the photo's two dark chimneys. Fitting skyline plus those two gullies on a 5 m grid:
  635950, 3998780, yaw 313.80, pitch 28.99, roll 1.34, field of view 38.73; skyline 2 px, left chimney +0.7 px,
  right corner +8.3 px. `spread.py` over the six best: 1.1 to 3.2 m.
- Fault found on the way: the fit must use the copy of the photo with its title painted out; with the title in the
  sky the skyline reads 25 px off for the same camera.
- `control.py`: no corner or rim along Birdland (the step it finds is 13 to 15 m right of the line, not the route's).
  Not turned.

**The face** (07:46 to 07:51). A line needs a face made from its routes. With one route that is 696 points, 46 m wide,
against 5,814 and 241 m: a strip, about an hour more sun than the old whole-wall selection. The model allows two
faces only if both get new ids (the address would change). Put to the owner with the numbers; they chose the buttress
only. `"made": "detailed"`, view from the topo's standpoint (bearing 131, 227 m).

Files: `pipeline/canyons/pine-creek.json` (Brass Wall), `pipeline/photos/brass-010.json` and `-lines.json`,
`web/walls/pine-creek/brass-wall*.json`, `web/walls/index.json`, `web/walls/pine-creek/overview.json`,
`data/build_stats.json`, `data/overview.png` (generated data is committed: rebuild rather than hand-merge);
`web/index.html` (the front view's caption removed, owner's request); `tools/route_match/autotrace.py` (`softred`,
`--bridge`), `edgefit.py` (runs when the aerial photo shows no bushes), `control.py` (a stray indent stopped it
running at all). `data/naip/brass-wall.jpg` fetched (not in git; it is in the main checkout's `data/`).
README and `web/how-it-works.html`: nothing they describe changed.

**Lessons** (held until the owner's word on the fit, then moved into the skill and the procedure, see below):
- A photo from the approach, 200 m out and looking up 30 degrees, registers. The stop sign is the foot of the wall.
- A wall between two gullies needs no pairs: skyline plus gully bottoms fixed the camera in ten minutes of machine
  time. Scratch scripts `skygrid2.py`, `gully.py`, `fit3.py`, `relief.py` (in this session's scratch folder; to become
  a tool in `tools/route_match/`).
- Hold the route's foot near the wall's map point in the standpoint search: it removes the look-alikes.
- Paint the title out before any skyline fit.
- `edgefit.py` still carries Brownstone's numbers (sky rows, crop sizes, a column range).
- Timings by the machine's clock: view check 9 min, registration 10 min, cast and checks 2 min, face and page 5 min;
  26 minutes from the start to a built page, none of the owner's clicks, one question.

**Review notes.** What changed: Brass Wall's page is the Birdland buttress with Birdland as a traced line and six
belays; the front view's caption is gone from every such page. How it was checked: see "How to check". Look at: the
line against the topo, belays 3 and 5, the shade line in early afternoon. Left as follow-ups: the right end of the
wall from `brass-wall/003` (then the face can span the wall); the scratch fitting tools.
**What this changes**
- Answered: can a topo taken from the approach be registered without pairs? Yes here: 1 to 3 m between cameras, both
  gullies within about a metre.
- Makes unnecessary: the "Birdland disagreement" in `redrockbeta-explore` (the old start was 56 m off; the database's
  point is 14 m off).
- Worth doing next: the same gully fit on the other 2018 topos taken from approaches; Brass Wall's right end.

**After the owner's word on the fit** (07:53 to 08:05). "skyline fit is not perfect ... but this is totally good enough
i think."
- Measured where the skyline misses: see "How to check". Lidar shape at an overhung block and a narrow slot, not a
  lean across the frame.
- The scratch scripts became `tools/route_match/standpoint.py` and `gullyfit.py` (the scratch copies are removed).
  Run from the rough skyline camera, the first version of `gullyfit.py` landed 15 m away with 4 degrees of roll: it
  read the lidar's gullies once, from a camera that was not yet good. It now reads them again after each of three
  rounds, and from the same rough start gives 635955, 3998775, yaw 313.90, pitch 28.32, roll 1.13, field of view
  38.76: skyline 80 % within 4 px (the hand-run fit: 10 px). That camera is the one saved.
- Casting from it broke: the trace's lowest pixels met the talus in front of the wall and `cast.py` then took the
  wall for rock "behind an edge" (90 m line, 304 points put back). The trace now starts 14 px above the topo's lowest
  point. The line is 0.5 m from the first fit's on average, 1.9 m at most. Pitches 33, 42, 32, 26, 37, 15.
- Rebuilt: 703 points (696), 47 x 207 m, 9.4 / 7.4 h unchanged, 5.76 / 5.32 kWh/m2. Checks run again.
- `.claude/skills/add-area/SKILL.md` (four walls; no pairs first; show the proof picture; ask about a one-route face)
  and `docs/adding-an-area.md` (a section "With no pairs at all: skyline and gullies", the timing table).
- Fault in my own page, caught on the second look: five belay dots, not six. The page draws a smoothed line (173 m)
  and places dots by pitch lengths; the cast measures the raw line (185 m: the 1 m lidar's steps add length), so the
  dots crept up the line and the fifth fell off the end. Pitch lengths are now measured along the smoothed line
  between the topo's belays (32, 37, 29, 24, 37, 14), which puts each dot at its belay, and the total comes out 1 m
  from the published 174 m. Other detailed walls take their pitch lengths from the raw cast: worth a look (follow-up).
- Owner, 08:10: the captions under the wall picture go, 3D and flat. `web/index.html` `d3ui()` and `drawFace`'s
  caller no longer write to `vnote`. Checked: Brass Wall in 3D and flat, Dark Shadows in 3D and flat, no caption, no
  console errors. `web/how-it-works.html` and README do not quote them.
- Approved by the owner in the conversation, 08:15: "Yes, merge and deploy".
