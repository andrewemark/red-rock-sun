---
title: Test the inline sun code in index.html, not just sun.js
status: todo
priority: 1
depends: []
area: tests
created: 2026-12-08
done:
waiting: 
---
# Test the inline sun code in index.html, not just sun.js

## Why
`tests/check_sun.py` only loads `web/sun.js`; the minified copy inlined in `web/index.html` (`sunPos`, `clearSky`) is what users run, and it is only checked by a one-off node command in the 2026-12-08 log. A silent divergence would ship wrong numbers.

## Done when
- [ ] `tests/check_sun.py` also extracts `sunPos` and `clearSky` from `web/index.html` and compares them with `web/sun.js` over many random inputs (max difference printed, must be ~0).
- [ ] CLAUDE.md "Keep in sync" no longer points at the log's one-off command.

## Notes
The 2026-12-08 log has the node one-liner that does the clear-sky half of this.

## Work log
