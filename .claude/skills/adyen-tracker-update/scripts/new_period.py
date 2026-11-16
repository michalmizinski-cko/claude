#!/usr/bin/env python3
"""new_period.py MODE DUMP.json SHEET_ID NEW_PERIOD SOURCE_PERIOD OUT.json
Build the batchUpdate `requests` that add ONE new period column.
MODE data     : Data tab. SOURCE_PERIOD is the same-type column to copy formulas from (e.g. 2025Q4 for 2026Q4, 2025H2 for 2026H2, 2025FY for 2026FY).
MODE analysis : TPV-NR / OPEX / FTE / Profitability tabs (analysis columns are labelled in row 4; the DUMP is the Data dump only used for sheet sizes). Use --last LETTER --label TEXT --type half|fy|quarter; formulas are copied from the column to the left.
Data mode inserts the column right after the last column of the block (the spacer position), copies formats, writes translated formulas
(typed input cells stay empty), writes header rows 3-5, and extends range references that end at the old last column
(`:LAST` -> `:NEW`) with a findReplace on the sheet. Run, apply with one update_spreadsheet call, re-dump, then load values."""
import sys, json, re
from tracker_lib import *

def shift_formula(f, delta):
    """Shift relative column references of a formula by delta columns (absolute $COL refs unchanged; skips sheet-qualified refs to other sheets' absolute ranges)."""
    def rp(m):
        pre, dol, col, rest = m.group(1), m.group(2), m.group(3), m.group(4)
        if dol: return m.group(0)
        return f'{pre}{col_name(col_index(col) + delta)}{rest}'
    return re.sub(r"((?:^|[^A-Za-z0-9_$!'.]|!)\$?)(\$?)([A-Z]{1,3})(\$?\d+)", lambda m: rp(m) if True else m.group(0), f)

def main():
    mode, dump, sid, newp, srcp, out = sys.argv[1:7]
    sid = int(sid)
    d = json.load(open(dump)); cols = d['cols']; formulas = d['formulas']
    if mode == 'data':
        typ = 'Q' if 'Q' in newp else ('H' if 'H' in newp else 'FY')
        same = [p for p in cols if (('Q' in p) if typ == 'Q' else (('H' in p) if typ == 'H' else p.endswith('FY')))]
        last = max(same, key=period_sort_key); lastc = cols[last]
        if newp in cols: raise SystemExit(f'{newp} already exists in column {cols[newp]}')
        new_idx = col_index(lastc)         # 0-based index of the column after the last one
        new_letter = col_name(new_idx + 1)
        src = cols[srcp]; src_idx = col_index(src) - 1
        delta = (new_idx + 1) - (src_idx + 1)
        reqs = [{'insertDimension': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': new_idx, 'endIndex': new_idx + 1}, 'inheritFromBefore': True}},
                {'copyPaste': {'source': {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 400, 'startColumnIndex': col_index(lastc) - 1, 'endColumnIndex': col_index(lastc)},
                               'destination': {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 400, 'startColumnIndex': new_idx, 'endColumnIndex': new_idx + 1}, 'pasteType': 'PASTE_FORMAT'}}]
        # source column index shifts if it lies to the right of the insertion point (never for same-type left neighbours)
        for a1, f in formulas.items():
            m = re.fullmatch(r'([A-Z]+)(\d+)', a1)
            if m.group(1) != src: continue
            r = int(m.group(2))
            if r > 400: continue
            nf = shift_formula(f, delta)
            reqs.append({'updateCells': {'range': {'sheetId': sid, 'startRowIndex': r - 1, 'endRowIndex': r, 'startColumnIndex': new_idx, 'endColumnIndex': new_idx + 1},
                                         'rows': [{'values': [{'userEnteredValue': {'formulaValue': nf}}]}], 'fields': 'userEnteredValue'}})
        year = int(newp[:4]); t = newp[4:]
        hdr = {}
        if typ == 'Q': hdr = {3: int(t[1]), 4: year, 5: f'Q{t[1]}-{str(year)[2:]}'}
        elif typ == 'H': hdr = {3: int(t[1]), 4: year, 5: f'H{t[1]}-{str(year)[2:]}'}
        else: hdr = {5: year}
        for r, v in hdr.items():
            uv = {'numberValue': v} if isinstance(v, int) else {'stringValue': v}
            reqs.append({'updateCells': {'range': {'sheetId': sid, 'startRowIndex': r - 1, 'endRowIndex': r, 'startColumnIndex': new_idx, 'endColumnIndex': new_idx + 1},
                                         'rows': [{'values': [{'userEnteredValue': uv}]}], 'fields': 'userEnteredValue'}})
        # Range ends that pointed at the old last column now point at the new one (plain-text replace; regex backreferences failed in the API).
        for pre in (':$', ':'):
            reqs.append({'findReplace': {'find': pre + lastc, 'replacement': pre + new_letter, 'searchByRegex': False, 'matchEntireCell': False, 'includeFormulas': True, 'sheetId': sid}})
        print(f'new column {new_letter} for {newp} (after {lastc}={last}); copying formulas from {src} ({srcp}); {len(reqs)} requests')
    else:
        lastc = sys.argv[sys.argv.index('--last') + 1]; label = sys.argv[sys.argv.index('--label') + 1]
        new_idx = col_index(lastc)
        reqs = [{'insertDimension': {'range': {'sheetId': sid, 'dimension': 'COLUMNS', 'startIndex': new_idx, 'endIndex': new_idx + 1}, 'inheritFromBefore': True}},
                {'copyPaste': {'source': {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 700, 'startColumnIndex': new_idx - 1, 'endColumnIndex': new_idx},
                               'destination': {'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 700, 'startColumnIndex': new_idx, 'endColumnIndex': new_idx + 1}, 'pasteType': 'PASTE_FORMAT'}},
                {'copyPaste': {'source': {'sheetId': sid, 'startRowIndex': 2, 'endRowIndex': 700, 'startColumnIndex': new_idx - 1, 'endColumnIndex': new_idx},
                               'destination': {'sheetId': sid, 'startRowIndex': 2, 'endRowIndex': 700, 'startColumnIndex': new_idx, 'endColumnIndex': new_idx + 1}, 'pasteType': 'PASTE_FORMULA'}},
                {'updateCells': {'range': {'sheetId': sid, 'startRowIndex': 3, 'endRowIndex': 4, 'startColumnIndex': new_idx, 'endColumnIndex': new_idx + 1},
                                 'rows': [{'values': [{'userEnteredValue': {'stringValue': label}}]}], 'fields': 'userEnteredValue'}}]
        print(f'analysis column {col_name(new_idx + 1)} labelled {label}')
    json.dump(reqs, open(out, 'w'), separators=(',', ':'))
main()
