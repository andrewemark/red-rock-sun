# Idea: is it comfortable to climb this route?

Status: banked for later, not started (2026-12-07). A crude estimate is the goal, not a precise one.

## Why it fits
The site already knows, for any route and moment, whether the rock is in direct sun, the sun's angle on the rock,
and the skyline in every direction around each point. Comfort on a desert wall is driven mostly by radiation and
wind, with air temperature setting the baseline; what's missing is a weather forecast and a simple heat balance.

## Crude model (first pass)
For a climber on a route at a given hour:

1. **Weather:** air temperature, humidity, wind speed and direction, cloud cover; hourly forecast for the canyon
   (Open-Meteo is free and needs no key) or recent history for back-testing.
2. **Radiation on the climber and the rock** (README "Next steps" item 5 already sketches this):
   - direct: DNI × cos(incidence) when the route's points are lit (we have both pieces);
   - diffuse: DHI × sky-view factor, from the stored skylines;
   - reflected and long-wave: sunlit rock in view heats up and radiates back; start with albedo ~0.3 for reflection
     and a rough rock-surface temperature (air temperature plus a sun-dependent offset, lagging by an hour or two).
   - DNI/DHI from the forecast's cloud cover, or pvlib clear-sky scaled by cloud.
3. **Wind at the wall:** forecast wind reduced when the wall faces away from it or the skyline shelters it in that
   direction (we have the skyline per direction), increased on exposed aretes; a single shelter factor is enough at first.
4. **Comfort:** combine into a mean radiant temperature and an operative or "feels like" temperature (UTCI or a
   simpler operative-temperature formula), then map to bands such as *too cold / cool / good / warm / too hot*,
   and flag rock likely too hot to hold (sunlit dark varnish in summer).

## Output ideas
- A comfort band per route for the chosen time, next to the existing sun numbers.
- A "best window today" for each wall on the canyon map.
- Over the year calendar: comfort instead of sun share.

## Open questions
- Calibration: climbers' own reports ("baking at 2 pm in October on Brass Wall") would be the cheapest check.
- Sandstone wet-rock rules matter more than comfort after rain (don't climb wet Red Rock sandstone); the forecast
  could flag recent rain too.
- Activity level and clothing change comfort a lot; pick one reasonable climber and say so.
