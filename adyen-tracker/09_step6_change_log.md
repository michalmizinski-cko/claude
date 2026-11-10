# Step 6 – Analysis tabs (playground sheet)

Backup: `Adyen metrics tracker_CLAUDE_backup_before_step6` (1nlr6eYTcCeDtRdhJeFSoYksL-dOkQoMUr5bsUob5o-k).

## Rewiring (TPV-NR, OPEX, Profitability)
- Every fixed link `=Data!D7` (about 3,000 cells) replaced by a lookup: `INDEX(Data!A1:CB1000, MATCH(<key in column C of the row>, Data!A:A), MATCH(<period key in row 3 of the column>, Data row 1))`.
- New helper cells: column C holds the Data metric key for each linked row (grey, size 8); row 3 holds the period key (`2017H1`, `2025FY`, `2026Q3`) built from the header in row 4.
- Mixed formulas (EBIT margin, per-TPV ratios, per-FTE) use the same lookup for their Data term.
- Adding a period now means adding one column in Data and one header cell per analysis tab, not editing links.
- Regression: all values in A:AK of the three tabs compared before and after: 0 differences; 0 error cells.

## FTE tab (new)
- Built from OPEX section 2.4 (rows 167-450, moved with their formulas); OPEX per-FTE row now points to FTE!row 8. OPEX section 3 moved up 284 rows. Values identical to the old OPEX FTE block (diff 0).
- Quarterly columns for total FTE with QoQ and YoY.

## Quarterly columns (TPV-NR, FTE)
- AM:BY = Q1-17 to Q3-26, same lookup mechanism; HoH rows are QoQ, YoY rows compare with the same quarter a year earlier (4 columns back); blank where the metric was not published.
- TPV-NR: total volume, pillar volumes and their online/POS split (row 96-149), net revenue, take rate (net).
- New row 246 in TPV-NR: net revenue growth YoY, constant currency (as printed), quarterly only.
- Profitability and OPEX have no quarterly columns: Adyen publishes no costs, EBITDA, CapEx or cash flow by quarter after 2018.

## Not done / next
- Gross revenue and gross take rate have no quarterly view (not published).
- Constant-currency growth by pillar and region (Q1-26 and H1-26 letters) not loaded.
- Prague office row still absent from the FTE list.
