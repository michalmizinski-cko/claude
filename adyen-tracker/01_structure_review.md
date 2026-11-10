> **Superseded in part by `02_revised_findings_and_plan.md`** (error list, disclosure gaps, structure and sequence updated after reading all Drive documents; the Balance sheet & cash tab was dropped).

# Adyen metrics tracker: structure review and recommendations

Scope: review of the playground copy "Adyen metrics tracker_CLAUDE" (all 7 tabs), checked against three source files: the H1 2026 Shareholder Letter, the Q3 2026 Business Update and the Q3 2026 Quarterly Comparison (xlsx). Nothing has been changed in the file.

---

## 1. How the file works today

| Tab | What it holds | How it is built |
|---|---|---|
| **Data** | ~150 metric rows: volumes, gross revenue (by type, by region), the income statement, non-IFRS measures (EBITDA, CapEx, FCF) and FTEs by office | Half-year columns D:V (H1-17 to H1-26). FY columns Y:AJ (FY14 to FY25), calculated with `SUMIFS` on the year label in row 4. FTEs take the H2 value. Source-citation matrix in AM:BN. |
| **Fin Highlights** | Management email summary. Quarterly block (rows 31-49) sits under the summary. | Feeds from *Quarterly Overview* and *H1-26 Financials* |
| **TPV-NR** | TPV, pillar volumes, gross and net revenue, geography, take rate; HoH and YoY | Pulls Data cell by cell (`=Data!V22`), with a fixed one-column offset |
| **OPEX** | Opex lines, employee benefits, FTEs by office (rows 167-449), other opex detail | Same pattern; FY columns are partly hard-wired `SUM(T:U)` |
| **Profitability** | EBITDA, EBIT, net income, FCF and conversion | Same pattern |
| **Quarterly Overview - H2-25** | Adyen's quarterly comparison, pasted: Q1-23 to Q2-26 | Typed values, newest first, several stored as text |
| **H1-26 Financials** | Adyen's half-year comparison, pasted | Typed values; the H1 2026 column is empty |

Dependencies: only **Fin Highlights** references *Quarterly Overview* (152 references) and *H1-26 Financials* (11). Data, TPV-NR, OPEX and Profitability do not reference any of the three tabs you want to remove. They can be deleted safely in this order: Fin Highlights, then the other two, after their data has moved into Data.

What works well and should stay:
- One input tab (Data) with analysis tabs that only read from it.
- Annual figures derived by formula from halves (`SUMIFS` on the year label), with FTEs on a period-end basis.
- Consistent analysis blocks: value, % of parent, HoH, YoY.
- Cash and P&L signs follow the statements (costs negative).

---

## 2. Errors to fix first (independent of the restructure)

| # | Where | Issue | Effect |
|---|---|---|---|
| 1 | OPEX `AK96`, `AK144` (FY25A) | `=SUM(U96:V96)` adds 2H24 and 1H25. FY25 should be `V:W`. | Wages and salaries FY25 show (630,553) against the correct (651,577) in `AK16`. Social security shows (99,253) against (104,610). |
| 2 | Data `AJ23` (Unified Commerce volume, FY2025) | Empty | In TPV-NR FY25A: TPV `AK96` = 952,800 against 1,394,300; UC YoY `AK109` = (100%); `AK114`/`AK122` show `#DIV/0!` |
| 3 | Data `AI23` (UC volume, FY2024) | Typed 334,800 rather than the `SUMIFS` formula. H1+H2 in the row is 334,900. | TPV-NR `AJ96` = 1,285,800 against 1,285,900 |
| 4 | Data rows 74-77, 80-81, 109-112, columns S (H2-24) and U (H2-25) | Only the subtotal is typed for H2 (rows 73, 79, 108). Sub-lines are blank, and `S75`/`U75` evaluate to 0. | FY24/FY25 sub-line totals count H1 only. Example: FY25 salaries `AJ74` = (302,528) while total wages are (651,577). OPEX employee-benefit detail (rows 98-164) stops at FY23. |
| 5 | Data row 32 (number of transactions) | Stops at H2-24. H1-25 (15.7bn), H2-25 (18.3bn) and FY25 (34bn) are in *H1-26 Financials* but not in Data. | Gap. The metric is not disclosed in the H1 2026 letter, so it looks discontinued. |
| 6 | Data vs Adyen's latest comparatives | H2-24 UC volume 194.4 vs 194.2; H2-24 POS volume 136.9 vs 137.1; FY24 POS 232.5 vs 232.7; FY25 Digital 744.3 vs 744.2 | Small restatement or rounding differences. Needs a restatement policy (see section 5). |
| 7 | OPEX rows 453-545 | The other-opex detail has no rows for *Bad debts and provisions* (16,064) or *One-off acquisition costs* (5,971), which Data rows 96-97 carry. | The OPEX subtotal (207,723) does not tie to Data (229,758). Prague FTEs (8) are also missing from the OPEX office list. |
| 8 | Data `W146` / `X146` | A typed 553363 and a formula sit in the spacer columns | Stray workings that will be caught by any future SUM over the row |
| 9 | Data source matrix AM:BN | Citations stop at FY22 / 2H22 | Nothing from 2023 onwards is traceable |
| 10 | Labels | Row 142 should read *Purchases of plant and equipment, excluding POS rental terminals* (63,000; the cash flow statement shows 68,394). Typos: "Miscallaneous", "contribition". Row 149 has no unit. | The difference matters once the cash flow statement is added |
| 11 | Data rows 135-139 (*Adjusted EBITDA*) | The only adjustment is the 2016 Visa gain, so Adjusted EBITDA equals EBITDA from 2017. | Adyen now reports *EBITDA margin excl. one-time transaction costs* (H1 2026: 50% vs 49% reported). Repurpose the row for that. |
| 12 | *Quarterly Overview* | Values stored as text ("22 %", " 301.0 ", "—"). Q2-26 TPV is 421.7 in row 23 but 421.8 in row 34. | Moves into Data as clean numbers |
| 13 | *H1-26 Financials* | The H1 2026 column is empty and the header reads "years ended December 31, 2025". It is really an H2-25 paste. | Moves into Data. All H1-26 figures in Data column V already tie to the H1 2026 letter. |

I checked Data column V (H1-26) against the H1 2026 letter: the income statement, revenue by type, geography, pillars, opex lines, personnel sub-lines, other financial results, CapEx, lease payments and FTEs by office all agree. There is one rounding note: the letter prints the EMEA FTE total as 3,274, while its own office figures sum to 3,275, which is what Data shows. Group FTEs are 5,020 in the letter and 5,021 in Data for the same reason.

---

## 3. What Adyen discloses that the tracker does not capture

From the H1 2026 letter and Q3 2026 update:

**Operating KPIs**
- Transacting terminals: 838K at H1-26 (+27% YoY); 878K at Q3-26 (+25%).
- Unified Commerce customers processing across channels at scale: 486 at H1-26; 499 at Q3-26.
- Platform customers processing more than €1bn: 37 at H1-26 (32 a year earlier); 46 at Q3-26 (37 QoQ, 31 YoY).
- Active business customers (Platforms): 293K at H1-26 (+51%); 312K at Q3-26 (+48%).
- Reported YoY growth and constant-currency growth for net revenue in total, by pillar and by region. Example for H1-26: Digital 13% / 15% CC; North America 23% / 30% CC.
- Pillar volume growth rates, and POS share of volume.

**Financial statements**
- **Balance sheet:** about 30 lines, at June 30 and December 31.
- **Cash flow statement:** about 40 lines, half-yearly.
- **Changes in equity:** low priority.

**Notes and per-share data**
- EPS, basic and diluted.
- Weighted-average and outstanding shares.
- Effective tax rate (H1-26: 24.44%) and current vs deferred tax.
- Revenue timing (point in time vs over time).
- D&A split: plant and equipment 45,610; right-of-use 30,019; intangibles 1,566.
- Lease liability roll-forward.
- Own funds / CET1 (5,310,640).
- Cash at central banks vs other banks.
- Cash excluding merchant liabilities: €4.9bn, about €4.6bn net of acquisitions.
- Fixed Salary shares expense.

**Team**
- Net new FTEs, split underlying vs acquired. In Q3-26: +177 underlying and +399 from Talon.One/Orb, for 5,596 in total.

**M&A**
- Talon.One: €750m preliminary consideration.
- Orb: $335m preliminary consideration.
- Both closed July 1, 2026, and are consolidated from Q3-26.
- Prepaid consideration of €655.2m sits on the balance sheet.
- About 1pp contribution to 2026 growth.
- **Implication:** organic vs inorganic needs flagging from Q3-26.

**Guidance**
- None of it is tracked today. It changed materially at Q3: the 2026 EBITDA margin is now 50%, and the medium-term objective of above 55% by 2028 has been discontinued.

**Metrics that appear discontinued** (keep the history, mark the rows as discontinued, collapse them in a group)
- Full-stack acquiring % (last value H1-24).
- Gross revenue by geography (last H2-24).
- Number of transactions (last H2-25).
- The old Enterprise/Mid-market volume split (last H2-21).

---

## 4. Recommended structure

### 4.1 Tab list

| # | Tab | Change |
|---|---|---|
| 1 | **README** (new) | Purpose, period conventions, units, sign convention, colour legend (blue = typed input, black = formula, green = cross-tab link), update checklist per release type (Q1/Q3 update, H1 letter, H2/annual letter) and change log. |
| 2 | **Data** | Restructured as in 4.2. Becomes the single store for quarterly, half-year and annual data, including the three statements. |
| 3 | **Guidance** (new) | One row per guidance item per publication date: metric, period targeted, low, high, wording, date given, superseded by, outcome vs actual. Lets you see how guidance moved (e.g. 2026 EBITDA margin: "1pp below 2025" at H1, then "50%" at Q3). |
| 4 | **TPV-NR** | Keep. Add quarterly columns, CC growth, and the new KPIs (terminals, customer counts). Collapse the discontinued disclosure sections into groups. |
| 5 | **OPEX** | Keep the cost analysis and move FTEs out. Add the new opex lines and opex per average FTE. |
| 6 | **FTE** (new, your suggestion) | FTE by region and office, net new joiners split underlying vs acquired, revenue and EBITDA per FTE, employee cost per average FTE. Quarterly group FTE (disclosed every quarter) next to the half-year office split. |
| 7 | **Profitability** | Keep. Add EBITDA excl. one-offs, EPS, ETR, and FCF vs the cash flow statement. Consider ROE. |
| 8 | **Balance sheet & cash** (new, optional) | Analysis of the new statements: merchant float (payables to merchants vs cash), own funds, cash excl. merchant liabilities, working capital, CapEx as % of net revenue against guidance. |
| 9 | **Sources** (new) | One row per document loaded: period, document title, publication date, date loaded, loaded by, pages used, notes (restatements, new or discontinued metrics). Replaces the AM:BN matrix. |
| — | Fin Highlights, Quarterly Overview - H2-25, H1-26 Financials | Delete, once their data is in Data and checks tie. |

### 4.2 Data tab layout

**Columns:** three period blocks. Each column carries helper header rows:
- period key (e.g. `2026Q3`, `2026H1`, `2026FY`)
- period type (Q/H/FY)
- fiscal year
- half
- quarter
- period-end date
- status (Reported / Derived)

| Block | Range | Notes |
|---|---|---|
| Quarterly | Q1-23 onwards (the first quarter in your quarterly data) | Only the rows Adyen discloses quarterly: net revenue (total, pillars), YoY and CC growth, volumes (total, POS, pillars incl. POS), FTEs, terminals, customer KPIs |
| Half-year | H1-17 onwards (as today) | For volume and net-revenue rows: `H = Q1+Q2` and `H2 = Q3+Q4`, with a check row against the half-year disclosure |
| Annual | FY14 onwards (as today) | `SUMIFS` from halves for flows; H2 value for stock items (balance sheet, FTEs, KPI counts) |

**Rows:** sections in a fixed order, each with a stable key in a hidden column A (e.g. `nr_total`, `vol_pos`, `bs_cash`). Later formulas and the skill can then find a metric by key rather than by row number.
1. Operating KPIs (volumes, POS, pillars, terminals, customers, transactions)
2. Income statement (as today, rows 34-120)
3. Net revenue breakdowns (pillar, geography, reported and CC growth)
4. Cost detail (personnel sub-lines, other opex lines incl. the two new ones)
5. Non-IFRS (EBITDA, EBITDA excl. one-offs, CapEx, FCF, conversion)
6. Balance sheet (stock values: H1 column = June 30, H2 and FY columns = December 31)
7. Cash flow statement (flows; FY = H1 + H2, or H2 = FY − H1 when only the annual figure is given)
8. Per share and capital (EPS, shares, own funds, ETR)
9. FTEs (group; region; office)
10. **Checks**: pillars = total; Q1+Q2 = H1 disclosed; H1+H2 = FY; assets = liabilities + equity; cash flow movement = change in cash; EBITDA = EBIT + D&A. Each check returns 0 or "OK", and one summary cell flags any failure.

**Analysis tabs** should read Data with a lookup on the period key and metric key, e.g. `=INDEX(Data!$A:$ZZ, MATCH("nr_total",Data!$A:$A,0), MATCH(F$4,Data!$5:$5,0))`, instead of `=Data!V22`. Today every new half-year means inserting a column in four tabs and re-pointing references by hand, which is how bugs 1 and 2 arose. With lookups, adding a period is one new column in Data plus one header cell per analysis tab.

**Sourcing:** each typed value gets a cell note in the form `Source: Adyen H1 2026 Shareholder Letter, p.18`, and each release gets a row on the Sources tab.

---

## 5. Decisions needed from you

1. **Restatement policy.** When Adyen's later comparatives differ from what we hold (e.g. H2-24 UC volume 194.4 vs 194.2), should we (a) overwrite with the latest figure and note the change, or (b) keep the original and add an "as restated" row? I recommend (a), with a cell note. It matches how Adyen presents trends and keeps one number per period.
2. **H2 detail.** Several H2 sub-lines are missing (bug 4). The fix needs the H2/annual letters, which are outside the files you shared. Should we derive H2 as FY minus H1 when the annual report is loaded, or leave them blank until then?
3. **Units.** Volumes are in €m today, P&L in €k, and Adyen's quarterly file uses €bn and €k. I suggest keeping €k for all money items and €m for volumes, and converting on load.
4. **History depth for quarterly data.** Start at Q1-23, which matches the quarterly data you hold, or earlier?
5. **Summary tab.** With Fin Highlights gone, would a one-page "latest period" view be useful (latest quarter and half, with YoY and vs guidance), or not needed?

---

## 6. Suggested sequence

1. Fix bugs 1-3, 7 and 8 (formula and link errors, no new data needed).
2. Add the period-key header rows and metric-key column to Data. Add the quarterly block and move in *Quarterly Overview* data as numbers.
3. Add the balance sheet, cash flow, KPI, per-share and checks sections to Data. Load H1-26 from the letter, and H1-25 / Dec-25 comparatives where the letter gives them.
4. Point the analysis tabs at Data via lookups. Split FTE out of OPEX.
5. Create the README, Guidance and Sources tabs.
6. Delete Fin Highlights, Quarterly Overview and H1-26 Financials after the checks tie.
7. Load Q3 2026 (all fields below), as the first test of the update process the skill will automate.

Q3 2026 data available to load:

| Metric | Q3 2026 | Q3 2025 |
|---|---|---|
| Net revenue (€k) | 738,122 | 598,365 |
| YoY growth / CC growth | 23% / 22% | 20% / 23% |
| Digital / Unified Commerce / Platforms net revenue (€k) | 387,403 / 250,482 / 100,237 | 334,958 / 194,791 / 68,616 |
| Processed volume (€bn) / of which POS | 451.1 / 103.8 | 346.9 / 79.5 |
| Digital volume / of which POS (€bn) | 235.5 / 0.1 | 183.7 / 0.1 |
| Unified Commerce volume / of which POS (€bn) | 135.0 / 78.0 | 111.1 / 62.7 |
| Platforms volume / of which POS (€bn) | 80.6 / 25.7 | 52.1 / 16.7 |
| Total FTEs | 5,596 (+177 underlying, +399 acquired) | 4,654 |
| Transacting terminals | 878K (+25% YoY) | |
| UC customers at scale / Platform customers above €1bn / Active business customers | 499 / 46 / 312K | – / 31 / – |
| Pillar net revenue growth (reported / CC) | Digital 16% / 14%; UC 29% / 27%; Platforms 46% / 44% | |

Q3 2026 guidance:
- 2026 net revenue growth: 21-23% CC.
- 2026 EBITDA margin: 50%.
- Medium-term EBITDA objective: discontinued.
- CapEx: 7% of net revenue in 2026, returning towards historical levels post-2026.
- Net new FTEs in 2026: 1,000-1,100 including acquisitions; 550-650 underlying.
