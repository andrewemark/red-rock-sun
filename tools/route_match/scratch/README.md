# Scratch scripts from the first photo registration (2026-12-08)

Kept so the work can be repeated; not finished tools. Both load `tools/route_match/pick.py`'s functions by reading
its source, are hard-wired to photo `ginger-buttress-007`, and write to `data/photos/scratch/` (gitignored, because
their pictures contain the photo). Run from the repo root with `.venv/bin/python`.

- `cast.py`: draws the solved camera's lidar edges and the clicked pairs on the photo (`user_overlay.jpg`), picks
  the photo's red route line by colour, casts each line pixel into the lidar (`cast_pts.npy`: photo px, py, x, y,
  elevation, distance) and prints how far the hand-set starts are from the cast line. The split into Ginger Cracks
  and Blade Runner above belay 5 (photo row 590, column 745) and the save to
  `pipeline/photos/ginger-buttress-007-lines.json` were done by hand afterwards; see the photo-registration task log.
- `posgrid.py`: moves the camera on a grid around the saved solve and re-fits direction, zoom and image centre at
  each spot, to see how well the position is pinned and whether the page's solver stopped short.

To do properly: fold both into `pick.py` (trace a line on the page, hold pairs out as check points).
- `ib_fab_prep.py`, `lce_search.py`, `lce_corner.py`, `lce_pair.py`, `lce_pairs_fit.py`, `lce_final.py`, `lce_view.py` (2026-12-16,
  docs/tasks/icebox-canyon.md): repainting a pale sky blue so the skyline tools read it, and tracing a see-through red line row by row
  (Frigid Air Buttress); La Cierta Edad's camera: searches on skyline, printed pitch lengths and a corner (they found the part of the wall,
  not the camera), fits to the owner's pairs with each left out, and `lce_final.py`, which placed it (pairs not held out plus the skyline
  counted up to 200 px).
