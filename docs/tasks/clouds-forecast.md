---
title: Use the weather forecast for sun strength
status: todo
priority: 3
depends: []
area: sun-model
created: 2026-12-08
done:
waiting: 
---
# Use the weather forecast for sun strength

## Why
Sun strength is clear-sky only. On cloudy days it overstates; a forecast (Open-Meteo, free, no key) gives cloud cover or even forecast DNI/DHI for the next days.

## Done when
- [ ] For dates within the forecast window, the viewer offers forecast-based sun strength next to clear sky, clearly labelled.
- [ ] Network failure falls back to clear sky without errors.
- [ ] `web/how-it-works.html` describes the forecast source and its limits.

## Notes
Open-Meteo has hourly shortwave, direct normal and diffuse radiation forecasts. Privacy: no user data in the request beyond the canyon's lat/lon.

## Work log
