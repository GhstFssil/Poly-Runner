# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Unsorted
New items go here until they are sorted into a group below.

## Planned
Sorted 2026-12-02. Groups are in the suggested order, top to bottom; Ricky sets the real priority. **Q:** marks a question for Ricky before that item starts.

### 1. Path Editor tools
- [ ] (Ricky, 2026-11-29) When multiple stamps are selected, all of the types should be listed with their own inspector, and values should be able to be set for each field which then become that field's value for each stamp of that type selected. (In progress on `next`, 2026-12-02.)
- [ ] (Ricky, 2026-11-29) Draw tool could be used to draw the borders of terrain patches. Patches are only Ellipse / Rectangle now: add a drawn outline shape, which the game follows (soft edge kept). (In progress on `next`, 2026-12-02.)

### 2. Rig Editor
- [ ] Ability to change leg rotation in all character animations. **Q:** twist round the leg's own length (toes in / out), or something else?

### 3. Comet
- [ ] Comet hovers over the surface of water when moving at 25 zips or more. **Q:** only in Hover, or any time she's that fast?

### 4. Movement
- [ ] A collision on the lower half of the body that would normally cause damage causes a faceplant instead. The character continues moving over the surface that caused the collision. Only applies to objects connected to a surface that could be faceplanted across. **Q:** which stamps count (Segs, ledge lips, mobs, ...)?
- [ ] (Ricky, 2026-11-29) The check for slopes that the character can't walk up should be done relative to the slope they're currently on, not as an absolute value. (Today: `tooSteep` by the ground's absolute steepness. Needed before the next item.)
- [ ] (Ricky, 2026-11-29) Paths should accept any slope value up to 360 degrees. 180 would be fully upside down. (Large, in stages: Slope Angle is capped at ±85° and Bank at ±90°, and the ground is a height map; wall paths' tilted-plane handling would grow into a stick-to-the-path system.) **Q:** Slope Angle (loop-de-loop), Bank (corkscrew), or both? Does she fall off below some speed?

### 5. Game flow
- [ ] Level start animations: When a level begins, the camera starts low, facing the character, and sweeps around to its normal spot. As the camera sweeps, a "3", "2", "1", "Go!" splashes in the center of the screen. Two animations in the rig editor to start. One is like a boxer jumping back and forth, and the other is runner's pose; for the runner's pose one, the character starts running at 50 zips on "Go!". **Q:** which plays: per character, per level, or the player's pick?
- [ ] Level progression, levels locked to one character; best rank, high score, and bonus goal tracking. (of course, dev mode can circumvent the locks) (Largest item, mostly decisions first.) **Q:** what sets a rank, what a score counts, what a bonus goal is.

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (Ricky, 2026-11-29) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.
- [ ] (Ricky, 2026-11-30) Test suite clean-up: run every test, find the flaky and stale ones, and fix or remove each.

## Nightly sweep suggestions
Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweep itself, one line each, tagged with the night's branch; details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
