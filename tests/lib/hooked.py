# Hooked copy for timing: the test copy with named inner functions of the game on window.__fn, so a test or a one-off script can
# call and time the real function (Game(html=hooked(['dashLineTick']))). Only names in the game's own scope, not the editors'.
from build import HTML
T = '/tmp/polyrun-work/t/'
AT = "  window.__tp = function (x, z) {"
def hooked(names, out='hooked.html', html=None):
    s = open(T + (html or HTML)).read()
    assert s.count(AT) == 1
    hook = '  window.__fn = { %s };\n' % ', '.join('get %s() { return %s; }' % (n, n) for n in names)
    open(T + out, 'w').write(s.replace(AT, hook + AT))
    return out
