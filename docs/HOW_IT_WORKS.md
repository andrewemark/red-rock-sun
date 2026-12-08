# How it works

A short tour for engineers new to the project. For commands, the data format and full details, see the
[README](../README.md).

## The problem

Climbers want to know whether a wall will be in sun or shade when they get there. In a desert canyon like
Pine Creek in Red Rock, NV, that depends on the date, the time, which way the rock faces, and whether a nearby
cliff or a ridge kilometres away blocks the sun. This project answers "which parts of this wall are in direct sun
at this moment?" for any date and time, using only public elevation data.

## A few terms

- **DEM (digital elevation model):** a grid of ground heights, like an image where each pixel is an elevation.
- **Lidar:** laser pulses fired down from a plane. The project's main DEM is built from lidar, one height per
  square metre.
- **Azimuth:** a compass direction in degrees, clockwise from north (0 = north, 90 = east).
- **Aspect:** the azimuth a slope faces, i.e. the direction water would run off it.
- **Skyline (horizon):** for a spot on the wall, how high the terrain rises above it in each compass direction,
  as an angle above horizontal.
- **Cell / point:** one sample on the wall, about 2 m apart. A wall has from several hundred to about ten thousand.

## The core idea

A spot on the wall is lit when the sun is higher than that spot's skyline in the sun's direction, and the rock
faces the sun.

Everything else is precomputing the skylines and rock directions once, then doing that comparison quickly.

## The big picture

```
 USGS elevation data
        |
        v
 1. fetch_dem.py ........ download terrain around the canyon (1 m lidar nearby, coarser DEM out to ~21 km)
        |
        v
 2. pick wall cells ..... from walls.json: steep rock near each wall's anchor point
        |
        v
 3. skylines ............ for every wall point, the terrain's angle above it in 180 directions
        |
        v
 4. year maps ........... share of the wall lit for every 10 minutes of a typical year
        |
        v
 web/walls/<id>.json  (one data file per wall)
        |
        v
 5. browser viewer ...... computes the sun's position live and compares it with each point's skyline
```

Steps 1 to 4 are an offline Python pipeline. Step 5 is a static web page with no server logic.

1. **Fetch terrain.** [fetch_dem.py](../pipeline/fetch_dem.py) finds public USGS elevation tiles and downloads
   only the part it needs: a 1 m lidar grid around the canyon, and a coarser grid covering a much larger area so
   distant ridges can still cast shadows.
2. **Pick the wall.** Each wall in [walls.json](../pipeline/walls.json) is just a name and an anchor point (a
   latitude/longitude on or near the wall, mostly from OpenBeta), plus optional tuning. [build_walls.py](../pipeline/build_walls.py)
   keeps cells that are steep and face roughly the same way as the rock at the anchor. The search area is a circle
   around the anchor on the open side, extended back into the wall as a strip, so a tall face is kept all the way to
   the top of its steep rock without the wall spreading sideways. A height cap (450 m above the base by default)
   limits how far up it goes; Challenger Wall is capped at 180 m because its routes are about 170 m long.
3. **Compute skylines.** From every wall point, the pipeline walks outward across the terrain in 180 compass
   directions and records the highest angle it sees in each. This is the expensive step, and it only has to run
   once per wall.
4. **Precompute year maps.** Using known sun positions for a typical year, the pipeline records what share of the
   wall is lit in each 10-minute slot of each day. These feed the viewer's day curve and year calendar.
5. **View.** [index.html](../web/index.html) loads a wall's data file, computes where the sun is for the chosen
   date and time (a standard astronomical formula, in [sun.js](../web/sun.js)), and colours each point lit or
   shaded. It also shows a top-down shadow map of the area.

**Sun position.** The browser uses NOAA's solar calculator formulas: from the date and time it gets the sun's
angle north or south of the equator and how far it has turned past local noon, then converts those to altitude
and azimuth, with a small correction for atmospheric refraction. It converts Las Vegas local time, including
daylight saving, to UTC itself. The pipeline uses the pvlib library instead, and
[check_sun.py](../tests/check_sun.py) keeps the two within 0.05° of each other.

## Where things live

| File | What it does |
| --- | --- |
| [pipeline/walls.json](../pipeline/walls.json) | Region and per-wall config: anchor point, selection settings, optional routes |
| [pipeline/fetch_dem.py](../pipeline/fetch_dem.py) | Downloads and reprojects the elevation grids |
| [pipeline/build_walls.py](../pipeline/build_walls.py) | Wall selection, skylines, year maps; writes `web/walls/` |
| [pipeline/build_overview.py](../pipeline/build_overview.py) | Canyon map data for the viewer's landing page |
| [pipeline/overview_map.py](../pipeline/overview_map.py) | Review image of every extracted wall on a map |
| [web/index.html](../web/index.html) | The viewer, a single self-contained file |
| [web/sun.js](../web/sun.js) | Readable copy of the sun-position code that `index.html` inlines |
| [tests/check_sun.py](../tests/check_sun.py) | Checks the browser sun math against a reference library |

## Running it

Follow the [Quick start](../README.md#quick-start) in the README: fetch terrain, build walls, check, then serve
`web/` as static files.

## Main limitations

- **Lidar sees cliffs from above,** so vertical faces come out less steep than they are and summer sun reaches
  them too easily. The viewer has a steepness setting to bracket this.
- **One height per grid cell:** no overhangs or roofs, and no trees (the DEM is bare ground).
- **Wall outlines are automatic** and can overlap or include the wrong rock; each needs a visual check and
  sometimes tuning in `walls.json`.
- **Route positions** exist only for Dark Shadows Wall, placed by hand.

## Where to go next

- [README.md](../README.md): how it works in detail, data format, data sources, known limits, next steps.
- [CLAUDE.md](../CLAUDE.md): conventions (coordinate system, azimuths, face orientation, time zones), files that
  must stay in sync, common traps, and how to validate a change.
