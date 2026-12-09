# Nightly gameplay edge cases, 2026-12-09

Branch `Nightly-gameplay-edges`. Slice 6 of set `gameplay`: `src/sandbox/sandbox.js` 1566-1889 (test hooks, `terrainProbe`, `startSandbox`, `spawnStart`, `oldWorldH`, the ground tiles: `buildChunk0` with the cave-mouth cut `caveHole`/`emitSub` and ledge wall faces, `updateChunks`) and `src/characters/character-stats.js` 1-201 (RIGCFG, the shipped and saved stats, `rigRead`, `applyStats`, `applyCharColors`, the stat cards).

## Setup
- Merged `origin/main`, `Nightly-backlog`, `Nightly-bugs`, `Nightly-perf` into the branch (path-editor-edges and tests already in). No conflicts.
- Python Playwright was missing again; installed `playwright==1.63.0` with pip for the session (no repo change).
- One headless page was killed for lack of memory (the 1e300 Top Speed case below); every other run was clean.

## What I drove (headless)
- **Odd saved stats** (`runnerRig2` in this browser), each on a fresh layout, running 2 s, jumping, 1 s more: all zeros (Top Speed, acceleration, gravity, grip, jump, fall, hearts, collision box, Barrier size, drift rate), negatives, wrong types (strings, null, an array, a bad colour), a bare number, broken JSON; and the editor's own maxima (Top Speed 10,000 Zips with 0.5 s acceleration; gravity and fall speed 10,000). All held to working values: no NaN, hearts drawn to match, stat cards built, no page errors. At Top Speed 10,000 she runs 70 km off the path's end with no error.
- **Top Speed 1e300 in saved storage**: the page hangs and is killed out of memory. Not reachable from the game: the Rig Editor's number box and pasted settings both hold Top Speed to 1-10,000 (`hold`, rig-editor.html). Only hand-edited storage or a broken shipped settings file gets there. Left for Ricky (below).
- **Character switching** Molly -> Brass -> Comet -> Molly -> Brass -> Molly, with Brass saved at 5 hearts and a green theme and Comet saved with a broken star colour: the Power line, charge bar and Seg gem take each runner's colour and go back to Molly's red; the broken colour falls back to Comet's blue; hearts drop to the new maximum and the hearts row redraws; stat cards rebuild each time. No errors.
- **A Player start high in the air** (`yAbs` 60 and 300 over flat ground).
- **Ground tiles on screen**: a 30-degree, 45-degree, 60-degree and 10-degree cave going down from the path, a square-ended ledge beside the path, a hill; screenshots from above, beside, behind, and at eye height, plus raycasts down the cave's centre line.

## Found, left for Ricky (not changed: design or outside one local cause)
- **Sky shows through slits at cave mouths.** A cave going down from flat ground at 30 degrees: a thin sky-blue band across the far lip of the opening, between the ground's cut edge and the top of the tunnel. At 45 degrees: thin sky-blue slivers down both sides of the opening. Raycasts at 30 degrees: no ground and no roof over about a unit at the far lip (z -76 to -77 for a cave at s 60), the roof starting about 0.6 below ground. The ground's cut (`caveHole`, `emitSub`, sandbox.js ~1685 and ~1728) and the tunnel mesh (slice 4's cave code) don't quite meet; which side should give is a call on how the mouth looks. Screenshots: `sweep-reports/2026-12-09-gameplay-edges/cave_mouth_30deg_far_lip.jpg`, `cave_mouth_45deg_sides.jpg`. Layout: `{"version":2,"width":9,"pieces":[{"len":400}],"objects":[{"type":"cave","id":1,"s":60,"u":0,"rot":0,"shape":"rect","width":10,"height":8,"angle":30,"depth":80}]}`.
- **A Player start 45 units or more above the ground costs hearts on the opening landing.** `spawnStart` (sandbox.js ~1610) puts her at the start's true height and counts the fall from there: from 60 up she lands with 2 hearts; from 300 up she loses all three and restarts on the ground without a word (respawns go to the ground, not the start's height). Should the opening drop be free, or is that the layout's problem?
- **The game trusts saved stats' size.** `applyStats` (character-stats.js ~135) holds stats from below but not above; a Top Speed of 1e300 in this browser's storage hangs the page. The Rig Editor never saves such a value, so this only matters for hand-edited storage or a damaged shipped settings file. Add the editor's upper limits on the game side too?

## Fixed
Nothing tonight: no clear fault with one local cause in this slice.

## Tests
None added (no fix). The checks above were scratch scripts.

## Coming up
Slices 7, 8, 9 are 6.5%, 6.5% and 6.8% of the set (average 6.7%): none oversized.

## Note
`tests/tools/screenshots.py` hides `#hud`, but the game's HUD cards (time, Speedometer, hearts, Segs) still show in its shots.
