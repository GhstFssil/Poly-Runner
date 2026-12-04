# Handoff

## Goal
Next: the Physics Engine (BACKLOG Movement; PHYSICS.md has the decisions, phases and inventory). v213 published 2026-12-03 (Path Editor tools, Leg Twist, Water Skim, Water Slowdown, Relative Slope Check). Test-suite audit done before the engine: report in the Project doc `claude/test-audit-2026-12-03.md`.

## Done (published in v213)
- Type sections: several stamps selected -> one inspector per kind (`renderGroup` -> `groupSection` / `groupChange`), every box a single stamp has (Ricky: no nudges or special cases); (mixed) where they differ (`MIXED` in dropdowns); buttons stay out. `renderInsp`'s body is `inspHTML(o, ghost)`; one field on one stamp is `applyOk`. Test `fu/pegrp1.py`.
- Drawn terrain patches: Draw + Terrain Patch -> `drawPatch`; `shape: 'drawn'`, `points` centred in the patch's frame. Game: `patchRec` gives every patch `pd` (signed distance); `level3H` and props.js's toxic-tree check use it. Test `fu/patch2.py`.
- Leg Twist: `tL` / `tR` in `KD` and `CQ_KEYS` (Jump, Slide, Faceplant, Runner's Pose, Drift adds, Comet's and Brass's poses), `__cometQ` / `toPose` / `poseDrift` turn the hip by qy after its swing (L +, R -: + toes out); mirrors swap them. Loops (`idle.`, `step.`, `runS/M/F.`) via `legTw`. Test `fu/legtw1.py` (measures the turn round the thigh's axis: exactly the stat).
- Water Skim: `skimOn` (comet.js, each step: Hover and speed >= `HOV_SKIM` 25 Zips) makes `groundH` take `sbWaterTop` (sea `SB.waterY` or a lake's `wy`) when it is above the ground and she is not under it; `groundGrad` gives it flat. Test `fu/skim1.py`.
- Water Slowdown (Ricky: in proportion to depth, per character): `stat.water` (0-100, default 0) -> `WATER_SLOW`; loop.js, top of the frame: `wSlow` = WATER_SLOW x `wDepth` (depth = (surface - her feet) / PLAYER_H, 0 in a cave) takes that share off top speed (`wTop`), acceleration, gravity (falling, and `slA`, the slope's pull) and adds it to friction (Ricky: one stat for all). Test `fu/wslow1.py` (rates over sim time: test hooks `__cfgSet`, `__wTop`, `__simT` in mk_test.py).
- Relative Slope Check (Ricky: landing = level, slow = level): `STEEP_REL_MIN` 10 Zips; `tooSteep(x, z, rx, rz)` judges against a reference slope by the angle between normals; loop.js passes `sgx`/`sgz` when running that fast; the per-step wall check (`climbRise`) allows CLIMB_SLOPE's angle above her slope along her heading, no cap (Ricky), only onto a steep surface at least 1 unit wide along it (`slopeWide`, Ricky's micro-slope rule; checked around the step's midpoint since ledge faces are true jumps). Never stricter than from level. Brass's climb and molly-moves.js keep the absolute check. Test `fu/slope2.py`.
- Physics Engine phase 1: PHYSICS.md, the inventory of every physics stat, constant and rule, with overlaps found.

## In progress
- Nothing.

## Decisions
- (Ricky) Physics Engine: formulas in `src/physics/`, character stats are only its inputs. Gravity Ramp: uncapped growth, resets when gravity's own velocity is 0. Terminal Velocity: one stat capping gravity's velocity in every case; Max Fall Speed to be scrapped (migrate `stat.fall`). Faceplant paused until the engine lands. 360° loops come after, on the same engine.
- (Claude, unreviewed) Relative Slope Check only ever allows more than before (downhill into an uphill is not stricter).
- (Claude, unreviewed) A drawn patch is picked by its bounding box on the map. Leg Twist range -90..90 on the sliders, held to -180..180 when typed.

## Next steps
- Ricky to decide on the test audit: regroup/rename tests, the proposed Testing rules, and the `fu/comet3.py` regression.
- Physics Engine phase 2: propose a short plan to Ricky (module layout, the velocity parts, how loop.js calls it), then move today's rules in with no change in feel; the current movement tests are the check. Then phases 3-5 (dials, new behaviour off by default, test track).
- Then the faceplant, then paths to 360° (stage a plan first).

## Gotchas
- Molly's clips are baked into her saved model by the Rig Editor (`clipFrom`); pose changes reach the game only when she is saved. Comet's and Brass's overlays use `__cometQ` live.
- Test audit (v213, serial): `fu/comet3.py` charging-on-45° fails 3/3 on v213, passed on v212 (1 run): likely a Water Slowdown / Relative Slope Check regression. Broken on v212 too: `fu/climb1.py`, `penext.py`, `rv5.py`. Flaky: `fu/cam1.py`, `fu/wind1.py`, `fu/wind2.py`, `fu/deckstamp.py`, `fu/gazerlos.py`, `fu/flyapex1.py`, `fu/hovtier1.py`. Missing input files: `fu/ends3`, `ends4`, `fu1c`, `steep2`, `steep5`, `lay1`.
- One browser test at a time: each peaks at about 2.3 GB, and two get OOM-killed ("Target crashed"). Tests print FAIL but exit 0.
- `fu/rebake.py` rewrites the tracked `fu/new_glb.b64` and `fu/new_settings.json`: `git checkout` them afterwards.
