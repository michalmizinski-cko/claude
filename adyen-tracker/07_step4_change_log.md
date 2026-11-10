# Step 4 – Quarterly block (playground sheet, Data tab)

Backup: `Adyen metrics tracker_CLAUDE_backup_before_step4` (1hI71C--3HmkN7H00BqomeqZISLntQ-klHTx_L1nya_E).

## Layout
- 41 columns inserted before the old flags column (after FY2025). New layout: AK spacer | **AL:BX = Q1-17 … Q3-26 (39 quarters)** | BY spacer | CA flags | CB onwards old sources matrix.
- Headers: row 1 key (`2026Q3`), row 3 quarter no. (`"Q"0`), row 4 fiscal year, row 5 label, row 6 quarter-end date (formula).
- Stored in euros; same display formats as the half-year columns.

## Rows loaded
Net revenue (57), pillar net revenue Q1-24+ (60–62, total row 59 = formula), TPV (7), pillar TPV Q3-22+ (22, 23, 26), POS total (30) and pillar POS (25, 28), transactions Q1-17/Q1-18 (32), EBITDA (129), net income Q1-17…Q2-18 (120), FTE (155), take rate (71), pillar-sum rows 20/21 and online rows 24/27 as formulas.
Quarterly KPIs (terminals, customers, etc.) wait for step 5, when their rows are created.

## Sources and derivations
- Q1-17, Q2-17, Q1-18, Q2-18: H1-18 quarterly comparison (original basis).
- Q4-18R, Q4-19R, Q4-20: H2-20 file "Q4" sheet (EUR m, 1 decimal). Q3 = H2 − Q4 (±50k precision).
- Q3-22: 2023-Q3 comparison file. Q4-22 = H2-22 − Q3-22.
- Q1-23…Q2-26: former "Quarterly Overview - H2-25" tab, overlaid with printed values from the 2025-Q1 xlsx where they conflicted (Q2-24, Q3-24, Q4-24 net revenue and Q2-24 TPV). Q2-25 net revenue = H1-25 − Q1-25 = 558,847 and Q4-25 = 672,328 so that Q3+Q4 = H2-25; Q2-26 TPV 421.8bn so that Q1+Q2 = H1-26.
- Q3-26: Q3-26 business update and comparison file.
- FTE: Q2/Q4 are formulas pointing to the half-year period-end; Q3-23 = Q2-23 + 175 (Q3-23 update).

## New checks (rows 221–233, flags in CA, total CA218)
Q1+Q2 = H1 and Q3+Q4 = H2 for net revenue, TPV, three pillar volumes, POS, three pillar net revenues, EBITDA, net income; quarterly pillar-sum checks.
Result: 3 new accepted flags, all Q1+Q2-18 vs H1-18 (original vs restated basis): net revenue −9,273, EBITDA −9,273, net income −7,473 (EUR k). Accepted flags D219 = 8; D219 note updated. D2 shows "Checks: OK (8 known source-rounding flags)".
Volume rounding differences of EUR 0.1bn do not flag (tolerance 0.15bn).

## Verification
0 error cells in Data, TPV-NR, OPEX, Profitability. Half-year/FY data untouched (insert was after AJ).
