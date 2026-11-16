"""Shared helpers for the Adyen tracker update skill. Run scripts with python3 from the skill folder."""
import json, re, csv

def col_name(n):
    s = ''
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s

def col_index(s):
    n = 0
    for ch in s:
        n = n * 26 + ord(ch) - 64
    return n

PERIOD_RE = re.compile(r'^\d{4}(H[12]|Q[1-4]|FY)$')

def parse_raw(path):
    """Parse a get_spreadsheet(includeGridData) JSON saved by the tool: returns vals, frm, notes dicts keyed 'A1'."""
    d = json.load(open(path))
    sheets = d['content']['sheets'] if 'content' in d else d['sheets']
    rows = sheets[0]['data'][0]['rowData']
    start_row = sheets[0]['data'][0].get('startRow', 0)
    start_col = sheets[0]['data'][0].get('startColumn', 0)
    vals, frm, notes = {}, {}, {}
    for i, row in enumerate(rows):
        for j, v in enumerate(row.get('values', [])):
            a1 = f'{col_name(j + 1 + start_col)}{i + 1 + start_row}'
            e = v.get('effectiveValue')
            if e is not None:
                vals[a1] = e.get('numberValue', e.get('stringValue', e.get('errorValue', e.get('boolValue'))))
            f = (v.get('userEnteredValue') or {}).get('formulaValue')
            if f:
                frm[a1] = f
            if v.get('note'):
                notes[a1] = v['note']
    return vals, frm, notes

def build_index(vals):
    """cols: period key -> column letter (from row 1); rows: metric key -> row (from column A, first occurrence)."""
    cols = {}
    for c in range(1, 120):
        k = vals.get(f'{col_name(c)}1')
        if isinstance(k, str) and PERIOD_RE.match(k):
            cols[k] = col_name(c)
    rows = {}
    for r in range(1, 1200):
        k = vals.get(f'A{r}')
        if isinstance(k, str) and k:
            rows.setdefault(k, r)
    return cols, rows

def load_dump(path):
    d = json.load(open(path))
    return d['vals'], d['cols'], d['rows'], d.get('unit', {})

def load_keymap(path):
    km = {}
    for r in csv.DictReader(open(path), delimiter='\t'):
        km[r['key']] = r
    return km

def to_euros(key, value, km):
    """Convert a document value (EUR k, EUR bn, count, fraction) to the stored unit."""
    return float(value) * float(km[key]['scale_to_euros_or_count'])

def from_euros(key, stored, km):
    return stored / float(km[key]['scale_to_euros_or_count'])

def period_sort_key(p):
    t = p[4:]
    order = {'Q1': 1, 'Q2': 2, 'Q3': 3, 'Q4': 4, 'H1': 2, 'H2': 4, 'FY': 5}
    return (int(p[:4]), order[t])
