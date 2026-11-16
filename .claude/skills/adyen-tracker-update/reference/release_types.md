# What each release loads, and what is derived

Release files appear in the user's Drive folder: 02 Semi-annual Financial Results (H1 and H2 letters + comparison xlsx), 03 Quarterly Business Updates (Q1 and Q3 only: PDF + comparison xlsx), 01 Annual Reports. Find the newest files with search_files (`parentId = '<folder id>'`, results come 5 per page: follow nextPageToken) or take the ids the user gives.

## Q1 or Q3 business update (PDF + quarterly comparison xlsx)
Periods added: the quarter (e.g. 2026Q3) plus comparatives (same quarter prior year; the file's other columns).
Load: net revenue total and pillars, reported and constant-currency growth, processed volume, POS, volumes by pillar and POS by pillar, FTEs (plus acquired FTEs from the text), KPIs in text (terminals, platform business customers, platform customers over EUR 1bn, UC customers in multiple regions and across channels) and the year-ago values they imply.
Derive: nothing else; Q2 and Q4 come with the half-year release.
Guidance: copy statements verbatim into the report; the user decides about the Guidance tab.

## H1 letter (+ half-yearly comparison xlsx with a quarterly sheet)
Periods added: 2026H1 and the quarters Q1 (check), Q2 (printed in the quarterly sheet), prior-year comparatives.
Load: income statement, non-IFRS table (EBITDA, CapEx lines, FCF lines), pillars, volumes, transactions, FTEs and FTEs by office, regional net and gross revenue (if printed), balance sheet (30 June), cash flow (six months), EPS and shares, tax note (current / deferred / ETR), revenue timing, D&A split, OCI, restricted cash (other banks / central banks), KPIs.
Derive: Q2 = H1 - Q1 for flows if the quarterly sheet does not print it; Q2 stocks = half-year value (formulas already in the sheet).

## H2 letter / annual report (+ comparison xlsx)
Periods added: 2026H2 and 2026FY and the quarters Q3 (check) and Q4 (printed in the quarterly sheet, else H2 - Q3).
Load: as for H1 but the H2 statements are stand-alone six months (cash flow, income statement); the balance sheet is at 31 December. FY columns are formulas (H1 + H2 for flows, H2 for stocks): do not write them, except FY items that are only printed annually (full-stack share, volumes where the comparison file prints the full year: write them and note).
Annual-report-only items (tax split, wage sub-lines, finance-result components, NPS, merchant concentration): if the user supplies the annual report pages, load them; otherwise leave blank.
Check the comparison file's FY column against H1 + H2: differences are rounding or restatement.

## Always
- Prior-period columns in every file are compared with stored values (compare_release.py): differences beyond rounding are restatements and need the user's decision, then an overwrite with a cell note and a line in Sources (restatement log).
- After the new period columns exist and are loaded, review the analysis tabs: new columns are copied from the previous column (new_period.py analysis mode).
- Update README (status line) and Sources (one row per document used).

## Adding the period columns (before loading)
Data tab blocks: halves D:V (spacers W,X), full years Y:AJ (spacer AK), quarters AL:BX (spacer BY), flags column after that. Letters move when columns are inserted: always take positions from the fresh dump (build_dump.py prints the latest quarter column).
Order for a half-year release (e.g. H2-26): add 2026H2 (half block), 2026FY (FY block), 2026Q3 if missing and 2026Q4 (quarter block), one column at a time, re-dumping after each insertion (the positions to the right shift). `new_period.py data` builds the requests; analysis tabs get the same period with `new_period.py analysis` (TPV-NR: halves block F:X (spacer Y), FY Z:AK, quarters AM:BY; FTE same; OPEX and Profitability have halves and FY only). Row 4 label format there: `2H26A`, `FY26A`; quarters `Q4-26`.

Tested so far (dry run on a Drive copy): adding a quarter column (Data, TPV-NR, FTE) and loading Q3-26 and H1-26 values. Adding a half-year or full-year column (insert at the spacer before the FY block; FY SUMIFS ranges already include the spacer column) has been generated but not exercised on a live sheet: check the first FY/half insertion carefully (FY formulas and flags range).
