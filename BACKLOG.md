# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Rig Editor (characters/rig-editor.html, rig-editor-start.html)
- [ ] (Ricky, 2026-11-28) Hair volume only increases the size of the single layer, making it float above the character's head.
- [ ] (Ricky, 2026-11-28) I need more facial feature controls, like iris spacing and pupil dimensions, as well as more dimensions for the nose, and independent controls for each side of the mouth.
- [ ] (Ricky, 2026-11-28) Option to minimize the body part controls.
- [ ] (Ricky, 2026-11-28) Body parts only have one stretch point. I wanted a point at each facet corner. **Decided (Ricky, 2026-11-28):** drag single corners to reshape freely.

## Menus (ui/menu-wiring.js, ui/screens.js, ui/page-body.html)
- [ ] (Ricky, 2026-11-28) Entering sandbox levels should prompt for which character to play, same as main levels.
- [ ] (Ricky, 2026-11-28) On the saved sandboxes menu, squish the edit and delete buttons far to the right so more of the level title is visible.

## Camera and spawn (core/input.js, core/spawn.js)
- [ ] (Ricky, 2026-11-28) Free Look should reset whenever the character spawns or the level is reset.
- [ ] (Ricky, 2026-11-28) Comet's spawn glow should be blue instead of red.

## Comet (characters/comet.js, core/loop.js)
- [ ] (Ricky, 2026-11-28) Bug: Comet starts rotating when flying very high or far (at least on Oceana Crags)
- [ ] (Ricky, 2026-11-28) Charging a star should lock Comet in place like Runner's Pose does. **Decided (Ricky, 2026-11-28):** speed locked at 0, she can still turn to aim.
- [ ] (Ricky, 2026-11-28) Remove runner's pose for Comet.

## Wind (sandbox/sandbox.js)
- [ ] (Ricky, 2026-11-28) Wind should be visible from farther away. At least 100 units outside the area.
- [ ] (Ricky, 2026-11-28) Downward wind isn't visible.
- [ ] (Ricky, 2026-11-28) Option for wind to follow the height of the ground. Note: the box already rises with the ground (one ground height per 1-unit piece); only the Up/Down tilt is measured from flat. **Decided (Ricky, 2026-11-28):** add a Tilt With the Ground option; do it after wind is visible so it can be judged.
- [ ] (Ricky, 2026-11-28) Bug: I'm not seeing the effect of wind at all in a sandbox saved before the update. Found: its winds hold Up/Down -135°; the game clamps to -90 (straight down: no sideways push, nothing to push into the ground, streaks die at once), the Path Editor loads it unclamped. Same cause as "Downward wind isn't visible". **Decided (Ricky, 2026-11-28):** past ±90 tilts on over: -135 = -45 blowing the opposite way. Range becomes -180 to 180 in both the game and the Path Editor.

## Dash Line (ui/dash-line.js)
- [ ] (Ricky, 2026-11-28) The dots on the ground when charging Dodecadash aren't very visible on non-flat surfaces. They should follow both the curve of a wall and the rotation of a slope/bank.

## Path Editor (path-editor.html, then tools/mk_pe_embed.py)
- [ ] (Ricky, 2026-11-28) All objects should have exactly the same options before placing the stamp as they do when the stamp is selected. No exceptions. Nothing left out.
- [ ] (Ricky, 2026-11-28) Review how difficult it would be to have a 3D view for the path editor, with game-faithful object heights?
- [ ] (Ricky, 2026-11-28) Shortcut for Select/Move on the path editor, and a sidebar with all of the shortcuts listed.
- [ ] (Ricky, 2026-11-28) Ability to draw things other than paths (seg chains, ledges, wind etc.) **Decided (Ricky, 2026-11-28):** every strip with a length and bend; Draw already covers Seg Chain, Ledge, Gap, Mud, so this adds Platform and Wind.
- [ ] (Ricky, 2026-11-28) Cursor coordinate readout in the path editor should show the Y value of the ground where the cursor is.

## Nightly sweep suggestions
Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweep itself, one line each, tagged with the night's branch; details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
