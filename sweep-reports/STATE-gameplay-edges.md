Next slice: 10

## Tests added by nights
- (core) tests/core/seg_respawn.py, a respawn after losing all hearts picks up no Segs on the line back to the spawn (2026-12-05-gameplay-edges)
- (sandbox) tests/sandbox/ground_chunk.py, loading a layout again and again frees the old Ground Chunks' geometry (2026-12-06-gameplay-edges)
- (sandbox) tests/sandbox/target_halves.py, a target broken just before the layout is loaded again leaves no halves behind in the scene (2026-12-08-gameplay-edges)
- (characters) tests/characters/barrier_width.py, Molly's collision width is 1.6 in the Barrier (even after a stat change there) and her stats' width again once it ends (2026-12-11-gameplay-edges)

## Time and efficiency by nights
- 2026-12-12-gameplay-edges: 13 min, efficiency 70
