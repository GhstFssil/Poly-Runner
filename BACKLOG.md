# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Unsorted
- [ ] (Ricky, 2026-11-29) Draw tool could be used to draw the borders of terrain patches.
- [ ] (Ricky, 2026-11-29) When multiple stamps are selected, all of the types should be listed with their own inspector, and values should be able to be set for each field which then become that field’s value for each stamp of that type selected.
- [ ] (Ricky, 2026-11-29) The check for slopes that the character can't walk up should be done relative to the slope they're currently on, not as an absolute value.
- [ ] (Ricky, 2026-11-29) Paths should accept any slope value up to 360 degrees. 180 would be fully upside down.

## Rig Editor (characters/rig-editor.html, rig-editor-start.html)
- [ ] (Ricky, 2026-11-28) Body parts only have one stretch point. I wanted a point at each facet corner. **Decided (Ricky, 2026-11-28):** drag single corners to reshape freely.

## Path Editor (path-editor.html, then tools/mk_pe_embed.py)
- [ ] (Ricky, 2026-11-28) 3D view for the Path Editor. **Decided (Ricky, 2026-11-30):** 3D View replaces Live preview: a free camera (Molly out of it; the game is paused and builds the world round the camera), Space locks the cursor for mouse look (and again frees it for the editor), WASD flies, Q up, E down, a small crosshair, the selection highlighted and F to fly to it; layout left to right: 3D | Shortcuts | Inspector | 2D map. Stages 1 (view) and 2 (click to select) and the column handles done on `next`. Stage 3 (Ricky, 2026-11-30): G picks up the selection and G drops it; while carried, a see-through copy rides the crosshair line at a set distance every frame (no rebuilds until the drop: one undo step, editor snapping applies, a group keeps its spacing); Shift+wheel sets the distance; right-click snaps it straight down to the ground and the camera follows it down so it stays selected and in the crosshair; Esc cancels (back where it was); turning the camera doesn't turn it; a note shows when a ground-sitting stamp would be saved at a fixed height.

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (Ricky, 2026-11-29) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.
- [ ] (Ricky, 2026-11-30) Test suite clean-up: run every test, find the flaky and stale ones, and fix or remove each.

## Nightly sweep suggestions
Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweep itself, one line each, tagged with the night's branch; details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
