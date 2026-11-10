# Step 5 – Statements and KPIs (playground sheet, Data tab)

Backup: `Adyen metrics tracker_CLAUDE_backup_before_step5` (1KlmJJmA5xddDx5QEhd4XZr5krW8O61xWNxeKjaSRIJc).

## New rows (103 inserted at row 198; checks moved down to 301+)
- 198-212 Operating KPIs: net revenue YoY (formula, all periods), YoY constant currency (quarterly, as printed), POS share (formula), transacting terminals (UC, Platforms, total), Platforms business customers, Platforms customers > EUR 1bn, UC customers in multiple regions / across channels at scale, mid-market merchants, FTE net new (formula), acquired (Q3-26 399), underlying (formula). Half-year, FY (stock = H2) and quarterly columns; Q2/Q4 quarter values point to the half-year value.
- 214-253 Balance sheet (39 lines incl. memo cash split, restricted cash, shares). H1-17 to H1-26 plus FY2015/FY2016 year-ends (Z:AA); FY2017+ = H2 value (formula).
- 255-283 Cash flow statement (28 lines). Halves; FY = H1 + H2 (formula).
- 285-299 EPS, shares, tax current/deferred/ETR, revenue timing, D&A split, OCI.
- Checks rows 338-349 (balance sheet foots; subtotals; cash flow sums; cash roll; closing cash = balance sheet cash). All within tolerance; flags total unchanged at 8.

## Sources
Half-year letters H1-18…H1-26 and comparison files (S1-S3 notes and TSVs in `08_step5_sources/`). Annual reports 2022-2025 were compressed by the user but the extractors still worked from the letters, which print the full IFRS statements; AR cross-checks not performed. H1-26 read from page images (scrambled text layer). KPIs from business updates and letters (see 02 plan, section 3.1).

## Known limits
- Balance sheet basis mixed for 2018-H1-20 (restated year-ends, original half-year ends) and 31/12/21, 30/6/22 not IAS-12 restated. See note on B214.
- 2018 cash flow, tax split and EPS on original basis. EPS/ETR blank for H1-19 and H1-20 restated.
- Tax split, ETR blank for H2-24 and H2-25; borrowings, dividends, treasury shares blank (not disclosed).
- Terminals: new total basis from H1-26 does not reconcile to UC + Platforms.
- Platforms customers > EUR 1bn: H2-25 31 vs Q3-25 31 and H1-25 32 to be verified. UC across channels H2-25 left blank (596 was a misread).
- D&A cash-flow total differs from income statement by 1k in some periods (rounding); FY15/16 balance sheets only to EUR 0.1m.
- Quarterly KPI cells typed in blue only on half-year columns (quarter typed cells keep default colour).
