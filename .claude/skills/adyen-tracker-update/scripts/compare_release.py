#!/usr/bin/env python3
"""compare_release.py DUMP.json READER.tsv KEYMAP.tsv OUT.tsv
Compare the reader agent's table (key, period, value, status, source, note) with stored values.
Classes: new (cell empty), same (within rounding), rounding (tiny diff), restated (real diff), formula_ok / formula_pending (blank until inputs are loaded) / formula_diff (cell holds a formula: never written, document value is only a check), unknown_key / no_column.
Writes OUT.tsv with an `action` column preset: write (new), skip (same/rounding), review (restated)."""
import sys, csv, json
from tracker_lib import *
dump, reader, keymap, out = sys.argv[1:5]
d = json.load(open(dump)); data = d['data']; cols = d['cols']; rows = d['rows']; formulas = d.get('formulas', {})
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
    addr = f'{cols[p]}{rows[k]}'
    if addr in formulas:   # formula cell: never overwritten; the document value only checks the sheet's computed value
        diff = None if old is None else new - old
        tol = TOL.get(km[k]['unit_label'], 1)
        row.update(cls='formula_pending' if (diff is None or (old == 0 and new != 0)) else ('formula_ok' if abs(diff) <= tol else 'formula_diff'), stored='' if old is None else from_euros(k, old, km), action='skip', value_stored_unit=new)
        res.append(row); continue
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
    if r['cls'] in ('restated', 'unknown_key', 'no_column', 'formula_diff'): print(r['cls'], r['key'], r['period'], 'doc', r['value'], 'stored', r.get('stored'), '|', r['source'])
