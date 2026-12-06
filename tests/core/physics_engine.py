# Physics Engine: no file outside src/physics/ sets her speed, vy or heading directly; they go through the engine calls (physSpeedTo, physVyTo, physHeadingTo)
import sys, os, re, glob; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib'))
from check import *
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = os.path.join(root, 'src')
pat = re.compile(r'(?<![.\w])(speed|vy|heading)\s*[-+*/]?=(?!=)')
skip = {'physics'}                                   # the engine itself
own = {'characters/rig-editor.html', 'characters/rig-editor-start.html', 'ui/path-editor-host.js'}   # separate scripts or their own local names
left = []
for f in sorted(glob.glob(os.path.join(src, '**', '*.*'), recursive=True)):
    rel = os.path.relpath(f, src).replace(os.sep, '/')
    if rel.split('/')[0] in skip or rel in own or not rel.endswith(('.js', '.html')): continue
    for i, line in enumerate(open(f, encoding='utf-8'), 1):
        code = line.split('//')[0]
        if 'window.__st ' in code: continue          # the tests' own setter
        for m in pat.finditer(code):
            if re.search(r'\bvar\b[^;]*$', code[:m.start()]): continue   # a declaration (state.js) or a local of the same name
            left.append('%s:%d %s' % (rel, i, m.group(1)))
chk('engine calls exist', all(re.search(r'function %s\(' % n, open(os.path.join(src, 'physics', 'physics.js')).read()) for n in ('physSpeedTo', 'physVyTo', 'physHeadingTo')))
chk('no direct writes outside src/physics/', not left, ('%d left: ' % len(left) + ', '.join(left[:12])) if left else '')
done()
