# Shared set-up for the core physics tests: start a level, Invulnerable on, then place her and run fixed 1/60 s frames.
# One place for the hooks (__put, __setHd, __yaw, __st, __vy, __fstep), so a hook change touches only this file.
from check import ticks
NOKEYS = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
class Phys:
    def __init__(self, pg, level, before=None):
        """Start `level` in the Sandbox, turn Invulnerable on, run `before` (JS, e.g. a fixed Math.random), note X (__L3X), P0 and H0 (her start)."""
        self.pg = pg
        pg.evaluate("j=>__sbStart(j)", level); ticks(pg, 1.2)
        pg.evaluate("document.getElementById('dvinvBtn').click()")
        if before: pg.evaluate(before)
        self.X = pg.evaluate("__L3X()"); st = pg.evaluate("__state()"); self.P0 = [st['x'], st['z']]; self.H0 = st['heading']
    def ground(self, x, z): return self.pg.evaluate("a=>__gH(a[0],a[1])", [x, z])
    def still(self):
        """Stand still one frame, so the velocity parts start from nothing."""
        self.pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NOKEYS)
    def put(self, x, y, z, h=None, speed=0, ball=False, air=False, yaw=None):
        """Put her at x, y, z facing h (her heading; the camera's yaw too unless yaw is given), at speed (u/s), in the Barrier if ball; air: no rise or fall."""
        h = self.H0 if h is None else h
        self.pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(a[3]);__yaw(a[4]);__st({speed:a[5],ballOn:a[6],segs:100});if(a[7])__vy(0);}", [x, y, z, h, h if yaw is None else yaw, speed, ball, air])
    def place(self, x, z, dy=0, speed=0, h=None, air=False):
        """Stand still one frame, then put her dy over the ground at x, z."""
        self.still(); self.put(x, self.ground(x, z) + dy, z, h, speed, False, air)
    def run(self, n, **k):
        """n frames with keys k held; returns the last __physDials.live() and how many checks found the parts not adding up to her speed and vy."""
        kk = dict(NOKEYS); kk.update(k); bad = 0; L = None
        for i in range(0, n, 5):
            self.pg.evaluate("a=>__fstep(a[0],1000/60,a[1])", [5, kk]); kk = None
            L = self.pg.evaluate("__physDials.live()")
            if abs(L['vDrive'] + L['vGrav'] + L['vPush'] - L['speed']) > 1e-3 or abs(L['vyGrav'] + L['vyPush'] - L['vy']) > 1e-3: bad += 1
        return L, bad
    def cfg(self, k, v): self.pg.evaluate("a=>__cfgSet(a[0],a[1])", [k, v])
