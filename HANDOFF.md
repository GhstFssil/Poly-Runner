# Handoff

## Goal
Rig Editor point editing (Ricky 2026-11-30): six stages, full plan in BACKLOG.md (Rig Editor). Work on `next`; ask before publishing; Ricky picks the version split.

## Done (on next, unpublished: v212)
- Stage 1: `RINGS` = 2 replaces the `rings` stat (HOLDS row gone; `tListOld` still reads an old save's value). Stretch tool and its dots removed (Draw stays). Hair is its own part (`SEGS` entry `of:'Head'`: built in `headFeatures` from `Pt.hair0`, split off in `soupOf` into `soups.Hair`, weighted and shaded as the Head; `HAIRLOCKS[].t0/t1` count in the Hair's own triangles; `EXTRA.Hair`; its panel hides the shape boxes). See-through: `#seeThru` button, `seeThru` in localStorage `rigSee`, `seeMat` via geometry groups (`seeApply`), skipped by `pickSeg`; export swaps back to `mat` with no groups. Test `fu/points1.py` (+ `points1_base.json`, order-free fingerprints of all three models: unchanged). Updated hair1, ringlet1, hairvol1, rigtool1, mk_test hooks (`seeThru`, `groups`, `pickRay`; `pickLock` selects Hair).
- Rebaking gives the same geometry in a different triangle order (head extras now before the hair): models not rebaked, not needed.

## In progress
- Nothing. Next is stage 2.

## Decisions (Ricky, 2026-11-30)
- Rings per Side of the Max frozen at 2 (all three runners already use 2).
- Points keep lasting IDs and surface coordinates; corner edits apply before the welds, shown on the welded skin.
- Deleting is free for every point (no guardrails); holes fill flat.
- No automatic left/right mirroring; Ctrl+R / Ctrl+L copy; desktop Reload moves to F5.
- Hair locks are placed one by one (Add Lock); count, part and the three lengths go; old hair converted with no change in look.
- Undo and the Controls column come in stage 5.

## Next steps
- Stage 2: the Points tool (corner dots on every part, hair included; select, surface drag, wheel; IDs and surface coordinates), then stages 3 to 6.

## Gotchas
- `tests/mk_test.py` hooks on the exact line `    renderer.render(scene, camera);`: keep other render calls off a line of their own.
- Headless: `Rig(draw=False)` draws nothing; use `draw=True` for screenshots.
- A `//` comment mid-line in an object literal swallowed the keys after it; put new keys on their own line.
- Flaky: `fu/deckstamp.py`, `fu/climb1.py`, `fu/comet3.py`, `fu/comet1.py` (Fly line), `fu/cam1.py`, `fu/v3pick1.py` (Shift+click). Don't run two browser tests at once.
