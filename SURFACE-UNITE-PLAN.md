# One surface type: plan
Status: written 2026-12-11, not started. Ricky decides when it starts. Comes from the BACKLOG Decision (C261205): the pillar a normal segment makes above a 3D segment. Questions for Ricky are marked **Q1** to **Q6**, each with a recommended answer (Rec) and how confident it is. Terms marked **(proposed)** go into GLOSSARY.md in the change that builds them.

## Goal
Every path piece becomes one kind of surface: a slab with a thickness, run on with Surface Run. The height map then holds the terrain only. Three things follow from that:
- The pillar can't happen, because no path writes a solid column into the ground.
- A normal segment is a 3D segment whose pitch comes from its Rise.
- Mobs and stamps sit on every path the same way.

## Where it stands (v218)
- **Two kinds of path sample.** Height-map samples are written into the ground by `level3H`, so under them the ground is solid all the way down. Wall and 3D samples (`wl`: a bank past 80°, or `p3`) are run on with Surface Run (`physics/surface.js`) on the Path Frames.
- **The pillar.** A height-map segment above a 3D wall makes a solid pillar, and leaving the wall lifts her to its top (Y 238 to 1983 in one frame). The workaround for now is a Slab Thickness on that segment.
- **Pieces already in place.** Path Frames (`sbFrames`) are built for every sample, not only 3D ones. Oceana Crags (`deckGround`) already makes every path a deck of its own (`dsk`), outside the height map. Floating slabs (`fl`, `sbSlabTop`, `sbSlabCut`, `sbSlabMeshes`) already cut the ground under them and draw themselves.
- **Code that reads the height map.** Her ground and slopes (`physics.js`, `ground.js`), mobs (`mobs.js`), the foot of each object (`sbFoot`, `props.js`), the Dash Line, the camera, and the ground meshes and tiles.

## Phases (area named first, one area at a time)
**Phase 0: baselines (tests). About 1 session.**
Record these before anything changes, so every later phase has something to compare against:
- `physics_same`
- the Test Track curves
- short fixed-input runs on all three official levels

Also list every place that reads the height map, with its file and line.

**Phase 1: one ground query (sandbox, physics). About 1 session.**
Add `surfaceAt(x, z, feetY)` **(proposed)**. It returns the surface under her feet, whichever kind it is (terrain, a path's surface, a slab or a platform), with its height, its normal and which kind it is. At first it only wraps today's functions, so nothing changes in play. All the code from the reader list switches over to it.

**Phase 2: paths leave the height map (sandbox). About 2 sessions. The pillar is fixed here.**
- Every level gets what Oceana has now: a path is a deck, and its thickness is the Slab Thickness (or a default).
- The ground under the path is cut away (`sbSlabCut`), and the path is drawn as a slab.
- `level3H` stops reading path samples, except for the shoulders (**Q3**).

**Phase 3: movement (physics). About 2-3 sessions. The risky one.**
- On any path she is on Surface Run, and stepping between terrain and a path is seamless.
- On paths, Stick replaces `LAUNCH_ANGLE` and `DROP_SLOPE`. The terrain keeps them, and keeps the Relative Slope Check.
- Done when `physics_same` and the Test Track are inside the tolerance (**Q2**) and every existing test passes.

**Phase 4: objects and mobs (sandbox, mobs). About 1-2 sessions.**
Mobs, hearts, checkpoints, wind and signs stand on surfaces through `surfaceAt`. This closes the BACKLOG item C261205 (mobs not on 3D segments).

**Phase 5: Path Editor. About 1 session.**
- There is one segment kind, and `seg3d` (Path Editor) and `sb3dSeg` (game) become one rule.
- Rise and Pitch set each other on every segment, which takes in the BACKLOG item R261205 (the Rise field).

**Phase 6: cleanup (sandbox, physics). About 1 session.**
Remove `wl`, the height-map path code in `level3H`, and the separate deck code (`dsk`).

## Scope and order
Total: about 6-10 sessions. If **Q1** goes the recommended way, the auto-slab ships first and fixes the pillar while this waits.

## Questions for Ricky
- **Q1. Scope.** Do the full plan now, or first an auto-slab: a normal segment within reach of a 3D segment gets a Slab Thickness on its own (one small session, sandbox)? **Rec:** the auto-slab now, and the full plan when you want it (80%).
- **Q2. Feel.** Her movement on paths will change slightly. Is it OK to re-record `physics_same` and the Test Track curves once, within a tolerance? **Rec:** yes, with every Test Track curve within 2% (75%).
- **Q3. Ground beside a path.** Today the terrain eases up to a path's edges. Should those shoulders stay where the path is near the ground? **Rec:** yes. The shoulders stay, but inside the path's width she always stands on the path's surface (70%).
- **Q4. Height With Others** (Supersede, Independent, Additive). These get compared with the path's surface instead of the height map. **Rec:** keep all three with the same meaning (70%).
- **Q5. Caves.** **Rec:** they stay part of the terrain for this project (85%).
- **Q6. Saved data.** **Rec:** no migration. The frozen keys (`p3`, `pt0`, `pitch`, `sw`, `hx`) keep their meaning, and a layout saved today loads the same (90%).
