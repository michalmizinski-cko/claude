# Data check of the playground tracker (before step 10)

Read-only check; no cell was changed. Scope: Data tab (rows 7-299, 70 period columns) and the analysis tabs.

## 1. Internal consistency (script over every Data cell)
- 0 error cells, 0 duplicate keys, all 70 period columns have valid keys and period-end dates; rows 7-299 scanned for interior gaps and scale outliers (no unit or scale errors).
- Identities that tie for every period: gross revenue lines, cost of sales, net interest, net revenue = non-interest + interest, pillar net revenue = total, wage/SBC/social/other-opex sub-lines, EBIT build, net finance, PBT, net income, EBITDA, adjusted EBITDA, CapEx, FCF, margins, take rate, TPV splits and pillars, FTE offices = regions = total, cash split, cash flow sums and cash roll, balance sheet foots, D&A split, revenue timing = gross revenue, ETR = tax / PBT, FY = H1 + H2 for 659 FY comparisons.
- Breaches, all known: FY15/16 regional sums, H2-24 / FY24 POS pillars (0.2bn), FY full-stack 2019-21 (derived from whole percentages), 2018 cash-flow PBT vs restated income-statement PBT (-9,273 / -15,260 = restatement), 2018 tax components and EPS (original basis).
- Retained earnings roll (change in RE less net income): 2019-20 residuals of +-35m to +-72m (mixed restated / original balance-sheet basis); 2021 onwards within +-14m (H1-24 -14.3m, partly the 31/12/23 revision in 3.1).
- Analysis tabs: 0 errors; formula-pattern scan found one pre-existing inconsistency (3.7).

## 2. Independent comparison with the source documents (five readers)
About 6,000 cell comparisons (overlapping documents): comparison xlsx/pdf 2018-2026, quarterly comparison files, business updates, and 17 letters' statements (H1-18 to H1-26). No unit, period-shift, swapped-line or sign error. Mismatch files in `13_data_check/`.

## 3. Findings
| # | Finding | Impact | Proposed action |
|---|---|---|---|
| 1 | 31/12/23 balance sheet revised in the H1-24 and H2-24 letters; tracker holds the H2-23 letter figures: retained earnings 2,610,044 vs 2,601,282; equity 3,159,629 vs 3,150,867; payables to merchants 5,942,035 vs 5,953,563; current tax payable 65,830 vs 63,063; total current liabilities 6,226,927 vs 6,235,689 (EUR k) | restatement not captured | overwrite with note (project rule) |
| 2 | Restricted cash H2-24 233,157 includes central-bank part 120,519 first shown in the H2-25 letter; H1-24 and H1-25 do not (letters print 112,638 for H2-24) | series break (noted on label) | keep, or show other-banks and central-bank parts separately |
| 3 | Number of transactions: row filled only for 2023-24 halves. Printed values missing for 2018-2021 (2.5/3.0/5.5; 3.6/4.7/8.3; 4.8/6.3/11.1; 7.2/8.5/15.7), H1-22 9.0, H1-25 15.7, H2-25 18.3, FY25 34.0, H1-26 19.3 | gap | load from comparison files |
| 4 | CapEx 2020: FY20 P&E 17,065 and CapEx 21,860 (sum of halves) vs printed 17,097 and 21,892; H2-20 P&E 12,012 vs 12,044 in the 2021-H2 comparative. Sources inconsistent; cell notes say left as is | 32k | decide: printed FY figures (step 2 plan item) |
| 5 | kpi_netrev_yoy blank for Q1-23 (printed 25%) and Q2-23 (18%): no 2022 quarterly revenue to compute; half-year and FY constant-currency growth has no row | gap | type the printed values; add cc rows for halves/FY |
| 6 | kpi_uc_multi_region Q3-23 blank (implied 559 - 91 = 468) | gap | derive with note |
| 7 | OPEX tab, FY16 column: the "% of OPEX" rows divide by row 70 (ex other gains) instead of row 8 like every other column (~15 cells) | pre-existing formula inconsistency | align to row 8 |
| 8 | 2018-H1-19 basis mixing: income statement restated, but OCI, tax current/deferred, EPS, cash-flow PBT and 2018 balance sheets (half-year ends) on the original basis; letters print original figures | documented, but internal sums do not tie for 2018 | keep and exempt, or restate OCI/tax split by difference |
| 9 | FTE total H1-20 1,449 (letter text and later table print 1,448; cell note exists); Amsterdam H2-20 1,011 (H2-20 note 1,010, H2-21 comparative 1,011) | 1 FTE | align to 1,448 or keep |
| 10 | Shares outstanding 31/12/18: tracker 29,553,891 (H1-19 / H2-19 letters) vs 29,553,166 in the H2-18 letter | immaterial | keep, note |
| 11 | Cash-flow classification changes: contract-asset amortisation and cash-settled SBC sit in receivables / cf_sbc to H2-23 and in other working capital from H1-24; other opex miscellaneous / bad debts reclassified in H1-26 comparatives | comparability | add notes |
| 12 | Rounding only: pillar-sum row 21 (H1-25 649.1 vs 649.0; H2-25 745.2 vs 745.3); Q4-24 pillar net revenue 1-4k vs the H2-25 file; Q2-24 volume 321.7 vs 321.8; FY17 TPV 108.4 vs 108.3 printed; FY21 mid-market 13.7 vs 13.8; 2017 wages/social +-1k; 3 pillar-sum totals off by 1k | none | no action |
| 13 | Known gaps: wage / SBC / social sub-lines, other financial result components and tax split for H2-24 and H2-25; EPS and ETR H1-19 and H1-20 (restated not printed); Digital POS volume row; CapEx % of net revenue row; Q3-23 constant-currency 26% vs 26.8% implied | documented | annual reports 2024-25 could fill several |
| 14 | Stale cell references in notes: Data AL5 note refers to D219 (now D322) | cosmetic | fix text |
| 15 | Minor printed-vs-computed growth differences (UC / Platforms volume +30% / +55% vs 29.5% / 54.4%; terminals +25% vs 26.0%; active customers +48% vs 47.2%) | source rounding / definition | none |

## 4. Not checked
- Annual reports 2022-2025 (cannot be read through the connector); FY statements rely on the letters.
- FTE by city where letter charts are images (H1-19 to H1-20; cities beyond the top 10 in H1-22 to H1-23); gross revenue by region for 2024.
- OPEX, FTE, Profitability and TPV-NR values were regression-tested in step 6 (identical to the pre-rewire version) but not re-read against sources beyond the Data rows they look up.
