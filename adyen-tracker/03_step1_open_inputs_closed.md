# Step 1: open inputs closed

Scope: step 1 of `02_revised_findings_and_plan.md` only. Nothing was changed in either Google Sheet. Your answers are applied: rely on the H2 letters for statements (no annual-report uploads), volumes displayed in millions (`#,##0,,`), restated basis confirmed, gross-revenue break flagged (not restated), ESG ignored.

## 1. Documents that were unreadable before, retried

| Document | Result |
|---|---|
| 2023-Q3 business update (PDF) | Readable now. The text layer is scrambled, so I read the three pages as images (downloaded copy). All its numbers also appear in the Q3-23 comparison file; see section 5 for the extra text items. |
| H2-25 letter | Readable via download. Used to settle the customer-KPI doubts (section 3). |
| H2-22, H1-23, H2-23 letters | Readable via download (full text). No transaction counts in any of them (section 4). |
| Annual reports 2019, 2020, 2021 | Readable in full via download, including the audited statements and notes. |
| Annual reports 2023, 2024, 2025 | **Still not readable.** Downloads of files above about 6 MB close the Drive connection (the connector's message-size limit). Nothing else can be done without another copy, and you have none; the H2 letters carry the same H2 statements (your choice b). |
| IPO prospectus | Not retried (6.4 MB, over the limit). Its FY2015 to FY2017 figures were already checked up to page 77 and all agree with the tracker. |
| H1-26 letter | Read from your upload (the Drive copy is scrambled). |
| Annual report 2022 | Already read in full earlier. |

Cross-check made possible by the annual reports: the tracker's FY2019 (restated), FY2020 and FY2021 income statements agree with the audited statements in AR2020 and AR2021 on all 50 lines compared (revenue, costs from financial institutions, cost of goods sold, net revenue, wages, social security, D&A, other opex, other income, EBIT, finance lines, tax, net income). The FY2019 restatement is explained in AR2020 note 1.3: card-scheme fees on refused or cancelled transactions were booked twice from 2018; FY2019 net revenue +37,619, net income +30,245, EPS 6.86 to 7.88, equity 868,321 to 918,334.

## 2. Restated basis for 2018 to H1-20: verified, and the regional gap closed

**P&L, volumes, CapEx.** The "Historic figures" sheet in the H1-21 comparison file holds the restated half-years for 2018 to 2020. I compared 207 tracker cells (columns F, G, AC, H, I, AD, J, K, AE; rows for revenue, costs, net revenue, personnel, D&A, other opex, EBIT, finance lines, tax, net income, EBITDA, CapEx lines, POS volume, TPV, transactions). Only these differ:

| Cell | Tracker | Document | Cause |
|---|---|---|---|
| `AC48`, `AC49` | -1,270,472; -9,030 | -1,270,473; -9,029 | tracker sums rounded halves |
| `AE141`, `AE142` | -21,860; -17,065 | -21,892; -17,097 | same |
| `AE30` | 32,300 | 32.2 bn | same |
| row 32 (transactions), F to K, AC to AE | blank | 2.5, 3.0, 3.6, 4.7, 4.8, 6.3; FY 5.5, 8.3, 11.1 | gap, to be filled |

So the tracker's 2018 to H1-20 profit lines are correctly on the restated basis, including H1-20 (the restated H1-20 values are in this sheet and in the H1-21 letter).

**Net revenue by region (rows 64 to 69).** Restated splits by period:

| Period | Source | Status |
|---|---|---|
| H2-19 | H2-20 letter: EMEA 192,206; North America 45,564; Asia-Pacific 27,717; Latin America 30,113; Rest of World 1,033 | tracker agrees |
| H1-20 | H1-21 letter: 190,957; 55,617; 29,062; 28,202; 969 | tracker agrees |
| FY19 | AR2020 p.118: 347,632; 80,250; 50,179; 54,225; 2,014 (total 534,300) | **missing; tracker's `AD65:AD69` mixes bases (517,729)** |
| H1-19 | FY19 less H2-19, exact: 155,426; 34,686; 22,462; 24,112; 981 (total 237,667, equals the restated H1-19 net revenue) | derive (decision 2) |
| H1-18, H2-18, FY18 | not published on a restated basis anywhere | keep the originally printed regional split and add a row "Restatement not allocated by region": H1-18 9,273; H2-18 15,260; FY18 24,533 (AR2020 note 1.3 shows the same size: 24,532 at 1 Jan 2019) |

Confirmation of error 1: the H2-20 letter prints Asia-Pacific 35,888 and Latin America 31,880 (restated 31,898 in the H2-21 letter). The tracker has them swapped (`K67` = 35,888, `K68` = 31,898). After the fix FY2020 Latin America is 60,100 and Asia-Pacific 64,950; AR2020 prints 60,082 and 64,950, the 18 difference being the Rest of World reallocation in the H2-21 letter.

Definition break to note: from H2-20 "EMEA" includes Rest of World. H1-20 and earlier keep Rest of World separate (H1-20: 969), so the FY2020 and later EMEA rows mix definitions. Adyen's own H1-21 letter still shows H1-20 Rest of World separately, so I recommend leaving it and noting the break.

## 3. Customer KPIs that were doubtful: settled

H2-25 letter (printed pages 16 to 18):

| KPI | H2-25 | Change |
|---|---|---|
| Unified Commerce customers processing in multiple regions | 596 | +22 on a year ago (so H2-24 = 574, as in the H2-24 letter) |
| Unified Commerce customers processing across channels at scale | **467** | +50 (H2-24 = 417) |
| Transacting Unified Commerce terminals | 456K | +92K |
| Platform customers processing over EUR 1 billion | 31 | 28 a year earlier |
| Platforms active business customers | 220K | 145K a year earlier |
| Platforms transacting terminals | 291K | +43% |
| Platforms POS share of volume | 31% | 25% a year earlier |
| Net new team members in H2 | 203 | |

So the "596" in my earlier notes was the multiple-regions figure, not the at-scale figure. The at-scale series is consistent: 320 (H2-23), 417 (H2-24), 451 (H1-25), 467 (H2-25), 486 (H1-26), 499 (Q3-26). The Platforms over-EUR-1bn series (28, 32, 31, 37, 46) is a genuine dip from H1-25 to H2-25 as printed.

Average transaction value is confirmed from the H2-21 letter chart (PDF page 5): EUR 27.5 (H2-20), 29.8 (H1-21), 35.1 (H2-21). The same chart gives take rate 21.7, 20.6, 18.6 bps, which equal the tracker's computed values.

## 4. Number of transactions

| Period | Value | Source |
|---|---|---|
| FY15, FY16, FY17 | 0.9, 2.3, 3.7 bn | prospectus |
| H1-18 to H2-21 and FY18 to FY21 | see section 2 and `02` table 2.3 | restated comparison files |
| H1-22 | 9.0 bn | H1-22 comparison file |
| **H2-22, FY22** | **not published in any document provided** | the H2-22, H1-23 and H2-23 letters contain no transaction counts, and the matching comparison files are not in the folder. Leave blank and mark "not disclosed in the documents provided". |
| H1-23 to FY24, H1-25 to FY25, H1-26 | in the tracker or listed in `02` | comparison files |

## 5. Extra items from the Q3-23 business update (new, for the quarterly block and Guidance tab)

Q3-23: processed volume EUR 243.1 bn (+21% YoY); net revenue EUR 413.6 m (+22% YoY; +4% higher on a constant-currency basis); Digital volume +21%, Unified Commerce +25%, Platforms +15% (+120% excluding eBay); 175 FTEs added in the quarter, with Q4 hiring capped at that level; guidance already in this update: net revenue growth low-twenties to high-twenties percent a year up to and including 2026, EBITDA margin above 50% in 2026, CapEx up to 5% (the Investor Day on 8 November followed). So the Guidance tab's first row for the 2026 objectives is Q3-23, not the Investor Day.

## 6. Changes to the plan

- Error 3 (mixed regional bases) is closed as described in section 2; error 1 is confirmed.
- Section 3.1 of `02`: replace the H2-25 at-scale figure 596 with 467, and the "verify" flags on ATV and Platforms customers with the confirmed values above.
- Section 2.3: H1-19 restated regions are derivable; 2018 uses an unallocated-restatement row; H2-22 and FY22 transactions are unavailable.
- Open inputs now left: none that block step 2. Still unreadable: annual reports 2023 to 2025 (not needed; H2 letters used).

## 7. On GitHub access (your question 7)

Not needed for any analysis or sheet work. It only matters for saving the finished skill in the repository. What you can do, in order of effort:
1. Re-link your GitHub account at https://claude.ai/connect-github (takes a minute).
2. If the Claude GitHub App is not installed for the `michalmizinski-cko` organisation, an organisation owner has to install it at https://github.com/apps/claude/installations/select_target.
3. If neither is possible, the skill files can instead be delivered to you as downloadable files from this session and added to the repository manually, or stored in your Drive folder.
Until then I keep working in this session and commit locally.
