# Measured curves (Physics Engine phase 5): scripted runs on the Test Track at a fixed timestep (1/60 s, the test copy's __fstep),
# for each character and mode, with what her stats say each result should be. Used by tools/physics_curves.py (the report)
# and core/physics_curves.py (expected against measured, and the stored fixture).
import os, json, math
from check import until, ticks
HERE = os.path.dirname(os.path.abspath(__file__))
TRACK_FILE = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'src', 'data', 'test-track.json')
CONFIGS = ['molly', 'comet', 'comet_hover', 'brass', 'brass_pyr']
NOKEYS = {'w': False, 's': False, 'a': False, 'd': False, 'jump': False}
# runs frames in the page, one evaluate per run: k = keys (held for the whole run), stop = a JS condition on s (the frame's state), every = keep every nth frame,
# Power is topped up every frame (Hover and Pyrarmor drain it and would switch off in a long run); steer = keep the camera this far (radians) left of her heading, so she turns as fast as her grip allows
RUN_JS = r"""a=>{var k=a.k,n=a.n,ev=a.every||1,stop=a.stop?new Function('s','return '+a.stop):null,out=[],L,p,i,t=0;
  for(i=1;i<=n;i++){__st({segs:100});if(a.steer)__yaw(__state().heading+a.steer);__fstep(1,1000/60,i===1?k:null);t=i/60;L=__physDials.live();var st=__state();
    var s={t:t,speed:L.speed,vy:L.vy,vDrive:L.vDrive,vGrav:L.vGrav,vPush:L.vPush,vyGrav:L.vyGrav,vyPush:L.vyPush,lim:L.lim,slope:L.slope,g:st.grounded,x:st.x,y:st.y,z:st.z,h:st.heading};
    if(i%ev===0)out.push(s); if(stop&&stop(s)){if(i%ev!==0)out.push(s);break;}}
  if(out.length&&out[out.length-1].t!==t){out.push(s);} return out;}"""

class Curves:
    def __init__(self, g, dials=None):
        self.g = g; pg = self.pg = g.pg; self.dials = dials or {}
        self.track = json.load(open(TRACK_FILE)); self.S = self.track['track']
        pg.evaluate("j=>__sbStart(j)", self.track); ticks(pg, 1.2)
        pg.evaluate("document.getElementById('dvinvBtn').click()")   # Invulnerable: falls from the Drop Tower height cost no hearts
        pg.evaluate("window.__noRender=true")
        self.X = pg.evaluate("__L3X()"); st = pg.evaluate("__state()")
        self.x0 = st['x']; self.zs = st['z'] + 10                     # the path runs straight toward -z from (x0, zs); her start is at path distance 10
        self.char = None

    # --- placing her and running
    def zat(self, s): return self.zs - s
    def place(self, x, z, dy=0, speed=0, air=False):
        pg = self.pg
        pg.evaluate("a=>{__st({speed:0});__vy(0);__fstep(1,1000/60,a)}", NOKEYS)   # stand still one frame first, so the parts start from nothing
        y = pg.evaluate("a=>__gH(a[0],a[1])", [x, z]) + dy
        pg.evaluate("a=>{__put(a[0],a[1],a[2]);__setHd(0);__yaw(0);__st({speed:a[3],ballOn:false,segs:100});if(a[4])__vy(0);}", [x, y, z, speed, air])
    def at(self, s, **kw): self.place(self.x0, self.zat(s), **kw)
    def run(self, n, stop=None, every=1, steer=0, **k):
        kk = dict(NOKEYS); kk.update(k)
        return self.pg.evaluate(RUN_JS, {'k': kk, 'n': n, 'stop': stop, 'every': every, 'steer': steer})

    # --- characters and modes
    def use(self, cfg):
        pg = self.pg; ch = cfg.split('_')[0]
        pg.evaluate("c=>__setChar(c)", ch); until(pg, "c=>__comet().char===c", 10000, ch)
        self.place(self.x0, self.zat(20))
        want = cfg.endswith('_hover') or cfg.endswith('_pyr')
        state = "()=>__comet().hov" if ch == 'comet' else "()=>!!__brass().pyr" if ch == 'brass' else "()=>false"
        for _ in range(3):
            if bool(pg.evaluate(state)) == want: break
            pg.evaluate("__st({segs:100})"); pg.keyboard.press('Digit2'); self.run(2)
        self.char = cfg; self.mode = (state, want)
        for k, v in self.dials.items(): self.set_dial(k, v)
        return bool(pg.evaluate(state)) == want
    def mode_on(self): return bool(self.pg.evaluate(self.mode[0])) == self.mode[1]
    def set_dial(self, k, v):
        if k.startswith('phys.'): return self.pg.evaluate("a=>__physDials.set(a[0],a[1])", [k, v])
        return self.pg.evaluate("a=>__cfgSet(a[0],a[1])", [k, v])
    def stat(self, k): return self.pg.evaluate("k=>{var r=__physDials.rows.filter(function(r){return r.k===k})[0];return r?r.v():null}", k)

    # --- what her stats say (Zips, seconds, units)
    def expected(self):
        P = self.pg.evaluate("__phys()"); R = self.pg.evaluate("()=>{var o={};__physDials.rules.forEach(function(r){o[r.l]=r.v()});return o}")
        T = 2.0
        top = P['RUN_SPEED'] / T; acc = R['Drive']; fric = P['FRIC'] / T; brk = R['Braking']; grav = P['GRAV'] / T; term = P['TERM_V'] / T
        jv = P['JUMP_V'] / T; jh = P['JUMP_H']; grip = P['GRIP']; maxTurn = self.stat('phys.maxTurn') or 7
        return {'top': top, 'accel': acc, 'fric': fric, 'brake': brk, 'grav': grav, 'termV': term, 'jumpV': jv, 'jumpH': jh, 'grip': grip, 'maxTurn': maxTurn,
                'minUp': R['Uphill Floor'], 'driveFade': self.stat('stat.driveFade') or 0, 'gramp': self.stat('stat.gramp') or 0,
                'tTop': top / acc, 'dTop': top * top / (2 * acc) * T, 'tCoast': top / fric, 'dCoast': top * top / (2 * fric) * T,
                'tBrake': top / brk, 'dBrake': top * top / (2 * brk) * T, 'tTerm': term / grav, 'airtime': 2 * jv / grav}

    # --- the measurements
    def measure(self, quick=False):
        E = self.expected(); top = E['top']; M = {}; C = {}
        def first(rows, f):
            for r in rows:
                if f(r): return r
            return None
        def dist(rows, z0): return round(abs(rows[-1]['z'] - z0), 3) if rows else 0
        # Straight: 0 to top speed, coasting, braking
        self.at(20); z0 = self.zat(20); r = self.run(1800, "s.speed>=%r-1e-4" % top, w=True)
        M['tTop'] = round(r[-1]['t'], 4) if r[-1]['speed'] >= top - 1e-4 else None; M['dTop'] = dist(r, z0); C['accel'] = [[q['t'], q['speed']] for q in r[::5]]
        straight_end = self.zat(self.S['ramp10_run'] - 10)
        self.at(20, speed=top * 2); z0 = self.zat(20); r = self.run(4800, "s.speed<1e-3||s.z<%r" % straight_end)
        M['tCoast'] = round(r[-1]['t'], 4) if r[-1]['speed'] < 1e-3 else None; M['dCoast'] = dist(r, z0); C['coast'] = [[q['t'], q['speed']] for q in r[::10]]
        self.at(20, speed=top * 2); z0 = self.zat(20); r = self.run(4800, "s.speed<1e-3", s=True)
        M['tBrake'] = round(r[-1]['t'], 4) if r[-1]['speed'] < 1e-3 else None; M['dBrake'] = dist(r, z0); C['brake'] = [[q['t'], q['speed']] for q in r[::3]]
        # Jump from standing: space held for the take-off (a full jump), let go straight after (held at the top, Comet's Hover would start to Fly)
        self.at(300); y0 = self.pg.evaluate("__state().y"); r = self.run(2, jump=True); r += [dict(q, t=q['t'] + r[-1]['t']) for q in self.run(600, "s.t>0.1&&s.g")]
        M['jumpH'] = round(max(q['y'] for q in r) - y0, 4); M['airtime'] = round(r[-1]['t'] - (first(r, lambda q: not q['g']) or r[0])['t'] + 1 / 60, 4)
        # Fall: from 1,000 units over the Circle Pad, Gravity Ramp off, then at 50 %/s
        px, pz = self.X + 300, -500
        gr0 = E['gramp']
        for key, ramp in (('fall', 0), ('fallRamp', 50)):
            self.set_dial('stat.gramp', ramp); self.place(px, pz, dy=1000, air=True); r = self.run(1200, "s.g")
            vmin = min(q['vy'] for q in r); hit = first(r, lambda q: q['vy'] <= -E['termV'] * 0.999)
            M[key + 'Term'] = round(-vmin, 4); M[key + 'TTerm'] = round(hit['t'], 4) if hit else None; C[key] = [[q['t'], q['vy']] for q in r[::5] if not q['g']]
        self.set_dial('stat.gramp', gr0)
        # Turn radius on the Circle Pad: W held, the camera kept well to her left from each speed; radius = speed / turn rate over the last second
        M['turn'] = []
        for v in ([20, 40, 60, top] if not quick else [40, top]):
            self.place(px, pz + 120, speed=v * 2); r = self.run(90, steer=1.0, w=True)
            seg = r[30:]; dh = 0
            for a_, b_ in zip(seg, seg[1:]):
                d = b_['h'] - a_['h']; d = (d + math.pi) % (2 * math.pi) - math.pi; dh += d
            vm = sum(q['speed'] for q in seg) / len(seg); w_ = abs(dh) / (seg[-1]['t'] - seg[0]['t'])
            M['turn'].append({'v': round(vm, 3), 'radius': round(vm * 2 / w_, 3) if w_ > 1e-9 else None, 'rate': round(w_, 4),
                              'expected': round(min(vm * 2 * vm * 2 / E['grip'], 1e9) if E['grip'] / (vm * 2) < E['maxTurn'] else vm * 2 / E['maxTurn'], 3)})
        if quick: return E, M, C
        # Ramps: climbing from top speed and from rest (holding W), down from rest (holding W and coasting)
        M['ramps'] = {}
        for a in (10, 20, 30, 45):
            k = 'ramp%d' % a; up, tp, dn, out = self.S[k + '_up'], self.S[k + '_top'], self.S[k + '_down'], self.S[k + '_out']; o = {}
            self.at(self.S[k + '_run'] + 20, speed=top * 2); r = self.run(2400, "s.z<%r" % self.zat(tp), w=True)
            on = [q for q in r if q['z'] < self.zat(up + 50)]
            o['upFromTop'] = {'min': round(min(q['speed'] for q in on), 3) if on else None, 'atTop': round(r[-1]['speed'], 3), 'lims': sorted(set(q['lim'] for q in on if q['lim'])), 't': round(r[-1]['t'], 3)}
            self.at(up + 5); r = self.run(3600, "s.z<%r||(s.t>2&&s.speed<0.05)" % self.zat(tp), w=True)
            o['upFromRest'] = {'atTop': round(r[-1]['speed'], 3), 't': round(r[-1]['t'], 3), 'made': r[-1]['z'] < self.zat(tp)}
            C[k + 'Up'] = [[q['t'], q['speed']] for q in r[::10]]
            for key, keys in (('downDriving', {'w': True}), ('downCoasting', {})):
                self.at(dn - 5); r = self.run(2400, "s.z<%r" % self.zat(out), **keys)
                o[key] = {'atBottom': round(r[-1]['speed'], 3), 'max': round(max(q['speed'] for q in r), 3), 'lims': sorted(set(q['lim'] for q in r if q['lim'])), 't': round(r[-1]['t'], 3)}
                if keys: C[k + 'Down'] = [[q['t'], q['speed']] for q in r[::5]]
            M['ramps'][a] = o
        # Mud and wind on the path, holding W from top speed; wind again coasting in from 20 Zips
        m0, w0 = self.S['mud'] + 100, self.S['wind'] + 100
        self.at(m0 - 60, speed=top * 2); r = self.run(1800, "s.z<%r" % self.zat(m0 + 450), w=True)
        inm = [q for q in r if self.zat(m0 + 400) < q['z'] < self.zat(m0)]
        M['mud'] = {'min': round(min(q['speed'] for q in inm), 3) if inm else None, 'exit': round(r[-1]['speed'], 3)}
        self.at(w0 - 60, speed=top * 2); r = self.run(1800, "s.z<%r" % self.zat(w0 + 550), w=True)
        M['wind'] = {'max': round(max(q['speed'] for q in r), 3), 'maxPush': round(max(q['vPush'] for q in r), 3), 'lims': sorted(set(q['lim'] for q in r if q['lim']))}
        self.at(w0 - 60, speed=40); r = self.run(1800, "s.z<%r" % self.zat(w0 + 550))
        M['windCoast'] = {'max': round(max(q['speed'] for q in r), 3), 'exit': round(r[-1]['speed'], 3)}
        # Water: across the lake, holding W from rest
        self.place(self.X + 300, -1000 + 130); r = self.run(480, "s.z<%r" % (-1000 - 130), w=True)
        M['water'] = {'max': round(max(q['speed'] for q in r), 3), 't': round(r[-1]['t'], 3)}
        C['water'] = [[q['t'], q['speed']] for q in r[::5]]
        return E, M, C

    def all(self, configs=None, quick=False):   # modeOn: Hover or Pyrarmor was on (or off) at the start and is still at the end
        out = {}
        for c in configs or CONFIGS:
            ok = self.use(c)
            E, M, C = self.measure(quick)
            out[c] = {'modeOn': ok and self.mode_on(), 'expected': {k: (round(v, 4) if isinstance(v, float) else v) for k, v in E.items()}, 'measured': M, 'curves': C}
        return out
