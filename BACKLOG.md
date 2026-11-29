# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Rig Editor (characters/rig-editor.html, rig-editor-start.html)
- [ ] (Ricky, 2026-11-28) Hair volume only increases the size of the single layer, making it float above the character's head.
- [ ] (Ricky, 2026-11-28) I need more facial feature controls, like iris spacing and pupil dimensions, as well as more dimensions for the nose, and independent controls for each side of the mouth.
- [ ] (Ricky, 2026-11-28) Option to minimize the body part controls.
- [ ] (Ricky, 2026-11-28) Body parts only have one stretch point. I wanted a point at each facet corner. **Decided (Ricky, 2026-11-28):** drag single corners to reshape freely.

## Path Editor (path-editor.html, then tools/mk_pe_embed.py)
- [ ] (Ricky, 2026-11-28) 3D view for the Path Editor. **Decision** (reviewed by Claude 2026-11-29): staged plan, (1) view-only 3D pane: Live preview's split screen with a free orbit camera, chunks streamed round the camera (`updateChunks(px, pz)` already takes a centre), fog pushed out, selected stamp highlighted, follows the 2D selection; (2) click a stamp in 3D to select it; (3) maybe drag on the ground in 3D. Uses the game's own build, so heights are exact; in the game only (not standalone). Go ahead with stage 1?

## Nightly sweep suggestions
Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweep itself, one line each, tagged with the night's branch; details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
