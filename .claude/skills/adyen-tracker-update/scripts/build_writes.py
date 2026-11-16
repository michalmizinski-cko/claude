#!/usr/bin/env python3
"""build_writes.py DUMP.json APPROVED.tsv KEYMAP.tsv SHEET_ID OUT.json [--per-call N]
Turn approved rows (action = write or overwrite) into batchUpdate `requests` (updateCells: value + cell note), split in files of N cells.
Pass each OUT.part*.json content as the `requests` argument of ONE update_spreadsheet call. Cells go to the Data sheet only."""
import sys, csv, json
from tracker_lib import *
dump, appr, keymap, sid, out = sys.argv[1:6]
per = int(sys.argv[sys.argv.index('--per-call') + 1]) if '--per-call' in sys.argv else 400
d = json.load(open(dump)); cols = d['cols']; rows = d['rows']; data = d['data']
km = load_keymap(keymap)
reqs = []; seen = set()
for r in csv.DictReader(open(appr), delimiter='\t'):
    if r['action'] not in ('write', 'overwrite'): continue
    k, p = r['key'], r['period']
    if (k, p) in seen: raise SystemExit(f'duplicate {k} {p}')
    seen.add((k, p))
    if k not in rows or p not in cols: raise SystemExit(f'unknown cell {k} {p}')
    if f'{cols[p]}{rows[k]}' in d.get('formulas', {}): raise SystemExit(f'{k} {p} is a formula cell: set action to skip')
    ri, ci = rows[k] - 1, col_index(cols[p]) - 1
    stored = round(float(r['value_stored_unit']), 4); old = data.get(f'{k}|{p}')
    if r['cls'] == 'restated' or old is not None:
        note = f"Restated: was {from_euros(k, old, km):g} ({km[k]['unit_label']}), now {r['value']} per {r['source']}. {r.get('note','')}".strip()
    elif r['status'] == 'derived':
        note = f"Derived: {r.get('note','')} ({r['source']})".strip()
    else:
        note = (r.get('note') or '').strip()
    cell = {'userEnteredValue': {'numberValue': stored}}
    fields = 'userEnteredValue'
    if note:
        cell['note'] = note; fields += ',note'
    reqs.append({'updateCells': {'range': {'sheetId': int(sid), 'startRowIndex': ri, 'endRowIndex': ri + 1, 'startColumnIndex': ci, 'endColumnIndex': ci + 1},
                                 'rows': [{'values': [cell]}], 'fields': fields}})
parts = [reqs[i:i + per] for i in range(0, len(reqs), per)] or [[]]
for i, part in enumerate(parts):
    json.dump(part, open(out.replace('.json', f'.part{i + 1}.json'), 'w'), separators=(',', ':'))
print(len(reqs), 'cells ->', len(parts), 'file(s)')
