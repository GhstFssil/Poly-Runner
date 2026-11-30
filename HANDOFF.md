# Handoff

## Goal
Sunset Hill, Act 1 made the official Level 3 (on `next`, unreleased; v206 is the current release).

## Done (on `next`, CHANGELOG entry v207, label still v206)
- Ricky's layout saved as `src/data/sunset-hill.json` (`OFFICIAL_L3`, manifest entry after Oceana Crags).
- Level Select: third row "Sunset Hill, Act 1" + Map (`bLevel3`, `bMapL3`; `src/ui/page-body.html`, `src/ui/screens.js`). Plays as an official level (no Path Editor on pause).
- Path Editor bar: Import Sunset Hill (`peL3`, `tools/mk_pe_embed.py`; `__import(3)` in `src/ui/path-editor-host.js`).
- GLOSSARY: level / layout / Sandbox rows updated. Test: `tests/fu/lv3.py` (pick1, sunset1 still pass).

## Decisions
- None new.

## Next steps
- Publish when Ricky says (bump label to v207, or his chosen number, in that push).
- Open question: should mob damage to Molly also go in halves?

## Gotchas
- Game internals aren't globals in tests: read state through `__dbg()` (`level`, `SB`, `x`, `z`).
- The layout's Layer 4 is hidden in the editor; hidden layers still build in the game (the toxic patch, some Wind).
- Read `tests/chk.py` output in full.
