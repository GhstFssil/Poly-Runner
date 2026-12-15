#!/usr/bin/env python3
"""Cut the source into slices for the nightly sweeps (SWEEPS.md) and print the table. Writes nothing.
Counted: the source parts in src/manifest.json (data files and the generated Path Editor embed left out) and path-editor.html,
in area order (core, level1, level2, sandbox, characters, mobs, ui; the Rig Editor's files after them,
the Path Editor last), weighed in bytes, so a slice is about the same amount of code whatever the line lengths.
<style> blocks and plain markup (an .html file's lines outside <script>) count at a quarter of their size, so a code slice holds more code.
Each slice is whole files where it can be: a cut falls at a file's start when that keeps the slice near its share; a big file is cut
inside, at section comments (`// ---- name`), <script>/<template>/<style> tags, top-level functions or top-level statements,
never inside a function.
Sets (which code a sweep covers):
  all          everything (bugs, perf)                                        20 slices
  gameplay     everything but the Path Editor and its host (gameplay edges)  15 slices
  path_editor  path-editor.html and src/ui/path-editor-host.js (PE edges)     5 slices
Usage: python3 tools/reslice.py [--set all|gameplay|path_editor]     (default all; --check is accepted and changes nothing)"""
import re, sys, os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PE_FILES = ['path-editor.html', 'src/ui/path-editor-host.js']
SKIP = {'src/ui/path-editor-embed.html'}             # generated from path-editor.html
AREAS = ['core', 'level1', 'level2', 'sandbox', 'characters', 'mobs', 'ui']   # slice order: by area, then the Rig Editor, then the Path Editor
MARKUP = 0.25                                        # what a line of markup or style weighs against a line of code
SETS = {'all': 20, 'gameplay': 15, 'path_editor': 5}

def files(which):
    m = json.load(open(os.path.join(ROOT, 'src/manifest.json'), encoding='utf-8'))
    src = ['src/' + p for p in m['parts'] if isinstance(p, str)]          # dict parts are data files the build wraps
    src = [f for f in src if f not in SKIP and not f.startswith('src/data/')]
    order = {f: i for i, f in enumerate(src)}
    def key(f):
        if f in PE_FILES: g = len(AREAS) + 1
        elif f.startswith('src/characters/rig-editor'): g = len(AREAS)
        else: g = AREAS.index(f.split('/')[1]) if f.split('/')[1] in AREAS else len(AREAS)
        return (g, order[f])
    src = sorted(src, key=key)
    if which == 'path_editor': return PE_FILES
    if which == 'gameplay': return [f for f in src if f not in PE_FILES]
    return src[:-1] + ['path-editor.html', src[-1]] if src[-1] in PE_FILES else src + ['path-editor.html']

SEC = re.compile(r'^\s{0,4}(?://|/\*)\s*-{3,}\s*(.*?)\s*(?:-{3,}\s*(?:\*/)?)?$')
FN = re.compile(r'^\s{0,2}function ([\w$]+)\s*\(')
BND = re.compile(r'^\s*</?(script|template|style)\b|^\s{0,2}function [\w$]+\s*\(|^(var|const|let) [A-Z_]+ =|^  [A-Za-z_$]')

def load(which):
    units = []   # (file, lineno, bytes, boundary, file_start, section_or_function)
    for f in files(which):
        L = open(os.path.join(ROOT, f), encoding='utf-8').read().split('\n')
        html = f.endswith('.html')
        opens = [i for i, l in enumerate(L) if re.match(r'\s*<script\b', l)]; closes = [i for i, l in enumerate(L) if '</script>' in l]
        code = not html or bool(closes) and (not opens or closes[0] < opens[0])   # a part that starts inside a script opened by an earlier one
        for i, l in enumerate(L, 1):
            if html and re.match(r'\s*<script\b', l) and '</script>' not in l: code = True
            elif html and '</script>' in l: code = False
            size = len(l.encode('utf-8')) + 1
            if not code: size *= MARKUP
            sec = None
            m = SEC.match(l)
            if m: sec = m.group(1).strip()[:60]
            fn = FN.match(l)
            units.append((f, i, size, i == 1 or bool(sec) or bool(BND.match(l)), i == 1, sec or (fn and fn.group(1) + '()')))
    return units

def cut(units, n):
    total = sum(u[2] for u in units); out = []; cur = []; w = 0; remaining = total
    nxt_file = {}; rest = [0] * len(units)             # size of the file starting at each unit; what is left of a unit's file from it on
    for k in range(len(units) - 1, -1, -1):
        rest[k] = units[k][2] + (rest[k + 1] if k + 1 < len(units) and not units[k + 1][4] else 0)
        if units[k][4]: nxt_file[k] = rest[k]
    for k, u in enumerate(units):
        target = remaining / max(1, n - len(out))
        if cur and len(out) < n - 1 and u[3]:
            whole = u[4] and w >= 0.6 * target and w + nxt_file[k] > 1.4 * target   # the next file won't fit: cut at its start
            if whole or (w >= target and (u[4] or rest[k] > 0.1 * target)):   # no cut that leaves a scrap of a file
                out.append(cur); remaining -= w; cur = []; w = 0
        cur.append(u); w += u[2]
    if cur: out.append(cur)
    return out, total

def row(i, s, total):
    byf = {}
    for u in s: byf.setdefault(u[0], [u[1], u[1]])[1] = u[1]
    where = '; '.join('%s %d-%d' % (f, a, b) for f, (a, b) in byf.items())
    names = [u[5] for u in s if u[5] and u[5].endswith('()') is False] or [u[5] for u in s if u[5]]
    names = '; '.join(names[:4]) + (' …' if len(names) > 4 else '') if names else '(inside one section)'
    kb = sum(u[2] for u in s)
    return '| %d | %s | %.0f KB (%.1f%%) | %s |' % (i, where, kb / 1024.0, 100.0 * kb / total, names)

def main():
    which = 'all'
    if '--set' in sys.argv: which = sys.argv[sys.argv.index('--set') + 1]
    if which not in SETS: sys.exit('unknown set %r: use one of %s' % (which, ', '.join(SETS)))
    sl, total = cut(load(which), SETS[which])
    print('set %s: %d KB counted, %d slices' % (which, total // 1024, len(sl)))
    print('| # | Where | Size | Sections inside |\n|---|-------|------|-----------------|')
    for i, s in enumerate(sl, 1): print(row(i, s, total))
main()
