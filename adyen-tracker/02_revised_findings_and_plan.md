# Adyen metrics tracker: revised findings and plan of next steps

Status: analysis only. Nothing has been changed in either Google Sheet. The playground copy ("Adyen metrics tracker_CLAUDE") is the default edit target from here on.

This document replaces the error list, the disclosure-gap section, the structure and the sequence in `01_structure_review.md`.

---

## 0. Decisions already taken (applied below)

| # | Decision | How it is applied |
|---|---|---|
| 1 | Restated figures: overwrite, with a note | Every overwritten cell gets a note: old value, new value, source document and page. A restatement log lives on the Sources tab. |
| 2 | Derive any period Adyen did not publish if the reports allow it | Derived cells are marked as "Derived" in a status row and keep a formula showing the derivation (e.g. `=FY - H1`). |
| 3 | All amounts stored in euros, displayed in thousands by number format; per-share data stays in euros per share | Inputs are multiplied up on load (EUR k x 1,000; EUR m x 1,000,000; EUR bn x 1,000,000,000). Counts (FTEs, customers, terminals, transactions) are stored as counts. Format `#,##0,` shows thousands. |
| 4 | Quarterly history as early as the documents allow | See section 4: sparse before Q1-23, continuous from Q1-23. |
| 5 | No one-page summary | Dropped. |
| 6 | No "Balance sheet & cash" tab | Dropped. Balance sheet and cash flow data live in the Data tab only. |

---

## 1. What was read, and the limits

53 documents in the Drive folder: 8 annual reports (FY2018 to FY2025), the 2018 IPO prospectus, 17 shareholder letters (H1-18 to H1-26), 14 half-year comparison files, and 14 quarterly files (7 business updates and 7 quarterly comparisons, Q3-23 to Q3-26). Each document was compared with the tracker's current values. Source quotes and page references are in `scratchpad/extract/` (one notes file per reader, plus `G_quarterly_series.tsv`).

**Limits you should know about**
- **Annual reports are only partly read.** The Drive connector cuts text off at roughly page 80 of about 220. The audited statements and notes of AR2019, AR2020, AR2021, AR2023, AR2024 and AR2025 were not readable (AR2018 was read in full; AR2022 was read in full by downloading the PDF, which failed for AR2023 and crashed the connector for AR2024 and AR2025). The prospectus is readable to page 77 only.
  - This matters less than it sounds: each H2 letter contains the full stand-alone H2 statements and the year-end balance sheet. What is lost is audited cross-checks and a few notes (see section 8, input 1).
- **Garbled files.** The Drive copy of the H1-26 letter and the 2023-Q3 business update PDF have scrambled text. (I read the H1-26 letter from your upload instead; the 2023-Q3 numbers come from its spreadsheet.) Charts in many letters lost their labels, so some office-level FTE figures and chart-only KPIs could not be read.
- **Missing or mis-filed files.**
  - No comparison spreadsheets for H2-22, H1-23, H2-23 and H1-24 (the letters carry the same tables).
  - `2024-Q3_Adyen_quarterly-comparison.xlsx` actually contains Q3-25 vs Q3-24, so there is no Q3-24 vs Q3-23 comparison. Q3-24 figures come from the 2025-Q1 file instead.
  - There is no Q1-23 business update (Q1-23 figures come from the Q1-24 file).
  - `2020-H1_Adyen_Comparison.xlsx` is a third-party Adyen vs Checkout.com sheet; the Checkout.com figures are unsourced and must never be loaded.
  - The 2024-Q1 and 2026-H1 comparison files contain stray analyst calculation cells (e.g. "Jefferies based", Cash App figures). These are not Adyen disclosures.
- **Not checked:** FY2014 (no document covers it), most of the 2017 half-year detail beyond the H1-18 comparatives, and tracker rows 59-62 and 94-97 for several periods.

---

## 2. Errors to fix first (revised)

Cell addresses refer to the **Data** tab unless another tab is named. "Printed" means the figure in Adyen's own document.

### 2.1 Wrong or inconsistent values

| # | Cells | Problem | Correct value / action |
|---|---|---|---|
| 1 | `K67`, `K68` | H2-20 net revenue for Latin America and Asia-Pacific are swapped (K67 holds 35,888, K68 holds 31,898). The swap flows into FY2020: `AE67` = 64,090, `AE68` = 60,960. | K67 = 31,898 and K68 = 35,888 (H2-21 letter p30; the original H2-20 letter had 31,880). FY2020 becomes 60,100 and 64,950, matching AR2020 p16 (60.1 and 65.0). |
| 2 | Rows 51, 57, 103, 116, 118, 120, 129 and derived rows 71, 133, 146, 151, columns F, G, H, I, J, AC, AD | 2018 to H1-20 profit lines are on Adyen's **restated** basis (Adyen corrected double-booked scheme fees in 2020), e.g. FY2019 net revenue 534,300 vs 496,681 originally printed; FY2018 373,446 vs 348,913. The take rate Adyen printed at the time (e.g. 20.7 bps FY19) therefore differs from the tracker's (22.3). | Keep the restated basis (decision 1). Add a basis note on each affected cell and on the README. Check column J (H1-20) and the 2018 halves against the "Historic figures" sheet in the H1-21 comparison file, which holds the restated half-years for 2018 to 2020. |
| 3 | Rows 64-69, columns F, G, H, AC, AD, I, J | Net revenue by region mixes bases: 2018 and H1-19 are on the original basis, H2-19 and H1-20 are restated, and `AD64` (FY2019 = 517,729) adds original H1 to restated H2, so it matches neither (original 496,681, restated 534,300). Rows 57 and 64 disagree inside the same column. | Load one basis: restated for every period. Restated regional splits for 2018 and H1-19 must come from the H1-21 "Historic figures" sheet or the 2019 comparison files' "Restated" blocks (AR2020 p16 gives FY2019 only in EUR m). Open until that sheet is read (section 7, step 1). |
| 4 | `T7`, `T21`, `U7`, `U21` | H1-25 TPV 649,100 and H2-25 TPV 745,200 are sums of the pillars (row 7 links to row 21). Adyen prints 649.0 bn and 745.3 bn. | Link row 7 to Adyen's printed total; keep the pillar sum as a separate check row. FY2025 stays 1,394.3 bn. |
| 5 | `S23`, `S24`, `AI24`, `M23` | H2-24 Unified Commerce volume 194,400 vs 194,200 printed (H2-24 letter, H2-24 and later comparison files); H2-24 online 79,400 vs 79,200; H2-21 UC volume 73,700 vs 73.6 bn in the H2-23 letter. | Use Adyen's latest printed figure, note the old one. The pillar sum then differs from the total by rounding; the check row shows it. |
| 6 | `S30`, `AI30`, `AJ30`, `AE16`, `AE30` | POS volume: H2-24 136,900 vs 137,100 printed; FY24 232,500 vs 232,700; FY25 311,000 vs 310,900 (comparison file and AR p16; AR p7 says 311.0); FY20 32,300 vs 32.2 bn printed. | Use the printed figures. |
| 7 | `AJ22` | FY25 Digital volume 744,300 vs 744.2 printed (tracker sums rounded halves). | Use printed. |
| 8 | `R155` and offices `R172`, `R174`, `R176`, `R181` | H1-24 FTE total 4,229 (APAC 314; Sydney 50, Melbourne 0, Bengaluru 0) follows the H2-24 letter. The H1-24 letter, the H1-25 letter and the quarterly files all print 4,233 (APAC 318; Sydney 49, Melbourne 1, Bengaluru 4). Adyen gives no reason. | Use 4,233 and the H1-24 office values; note the alternative. |
| 9 | `U155`, `AJ155`, `U157`, `AJ157`, `V155`, `V157`, `J155` | The tracker sums the offices, which is 1 higher than Adyen's printed totals: FY25 4,772 vs 4,771; EMEA 3,171 vs 3,170; H1-26 5,021 vs 5,020 (EMEA 3,275 vs 3,274); H1-20 1,449 vs 1,448 ("Other" 135 vs 134). | Use printed totals and add a check row "sum of offices minus printed total". |
| 10 | `AI74:AI77`, `AI80:AI81`, `AI109:AI112`, `AJ74:AJ77`, `AJ80:AJ81`, `AJ109:AJ112`; `S74:S77`, `U74:U77`, `S80:S81`, `U80:U81`, `S109:S112`, `U109:U112` | The FY sub-lines hold H1 only because the H2 columns have just the subtotal (rows 73, 79, 108) and hard zeros in `S75`, `U75`, `S110`, `U110`. Example: `AJ74` = (302,528) while `AJ73` = (651,577). | Fill H2 by derivation where the documents allow (section 2.3); mark the rest "not disclosed" instead of zero, and make the FY formula refuse to sum a partial set. |
| 11 | `AE141`, `AE142`, `AE146` | FY2020 CapEx 21,860, purchases of P&E 17,065 and FCF 371,181 are sums of the halves. Adyen prints CapEx 21,892, P&E 17,097; FCF 371,149 (AR2020 p18 shows 371.1). The source itself is inconsistent: H2-20 P&E is 12,012 in the non-IFRS tables and 12,044 in the cash flow statement. | Use the printed FY figures; note the source inconsistency. |
| 12 | `S142`, `AI142`, label of row 142 | Row 142 is labelled "Purchases of plant and equipment" but holds the CapEx-basis figure (excludes POS rental terminals, since 2024; Adyen says comparatives unaffected). Cash-flow purchases of P&E are higher: H2-24 57,430 vs 47,233; H2-25 77,906 vs 68,921; H1-26 68,394 vs 63,000. | Rename the row "Purchases of P&E, excluding POS rental terminals" and add a separate row for the difference (POS rental terminal purchases) from the cash flow statement. |
| 13 | `I109`, `J109`, `I114`, `AD114` | Exchange gains: H2-19 1,466 vs 1,467 printed; H1-20 (1,553) vs (3,193) printed. The tracker nets the "Other" line (-1 and 1,640) into the line above and leaves row 114 blank; `AD114` is -196 vs -197. | Load exchange gains and "Other" as printed. |
| 14 | `AC48`, `AC49`, `F45`, `G45`, `F69`, `G69`, `F114`, `D73`, `D79`, `E73`, `E79` | One-unit differences against the printed statements (the tracker was forced to foot). | Enter printed values; let the check rows show the rounding. |
| 15 | `D17`, `E17`, `AB17` | Mid-market volume for 2017 is 0. Adyen says "in 2017 we did not differentiate mid-market volume". | Blank, not zero. |
| 16 | `AJ23` (empty), `AI23` (typed 334,800) | FY25 Unified Commerce volume is missing, which breaks TPV-NR (FY25 TPV 952,800 instead of 1,394,300; UC growth -100%; `#DIV/0!` in `AK114` and `AK122`). `AI23` is the printed FY24 figure but does not equal the sum of its halves (334.9). | `AJ23` = 441,500,000,000 EUR (printed 441.5 bn). Make FY pillar rows follow one rule (printed figure, with a rounding check). |
| 17 | Rows 34-49 (gross revenue and costs from financial institutions) across 2022/2023 | From 1 Jan 2023 Adyen presents settlement fees net (principal to agent), so gross revenue and costs fall by about EUR 3 bn per half (H1-22 gross 3,947,481 vs H1-23 853,550; settlement fees 3,641,350 vs 485,582). Net revenue is unaffected and 2022 was not restated. Nothing in the tracker flags this, so gross take rate and gross growth rates across the break are meaningless. | Add a basis flag from H1-23 on, blank out cross-break growth in TPV-NR section 2 and the gross take rate, and note it. |

### 2.2 Formula and structure errors

| # | Where | Problem |
|---|---|---|
| 18 | **OPEX** `AK96`, `AK144` | `=SUM(U96:V96)` adds H2-24 and H1-25 (FY25 should be `V:W`). Wages show (630,553) vs (651,577) in `AK16`; social security (99,253) vs (104,610). |
| 19 | **OPEX** rows 453-545, 169 and office list | Other-opex detail has no rows for "Bad debts and provisions" (16,064) or "One-off acquisition costs" (5,971), so the subtotal (207,723) does not tie to Data (229,758). Prague (8 FTEs) is missing from the office list. |
| 20 | **TPV-NR** and **OPEX** | Every analysis cell links to a fixed Data cell (`=Data!V22`, 3,000+ such links) and the FY blocks are partly hard-wired. Adding a period means editing four tabs by hand, which is how errors 16 and 18 happened. |
| 21 | Data `W146`, `X146` | Stray typed 553363 and a stray formula sit in spacer columns. |
| 22 | Data rows 8-11, `AG8:AJ11` | Full-stack and gateway euro rows are TPV x a rounded whole-number percentage, so they are estimates. | Keep, but label them "approx." and fill `AI8` = 83% and `AJ8` = 84% (AR p13, p16). |
| 23 | Data AM:BN | Source citations stop at 2022; nothing from 2023 on is traceable. Replace with the Sources tab and cell notes. |
| 24 | Labels | Typos ("Miscallaneous", "contribition"); row 149 has no unit; row 94 (UN SDG contribution) is blank for 2021 where Adyen shows nil; row 194 "Sao Jose" is "San Jose" in the AR graphic (check). |
| 25 | Row 135-139 "Extraordinary Visa gain" / "Adjusted EBITDA" | The prospectus used "Adjusted EBITDA" (2016 Visa gain). Adyen dropped "Adjusted" from H1-18. Adjusted EBITDA equals EBITDA from 2017, so the row is dead. Adyen now shows EBITDA margin excluding one-time transaction costs (H1-26: 50% vs 49% reported), which this row can hold. |

### 2.3 Gaps the documents can fill (decision 2: derive)

| What | Periods | Value and source |
|---|---|---|
| Number of transactions (bn), row 32 | FY15, FY16, FY17 | 0.9, 2.3, 3.7 (prospectus p71) |
| | H1-18, H2-18, H1-19, H2-19 | 2.5, 3.0, 3.6, 4.7 (comparison files) |
| | H1-20, H2-20, H1-21, H2-21 | 4.8, 6.3, 7.2, 8.5 |
| | FY18, FY19, FY20, FY21 | 5.5, 8.3, 11.1, 15.7 |
| | H1-22 | 9.0 (H1-22 comparison). H2-22 and FY22: read from the H2-22 letter / comparison; not yet confirmed. |
| | H1-25, H2-25, FY25, H1-26 | 15.7, 18.3, 34.0, 19.3 |
| Full-stack share | FY24, FY25 | 83%, 84% (AR p13, p16) |
| Equity-settled share-based pay | H2-24 | -16,822 (H2-24 cash flow; checks to FY 34,787 less H1 17,964) |
| H2-25 and FY25 wage sub-lines | H2-25 | Derived from the H2-25 cash flow: equity-settled -23,708; cash-settled +919; share-based -22,789; salaries -306,652. FY25: -42,372 / -25 / -42,397 / -609,180. Treat as provisional until AR2025 notes are read. |
| Not derivable | H2-24 and H2-25 cash-settled expense, social security vs pension split for H2 and FY | Need AR notes (unreadable) |
| UC volume | FY25 | 441,500 |
| FTE "Other" bucket | several dates | e.g. 31/12/19 93; 31/12/20 174; 30/6/21 227; 31/12/21 200 |
| Q2 and Q4 quarters | all | Q2 = H1 - Q1 and Q4 = H2 - Q3 for flows (net revenue, volume); FTEs are period-end, so Q2 = H1 end, Q4 = year end |

### 2.4 Source quirks the update skill must handle (not tracker errors)

- Adyen restates quietly (restatements table in section 5). Always compare each new release's comparatives with stored values.
- Rounding: pillar volumes rarely sum to Adyen's printed total (H1-25, H2-25, H2-24 UC), and quarterly pillar net revenue differs from the printed total by 1 in places (Q3-24, Q4-24, Q1-26). Store printed values; show differences in check rows.
- The H2-24 letter's UC volume (194.2) conflicts with its own quarters (84.4 + 110.0 = 194.4); the printed total only adds with 194.4. Treat as a source typo and keep the printed figure with a note.
- FTE tables compare with the previous period end (H2), not the prior year.
- AR headcount (4,780 for 2025; Amsterdam 2,401) differs from FTE (4,771; 2,393). The tracker uses FTE; the skill must not mix them.
- Footnote digits are glued to numbers in some extractions ("23,4546" = 23,454 + footnote 6).
- Whole-percent vs one-decimal percentages vary by file.
- Page numbers: printed page vs PDF page differ by one in most letters. Cite printed pages.
- Source typos worth knowing: Q3-23 comparison labels a column "Q2 2022"; AR2021 says 26 offices where the H2-21 letter says 27; H1-22 note 1.2 swaps the APAC and LatAm labels (the tracker is right).

---

## 3. What Adyen discloses that the tracker does not capture (revised)

### 3.1 Operating KPIs

| Disclosure | Seen from - to | Source | Periods to load |
|---|---|---|---|
| Number of transactions | FY15 - H1-26 (letters stop; spreadsheets continue to H1-26, not in Q3-26) | Prospectus, comparison files | Halves, FY, plus Q1-17/Q1-18 |
| POS volume as % of volume | H1-18 - Q3-26 | all comparison files | add as a formula row |
| Pillar volumes and POS inside each pillar | H1-20 (restated back) - Q3-26; Digital POS shown "-" until Q3-25 (0.1) | letters from H1-22; comparison files | halves and quarters; Digital POS row missing |
| Net revenue by pillar (Digital / UC / Platforms) | first printed H1-25 (with history back to Q1-24) - Q3-26 | H1-25 letter and comparison files | Q1-24 onward; H1-24, H2-24, FY24 derived from quarters (already in tracker) |
| Net revenue YoY and constant-currency growth | Q3-23 (quarterly), halves earlier | comparison files, letters | add rows (reported and constant currency) |
| Constant-currency growth by pillar and region | Q1-26 (pillars), H1-26 (regions) | letters | add rows |
| Mid-market merchant count (merchants processing under EUR 25m) | H2-19 3,867; H1-20 4,050; H2-20 4,278; H1-21 4,698; H2-21 4,910 | letters | add row, then retire |
| Average transaction value | H2-21 onwards (values read from a garbled chart: H2-20 27.5, H1-21 29.8, H2-21 35.1; order assumed, verify) | H2-21 letter | verify |
| Unified Commerce customers processing across channels at scale | H2-23 320; H2-24 417; H1-25 451; H1-26 486; Q3-26 499 (an H2-25 value of 596 appears in the F reader's notes from a scrambled call-out; treat as unverified) | letters, business updates | add row; definition: at least EUR 10m on both POS and online and over EUR 50m in total over 12 months |
| UC customers in multiple regions | H2-22 about 448 (500 less 52); H2-23 500; H1-24 540; H2-24 574; H1-25 591; not in Q3-26 | letters | add row, mark ended |
| Transacting terminals: UC | H2-23 277K; H1-24 292K; H2-24 363K; H1-25 402K; H2-25 456K | letters | add row |
| Transacting terminals: Platforms | H2-23 122k; H1-24 165k; H2-24 204k; H1-25 255k; H2-25 291k | letters | add row |
| Transacting terminals: total | H1-26 838K (+27%); Q3-26 878K (+25%), not reconcilable to the UC + Platforms split | letters | add row (new basis from H1-26) |
| Platform business customers (renamed "Active business customers" in Q3-26) | H2-23 87k; Q1-24 96k; H1-24 104k; H2-24 145k; H1-25 193K; H2-25 220K; H1-26 293K; Q3-26 312K | letters, business updates | add row; definition changed in Q3-24 ("end-customers that meet the processed volume thresholds for capital grants"), Q1-24 not restated |
| Platform customers processing over EUR 1bn | H2-22 about 10; H2-23 18; Q1-24 19; H1-24 22; H2-24 28; H1-25 32; H2-25 31 (verify against 32 at H1-25); H1-26 37; Q3-26 46 | letters, business updates | add row |
| Top-100 Digital customers on local payment methods | 91% (H2-23, H1-24, H2-24); 93% (H1-25) | letters | optional |
| FTEs: net new joiners, underlying vs acquired; hiring mix | quarterly; Q3-26 +177 underlying, +399 acquired | business updates, letters | add rows; FTE history from Q1-23 |
| Merchant concentration | top 10 merchants: FY17 33% of net revenue; FY18 31%; FY21 29% / 20% (gross / net); FY22 33% / 18% | prospectus, annual reports | annual, AR-only |
| Volume churn below 1%; growth from existing customers above 80% | every half-year | letters | qualitative, skip |
| Net promoter score | 66 (H2-24, AR) | AR2024 | optional |
| Guidance | see 3.4 | | new Guidance tab |

### 3.2 Financial statements and notes (not in the tracker at all)

| Block | Available | Notes |
|---|---|---|
| Balance sheet | 31/12/15, 31/12/16, 31/12/17, 31/3/18, 30/6/18, then every half-year-end to 30/6/26 | Lines from the H1-26 letter: about 30. 31/12/22 was restated for IAS 12 (deferred tax asset +3,938; equity +3,938); use the restated figures. |
| Cash flow statement | H1-17 (comparative) onward, every half-year | H2 statements are stand-alone six months, so FY = H1 + H2. |
| Statement of changes in equity | every half-year | lowest priority; needed only for share counts and share-based payment reconciliation |
| Other comprehensive income | every half-year (currency translation) | |
| EPS (basic, diluted), share counts | from H1-18 (e.g. H1-26: 17.24 / 17.18; 31,566,677 shares outstanding) | per-share rows in euros |
| Effective tax rate; current vs deferred tax; statutory reconciliation incl. innovation box | every half-year (e.g. H1-26 24.44%) | |
| Revenue by timing (point in time vs over time) | from H1-18 | |
| Depreciation and amortization split (plant and equipment; right-of-use; intangibles); plant and equipment roll-forward; lease liability roll-forward | every half-year | |
| Inventories, contract assets (eBay) | every half-year | contract asset fully amortised at 30/6/25 |
| Own funds (CRR/CRD IV), cash at central banks vs other banks, restricted cash, bank guarantees | every half-year | |
| Acquisitions | from H1-26: Talon.One (EUR 750m preliminary), Orb (USD 335m preliminary), closed 1 July 2026; prepaid consideration 655,214 on the H1-26 balance sheet | consolidated from Q3-26; mark Q3-26 as not like-for-like |
| New cost lines | "Bad debts and provisions", "One-off acquisition costs" (H1-26 note 4) | already in Data rows 96-97; missing in OPEX |

### 3.3 Disclosures that stopped, changed or restated

| Item | What happened |
|---|---|
| Enterprise / mid-market volumes | Introduced in the H2-18 letter. Threshold changed from EUR 12m to EUR 25m in the H2-19 letter; the 2019 comparison files recast history back to H1-18. The last figure is H2-20 (new definition) and the split is replaced by the pillar split from H1-22 (which Adyen recast back to H1-20). |
| Gross revenue by geography | Last printed in the H2-24 letter; absent from the H1-25 letter. |
| Full-stack share | Annual whole percentages only: FY17 61%, FY18 70%, FY19 72%, FY20 80%, FY21 82%, FY22 79%, FY23 81%/83% (letters/AR), FY24 83%, FY25 84%. Half-year splits exist only for H1-19 to H2-23 and H1-24. Still reported in the annual report. |
| Number of transactions | Not in the letters since H1-22; kept in the half-year comparison files up to H1-26. |
| Net revenue definition | Includes net interest income from 2024 (H2-24 letter note). |
| CapEx definition | Excludes POS rental terminals from 2024. |
| Free cash flow definition | EBITDA less CapEx until H2-19; from H1-20 also less lease payments (H1-19 recast from 117,624 to 112,425). IFRS 16 applies from 2019 (2018 not restated). |
| Pillar definitions | Digital over 99.5% online; Unified Commerce at least 0.5% POS; Platforms at least 50% via Adyen for Platforms. Introduced in the H1-22 letter. |
| Cadence | Quarterly in 2017-18 (H1-18 quarterly comparison), half-yearly only 2018 to 2022, quarterly business updates from Q3-23 (Q1 and Q3 only). |
| Q3-26 scope | First consolidation of Talon.One and Orb (399 FTEs; revenue in Unified Commerce). |

### 3.4 Guidance history (for the new Guidance tab)

| Given in | 2018 | Medium and long term | 2026 and beyond |
|---|---|---|---|
| Prospectus, H1-18 letter | net revenue growth at least 40% in 2018 (dropped in H2-18 letter) | net revenue CAGR mid-twenties to low-thirties; EBITDA margin above 65% long term; CapEx up to 5% | |
| H2-22 letters to H1-23 | | unchanged | |
| H2-23 letter, Investor Day Nov 2023 | | | net revenue growth low-twenties to high-twenties through 2026; EBITDA margin above 50% in 2026; CapEx up to 5% |
| Q3-25 update | | | 2026 growth low- and mid-twenties |
| H2-25 letter (after Nov 2025 Investor Day) / Q1-26 update | | EBITDA margin above 55% by 2028 | 2026 net revenue growth 20-22% constant currency; margin broadly in line with 2025; CapEx up to 5%; 550-650 net hires |
| H1-26 letter | | above 55% by 2028 reaffirmed | 21-23% constant currency incl. acquisitions; margin about 1 pp lower than 2025 with acquisitions |
| Q3-26 update | | medium-term EBITDA objective discontinued | 21-23% constant currency; EBITDA margin 50%; CapEx 7% of net revenue; 1,000-1,100 net new FTEs incl. acquisitions (550-650 underlying); 2027 objectives in February 2027 |

---

## 4. Quarterly data: what exists

| Period | Metrics available | Source |
|---|---|---|
| Q1-17, Q2-17, Q1-18, Q2-18 | full P&L, volume, POS volume, EBITDA, CapEx, FCF (original basis) | H1-18 quarterly comparison; Q1-17 and Q1-18 also in the prospectus |
| Q4-18 (restated), Q4-19 (restated), Q4-20 | volume, net revenue, EBITDA | H2-20 comparison file, "Q4" sheet |
| Q3-22 | volume 200.3 bn, net revenue 339,152 k, pillar volumes | comparatives in the 2023-Q3 file |
| **Q1-23 to Q4-24** | net revenue, YoY and constant-currency growth, volume, POS, volume by pillar and POS by pillar | H2-24 comparison file |
| Q1-24 to Q2-26 | net revenue by pillar, total FTEs | H1-25, H2-25, H1-26 comparison files |
| Q3-26 | all of the above | Q3-26 update and comparison |
| FTEs | Q1-23 3,667; Q1-24 onward every quarter | business updates, H1-25 file |
| Terminals and customer KPIs | Q1-24 onward (year-ago values give Q1-23 and Q3-23) | business update text |

Derivable: Q3-18, Q3-19 and Q3-20 as H2 less Q4 (mixed basis for 2018 and 2019: Q4 is restated, so derived Q3 only works on the restated H2). Q2 and Q4 elsewhere as above. Not available: costs, EBITDA, CapEx, cash flow or geography by quarter after 2018 (Adyen publishes none).

Recommendation: create the quarterly block from **Q1-17** so the columns exist; leave empty cells blank (not zero) where Adyen published nothing; the series is continuous for net revenue, volume and pillar volume from Q1-23, for pillar net revenue from Q1-24.

Quarterly checks: Q1+Q2 = H1 and Q3+Q4 = H2 for net revenue (the 1-unit differences noted in section 2.4 will show up).

---

## 5. Restatement and basis log (start of the Sources tab)

| Item | Period | Originally | Restated | Source |
|---|---|---|---|---|
| Net revenue | H1-18 | 156,431 | 165,704 | 2019 comparison files |
| | H2-18 | 192,482 | 207,742 | |
| | FY18 | 348,913 | 373,446 | |
| | H1-19 | 221,096 | 237,667 | |
| | H2-19 | 275,585 | 296,633 | H2-20 letter p33 |
| | FY19 | 496,681 | 534,300 | |
| Net income | FY18 / FY19 | 131,146 / 204,039 | 150,914 / 234,284 | |
| EBITDA | FY19 | 279,323 | 316,942 | |
| H1-20 net revenue / EBITDA | H1-20 | 279,942 / 140,857 | 304,807 / 165,722 (tracker) | restated in the H2-20 letter; verify |
| Balance sheet | 31/12/22 | deferred tax assets 143,727; equity 2,412,118 | 147,665; 2,416,056 | IAS 12 amendment (H1-23, H2-23 letters) |
| Regional gross and net revenue | H2-20 | Europe 884,837 etc. | EMEA 887,420; Rest of World reallocated | H2-21 letter p29-30 |
| H1-24 FTE | H1-24 | 4,233 | 4,229 (H2-24 letter only), 4,233 again later | |
| Presentation | H1-23 on | gross revenue incl. pass-through settlement fees | net of them (about EUR 3bn per half lower) | principal-to-agent change; not restated for 2022 |
| FCF definition | H1-19 | 117,624 | 112,425 (less lease payments) | H1-20 letter |
| UC volume | H2-21 | 73.7 bn | 73.6 bn | H2-23 letter |
| UC volume | H2-24 | 194.4 bn | 194.2 bn | H2-24 comparison file |

---

## 6. Target structure (unchanged except the dropped tab)

| Tab | Purpose |
|---|---|
| README | Purpose, period and sign conventions, unit rules (store in euros, display in thousands; counts as counts; per share in euros), colour legend, update checklist per release type, change log |
| Data | Single store. Columns: quarterly block (from Q1-17), half-year block, annual block. Header rows: period key (e.g. `2026Q3`, `2026H1`, `2026FY`), period type, fiscal year, period-end date, status (Reported / Derived / Not disclosed). Hidden metric-key column. Sections: operating KPIs; income statement; net revenue breakdowns; cost detail; non-IFRS; balance sheet; cash flow; per share, tax and capital; FTEs; checks |
| TPV-NR, OPEX, Profitability | Analysis; look up Data by period key and metric key instead of fixed cell links; add quarterly and constant-currency columns; FTEs removed from OPEX |
| FTE (new) | Offices and regions, net new joiners (underlying vs acquired), revenue per FTE, cost per average FTE |
| Guidance (new) | Table in 3.4 as data: metric, target period, low, high, wording, date given, superseded by, outcome vs actual |
| Sources (new) | One row per document loaded, plus the restatement log |
| Removed | Fin Highlights, Quarterly Overview - H2-25, H1-26 Financials (after their data is in Data and checks tie) |

Checks section (each returns 0 or OK; one summary cell flags any failure): pillars vs total (net revenue; volume, with the rounding tolerance), Q1+Q2 vs H1 and Q3+Q4 vs H2, H1+H2 vs FY, assets vs liabilities and equity, cash flow movement vs balance-sheet cash change, EBITDA = income before finance + D&A, sum of offices vs printed FTE.

---

## 7. Plan of next steps

Every phase starts with a Drive copy of the playground file (named with the phase) so any step can be reverted. The production tracker is not touched until you ask.

| Step | Work | Output | Acceptance check |
|---|---|---|---|
| **1. Close open inputs** | Read the "Historic figures" sheet in the H1-21 comparison file and the 2019 "Restated" blocks (restated 2018 to H1-20 splits). Confirm H2-22, FY22 transactions. Verify the H2-25 "596" customer figure and H2-25 Platforms customers over EUR 1bn (31 vs 32) from the original letter. | Short list of confirmed values | Every open item in section 2 closed or flagged |
| **2. Fix existing errors** (no structural change) | Items 1-16, 18, 19, 21 in section 2; keep values consistent with decisions 1-3 | Corrected playground, with notes on every changed cell | TPV-NR and OPEX FY25 columns show no `#DIV/0!`; sum checks pass; each changed cell has a note |
| **3. Data foundation** | Add header rows (period key, type, status), metric-key column and check section; convert all stored values to euros and apply display formats; rename ambiguous rows | Data tab with new header block | Every existing number still displays the same as before the conversion |
| **4. Quarterly block** | Add columns from Q1-17; load Q1-17 to Q3-26 from `G_quarterly_series.tsv`, the H1-18 quarterly comparison, the H2-20 Q4 sheet and the H2-24 file; derive Q2 and Q4; move in the Quarterly Overview tab data as numbers | Populated quarterly block | Q1+Q2 = H1, Q3+Q4 = H2 checks pass (documented 1-unit rounding) |
| **5. Statements and KPIs** | Add balance sheet, cash flow, EPS and share data, tax, D&A split, own funds and cash, KPI rows (terminals, customers, transactions, guidance excluded). Load from H1-26 backwards (the latest letter first, then each earlier letter); H2 values from the H2 letters; derive what is derivable | Full Data tab | balance sheet balances; cash flow ties to balance-sheet cash; each loaded row has a source note |
| **6. Analysis tabs** | Rewire TPV-NR, OPEX, Profitability to lookups; add quarterly and constant-currency columns; build the FTE tab | Four analysis tabs | Every value identical to the pre-rewire version except where an error fix changed it (diff report) |
| **7. New tabs** | README, Guidance (table 3.4), Sources (document log and restatement log) | | each document in the Drive folder appears once on Sources |
| **8. Remove old tabs** | Delete Fin Highlights, Quarterly Overview, H1-26 Financials after confirming nothing references them | | no `#REF!` anywhere |
| **9. Load Q3-26** | Q3-26 business update and comparison into the quarterly block, Guidance and KPIs | first test of the update process | matches the Q3-26 source table (net revenue 738,122,000 EUR; volume 451.1 bn; FTEs 5,596) |
| **10. Build the skill** | Skill folder `.claude/skills/adyen-tracker-update/` in this repository: `SKILL.md` (workflow per release type: Q1/Q3 business update; H1 letter; H2/annual), a row-key map (metric key to Data row, unit, sign, conversion), a document-to-metric mapping for each release type, the rules in section 2.4, the checks list, the note and log conventions, a script that compares a new release's comparatives with stored values and lists restatements, and the default-file rule (playground unless asked) | skill files | dry run: delete the Q3-26 and H1-26 columns from a fresh copy, run the skill on the two source sets, diff against the hand-loaded version |

Sequencing notes:
- Steps 2 to 5 are done on the playground only.
- Steps 4 and 5 use the extraction files already saved, so no document needs to be read again for the quarterly block and most of the statement data; the H1-26 letter and the 2025 letters need a second pass for the balance sheet and cash flow line items.
- The skill (step 10) is written last, because its row-key map is the finished Data tab.

---

## 8. What I need from you

1. **Readable annual reports.** AR2019, AR2020, AR2021, AR2023, AR2024 and AR2025 financial statements and notes could not be read through the connector. Do you want to (a) upload those PDFs here (I can then extract the statements locally), or (b) rely on the H2 letters, which contain the same H2 statements and year-end balance sheets? I recommend (b) for the statements, and (a) only for AR2024 and AR2025 notes, which would fill the H2-24 and H2-25 social security, pension and cash-settled sub-lines.
2. **Missing files.** Add or confirm absent: Q3-24 vs Q3-23 comparison (the file in Drive has the wrong content), the Q3-23 business update (PDF is unreadable; the spreadsheet is fine), comparison spreadsheets for H2-22, H1-23, H2-23, H1-24 if you have them.
3. **Display of volumes.** Stored in euros as agreed; displaying volumes in thousands gives 12-digit numbers (e.g. 803,800,000 for H1-26). I suggest displaying volumes in millions (format `#,##0,,`) and keeping thousands for revenue and costs. Confirm or tell me to keep thousands everywhere.
4. **Basis for 2018 to H1-20.** I recommend loading the restated series everywhere (what the tracker mostly does now) and logging the originals in the restatement log. Confirm.
5. **Gross revenue break (error 17).** I recommend flagging the 2023 presentation change rather than restating 2022 (we cannot restate it; Adyen did not). Confirm.
6. **Optional scope.** ESG items (greenhouse gas emissions, gender split) and the Net Promoter Score appear in the annual reports. I recommend leaving them out unless you want them.
7. **GitHub access.** My commit of the first review is stuck locally because the push is refused (the Claude GitHub App is not authorised for this repository). The skill in step 10 needs the same access to be saved in the repository.
