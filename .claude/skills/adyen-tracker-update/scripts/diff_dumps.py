#!/usr/bin/env python3
"""diff_dumps.py BEFORE.json AFTER.json : list every key x period whose numeric value differs (proves an update changed only what was intended)."""
import sys, json, collections
a = json.load(open(sys.argv[1]))['data']; b = json.load(open(sys.argv[2]))['data']
diff = []
for k in set(a) | set(b):
    x, y = a.get(k), b.get(k)
    if x is None or y is None or abs(x - y) > 1e-9 * max(1, abs(x)):
        diff.append((k, x, y))
by = collections.defaultdict(list)
for k, x, y in sorted(diff):
    key, p = k.split('|'); by[key].append((p, x, y))
print(len(diff), 'changed key x period values')
for key, l in by.items():
    print(key, len(l), l[:8])
