# Handoff

## Goal
Brass (third runner) and Oceana Crags Act 2 (Level 4, her level), planned with Ricky 2026-11-29. Stages: 1 Brass the character, 2 Punch, 3 Pyrarmor (+ wall climb), 4 Rig Editor pages for her poses, 5 Oceana Crags Act 2 ground. Work on `next`; ask before publishing.

## Done (v210)
- Stage 1: `CHAR = 'brass'` (`CHARS`, `isBrass`, `isMolly`), `brassRig`, `brassGlb`, `BRASS_DEF` (`brass.cTheme` #ffc21a: Power Line, Segs, charge bar, spawn glow), shipped `brass-settings.json` (Molly's copy: scale 2, yellow, rough mullet = short front/sides + back locks with Ringlet Turns 0.25 so they hang; top 70 Zips, accelT 12) and `brass.glb` (bake_models.py bakes all three). Character Select / Characters page show three cards. No Strafe / Runner's Pose / Barrier / Dodecadash / Dash Line. Camera height and boom scale with Overall scale above 1 (game and Rig Editor preview). Rig Editor Brass page (`defOf`, `DEFB`, Brass's Moves box with her colour; Barrier, Runner's Pose and Sidestep modes hidden). Test `fu/brass1.py`; `fu/pick1.py` updated for three cards.

## Decisions (Ricky, 2026-11-29)
- Brass: twice the size incl. collisions; mullet; yellow like Molly's red (suit, Segs, Power Line, HUD, spawn glow); 70 Zips / 12 s; keeps Drift, Lock Heading, jump.
- Punch (Q/E): charged; a charged punch lunges a little and adds damage and knockback; reach ~4 units; hits mobs and Targets (a breakable stamp later); no Power cost; 0.5 heart (1 in Pyrarmor).
- Pyrarmor (2): toggle, costs 6 Power then 2/s, ends at 0 Power; octahedrons on forearms and calves, square pyramids on shoulders; top 40 Zips; damage taken halved, rounded down to the half heart (a half-heart hit does nothing); wall climb: any surface too steep to walk, hold W into it + Space, max 20 Zips along it, jump-off and pull-up at the top, no time limit.
- Rig Editor: every Brass pose/aspect editable (punch charge/strike per arm, climb, armored idle/run, armor shapes).
- Crags 2: new ground "Oceana Crags Act 2": Crags 1's (`level2`) rock shelf + spikes at the same density, endless in X and -Z; jagged east-west shore averaging Z +100 with 30-100-unit inlets, Crags 1's sea behind; no Sink; paths are decks over the rock (as on Crags 1); open to every runner.

- Stage 2: Punch (`src/characters/brass.js`): Q/E hold to charge (whole seconds up to `brass.punch.cMax` 2: +0.5 heart, +15 Zips knockback, lunge up to 15 Zips each), release punches with that hand; nearest mob or Target within `brass.punch.reach` 2 x Overall scale past her front; knockback is the mob's own `kbx`/`kbz`, run down in `mobWind` at `KB_DEC` 60 Zips/s (15 Zips carries ~4 units; walls stop it); cooldown 0.35 s; no Power. Poses `brass.pc.*` (charging) / `brass.ps.*` (strike), the same CQ_KEYS sets as Comet's throw, applied by `brassPose` (Q mirrors). Mobs touch her at `PLAYER_RADIUS` (min Molly's 0.5). Test `fu/punch1.py`; `mk_test.py` has `__yaw(v, pitch)`; `__brass()` hook.

- Stage 3a: Pyrarmor (`brass.js`): 2 toggles; `brass.pyr.cost` 6 then `pyr.drain` 2/s, off at 0 Power, at every spawn and on a character change; top `pyr.top` 40 Zips in `applyStats` (acceleration rate unchanged); every hurt goes through `pyrDmg` (`pyr.taken` 0.5, floored to the half heart); toxic ground checks `pyrOn` (Ricky: no toxic harm in Pyrarmor); Punch x `pyr.punch` 2. Armor meshes (`brass.cArmor` bronze, `pyr.size`) are children of ElbowL/R, KneeL/R, ShoulderL/R. Stat card row. Test `fu/pyr1.py` (game-time drain via `__brass().pyrT/pyrUsed`).

- Stage 3b: Wall Climb (`brassClimb`, `brassClimbTry` in brass.js; loop.js: steps 0 while `clmOn`, no turning, she faces the face). `brass.climb.top` 20, `accelT` 0.3, `jump` 15, `pull` 0.4. Face found by marching into the height field (`clmFace`); goes round outside corners; pull-up only onto a top near her height. Test `fu/climb1.py`.

- Stage 4: Rig Editor Brass page: animations Punch (`bPunch`; each hand its own Charging / Strike poses: E `brass.pc/ps`, Q `brass.qc/qs`, Q's defaults = E's mirrored; Copy-mirrored button), Pyrarmor (`bArmor`; `brass.ai/ar` laid over idle / run by speed 0 to `pyr.top`; armor pieces `brass.arm.{fa,cf,sh}.{s,l,y,o,t}` + `pyr.size` + `cArmor`, shown on the preview via the game's `__brassArmor`), Wall Climb (`bClimb`; `brass.cl` and its mirror alternate at `climb.cyc` x speed fraction; `brass.cu` over the pull-up). Brass's Moves box: all Punch / Pyrarmor / climb stats. Game: `brassPose(dt)` does all of it; armor rebuilds when its stats change (`__brassArmorSig`). Test `fu/brassrig1.py`; hook `__brassBone(n)`.

- Stage 5: ground `crags2` "Oceana Crags Act 2's Generated Terrain" (`level2.js`: `crags2H`, `c2Lat`, `c2ShoreZ`; shelf `MT_BASE` + `mtSpikes`, shore avg Z `C2_SHORE` 100, inlets per `C2_CELL` 240 (65%), 30-100 wide, 40-110 deep; sea plane `C2_SEA` follows her X in `sbTick`). `deckGround(t)` (sandbox.js) = level2 or crags2: decks, ramps, sea, path height L2_Y. Not toxic. Path Editor lists it (Act 1's renamed "Oceana Crags Act 1's"). Test `fu/crags2.py`.
- v210 published 2026-11-29.
- Brass's birthday: February 10 (Ricky: in honor of v210), on her Characters page card.

## Next steps
- Ricky: build Oceana Crags Act 2 (Level 4) on the `crags2` ground in the Path Editor; then make it official (`OFFICIAL_L4`, not added yet).

## Gotchas
- A `//` comment added mid-line in an object literal swallowed the keys after it; the build's swallowed-code check did NOT catch it. Put new keys on their own line.
- `fu/deckstamp.py`'s run-over-the-hill check is timing-flaky (fails on next before stage 5 too).
- `fu/climb1.py` is flaky (fails different checks run to run, also before stage 4).
- `fu/comet3.py` is flaky on main too; `fu/comet1.py`'s Fly line sometimes says False (passes on rerun); `fu/cam1.py` failed once on "camera back behind her" and passed on rerun.
- Hair locks follow the head's surface; only ringlets (Ringlet Turns > 0) hang down past the widest line. Brass's mullet relies on that.
- Game internals aren't globals in tests: use `__dbg()`.
- Headless game time runs well behind wall time: measure drains with game-time counters, wait on conditions, not fixed sleeps. Don't run two browser tests at once (they crash).
- Standing still she turns toward the camera's yaw (loop.js), so a test can't face her away with `__hd` alone; give her a little speed or place things behind her.
