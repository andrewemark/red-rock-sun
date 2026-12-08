---
title: Use the site offline at the crag
status: todo
priority: 3
depends: []
area: deploy
created: 2026-12-08
done:
waiting: 
---
# Use the site offline at the crag

## Why
Phones lose signal in Pine Creek. A service worker that caches the viewer and chosen walls would let climbers check sun and shade at the base.

## Done when
- [ ] Viewer and the walls a visitor opened keep working in airplane mode after one online visit.
- [ ] Cache updates when a new version is deployed (no stale wall data after a rebuild).

## Notes
README next step 1. Wall data is 0.1–1.4 MB gzipped per wall; caching all 8 is fine.

## Work log
