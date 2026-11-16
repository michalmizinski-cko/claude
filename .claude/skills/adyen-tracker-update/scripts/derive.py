#!/usr/bin/env python3
"""derive.py DUMP.json APPROVED.tsv KEYMAP.tsv OUT.tsv --periods P1,P2 : add derived rows (status=derived) for keys that have quarterly columns:
Q2 = H1 - Q1 and Q4 = H2 - Q3 (flows); Q2/Q4 = half-year value (stocks); H2 = FY - H1 (flows) when FY printed and H2 missing.
Uses stored values plus the approved rows (action write/overwrite). Prints what it derived; a human reviews before writing."""
import sys, csv, json
from tracker_lib import *
dump, appr, keymap, out = sys.argv[1:5]
only = set(sys.argv[sys.argv.index('--periods') + 1].split(',')) if '--periods' in sys.argv else None
if only is None: raise SystemExit('pass --periods with the periods this release adds (e.g. 2026Q2,2026H1)')
d = json.load(open(dump)); data = dict(d['data']); cols = d['cols']; rowsmap = d['rows']; formulas = d.get('formulas', {})
def isf(k, p): return f'{cols[p]}{rowsmap[k]}' in formulas
km = load_keymap(keymap)
rows = list(csv.DictReader(open(appr), delimiter='\t'))
for r in rows:
    if r.get('action') in ('write', 'overwrite'):
        data[f"{r['key']}|{r['period']}"] = float(r['value_stored_unit'])
haveq = {k.split('|')[0] for k in data if '|' in k and 'Q' in k.split('|')[1]} | {k for k in km if km[k]['kind'] == 'stock' and (k.startswith('kpi_') or k == 'fte_total')}
new = []
def get(k, p): return data.get(f'{k}|{p}')
def val_out(k, v): return v / float(km[k]['scale_to_euros_or_count'])
years = sorted({int(p[:4]) for p in cols})
for k in sorted(haveq):
    if k not in km: continue
    kind = km[k]['kind']
    for y in years:
        for q, h, src in ((2, 'H1', 'Q1'), (4, 'H2', 'Q3')):
            tgt = f'{y}Q{q}'
            if tgt not in only or tgt not in cols or get(k, tgt) is not None or isf(k, tgt): continue
            H = get(k, f'{y}{h}')
            if H is None: continue
            if kind == 'stock':
                new.append((k, tgt, val_out(k, H), f'derived: period-end value = {y}{h}'))
            elif kind == 'flow':
                S = get(k, f'{y}{src}')
                if S is None: continue
                new.append((k, tgt, val_out(k, H - S), f'derived: {y}{h} less {y}{src}'))
    if km[k]['kind'] == 'flow':
        for y in years:
            tgt = f'{y}H2'
            if tgt in only and tgt in cols and not isf(k, tgt) and get(k, tgt) is None and get(k, f'{y}FY') is not None and get(k, f'{y}H1') is not None:
                new.append((k, tgt, val_out(k, get(k, f'{y}FY') - get(k, f'{y}H1')), f'derived: {y}FY less {y}H1'))
fields = ['key', 'period', 'value', 'status', 'source', 'note', 'cls', 'stored', 'action', 'value_stored_unit']
allrows = rows
for k, p, v, note in new:
    allrows.append({'key': k, 'period': p, 'value': repr(v), 'status': 'derived', 'source': 'derived', 'note': note, 'cls': 'new', 'stored': '', 'action': 'write', 'value_stored_unit': repr(v * float(km[k]['scale_to_euros_or_count']))})
w = csv.DictWriter(open(out, 'w'), fieldnames=fields, delimiter='\t', extrasaction='ignore'); w.writeheader(); w.writerows(allrows)
print(len(new), 'derived rows added')
for k, p, v, note in new[:40]: print(' ', k, p, v, note)
