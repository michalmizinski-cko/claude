# Step 2: existing errors fixed in the playground file

File: "Adyen metrics tracker_CLAUDE" (playground). Backup taken before any change: "Adyen metrics tracker_CLAUDE_backup_before_step2" (same Drive folder). The production tracker was not touched. All amounts are still in the original units (EUR k, EUR m) because the euro conversion is step 3.

Every changed cell carries a note starting "Step 2" (old value, new value, source). Formulas stay black, typed inputs blue, as in the file.

## Result

| Check | Result |
|---|---|
| Error cells (`#DIV/0!`, `#REF!` etc.) in the whole file | 0 (18 pre-existing ones fixed: 16 in OPEX office detail, 2 in OPEX share-based pay) |
| Tabs I did not edit (Profitability, Fin Highlights, Quarterly Overview, H1-26 Financials) | 2,709 cells compared, no value changed |
| OPEX "Other operating expenses" subtotal vs Data row 85 | ties in every period (H1-25 174,722; H1-26 229,758; FY25 363,316) |
| OPEX FY2025 wages and social security | now equal rows 16 and 25 (651,577; 104,610) |
| Total FTEs, Data and OPEX | H1-24 4,233; H2-25 4,771; H1-26 5,020 (Adyen's printed totals) |
| Restated net revenue vs regional split | row 64 equals row 57 in every 2018 to H1-20 column |

Counts of changes: Data 100 input/formula edits and 17 note-only; TPV-NR 44 edits (the n.m. cells); OPEX 45 edits plus the new rows. Other cells changed only as a result of those edits (28 in Data, 204 in TPV-NR, 63 in OPEX; the ones that matter are listed under "Visible effects").

## Fixes by item (numbers refer to `02_revised_findings_and_plan.md`, section 2)

### Data tab

| Item | Cells | Change |
|---|---|---|
| 1 | `K67`, `K68` | Latin America and Asia-Pacific H2-20 were swapped. Now 31,898 and 35,888. FY2020 `AE67` 60,100 (was 64,090), `AE68` 64,950 (was 60,960); AR2020 prints 60,082 and 64,950 before the Rest of World reallocation. |
| 2, 3 | `H65:H69`, row 70, `F64`, `G64` | H1-19 regions are now on the restated basis (derived: FY19 restated from AR2020 p.118 less H2-19 restated). FY19 regional split `AD65:AD69` now equals AR2020: 347,632; 80,250; 54,225; 50,179; 2,014 (total 534,300; was 517,729, a mix of bases). New row 70 "Restatement not allocated by region" for H1-18 (9,273), H2-18 (15,260), FY18 (24,533): Adyen published no restated regional split for 2018, so the regions stay as printed and row 64 now sums to the restated net revenue. |
| 3, 4 | `T7`, `U7`, `AG7:AJ7`, new row 20 | H1-25 and H2-25 TPV now Adyen's printed totals (649,000 and 745,300; were pillar sums 649,100 and 745,200). FY rows sum the printed halves. New check row 20 shows pillar sum less printed total: T +100, U -100, all other periods 0. |
| 5 | `M23`, `S30`, `AE16`, `AJ22`, `AJ30` | H2-21 UC volume 73,700 to 73,600 (pillars now sum to 300,000); H2-24 POS 136,900 to 137,100 (FY24 232,700); FY20 POS 32,300 to 32,200; FY25 Digital 744,300 to 744,200; FY25 POS 311,000 to 310,900. |
| 6 | `R174`, `R176`, `R181` | H1-24 offices follow the H1-24 letter (Sydney 49, Melbourne 1, Bengaluru 4): APAC 318, group 4,233 (was 4,229). |
| 6 | `U196`, `V196`, `AJ196`, notes on `U157`, `V157` | Adyen's own tables are 1 off: offices sum to 4,772 at H2-25 and 5,021 at H1-26, while the printed totals are 4,771 and 5,020. The 1 is booked on the "Other" line so the group totals match; EMEA stays at the sum of offices, with notes. |
| 7 | `S75`, `U75`, `S110`, `U110` (cleared), `S76`, `U76`, FY24/FY25 formulas on rows 74, 75, 77, 80, 81, 109 to 112 | The H2 sub-lines were blank or zero while the FY lines summed H1 only. Now: H2-24 and H2-25 equity-settled share-based pay filled (-16,822 and -23,708, from the H2 cash flow statements; FY25 -42,372 ties to the equity statement). Where a half is not disclosed the FY cell shows "n.a." instead of a half-year figure. Cash-settled expense, salaries, social security, pension and the H2 financial-result splits are not in the H2 letters and stay blank. |
| 8 | `I109`, `I114`, `J109`, `J114`, `AE114` | Exchange gains and the "Other" line were netted together in H2-19 and H1-20. Now as printed (1,467 / -1; -3,193 / +1,640); FY totals unchanged. |
| 9 | `D17`, `E17`, `AB17` | 2017 mid-market volume cleared (Adyen did not differentiate it; was 0). |
| 10 | `AI8:AJ11` | FY24 and FY25 full-stack share added (83%, 84%, AR2024 p.13 and AR2025 p.16); euro rows are TPV x the rounded percentage and labelled as estimates. |
| 11 | label `B142`, `C149`, `B81`, `B93`, notes | Row 142 relabelled "excl. POS rental terminals" (it is Adyen's CapEx basis, not the cash flow purchases); unit added on row 149; typos fixed. |
| 12 | `W146`, `X146` | Stray typed number and formula cleared. |
| 13 | `M94`, `AF94`, `AJ96` | Nil 2021 UN SDG line set to 0; FY25 bad debts row added (H1-25 only, 2,620) so FY25 lines tie to row 85. |
| 14 | `P34`, `P35`, `P48`, `F57:AD57`, `AD71`, `J71`, `AE141`, `AE142` | Notes only: the 2023 gross-revenue presentation break; the restated basis of 2018 to H1-20 with originally printed values; the take rate on the restated basis; the FY20 CapEx difference of 32 left as is. |

### TPV-NR tab

| Item | Cells | Change |
|---|---|---|
| 17 | `R`, `S`, `AI` columns of rows 157 to 160, 169 to 172, 176 to 179, 183 to 186, 190 to 193, 291, 292 | Changes in gross revenue and gross take rate across the 1 Jan 2023 net-presentation break replaced with "n.m." and explained in notes. Net revenue and net take rate rows are unaffected. |

### OPEX tab

| Item | Cells | Change |
|---|---|---|
| 18 | `AK96`, `AK144` | FY25 formulas added H2-24 and H1-25; now H1-25 plus H2-25. |
| 19 | rows 555 to 573, `V453`, `X453`, `AK453` | New blocks for "Bad debts and provisions" and "One-off acquisition costs"; the subtotal now includes them and ties to Data row 85. |
| extra | `R126`, `S128`, 14 cells in rows 313, 315, 394 | Division-by-zero errors (zero-FTE Melbourne and Boston, zero prior-period equity-settled pay) wrapped so they show "-" or "n.a.". |
| extra | `D525`, `D156` | Label typos. |

## Left unchanged on purpose (already annotated in the file, or source conflict)

| Cell | Reason |
|---|---|
| `S23` (H2-24 UC volume 194,400) | Existing note: added to match total TPV. Adyen prints 194.2 in the letter and 194.4 in the sum of its own quarters. Kept; pillar check row shows 0. |
| `J155` note "Reported 1,448 FTEs"; `K142`, `K148` notes (12,012 vs 12,044) | Existing notes document known source inconsistencies. |
| `AC48`, `AC49`, `F45`, `G45`, `F69`, `G69`, `F114`, `D73`, `D79`, `E73`, `E79` | One-unit differences against the printed statements where Adyen's own tables do not foot. Forcing them would break subtotals; accepted rounding. |
| `AE141`, `AE142`, `AE146` | FY2020 CapEx 21,860 and FCF 371,181 vs printed 21,892 and 371,149 (H2-20 purchases of P&E 12,012 vs 12,044 in the source). Difference of 32, noted. |
| Prague office row in OPEX | Moves to the new FTE tab in step 6. |
| FY26 and later "n.a." strings | None added. |

## Visible effects

- FY2025 total TPV in TPV-NR section 1.3.2 (`AK96`) is now 1,394,200: the sum of the three pillars after the Digital correction. Adyen's printed total (`AK10`) is 1,394,300.
- Take rate H1-25 and H2-25 recalculated on the printed TPV (still 17 bps).
- FY2024 and FY2025 share-based compensation and related sub-lines now read "n.a." where H2 is not disclosed (they previously showed H1 only).
- The OPEX "Other" FTE row shows (1) at H2-25, H1-26 and FY25 (the rounding line above).

## Dropped from the original list

Item 16 (FY25 Unified Commerce volume missing) had already been fixed in the file before I started: `AJ23` is populated. Items 2 and 3 were done as in the plan, but the 2018 regional split could not be restated (no source), so a reconciling row was added instead.

## For step 3

Row 20 (check) and row 70 are now in the layout; step 3 moves them into the checks section. Rows 74, 75, 77, 80, 81, 109 to 112 use a guard formula that step 3 should keep when converting units to euros.
