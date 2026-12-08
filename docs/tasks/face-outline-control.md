---
title: Let an area hold several faces, each with a set facing direction and outline
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: [canyon-data-model]   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# Let an area hold several faces, each with a set facing direction and outline

## Why
An area is not one wall. Ginger Buttress is two faces whose sun differs sixfold in December (east face 2.3 h,
north-east face 0.4 h), and with default settings the automatic selection there takes in the whole mountainside
(34,000 cells, 424 m high). In the Juniper trial ([findings](../ideas/juniper-trial.md)) every face needed its
anchor, width, height and aspect tolerance found by trial, and the facing direction could not be set at all: it is
measured from rock within 40 m of the anchor, which came out as 54° for a face whose rock faces 43°. Before Juniper
is published ([juniper-publish](juniper-publish.md)) a face has to be something a person decides and checks.

## Done when
- [ ] In the configuration an area can hold several faces. Each face has its own anchor (a point on its base that
      need not be a route's start) and may carry `aspect` (the facing direction to use instead of the measured one)
      and `outline` (a closed list of lat/lon points; only cells inside it are kept).
- [ ] `select()` in `pipeline/build_walls.py` honours both, and prints a warning when a face reaches its radius,
      height or depth limit on any side, so a selection that was cut off is visible.
- [ ] Routes are placed by a point in the world and assigned to the face whose cells are nearest, so a route that
      starts on the edge between two faces (Ginger Cracks) has a defined home.
- [ ] Ginger Buttress's two faces and Jackrabbit Buttress's south face are defined this way in a scratch copy and
      give the trial's sun numbers within 0.2 h; Pine Creek's 8 walls build to the same numbers as before.
- [ ] `pipeline/overview_map.py` draws each face's outline so it can be checked by eye.
- [ ] README (configuration fields) and `web/how-it-works.html` (how a wall is chosen) updated; checks from
      CLAUDE.md "Validating changes" pass.

## Notes
- Depends on [canyon-data-model](canyon-data-model.md) for where faces live in the configuration; if that task has
  not settled the shape, do it there instead and close this one into it.
- The trial's face settings are in the findings, "Scratch configuration". The Brownstone and Rose Tower faces there
  are first guesses.
- Related: [wall-outline-from-photos](wall-outline-from-photos.md) gets an outline from photos; this task only makes
  the pipeline accept one.
- "Height at least the longest route's length" does not work as a check: rope length is not height, and some areas
  list routes that carry on 500 m to a summit. Cover the anchor route from start to top instead.

## Work log
