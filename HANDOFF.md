# Handoff

## Goal
Rig Editor point editing (Ricky 2026-11-30): six stages, full plan in BACKLOG.md (Rig Editor). Work on `next`; ask before publishing; Ricky picks the version split.

## Done (on next, unpublished: v212)
- Stage 1: `RINGS` = 2 replaces the `rings` stat (HOLDS row gone; `tListOld` still reads an old save's value). Stretch tool and its dots removed (Draw stays). Hair is its own part (`SEGS` entry `of:'Head'`: built in `headFeatures` from `Pt.hair0`, split off in `soupOf` into `soups.Hair`, weighted and shaded as the Head; `HAIRLOCKS[].t0/t1` count in the Hair's own triangles; `EXTRA.Hair`; its panel hides the shape boxes). See-through: `#seeThru` button, `seeThru` in localStorage `rigSee`, `seeMat` via geometry groups (`seeApply`), skipped by `pickSeg`; export swaps back to `mat` with no groups. Test `fu/points1.py` (+ `points1_base.json`, order-free fingerprints of all three models: unchanged). Updated hair1, ringlet1, hairvol1, rigtool1, mk_test hooks (`seeThru`, `groups`, `pickRay`; `pickLock` selects Hair).
- Stage 2: Points tool (button before Draw; `ptFrame`/`ptAt`/`ptDrag`/`ptInit`, `#ptBox`). IDs on vertices as `pid` (ring names from `tList(..).names`; extras via `ptTag`), carried through `soupOf`, clips and `weldMirror`'s snap; `PTV[seg][ID]` = mesh vertex. Edits `P.pts` (`DEF.pts={}`, `ptsClean` in `takeSettings`): ring corners in `buildSeg`, everything else `ptCyl`. Old eye/mouth patches and `face.on` removed (drawn face only). Test `fu/points2.py`; points1 unchanged.
- Path Editor fix (also v212): the 3D View places the layout's own mobs (`v3Build` calls `resetMobs`); minions left from the last Sandbox run no longer float under Oceana's sea. Test `fu/v3mobs1.py`.
- Stage 3: right-click adds (edge within min(8 px, a thin facet's half middle distance) else facet), Ctrl+Right-click on a dot deletes; `P.ptOps` (`DEF.ptOps=[]`, `ptOpsClean`) run by `ptOpsRun` in `soupOf` after `quadSplit` (centre-plane quad centres got IDs `mid@`), before welds; `hairLockRanges` re-finds lock ranges; `PIDV` = point ID per mesh vertex for picking. Test `fu/points3.py`.
- Stage 4: Ctrl+R / Ctrl+L on the selected part (`ptMirror`): `ptHome` rebuilds once with no edits to read `PTPOS` (every point's pre-weld place, cut ones too), matches mirrored places within `PT_MIR`, copies pts (along/round signs from `ptDirs`) and ptOps (sides: by key for pairs, by x / parents for middle parts), replacing the target side's. Desktop Reload on F5 (desktop version not bumped: Ricky's call). Test `fu/points4.py`.
- Stage 5, step 1 (hair rework): locks one by one in `P.locks` ({id lock<n>, a, b (root degrees), up, len, thick (cm), curl, ang, flip, solo, mi}); old ring converted in `upgrade` by `hairConvert` (`HAIR_OLD` = old defaults); Lock Count / Thickness / Part / three lengths / `hair.L<k>` gone. Right-side locks built as mirror images (flip swaps). Add Lock (`ui.adding`, `capHit`), root dots with Points on (drag, wheel = Lift, Ctrl+Right-click deletes), lock rows via `addRows` opts `obj`/`hold`/`pre`. `lockMirror` runs first in `ptMirror` on Hair; solo locks and their points ('X' side) untouched, no copy beside a solo copy. All three models unchanged (points1). Tests: hair1 (rewritten), rigtool1, mirror1, points1 updated.
- Step 2: shipped settings JSON rewritten with `locks` (old hair keys dropped); three models rebaked (same geometry, new triangle order).
- Step 3: undo / redo. `save()` pushes `histNow()` onto `HIST[CHAR]` (joins within `UNDO_JOIN` 600 ms); `histStep` replaces P, writes storage, `syncAll`. `loadChar` adds a step if the runner already has history (pasted settings). Test `fu/undo1.py`.
- Step 4: Controls column `#keys` in rig-editor-panel.html (grid 200px | stage | 392px; hidden under 820px; `.kRig` hidden on Mobs). Test `fu/keys1.py`; hair1 window widened to 1300.

## In progress
- Nothing. Stage 5 done; next is stage 6.

## Decisions (Ricky, 2026-11-30)
- Rings per Side of the Max frozen at 2 (all three runners already use 2).
- Points keep lasting IDs and surface coordinates; corner edits apply before the welds, shown on the welded skin.
- Deleting is free for every point (no guardrails); holes fill flat.
- No automatic left/right mirroring; Ctrl+R / Ctrl+L copy; desktop Reload moves to F5.
- Hair locks are placed one by one (Add Lock); count, part and the three lengths go; old hair converted with no change in look.
- Undo and the Controls column come in stage 5.
- (2026-12-01) Each lock has its own Thickness; Ctrl+R / Ctrl+L mirror whole locks; Keep Out of Mirroring per lock (not changed, no counterpart made).

## Next steps
- Stage 6 (welds: cut-edge and bridge points); stage 5 is done, unpublished in v212 (weld points must join the mirror copies).

## Gotchas
- Added/deleted points work on facets after `quadSplit`, in figure space (`ptFig` undoes `pr.M`, not `displace`). Ops whose points are gone do nothing.
- `buildSeg` has its own local `rad` (a function): use `Math.PI/180` there.
- Welds cut many corners near joints (thigh tops): those IDs have no dot. A weld's bridge holds the body's cut-edge points; `PTV` keeps them under the body only.
- Fill rings come and go by the ring spacing rule as stats change; their edits wait until the ring is back.
- `tests/mk_test.py` hooks on the exact line `    renderer.render(scene, camera);`: keep other render calls off a line of their own.
- Headless: `Rig(draw=False)` draws nothing; use `draw=True` for screenshots.
- A `//` comment mid-line in an object literal swallowed the keys after it; put new keys on their own line.
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`, `fu/v3pick1.py` (Shift+click). Don't run two browser tests at once.
