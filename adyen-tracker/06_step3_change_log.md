# Step 3: Data foundation (playground file)

File: "Adyen metrics tracker_CLAUDE". Backup before the step: "Adyen metrics tracker_CLAUDE_backup_before_step3" (same Drive folder). The production tracker was not touched. No rows or columns were inserted, so every cell address quoted in the earlier documents is still valid; new content sits in row 1, row 6, column A and rows 198 to 219.

## Result in one table

| Check | Result |
|---|---|
| Stored unit | All amounts and volumes now stored in euros; transactions stored as counts |
| Display | Unchanged: 21,615 displayed cells on Data, TPV-NR, OPEX and Profitability show exactly what they showed before the conversion (compared cell by cell, 0 differences) |
| Scale check | Every numeric cell on the four tabs (18,383) changed by exactly 1, 1,000, 1,000,000 or 1,000,000,000 times; no other ratio occurred |
| Error cells | 0 in the whole file (all 7 tabs) |
| Untouched tabs | Fin Highlights, Quarterly Overview and H1-26 Financials have no changes (they hold their own typed data) |
| Checks section | 16 checks; 5 flags, all known source rounding (documented in a note) |

## What changed

**1. Values converted to euros (Data tab).** 973 typed numbers in rows with unit EUR k (x 1,000), EUR m (x 1,000,000) or transactions in bn (x 1,000,000,000; 6 cells). Formulas were left alone, so sums and links followed automatically. Example: H1-26 TPV 803,800 (EUR m) is now 803,800,000,000; H1-26 net revenue 1,302,922 (EUR k) is now 1,302,922,000.

**2. Formulas that carried unit constants were simplified** (find and replace on the formula text; counts matched exactly): 30 take-rate formulas on Data, 60 gross and net take-rate formulas on TPV-NR and 663 "% of TPV" formulas on OPEX. They no longer multiply TPV by 1,000 (for example `=V57/(V7*1000)*10000` is now `=V57/V7*10000`). Margin formulas on Profitability were already unit-free.

**3. Display formats.** 308 rows (Data 100, TPV-NR 103, OPEX 80, Profitability 25) got comma-scaled number formats that show the same figures as before:
- EUR k rows: `_(#,##0,_);(#,##0,)` (thousands)
- EUR m rows (volumes): `_(#,##0,,_);(#,##0,,)` (millions)
- transactions: `#,##0.0,,,` (billions)
- per-FTE cost on OPEX: `#,##0.0,` (thousands, one decimal)
The unit label in column C is the display unit, explained in a note on `C5`.

**4. Header rows and keys on Data.**
- Row 1: period key (`2026H1`, `2025FY`), used to find a column. Row 6: period end date (30 June or 31 December).
- Column A: a metric key on every data row (143) and every check row (16), 159 unique keys, e.g. `tpv_total`, `netrev_digital`, `fte_emea_amsterdam`. Map saved as `05_data_metric_keys.tsv` (row, key, label, display unit, stored as, section).
- `D2` shows the checks status.

**5. Labels made unambiguous (29 rows).** Examples: the two "Online" and two "POS" rows under Unified Commerce and Platforms are now "TPV - Unified Commerce - Online" and so on; the gross and net regional rows carry "Gross revenue -" or "Net revenue -" prefixes; share-based pay lines say "Share-based compensation - Equity-settled"; "Other" in the FTE block is "Other offices (incl. rounding to printed total)"; "Sao Jose" is "Sao Jose dos Campos". Formulas refer to cells, not labels, so nothing else moved.

**6. Checks section (rows 198 to 219).** Differences by period, blank where not applicable:
- Net revenue: pillars vs total; regions plus the unallocated restatement vs total.
- Gross revenue: regions vs total.
- Wages, social security and share-based pay: sub-lines vs totals; other financial results: components vs total.
- Volumes: pillar TPV vs printed total (row 20); pillar POS vs total POS.
- Full year vs sum of halves for TPV, Digital, Unified Commerce, Platforms, POS volume, net revenue and net income.
Tolerances are inputs (`D199` EUR 1,500 for amounts, `D200` EUR 150 million for volumes). Column AL counts flags per check; `AL218` totals them; `D219` holds the accepted count (5).

The five accepted flags: net revenue regions FY2015 (50k) and FY2016 (15k) and gross revenue regions FY2016 (39k), because the prospectus gives those years in EUR m with one decimal; POS volume pillars H2-24 and FY2024 (0.2bn), where Adyen's printed total POS differs from the sum of the pillar lines. A higher count means a new difference.

**7. One missing formula found by the checks:** `AF113` (FY2021 "Loss on redemption") was blank, so FY2021 other financial results did not add up by 138k. Added.

## Where I departed from the plan

- No "period type" and "status" header rows. The type is in the key (H1, H2, FY, later Q) and cell status is already carried by the colour convention (blue input, black formula) and the notes, so a column-level status row would say less than that. Say if you want it anyway.
- Column A is 150 px wide and grey, not hidden, so the keys can be audited.

## For step 4 (quarterly block)

Period keys will use the same pattern (`2026Q3`). The check rows can be extended to the quarterly columns (Q1 + Q2 = H1, Q3 + Q4 = H2). Volumes and amounts must be entered in euros (EUR k x 1,000; EUR m x 1,000,000; EUR bn x 1,000,000,000) and format rows already display thousands and millions.
