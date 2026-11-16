#!/usr/bin/env python3
"""build_dump.py RAW.json OUT.json : turn a saved get_spreadsheet(Data!A1:CC400) result into a key x period dump."""
import sys, json
from tracker_lib import *
raw, out = sys.argv[1], sys.argv[2]
vals, frm, notes = parse_raw(raw)
cols, rows = build_index(vals)
unit = {k: vals.get(f'C{r}') for k, r in rows.items()}
data = {}
for k, r in rows.items():
    for p, c in cols.items():
        v = vals.get(f'{c}{r}')
        if isinstance(v, (int, float)):
            data[f'{k}|{p}'] = v
json.dump({'vals': vals, 'cols': cols, 'rows': rows, 'unit': unit, 'data': data,
           'formulas': {a: f for a, f in frm.items()}, 'notes': notes}, open(out, 'w'))
errs = [a for a, v in vals.items() if isinstance(v, dict)]
print(f'{len(rows)} keys, {len(cols)} period columns, {len(data)} numeric cells, {len(errs)} error cells')
last_q = max([p for p in cols if 'Q' in p], key=period_sort_key)
print('latest quarter column:', last_q, cols[last_q])
