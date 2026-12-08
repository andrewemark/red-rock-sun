---
title: An API that AI assistants (and scripts) can ask: which walls and routes suit this day's sun
status: todo        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: [red-rock-index]   # task slugs that must be done first
area: pipeline
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative: red-rock-wide       # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-08
done:
waiting:            # for parked tasks: what the user needs to decide or do
---
# An API that AI assistants (and scripts) can ask: which walls and routes suit this day's sun

## Why
Idea from the user (2026-12-08). In the hot months (May, June) the question is "what can I climb on Saturday
without baking, and when?", and the natural way to ask it is to an AI assistant, not by clicking through the map. The
assistant needs a documented endpoint on this site it can call to get answers it can trust: which walls and routes
are in the shade (or sun) in a time window on a given date, what the usable windows are for each, and which walls
are off for the day. Today the only way in is the viewer, and the data behind it (220 KB per wall per year) is not
shaped for questions.

## Done when
- [ ] A documented, stable HTTP endpoint on the site answers, for a date (and optionally a time window, canyon(s),
      facing, verified-only):
      - walls and routes in shade, or in sun, for the whole window ("shade after 1 pm on Jun 6");
      - for each wall or route, its sun and shade windows that day (start and end of sun, hours of sun, energy);
      - which walls are off for the day by a stated rule (for example sun on the rock in the hottest hours) and
        which are on, with the reason.
      Answers carry each row's verification status ([verification-standard](verification-standard.md)) and the
      times in America/Los_Angeles.
- [ ] An AI assistant can find and use it without help: a short machine-readable description at a well-known path
      (for example an OpenAPI file and/or `/llms.txt`) with the parameters, units and an example per kind of
      question. Tried with Claude on at least three real questions (a May afternoon, a June morning, a winter
      "where is it sunny" day) and the answers checked against the viewer.
- [ ] Answers agree with the wall list's sort and filters: both read the same index
      ([red-rock-index](red-rock-index.md)) and the same sun-pattern / shade-window function, not a second copy.
- [ ] Responses are small (a day's answer for all of Red Rock in a few KB) and cacheable; no key needed to read.
- [ ] README (endpoint and format), `web/how-it-works.html` (that the API exists and gives the same numbers as the
      list, with its limits: clear sky, no wind or temperature) updated. "Validating changes" passes.

## Notes
- How to serve it is open; decide at pick-up. The site is static on Vercel today (`web/vercel.json`), so:
  1. Static only: the index itself plus precomputed per-day answer files (`/api/day/2027-06-06.json`, 365 small
     files). No server, but fixed shapes: the assistant filters the rows itself.
  2. A Vercel serverless function reading the index, with query parameters (`/api/find?date=…&shade=13:00-18:00`).
     Real queries; the sun-pattern and window logic would need a Python or JS copy, so keep one implementation
     (for example run the browser's JS in the function) rather than a third.
  3. An MCP server (remote, over HTTP) on top of 1 or 2, so Claude can call it as tools. Worth it if plain HTTP
     with a description file turns out awkward for assistants.
  Option 1 or 2 first; 3 is a thin layer over either.
- The index's signature is half-hours by week of the year; a "which day" answer for a given date uses that week.
  If finer timing matters for the API (start of shade to the quarter hour), note the error the index check measured.
- "Off-limits" depends on heat, which the model doesn't know (clear sky only). A first rule can be sun hours or energy
  in a window; [clouds-forecast](clouds-forecast.md) and [comfort-estimate](comfort-estimate.md) would let it use the
  day's forecast later. Keep the rule named and visible in the response so the assistant can explain it.
- Route rows need their own sun numbers (red-rock-index Done when), otherwise route answers are the wall's average.
- Unverified walls and routes: excluded by default, like the list, with a parameter to include them labelled.

## Work log
