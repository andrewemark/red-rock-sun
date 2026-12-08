---
title: Ask the trip-report site's author before showing anything traced from their topos
status: parked      # todo | parked | done
priority: 3         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: routes
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: photo-topos       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting: User to say whether the permission also covers showing the photos themselves, and how the author wants to be credited (lines traced from the topos are cleared, 2026-12-08).
---
# Ask the trip-report site's author before showing anything traced from their topos

## Why
The whole-wall photo topos collected in [topo-photos-from-trip-reports](topo-photos-from-trip-reports.md) are a
climber's own work, and the site's footer reserves all rights. Today they are a private reference: a route start is
read off a photo and only that position is published. [route-topo-lines](route-topo-lines.md) goes further: a
whole route line traced from a topo is much closer to the author's drawing than one point is, and showing a photo
with lines over it is closer still. Red Rock Beta shows some of these topos by permission. Before the site does
anything like that, the author should have said yes.

## Done when
- [ ] The user has decided whether to ask, and if so has the author's answer on: (a) publishing positions and route
      lines derived from the topos, (b) showing the photos themselves, (c) how to credit, given the repo's rule not
      to name topo authors (the author may want a credit, which would need that rule revisited).
- [ ] The answer is written in the photo-topos initiative's Decisions and in `pipeline/photos/trip-reports.json`
      ("about"), and [route-topo-lines](route-topo-lines.md) follows it.

## Notes
- User, 2026-12-08: happy to use the site; its author generally gives them permission to pull data when they build
  tools. That is a general statement, not an answer to (a)-(c), so this stays open until it is.
- Nobody has contacted the site or the author from this repo's sessions. That is the user's to do.
- Until answered: photos stay in `data/photos/` (gitignored, never deployed); only derived start positions are
  published, with a source note that does not name the author.
- One overlay is drawn on a photo credited to a different photographer (index: `pine-creek/red-rocks-2018`, image
  003), and a few on-route photos on the Blade Runner page are credited to another photographer too. Permission
  from the site's author would not cover those photos.

## Work log
### 2026-12-08
- User: "we do have permission for those traced lines" (Ginger Cracks, Blade Runner, Unimpeachable Groping, cast from
  the photo topos). So question (a), publishing positions and route lines derived from the topos, is answered yes.
  Still open: (b) showing the photos themselves, (c) how to credit. Photos stay in `data/photos/` and out of the
  deploy until (b) is answered. The "not for display" notes were removed from `pipeline/photos/*-lines.json`.

