---
title: Mark the detailed walls in the wall lists
status: done        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-09
done: 2026-12-09
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-09
---
# Mark the detailed walls in the wall lists

## Why
The owner (2026-12-09): "highlight in our tables which pages are fancy. not sure the language to use, just want to some
how flag it as 'enhanced'". The standard is accuracy before coverage, so a visitor should see at a glance in the lists
which walls have the full treatment (a front view, route lines traced with pitch marks) and which are plain or rough.

## Done when
- [x] `detailed: true` is in `index.json` and each `<canyon>/overview.json`, worked out by the build from the wall's own data, no hand-kept list.
- [x] The front page's list and each map page's list show a small mark beside detailed walls, next to the existing rough-draft one, readable at 375 px, no layout shift.
- [x] The owner has picked the wording.
- [x] README format, how-it-works line, build and viewer in step; wall files byte-identical after a rebuild; no console errors.

## Notes
- Not here: what rough-draft pages show for routes (`rough-draft-routes`). The rough mark is unchanged.
- Never on the site: no "verified", "checked", photos or sources. The mark says what the page has.

### What each live wall has (main at f882a69)
| Wall | Front view | Routes | Traced (with pitch marks) | Rough | Detailed? |
|---|---|---|---|---|---|
| pine-creek/dark-shadows | no | 5 starts | 0 | | no |
| pine-creek/brass-wall | no | 1 start | 0 | | no |
| pine-creek/flight-path, stick-gully, mescalito-east, straight-shooter, challenger | no | 0 | 0 | | no |
| pine-creek/magic-mountain-north | yes | 3 lines | 2 (1 approx) | | **yes** |
| juniper/ginger-buttress-east | yes | 3 lines | 1 (2 approx) | | **yes** |
| juniper/ginger-buttress-northeast | yes | 2 lines | 2 | | **yes** |
| juniper/brownstone-wall | yes | 3 lines | 3 | | **yes** |
| calico-basin/funk-rock | yes | 9 lines | 0 | yes | no |
| calico-hills/running-man-wall | yes | 15 lines | 0 | yes | no |
| calico-hills/great-red-book | yes | 19 lines | 1 | yes | no (rough wins) |

The rule (`model.detailed()`): a front view, at least one route with `fit: "traced"` and pitch marks `vt`, and not
rough. In-between cases: Great Red Book has one traced line but is a rough draft, so it stays rough (one mark, never
both). Dark Shadows was expected to be detailed, but its `dark-shadows-routes` task stopped without lines (the close
topos could not be registered) and kept its old view, so it is not. Cloud Tower, when merged, gets the mark by itself
if it is built the same way.

## How to check
About 2 minutes, on a phone or a narrow window (server running from this worktree on port 8061; if it is not, run
`python3 scripts/serve.py 8061` in the worktree).
1. [The front page](http://localhost:8061/?date=2026-12-09&time=12:00): Magic Mountain North Face, both Ginger Buttress
   faces and Brownstone Wall carry a small grey "DETAILED" tag under the name; Funk Rock, Running Man Wall and the Great
   Red Book Area keep the orange dashed "ROUGH DRAFT"; every other wall has no tag.
2. [Juniper's map](http://localhost:8061/juniper?date=2026-12-09&time=12:00): scroll to the list under the map; all
   three walls show "DETAILED".
3. [Brownstone Wall](http://localhost:8061/juniper/brownstone-wall?date=2026-12-09&time=12:00): the same small tag
   after the title. [Dark Shadows](http://localhost:8061/pine-creek/dark-shadows?date=2027-06-21) has none.
4. [How it works, Checks](http://localhost:8061/how-it-works#checks): one new bullet says what "Detailed" means.

Evidence:
- ![Front page at 375 px: Detailed and Rough draft tags](checks/detailed-wall-mark/front-page.jpg)
- ![Juniper map's wall list](checks/detailed-wall-mark/juniper-map-list.jpg)
- ![Brownstone Wall's title](checks/detailed-wall-mark/brownstone-title.jpg)
- Full rebuild (`build_walls.py`, then `build_overview.py` for all four canyons): every `<canyon>/<id>.json` and
  `.plan.json` byte-identical; only `index.json` and the Pine Creek and Juniper overviews changed (the new field).
  No sun or energy number moved. `check_sun.py` passes; no console errors on `/`, `/juniper`, a detailed and a plain
  wall; `/dark-shadows` still ends at `/pine-creek/dark-shadows` with the query kept.

Wording chosen by the owner, 2026-12-09, from three options shown at phone width ("Detailed", "Topo", an icon with
a legend line): "Detailed (Recommended)".

Not checked: the map's floating labels carry no mark (left as they are; only the lists were asked for); the wall menu
(select) shows "(rough draft)" but nothing for detailed walls.

## Work log
### 2026-12-09
- Plan: list what each wall has; derive the flag in the build; tag in both lists and the wall title; show the owner
  wording options; rebuild and check.
- Flag in `pipeline/model.py` (`detailed()`), written by `build_walls.py` (index row) and `build_overview.py`
  (overview walls) from the face's built file. Viewer: `.tag.det` (muted, solid border; the rough tag is orange and
  dashed), `mark()` used in both lists, the same tag after the wall page's title. README and how-it-works in step.
- Rebuilt everything. First run changed the four detailed walls' `view.tone`: the worktree lacked `data/naip` (the
  build then draws plain shading). Linked `data/naip` and the terrain files from the main checkout, rebuilt: byte-identical.
- Showed the owner three wordings at 375 px: "Detailed" (grey solid tag), "Topo" (same tag), a route-line icon with a
  legend line (looked like a lightning bolt at phone size). Owner chose "Detailed".
- Checked `/`, `/juniper`, `/juniper/brownstone-wall`, `/dark-shadows` (redirect kept) at 375 px: no console errors.
  The tag wraps under the name on a phone, as the rough tag does; it is drawn from the index row, so no late shift.

**Review notes (2026-12-09).**
What changed: `model.detailed()` (front view + a traced route with pitch marks + not rough), written as `detailed` in
`index.json` and the overviews by `build_walls.py` / `build_overview.py`; a grey "Detailed" tag in both wall lists and
after a detailed wall's title; README format and one how-it-works bullet. How checked: full rebuild byte-identical
apart from the field, pages loaded at phone width, no console errors. Look at: the tag beside the rough one on `/`.
Dark Shadows is not detailed: its detailed-way task stopped without lines.

**What this changes**
- Which walls have the full treatment, visible in the lists? 4 of 14 now say "Detailed", 3 say "Rough draft".
- Makes unnecessary: nothing.
- Worth doing next: `rough-draft-routes` can lean on the three states; Cloud Tower gets the mark from its data.
- 2026-12-09: the owner approved in the conversation ("Yes, merge it"); merged and deployed from main.
