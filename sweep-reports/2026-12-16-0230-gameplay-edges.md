# Gameplay edge cases, 2026-12-16 02:30 (branch Nightly-gameplay-edges)

Share: slice 14 of 15: the end of the Rig Editor (settings copy/paste, resets, move panels, mob panel, export, previews) and the physics dial table (src/physics/dials.js). Plus my one open BACKLOG entry (cave slivers).
Start: merged main, Nightly-bugs and Nightly-perf, no conflicts.

## Fixed (3 of 3 allowed)
1. (C261214, partly) Sky slivers at cave mouths. Where the lining's ledge turns into the wall face beside it, one triangle was never drawn (src/sandbox/sandbox.js, sbCaveLining). Sky pixels, before to after (800x500): 45 degrees from high up 97 to 0, from the side 741 to 87; 30 degrees from the side 99 to 0; 15 degrees from high up 298 to 67. Test: sandbox/cave_sky (two checks added). Screenshot: sweep-reports/2026-12-16-0230-gameplay-edges/cave_slivers_before_top_after_bottom.jpg.
2. Copy Settings / Apply Pasted Settings lost dragged points, added or deleted points and hair locks: the copy dropped them for any runner whose page was not open, and applying a four-page block wrote the defaults over them on every page, the open one included (src/characters/rig-editor.html, pageOf and applyAll put them through the number filter, hold). Test: rig_editor/copy_all (new; failed before).
3. "Reset Comet's moves" reset the values but the open Comet move's sliders still showed the old ones. Test: rig_editor/comet_reset (new; failed before).

Tests run, all pass: sandbox/cave_sky, cave_mouth, cave_shaft; levels/every_way_in; rig_editor/copy_all, comet_reset, pasted_settings, ringlet_limits, pages, brass_page, comet_upgrade; characters/shipped_defaults.

## Left for Ricky (BACKLOG.md)
- A thin sky slit is still there low beside a cave mouth, mostly seen from low on the far side (45 degrees: 1329 sky pixels from that view, was 1517). It sits where the tunnel's slanted end meets the trench side and needs a new backing wall, not a missing triangle. Rec: build it in a session (55%). Lengthening the tunnel's floor lip was tried first and changed nothing (undone).
- Reset All on Molly's page also resets every mob's stats, though the Mobs page has its own reset. Rec: Reset All leaves the mobs alone (55%). Read from the code, not driven.
- Efficiency: a shared sky-gap probe in tests/lib. Rec: yes (60%).

## Looked at, no fault seen
Pasted settings that are not an object, Reset Stats, Reset Brass, the Physics dials' clamping, export's restore of the preview.

## Limits, time
Three-change cap reached. Slices 15, 1 and 2 are not oversized. A first run of the Rig Editor tests hit the 240 s limit; the two it did not reach were run separately.
Time: 15 min. Efficiency 70: the biggest waste was chasing the remaining cave slit (a floor-lip try and several probe runs that fixed nothing).

Usage: weekly +0%, five-hour +6% (/12 = 0.5% of the week)
Counts: built 1, added 0, asked 3, resolved 0, own 2
