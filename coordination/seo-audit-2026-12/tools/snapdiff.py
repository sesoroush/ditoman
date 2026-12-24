#!/usr/bin/env python3
"""Compare two layout snapshots: snapdiff.py A.json B.json [--shots DIRA DIRB]. Prints pages whose boxes differ."""
import json, sys
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
same = diff = 0; rows = []
for k in sorted(set(a) | set(b)):
    x, y = a.get(k), b.get(k)
    if x is None or y is None: rows.append((k, 'missing in ' + ('A' if x is None else 'B'))); diff += 1; continue
    if x.get('error') or y.get('error'): rows.append((k, f"error A={x.get('error')} B={y.get('error')}")); diff += 1; continue
    notes = []
    if x['doc'] != y['doc']: notes.append(f"doc {x['doc']} -> {y['doc']}")
    if x['boxes'] != y['boxes']:
        bx, by = x['boxes'], y['boxes']
        if len(bx) != len(by): notes.append(f"box count {len(bx)} -> {len(by)}")
        ch = [(p, q) for p, q in zip(bx, by) if p != q]
        notes.append(f"{len(ch)} boxes moved, first: {ch[:2]}")
    for f in ('broken', 'errors', 'failed', 'font', 'title'):
        if x.get(f) != y.get(f): notes.append(f"{f}: {str(x.get(f))[:120]} -> {str(y.get(f))[:120]}")
    if abs(x.get('text', 0) - y.get('text', 0)) > 0: notes.append(f"text {x.get('text')} -> {y.get('text')}")
    if notes: diff += 1; rows.append((k, '; '.join(notes)))
    else: same += 1
print(f"identical: {same}   different: {diff}")
for k, n in rows[:400]: print(' ', k, '|', n[:600])
if '--shots' in sys.argv:
    from PIL import Image, ImageChops
    import os
    da, db = sys.argv[sys.argv.index('--shots') + 1: sys.argv.index('--shots') + 3]
    eq = ne = 0
    for f in sorted(os.listdir(da)):
        if not os.path.exists(os.path.join(db, f)): print('  shot missing in B', f); ne += 1; continue
        ia, ib = Image.open(os.path.join(da, f)).convert('RGB'), Image.open(os.path.join(db, f)).convert('RGB')
        if ia.size != ib.size: print('  shot size', f, ia.size, ib.size); ne += 1; continue
        box = ImageChops.difference(ia, ib).getbbox()
        if box: ne += 1; print('  shot differs', f, box)
        else: eq += 1
    print(f"screenshots identical: {eq}   different: {ne}")
