# Nightly sweep: gameplay edge cases

Tag `gameplay-edges`, branch `Nightly-gameplay-edges`, slice set `gameplay` (15 slices: the game and the Rig Editor, without the Path Editor, which has its own sweep). Every night this sweep runs what one slice of the code does, headless, pushes it to its edges, and looks at the result and the behaviour; it fixes only what is clearly broken. The shared rules are in `SWEEPS.md`: read it first, then this file. Together with CLAUDE.md they are the whole job.

Never change features, physics, tuning numbers, level content, looks or design: anything like that goes to Ricky (SWEEPS.md, For Ricky).

## The work
This sweep watches the game run rather than reading for bugs (the bugs sweep does that). Find out what the slice draws or does, then drive it headless to its edges and check both what it looks like and how it behaves.

**Edges to try** (pick the ones that fit the slice):
- Limits: the ends of a level or of the world, the first and last piece of a path, the smallest and largest values a stat or setting allows, zero, empty and one-of-something cases (a single stamp, many overlapping ones).
- Transitions: pause and resume, respawn, checkpoint, level switch, the five-minute clock running out, opening and closing an editor, saving and loading, switching characters.
- Extremes in play: top speed, steep and near-vertical slopes, walls, caves, water, landing from great heights, strafing into things, inputs pressed together or very fast, a dropped frame (a long time step).
- The Rig Editor: every page (Molly, Comet, Brass, Mobs), sliders at both ends, undo and redo at both ends, the Points and Draw tools on their limits, mirror copies, Save to game and a reload, pasted settings that are odd or broken.

**Look for, on screen** (render from several close-up angles; screenshot helpers: `tests/tools/screenshots.py`, `tests/lib/rig_visual.py`, `tests/tools/rig_views_sheet.py`): cracks or gaps between meshes, holes, z-fighting or flicker, stretched or flipped faces, T-junctions, lighting seams, wrong normals, pop-in, objects floating or sunk, colour breaks at joins, jagged silhouettes where it should be smooth.

**Look for, in behaviour**: Molly (or Comet, or Brass) falling through or sticking in things, getting stuck in a state (still "held", still hurt, still paused), values running away or turning NaN, anything that differs after a save and reload, errors in the console.

Fix only a clear fault with one obvious cause, locally, with a test that shows it (for something visual, before and after screenshots in `sweep-reports/<night>/`, plus a test where one can be written). If the fix would change how something is designed or how it plays (a shape, a colour, a size, a speed, a rule), do not change it: it goes to "For Ricky" with the screenshot's path or the exact steps. If a slice has nothing to see, check behaviour only.

## The message
Name the sweep "gameplay edge cases".
