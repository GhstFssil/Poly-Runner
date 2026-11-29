# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Rig Editor (characters/rig-editor.html, rig-editor-start.html)
- [ ] (Ricky, 2026-11-28) Hair volume only increases the size of the single layer, making it float above the character's head.
- [ ] (Ricky, 2026-11-28) I need more facial feature controls, like iris spacing and pupil dimensions, as well as more dimensions for the nose, and independent controls for each side of the mouth.
- [ ] (Ricky, 2026-11-28) Option to minimize the body part controls.
- [ ] (Ricky, 2026-11-28) Body parts only have one stretch point. I wanted a point at each facet corner. **Decided (Ricky, 2026-11-28):** drag single corners to reshape freely.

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
