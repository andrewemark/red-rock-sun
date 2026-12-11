---
title: A Today button that resets the date
status: done        # todo | parked | done
priority: 2         # 1 = first; the board orders Ready tasks by this, then by created
depends: []   # task slugs that must be done first
area: viewer
kind: build         # build | explore (questions answered and findings written; ships no site changes)
initiative:        # optional: the docs/tasks/initiatives/<slug>.md this task belongs to
created: 2026-12-11
done: 2026-12-11
waiting:            # for parked tasks: what the user needs to decide or do
user: check         # check (runs alone, ends with a staged check) | hands-on (needs the user throughout)
checked: 2026-12-11 # date the user approved the finished work
---
# A Today button that resets the date

## Why
Owner, 2026-12-11: "we should have a Today button or similar to reset date. That resets the site date to today."
After looking at another date (a link with `date=`, the year calendar, the date box) there was no quick way back to
today: on a phone the native date picker takes several taps.

## Done when
- [x] A "Today" button sits right of the Date box on the front page, a canyon map and a wall page; pressing it sets the
      date to today in Las Vegas time and everything (picture, numbers, chart, `date=` in the address) follows, as if
      that date had been picked in the box. The time of day stays.
- [x] When the date already is today the button is greyed out (disabled), not hidden, so nothing moves.
- [x] Fits at 375 px on the same row as the Date box, no sideways scrolling.
- [x] No console errors. (No calculation changed: how-it-works and README untouched.)

## Notes
Disabled rather than hidden: hiding would move the row and break the layout-stability rule in index.html's CSS; a greyed
button also tells you that you are already on today. The state is recomputed in every `update()`, so it is right after
the date box, the year calendar, a link or back/forward changes the date, and after midnight.

## How to check
About 1 minute.

1. Open http://localhost:8041/pine-creek/dark-shadows?date=2026-06-21&time=11:30 (`python3 scripts/serve.py 8041`):
   a "Today" button sits right of the Date box; Dark Shadows is 92 % in sun.
2. Press Today: the date box shows today, the address says today's `date=` with `time=11:30` kept, the wall turns to
   winter shade (1 % on Dec 11) and the button greys out.
3. Open http://localhost:8041/juniper?date=2026-03-01&time=10:00 and http://localhost:8041/?date=2026-06-21&time=10:00
   and press Today on each: the map's list and the front page's hours change to today's.

Evidence (built-in browser at 375 px, 2026-12-11):
- ![wall page, Jun 21, button live](checks/today-button/before-jun21.jpg)
- ![after pressing Today, button greyed](checks/today-button/after-today.jpg)
- Wall: 92 % → 1 % in sun, address `date=2026-06-21` → `date=2026-12-11`, time 11:30 kept. Map: Ginger Buttress East
  88 % / 4.6 h → 45 % / 2.8 h. Front page: Dark Shadows 10.1 h → 0.1 h, heading "Sun on Jun 21" → "Dec 11".
- Page width 375 = scrollWidth 375 on the map page; button on the same row as the date box. No console errors.

Not checked: desktop Safari and a real phone; the day rolling over at midnight with the page left open (the code
recomputes the button's state on each redraw, but this was not watched happen).

## Work log

### 2026-12-11
- Plan: a button beside the Date input, using `nowPacific()` (the page's own Las Vegas "now", same as the default date),
  then `setDateInput()` and `update()`, exactly like the date box's change handler. Keep `st.min`.
- Done in web/index.html: markup `<span class="dpair"><label>Date …</label><button id="today" class="today">` in `.ctl`;
  CSS `.dpair`, `.today`, `.today:disabled` (outlined like the date box, 44 px tall); JS `todayBtn()` (sets `disabled`
  when `st` already is today) called at the top of `update()`, and a click handler on `#today`.
- Checked in the built-in browser at 375 px on `/pine-creek/dark-shadows?date=2026-06-21&time=11:30`, `/juniper?date=2026-03-01&time=10:00`
  and `/?date=2026-06-21&time=10:00`: numbers above under How to check. README does not describe the controls; nothing to change.

**Review notes**: one button, ~10 lines in web/index.html. Look at the greyed state (disabled, not hidden) and whether
the label reads well. Not checked: Safari, a real phone, midnight rollover.

**What this changes**
- Answered: nothing measured; a small control the owner asked for.
- Makes unnecessary: nothing.
- Makes worth doing next: nothing.
- Owner, after trying it: "its pretty good; is there better ux to imply the button goes back to today". Changed to show
  state as the page's switches do: filled (`aria-pressed=true`, no arrow) when the date is today, an outline with a
  return arrow ("↩ Today") when it is not. No longer disabled or greyed; a press on today changes nothing. Same width in
  both states (89.6 px, `min-width:5.6em`), so the row does not move. Checked in the browser: wall page before and after
  a press (date to 2026-12-11, time kept, address updated); at 375 px on a wall page and the front page the button is
  on the date box's row and the page does not scroll sideways; no console errors. The screenshots under
  `checks/today-button/` show the earlier greyed look. Not checked: a canyon map with the new look, a real phone, how
  the arrow draws in Safari (it carries the text-style selector so it should not become an emoji).
- Owner, after the restyle: "Merge and deploy".
- Owner, after it went live: "i almost want that today back button the only show on the date picker widget when we are
  off today. i.e. when on today, show nothing. the button is just huge". Now a small chip beside the date box (68 x 32
  px, was 90 x 44; 13 px muted text, "↩ Today"), shown only when the date is not today. On today it is invisible but
  keeps its place (`visibility:hidden`), so the row does not move: the controls block measured 154.8 px before and after
  a press. Checked in the browser: wall page before and after a press; at 375 px on a canyon map it sits on the date
  box's row with no sideways scrolling; no console errors. Not checked: Safari, a real phone.
- Owner: "why not use white on the text". Text now the page's main text colour (`--vink`), not muted; the hover rule dropped.
- Owner: "the calendar icon is too dark btw". The date box is a dark field on every theme, but its icon followed the system's light or dark setting: `color-scheme:dark` on the date input, so the icon is light.
- Owner, after the chip and the icon: "Merge and deploy".
