# Which build a test loads: run_area.py --prev <tag> points these at an older build's copies; by default the current one
import os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML = os.environ.get('POLY_HTML', 'aud.html')                       # the hooked test copy of the game, in /tmp/polyrun-work/t/
PE_FILE = os.environ.get('POLY_PE', os.path.join(REPO, 'path-editor.html'))
PE_URL = 'file://' + PE_FILE
