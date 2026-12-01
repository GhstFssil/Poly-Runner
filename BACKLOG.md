# Backlog
Open work only, in focused groups. Ricky decides priority and version numbers (see CLAUDE.md). Either of us adds items. Delete an item when it's done (HISTORY.md records the change; add a CHANGELOG entry too if players see it). Items marked **Decision** need Ricky's answer first.
Format for new entries: `- [ ] (who, YYYY-MM-DD) short description; where/how to reproduce`. The sweeps tag theirs `(nightly/<name>)`. Older entries below have no who or date.

## Unsorted
- [ ] (Ricky, 2026-11-29) Draw tool could be used to draw the borders of terrain patches.
- [ ] (Ricky, 2026-11-29) When multiple stamps are selected, all of the types should be listed with their own inspector, and values should be able to be set for each field which then become that field’s value for each stamp of that type selected.
- [ ] (Ricky, 2026-11-29) The check for slopes that the character can't walk up should be done relative to the slope they're currently on, not as an absolute value.
- [ ] (Ricky, 2026-11-29) Paths should accept any slope value up to 360 degrees. 180 would be fully upside down.

## Rig Editor (characters/rig-editor.html, rig-editor-start.html)
- [ ] (Ricky, 2026-11-28/30) Point editing in the Rig Editor (replaces "one stretch point per part"). **Decided (Ricky, 2026-11-30)**, six stages on `next`:
  1. Rings per Side of the Max removed (fixed at 2); Stretch's Length dots removed; Hair its own part (rides the Head bone, keeps its weld; `hair.*` names unchanged); a See-through switch per part (translucent, its points hidden, clicks pass through; editor-only).
  2. Points tool (replaces Stretch): a dot on every corner of every part, hair cap and hair locks included. Lasting IDs (part, side, ring named by the feature that makes it, place round the ring; cap row/column; lock ID, step, corner). Saved as surface coordinates (along, round, out) on the part's own surface, so they follow the stats; only edited points are saved, per character and side. Left click selects (panel: ID, numbers, Reset), left-drag slides along the surface, wheel in/out (Shift finer). Corner edits apply before the welds; you see and drag them on the welded skin.
  3. Right-click on an edge adds a point there (the two facets split); right-click on a facet adds a point with edges to its corners. Ctrl+Right-click deletes any point and its edges, the hole filled flat. No guardrails.
  4. No automatic mirroring; Ctrl+R: right side mirrors the left, Ctrl+L: left mirrors the right (paired parts, halves of middle parts, hair locks, welds). Desktop app Reload moves to F5.
  5. (Done 2026-12-01, on `next`: each lock also has its own Thickness and a Keep Out of Mirroring switch; Ctrl+R / Ctrl+L mirror whole locks.) Hair: Lock Count, Part Position, Front/Sides/Back lengths and partners removed; Thickness in cm. Add Lock button places a lock by clicking on the hair cap (like a Path Editor stamp); each lock has a lasting ID, its own Length (cm), Extra Curl, Angle and corner edits; a root dot drags it across the cap, wheel lifts/sinks it, Ctrl+Right-click deletes it. Old saves converted once with no change in look; rebake the three models. Also: Ctrl+Z / Ctrl+Y undo, and a Controls column on the left listing every control and shortcut (like the Path Editor's).
  6. Welds: Body Cut Back, Limb Cut Back, Cut Tilt, Bridge Bulge, Bridge Rows (defaults change nothing); cut-edge and bridge points (IDs by weld, row, angle round the joint) with the same tools.

## Path Editor (path-editor.html, then tools/mk_pe_embed.py)

## Backburner
Parked by Ricky. Not part of backlog reviews: skip this section and never bring these up unless Ricky does first.
- [ ] (Ricky, 2026-11-29) Pathfinder (Dev Mode): plays a level at its true fastest (or within a few seconds) to set rank times and find unintended shortcuts. Backburner; plan in PATHFINDER-PLAN.md.
- [ ] (Ricky, 2026-11-30) Test suite clean-up: run every test, find the flaky and stale ones, and fix or remove each.

## Nightly sweep suggestions
Questions and suggestions the sweep may not act on (possible bugs that might be intended, features, physics, tuning, looks, design) are appended below by the sweep itself, one line each, tagged with the night's branch; details are in that night's report in `sweep-reports/`. Ricky promotes or deletes them.
