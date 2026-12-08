Next slice: 5

## Tests added by nights
- (path_editor) tests/path_editor/path_long.py, a path over 100000 units, or a file with negative segment lengths, loads, draws and round-trips without errors (2026-12-04-path-editor-edges)
- (path_editor) tests/path_editor/type_sections.py, with ledges on the path, free and joined selected together, a box only some of them have (Start, Across, Rotation) changes only those, nothing turns null (2026-12-06-path-editor-edges)
- (path_editor) tests/path_editor/load_refused.py, a file that fails part way through Load From Box leaves the layout as it was, editable and saved, the box's text kept, no empty undo step (2026-12-07-path-editor-edges)
- (path_editor) tests/path_editor/path_panel.py, Delete Path frees a piece joined to one of its stamps where it stood; the Width box shows the width taken (2026-12-07-path-editor-edges)
- (path_editor) tests/path_editor/stretch_limits.py, Stretch never makes a segment longer than 20000 or a strip longer than 5000 when dragged behind its start (2026-12-07-path-editor-edges)
