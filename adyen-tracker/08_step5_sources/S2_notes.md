# S2 notes (H1-21 .. H2-23)

## 1. Documents read
- Half-year shareholder letters (statements + notes, text extracted): H1-21 (step1/dl/2021-H1.txt), H2-21 (step1/dl/2021-H2.txt), H1-22 (d22/h1_22.txt), H2-22 (step1/dl/2022-H2_letter.txt, two-column layout, readable), H1-23 (d22/h1_23.txt), H2-23 (step1/dl/2023-H2_letter.txt). All statements and notes 1, 6, 7, 9, 13 readable.
- NOT used: Annual Reports 2021/2022/2023 for the numbers. The AR2022/AR2023 Drive PDFs could not be pulled into this session in usable form (the Drive tools return only base64 or a truncated text view; AR2022/AR2023 financial statements were never extracted locally and AR2023 download previously failed on size). Every requested figure is printed in the half-year letters (H2 letters are stand-alone six-month flows, year-end balances), so no FY-minus-H1 derivation was needed. AR2021 text was not needed either. No FY cross-check against the ARs was made (gap).
- Page refs in the source column are by document/statement, not printed page number (extracted-text page markers are unreliable for statements).

## 2. Mapping decisions
- bs_receivables = Receivables from merchants and financial institutions + Trade and other receivables (summed). bs_contract_assets_c, bs_borrowings_*: no such lines -> empty.
- bs_other_nc_assets = Other financial assets at FVPL. bs_other_current_assets = Other financial assets at amortized cost: printed "-" at 30/6/21 and 31/12/21 (0), no line afterwards (empty).
- bs_other_nc_liab = Derivative liabilities (eBay warrants) + Cash-settled share-based payment plan (summed). Payables to merchants and financial institutions -> bs_payables_merchants. bs_other_c_liab: none (empty).
- bs_other_reserves = Other reserves line (legal + share-based payment + warrant reserves); no treasury shares disclosed (bs_treasury_shares empty).
- bs_total_liab is not printed: derived = total NC + total current liabilities.
- cf_da = dep. P&E + amortisation intangibles + dep. ROU (sum; the three also separately in da_*). cf_sbc = equity-settled + cash-settled share-based payment adjustments. cf_net_finance = -finance income + finance expense - other financial results adjustments. cf_wc_receivables = inventories + trade/other receivables + merchant receivables + contract assets amortisation/additions. cf_wc_other = "Other income/(expense)" non-cash adjustment (840 in H1-23, 257 in H2-23; the "11" beside it is the note reference). cf_other_investing = purchases/redemptions of other financial assets (-211 and +12,427 in H1-21; +11,407 in H2-22).
- Interest paid/received are shown in the CF as printed (they equal finance expense/income). Operating CF equals the sum of mapped lines (check below).
- tax_deferred shown as printed in note 6.1 (negative = deferred income). tax_etr as printed %, e.g. 19.97.
- Revenue timing: note 1 point-in-time / over-time; gross revenue basis (2023 principal->agent change affects gross revenue and costs from financial institutions only; timing split sums to the printed gross revenue of each period).
- OCI: only currency translation adjustments subsidiaries/foreign operations.
- Units: EUR thousand as printed; no conversions. EPS in EUR; share counts in units (H1-23 letter printed dilutive effect as "111" thousand but weighted diluted shares printed in full, used).

## 3. Restatements
- 31/12/22 balance sheet restated for IAS 12 single-transaction deferred tax (H1-23 letter note 6.2 and H2-23 letter comparatives): DTA 143,727 -> 147,665; total NC assets 535,215 -> 539,153; total assets 7,616,350 -> 7,620,288; retained earnings 1,902,857 -> 1,906,795; total equity 2,412,118 -> 2,416,056; total equity and liabilities likewise. H2-22 column uses restated figures (source: H1-23/H2-23 letters), unrestated figures are in the H2-22 letter itself.
- The same 3,938 adjustment applies to the opening 1 Jan 2022 (31/12/21) balance: equity 1,810,414 -> 1,814,352, retained earnings 1,336,922 -> 1,340,860 (H2-23 letter SOCE; note 6.2 says the cumulative effect is as at 31 Dec 2021). A full restated 31/12/21 balance sheet is NOT printed, so the H2-21 column keeps the originally printed H2-21 letter figures (DTA 127,782, RE 1,336,922, equity 1,810,414). Adjust by +3,938 to DTA / total assets / RE / equity if a restated basis is wanted. 30/6/22 (H1-22) is likewise not restated in any document and kept as printed.
- 2023 principal->agent change: H1-23 and H2-23 gross revenue/costs from financial institutions exclude pass-through settlement fees; 2022 and earlier comparatives not restated. Net revenue unaffected.
- H1-22 P&L/CF comparatives in the H1-23 letter equal the H1-22 letter (no change). H2-22 tax-reconciliation presentation changed in H2-23 letter only (total unchanged). The H1-21 letter restated H1-20 only (not in scope).

## 4. Self-checks (script build_S2.py in same folder)
All periods H1-21..H2-23: total assets = total equity+liabilities; total assets = NC + current; NC assets, current assets, equity, NC liabilities, current liabilities subtotals equal sum of lines; total equity + total liabilities = total equity and liabilities; cash central + other banks = BS cash; operating CF lines sum to printed net operating CF; investing and financing subtotals; operating+investing+financing = net change; open + net change + fx = close; close = BS cash; D&A split = cf_da; current + deferred tax = printed income taxes. NO check failed in any period (all differences 0).

## 5. Gaps
- bs_contract_assets_c, bs_borrowings_*, cf_acquisitions, cf_borrowings, cf_dividends, cf_treasury, cf_other_financing, bs_treasury_shares, bs_other_c_liab: no such items in the statements (left empty). cf_wc_other empty before H1-23.
- No Annual Report cross-check (see 1).
- Cash-flow detail: the "Other income/(expense)" non-cash adjustment (840) appears in the H1-23 letter in the H1-23 column (H1-23 adjustments reconcile to cash generated only with it); the H2-23 value is 257; earlier periods have no such line.
