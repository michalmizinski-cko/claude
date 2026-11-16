#!/usr/bin/env python3
"""checks.py DUMP.json [--periods 2026Q3,2026H1]  : arithmetic identities and period-sum checks on the Data dump.
Without --periods all periods are tested. Prints breaches beyond tolerance (EUR 1,500 for amounts, EUR 0.15bn for volumes).
Known, accepted exceptions are listed in reference/checks.md."""
import sys, json
from tracker_lib import *
d = json.load(open(sys.argv[1])); data = d['data']; cols = d['cols']
sel = sys.argv[sys.argv.index('--periods') + 1].split(',') if '--periods' in sys.argv else None
P = [p for p in cols if sel is None or p in sel]
def g(k, p): return data.get(f'{k}|{p}')
bad = []
def chk(name, fn, tol=1500):
    for p in P:
        r = fn(p)
        if r is not None and abs(r) > tol: bad.append((name, p, round(r)))
def part(keys, total, optional=()):
    def f(p):
        t = g(total, p); v = [g(k, p) for k in keys]
        if t is None or any(x is None for x in v): return None
        return sum(v) + sum((g(k, p) or 0) for k in optional) - t
    return f
chk('gross = lines', part(['grossrev_settlement', 'grossrev_processing', 'grossrev_goods', 'grossrev_other'], 'grossrev_total'))
chk('net revenue = non-interest + interest', part(['netrev_noninterest', 'netinterest_total'], 'netrev_total'))
chk('net revenue = pillars', part(['netrev_digital', 'netrev_uc', 'netrev_platforms'], 'netrev_total'))
chk('wages = salaries + sbc', part(['opex_salaries', 'opex_sbc_total'], 'opex_wages_total'))
chk('social = lines', part(['opex_social_security', 'opex_pension'], 'opex_social_total'))
chk('ebit build', lambda p: None if any(g(k, p) is None for k in ('netrev_total', 'opex_wages_total', 'opex_social_total', 'opex_da', 'opex_other_total', 'ebit')) else g('netrev_total', p) + g('opex_wages_total', p) + g('opex_social_total', p) + g('opex_da', p) + g('opex_other_total', p) + (g('other_income', p) or 0) + (g('other_gains_losses', p) or 0) - g('ebit', p))
chk('pbt = ebit + net finance', part(['ebit', 'netfin_total'], 'pbt'))
chk('net income = pbt + tax', part(['pbt', 'tax'], 'net_income'))
chk('ebitda = ebit + da', lambda p: None if any(g(k, p) is None for k in ('ebit', 'opex_da', 'ebitda')) else g('ebit', p) - g('opex_da', p) - g('ebitda', p))
chk('capex = ppe + intangibles', part(['capex_ppe', 'capex_intangibles'], 'capex_total'))
chk('fcf build', lambda p: None if any(g(k, p) is None for k in ('fcf_ebitda', 'fcf_capex', 'fcf_leases', 'fcf')) else g('fcf_ebitda', p) + g('fcf_capex', p) + g('fcf_leases', p) - g('fcf', p))
chk('tpv = pillars', part(['tpv_digital', 'tpv_uc', 'tpv_platforms'], 'tpv_total'), tol=1.5e8)
chk('pos = pillars', part(['tpv_uc_pos', 'tpv_platforms_pos'], 'tpv_pos_total', optional=['tpv_digital_pos']), tol=1.5e8)
chk('bs foots', part(['bs_total_nc_assets', 'bs_total_current_assets'], 'bs_total_assets'))
chk('assets = equity + liabilities', part(['bs_total_assets'], 'bs_total_equity_liab'))
chk('equity + liabilities', part(['bs_total_equity', 'bs_total_liab'], 'bs_total_equity_liab'))
chk('cf sums', part(['cf_operating', 'cf_investing', 'cf_financing'], 'cf_net_change'))
chk('cash roll', lambda p: None if any(g(k, p) is None for k in ('cf_cash_open', 'cf_net_change', 'cf_cash_close')) else g('cf_cash_open', p) + g('cf_net_change', p) + (g('cf_fx', p) or 0) - g('cf_cash_close', p))
chk('cash = balance sheet cash', lambda p: None if g('cf_cash_close', p) is None or g('bs_cash', p) is None else g('cf_cash_close', p) - g('bs_cash', p))
# period sums (quarters vs halves vs FY) for flow keys that have quarterly values
flows = [k for k in d['rows'] if any(f'{k}|{p}' in data for p in cols if 'Q' in p)]
unit = d['unit']
for k in flows:
    tol = 1.5e8 if unit.get(k) == '€m' else 1500
    if unit.get(k) not in ('€k', '€m'): continue
    for y in sorted({int(p[:4]) for p in cols}):
        for h, qs in (('H1', ('Q1', 'Q2')), ('H2', ('Q3', 'Q4'))):
            if sel and f'{y}{h}' not in sel and not any(f'{y}{q}' in sel for q in qs): continue
            v = [g(k, f'{y}{q}') for q in qs]; H = g(k, f'{y}{h}')
            if H is not None and None not in v and abs(sum(v) - H) > tol: bad.append((f'{k}: {qs[0]}+{qs[1]} vs {h}', str(y), round(sum(v) - H)))
        a, b, f = g(k, f'{y}H1'), g(k, f'{y}H2'), g(k, f'{y}FY')
        if None not in (a, b, f) and (not sel or f'{y}FY' in sel or f'{y}H2' in sel) and abs(a + b - f) > tol: bad.append((f'{k}: H1+H2 vs FY', str(y), round(a + b - f)))
print(len(bad), 'breaches')
for b in bad[:80]: print(' ', b)
