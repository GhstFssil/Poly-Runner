Next slice: 4

## Tests added by nights
- (path_editor) tests/path_editor/path_long.py, a path over 100000 units, or a file with negative segment lengths, loads, draws and round-trips without errors (2026-12-04-path-editor-edges)
- (path_editor) tests/path_editor/type_sections.py, with ledges on the path, free and joined selected together, a box only some of them have (Start, Across, Rotation) changes only those, nothing turns null (2026-12-06-path-editor-edges)
- (path_editor) tests/path_editor/load_refused.py, a file that fails part way through Load From Box leaves the layout as it was, editable and saved, the box's text kept, no empty undo step (2026-12-07-path-editor-edges)
- (path_editor) tests/path_editor/path_panel.py, Delete Path frees a piece joined to one of its stamps where it stood; the Width box shows the width taken (2026-12-07-path-editor-edges)
- (path_editor) tests/path_editor/stretch_limits.py, Stretch never makes a segment longer than 20000 or a strip longer than 5000 when dragged behind its start (2026-12-07-path-editor-edges)
- (path_editor) tests/path_editor/layer_order.py, stamps and paths a file leaves without a layer stay on their layer when a layer is added or moved; blank layer and preset names show the name taken (2026-12-08-path-editor-edges)
- (path_editor) tests/path_editor/view3d_play.py, Play in Sandbox from the 3D View, mid-carry with a stamp selected, leaves no camera readout, carry or selection rings in play (2026-12-08-path-editor-edges)
- (path_editor) tests/path_editor/segment_3d_length.py, a 3D segment with Length 0, negative or typed as text is laid out the same in the editor as in the game (2026-12-09-path-editor-edges)
- (path_editor) tests/path_editor/old_save.py, a layout kept under the oldest browser key (v1) opens with its path and stamps on the first layer and reopens identical (2026-12-09-path-editor-edges)
- (path_editor) tests/path_editor/missing_position.py, a layout file whose stamps leave out Across, X or Z opens with them at 0 (never NaN or null) and reloads identical (2026-12-10-path-editor-edges)
- (path_editor) tests/path_editor/layer_moves.py (extended), a type section's Layer box moving several stamps onto a hidden layer leaves none selected (2026-12-12-path-editor-edges)
- (path_editor) tests/path_editor/group_spacing.py, Space This Group Evenly spaces only the group's moving platforms (2026-12-12-run2-path-editor-edges)
- (path_editor) tests/path_editor/tip_text_undo.py, typing a tip's text is one undo step of its own; the next-stamp panel's text never changes the selected tip (2026-12-12-run2-path-editor-edges)
- (path_editor) tests/path_editor/carry_key_hold.py, holding G in the 3D View picks a stamp up once; the key's repeats neither drop nor move it, a second press drops it (2026-12-13-0730-path-editor-edges)
- (ui) tests/ui/installer_no_game.py, build-and-install.sh with no game folder stops before npm runs or the installed app is touched (2026-12-14-0500-path-editor-edges)
- (path_editor) tests/path_editor/file_values.py, a file's Width and numbers given as text are read as the boxes read them (editor and game), X / Z stop at 99999, 80 joined pieces lay out in order, a 120-loop is broken (2026-12-15-0000-path-editor-edges)
- (path_editor) tests/path_editor/split_undo.py, Layer-Split Overlap leaves no undo step when it moves nothing (2026-12-17-2300-path-editor-edges; written, not run)
- (path_editor) tests/path_editor/level_files.py, each shipped level file opens in the Path Editor and saves back with nothing lost beyond heading becoming rot and the ignored trapped (2026-12-18-1600-path-editor-edges; written, not run)
- (path_editor) tests/path_editor/drawn_patch_limits.py, a drawn patch's Width and Length boxes hold a typed value to 4 to 20000 like other patches (2026-12-19-0400-path-editor-edges; written, not run)

## Time and efficiency by nights
- 2026-12-12-path-editor-edges: 2 min, efficiency 88
- 2026-12-12-run2-path-editor-edges: 10 min, efficiency 72
- 2026-12-13-0730-path-editor-edges: 23 min, efficiency 62
- 2026-12-14-0500-path-editor-edges: 2 min, efficiency 85
- 2026-12-15-0000-path-editor-edges: 9 min, efficiency 78
- 2026-12-16-0345-path-editor-edges: 3 min, efficiency 70
- 2026-12-17-2300-path-editor-edges: 10 min, efficiency 80
- 2026-12-18-1600-path-editor-edges: 12 min, efficiency 70
- 2026-12-19-0400-path-editor-edges: 0 min, efficiency 85
