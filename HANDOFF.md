# Handoff
Last updated 2026-12-05 (Physics Engine phase 5 done, on `next` for v216, unpublished). Overwrite each time; keep under 40 lines. Change record: HISTORY.md (don't read unless asked).

## Goal
The Physics Engine (PHYSICS.md): every movement formula in `src/physics/`, character stats as its inputs, dials to play with.

## Done (2026-12-05)
- Phases 2 (v215), 3, 4a-4h on `next` (see PHYSICS.md). Phase 4 completed.
- 5a Test Track (`src/data/test-track.json`, `TEST_TRACK`; Dev Mode title screen, Test Track): straight, 10/20/30/45° ramps, mud, tailwind, Circle Pad, lake, Drop Tower with a wind lift; tips name each part; `track` lists section starts.
- 5b Physics Recorder (Dev Mode pause screen): per-frame log, live graph above the Readout, Export Recording (JSON). `updateCoords(sdt)` in loop.js.
- 5c `tests/tools/physics_curves.py` (shared code `tests/lib/curves.py`, template `tests/fixtures/physics_curves_report.html`): all five characters/modes, `--dial`, `--only`, `--quick`, `--compare`; writes curves.json and report.html to /tmp/polyrun-work/physics-curves/ (about 10 min).
- 5d `tests/core/physics_curves.py` (about 2 min): Molly and Comet (Hover) against their stats and the stored run `tests/fixtures/physics_curves.json`.
- 5e PHYSICS.md, GLOSSARY (Test Track, Physics Recorder, Physics Curves), ARCHITECTURE, CHANGELOG.
- Phase 5 completed.

## In progress
- v216 waits on Ricky's go-ahead to publish. Tests run after phase 5 (Ricky: new tests only): build, chk, mk_test, `core/physics_curves.py` ALL PASS; the full tool run: every stat formula matches within 2% / 2 frames for all five.
- Not run since phase 5: the rest of `core` (incl. physics_same; loop.js only passes sdt on), `ui` (Dev Mode markup), `sandbox`. Run `core`, `ui/physics_readout`, `characters` before publishing.

## Decisions
- (Ricky) Test Track playable in game; curves both in game (Recorder graph) and in the HTML report.
- (Claude) Measuring runs steer by holding the camera 1 rad left of her heading (A/D don't turn her); Power is topped up every frame so Hover and Pyrarmor stay on; jumps hold space for the take-off only (held at the apex, Hover would start Fly).
- (Claude) The Drop Tower is measured by placing her 1,000 units over the Circle Pad; the tower and its wind lift are for play (not checked by hand yet).

## Next steps
1. Ricky: play the Test Track (is the Drop Tower's wind lift usable?), try the Recorder; publish v216 when happy.
2. Ricky, findings from the report (no change made): path mud doesn't slow anyone holding W at top speed; Comet's Hover never passes 80 Zips downhill (hard cap) and coasts to 0 on every ramp; Hover coasting into the tailwind stops in it (19.8 then 0).
3. Phase 6 (PHYSICS-PHASE6-PLAN.md): use `physics_curves.py --compare` before/after.

## Gotchas
- One browser test at a time (about 2.3 GB each). `run_area.py all` takes about 80 min.
- Her heading follows the camera (yaw); tests turn her with `__yaw`, not A/D.
- Molly's shipped Friction is 2.4 Zips/s², not the 11.4 default: read live values (`__phys()`, `__physDials.rules`).
- `physLive()` settles the parts before reading. The Rig Editor's script reads the table through `window.__physDials`.
- `test-track.json` is generated compact; its `track` key must match the pieces if the path is edited.
