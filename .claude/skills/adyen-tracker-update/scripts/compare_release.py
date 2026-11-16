#!/usr/bin/env python3
"""compare_release.py DUMP.json READER.tsv KEYMAP.tsv OUT.tsv
Compare the reader agent's table (key, period, value, status, source, note) with stored values.
Classes: new (cell empty), same (within rounding), rounding (tiny diff), restated (real diff), unknown_key.
Writes OUT.tsv with an `action` column preset: write (new), skip (same/rounding), review (restated)."""
import sys, csv, json
from tracker_lib import *
dump, reader, keymap, out = sys.argv[1:5]
d = json.load(open(dump)); data = d['data']; cols = d['cols']; rows = d['rows']
km = load_keymap(keymap)
TOL = {'€k': 1500, '€m': 1.5e8, '#bn': 1.5e8, '#': 0.5, '%': 0.006, 'bps': 0.06, '€/sh': 0.015}
res = []
for r in csv.DictReader(open(reader), delimiter='\t'):
    k, p, v = r['key'], r['period'], r['value']
    if v in ('', None): continue
    row = dict(r)
    if k not in km or k not in rows:
        row.update(cls='unknown_key', stored='', action='review'); res.append(row); continue
    if p not in cols:
        row.update(cls='no_column', stored='', action='review'); res.append(row); continue
    new = to_euros(k, v, km)
    old = data.get(f'{k}|{p}')
    unit = km[k]['unit_label']
    if old is None:
        row.update(cls='new', stored='', action='write')
    else:
        diff = new - old
        tol = TOL.get(unit, 1)
        if abs(diff) < 1e-9 * max(1, abs(old)): cls, act = 'same', 'skip'
        elif abs(diff) <= tol: cls, act = 'rounding', 'skip'
        else: cls, act = 'restated', 'review'
        row.update(cls=cls, stored=from_euros(k, old, km), action=act)
    row['value_stored_unit'] = new
    res.append(row)
fields = ['key', 'period', 'value', 'status', 'source', 'note', 'cls', 'stored', 'action', 'value_stored_unit']
w = csv.DictWriter(open(out, 'w'), fieldnames=fields, delimiter='\t', extrasaction='ignore'); w.writeheader(); w.writerows(res)
import collections
print(dict(collections.Counter(r['cls'] for r in res)))
for r in res:
    if r['cls'] in ('restated', 'unknown_key', 'no_column'): print(r['cls'], r['key'], r['period'], 'doc', r['value'], 'stored', r.get('stored'), '|', r['source'])
