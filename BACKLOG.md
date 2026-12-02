# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Unsorted
- [ ] (Ricky, 2026-11-29) Draw tool could be used to draw the borders of terrain patches.
- [ ] (Ricky, 2026-11-29) When multiple stamps are selected, all of the types should be listed with their own inspector, and values should be able to be set for each field which then become that field’s value for each stamp of that type selected.
- [ ] (Ricky, 2026-11-29) The check for slopes that the character can't walk up should be done relative to the slope they're currently on, not as an absolute value.
- [ ] (Ricky, 2026-11-29) Paths should accept any slope value up to 360 degrees. 180 would be fully upside down.
- [ ] Comet hovers over the surface of water when moving at 25 zips or more.
- [ ] A collision on the lower half of the body that would normally cause damage causes a faceplant instead. The character continues moving over the surface that caused the collision. Only applies to objects connected to a surface that could be faceplanted across.
- [ ] Level start animations: When a level begins, the camera starts low, facing the character, and sweeps around to its normal spot. As the camera sweeps, a "3", "2", "1", "Go!" splashes in the center of the screen. Two animations in the rig editor to start. One is like a boxer jumping back and forth, and the other is runner's pose; for the runner's pose one, the character starts running at 50 zips on "Go!".
- [ ] Level progression, levels locked to one character; best rank, high score, and bonus goal tracking. (of course, dev mode can circumvent the locks)
- [ ] Ability to change leg rotation in all character animations.

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (Ricky, 2026-11-29) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.
- [ ] (Ricky, 2026-11-30) Test suite clean-up: run every test, find the flaky and stale ones, and fix or remove each.

## Nightly sweep suggestions
Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweep itself, one line each, tagged with the night's branch; details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
