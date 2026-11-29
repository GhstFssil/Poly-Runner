# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Unsorted
- [ ] (Ricky, 2026-11-29) Draw tool could be used to draw the borders of terrain patches.
- [ ] (Ricky, 2026-11-29) Bug, path editor: Clicking well outside the borders of certain stamps sometimes selects them. This is especially bad with the width edges of wind.
- [ ] (Ricky, 2026-11-29) Just for style, trees that are touching toxic terrain should have black trunks and darkish-lavender-colored leaves.
- [ ] (Ricky, 2026-11-29) Ability to change the duration a tip lingers for.
- [ ] (Ricky, 2026-11-29) Invulnerable should also protect from fall damage, collision damage, toxic damage, etc. It should make the character completely unable to be hurt. And also unable to drown.
- [ ] (Ricky, 2026-11-29) Comet should jump before flying when in hover. When she jumps, Fly should wait to activate till she’s at the peak of the jump.
- [ ] (Ricky, 2026-11-29) When multiple stamps are selected, all of the types should be listed with their own inspector, and values should be able to be set for each field which then become that field’s value for each stamp of that type selected.
- [ ] (Ricky, 2026-11-29) Spawners should have the option to spawn any mob, not just minions.

## Rig Editor (characters/rig-editor.html, rig-editor-start.html)
- [ ] (Ricky, 2026-11-28) Hair volume only increases the size of the single layer, making it float above the character's head.
- [ ] (Ricky, 2026-11-28) I need more facial feature controls, like iris spacing and pupil dimensions, as well as more dimensions for the nose, and independent controls for each side of the mouth.
- [ ] (Ricky, 2026-11-28) Option to minimize the body part controls.
- [ ] (Ricky, 2026-11-28) Body parts only have one stretch point. I wanted a point at each facet corner. **Decided (Ricky, 2026-11-28):** drag single corners to reshape freely.

## Path Editor (path-editor.html, then tools/mk_pe_embed.py)
- [ ] (Ricky, 2026-11-28) 3D view for the Path Editor. **Decision** (reviewed by Claude 2026-11-29): staged plan, (1) view-only 3D pane: Live preview's split screen with a free orbit camera, chunks streamed round the camera (`updateChunks(px, pz)` already takes a centre), fog pushed out, selected stamp highlighted, follows the 2D selection; (2) click a stamp in 3D to select it; (3) maybe drag on the ground in 3D. Uses the game's own build, so heights are exact; in the game only (not standalone). Go ahead with stage 1?

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (Ricky, 2026-11-29) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.

## Nightly sweep suggestions
Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweep itself, one line each, tagged with the night's branch; details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
