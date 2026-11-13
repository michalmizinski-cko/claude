# Hand-off prompt for a new session (paste this as the first message)

Continue the Adyen metrics tracker redesign. Act as a Strategic Finance Associate.

Files and ids
- Playground sheet (default target for "edit the Adyen metrics tracker"): https://docs.google.com/spreadsheets/d/1TDFLR5F_Gl1KglmfTiJoF-01sKhVtHjxpHXRcUU2-KY/ . Do not touch production sheet 1MBHpvL538c9OzyVDO4L0Esmqbs... (1MBHpvL538c9OzyVDO4L0Ewlmt9tyGBcHPv0h5BhbMRM) unless asked.
- Data sources: only the Drive folder 1swmdgKsIUAFr-uvy_79QOiKv35BXYVMb (subfolders 01 Annual Reports, 02 Semi-annual, 03 Quarterly updates, 04 Prospectus). Do not look elsewhere.
- Working notes: the folder adyen-tracker/ (attached or in the repo): 02 plan, change logs 03-12, 13_data_check_report.md.

State: steps 1-9 of the 10-step plan are done (tabs: README, Data, TPV-NR, OPEX, FTE, Guidance, Sources, Profitability). A full data check was run (13_data_check_report.md). Do NOT start step 10 (building the skill) yet.

Task now: apply these fixes to the playground sheet, take a Drive backup copy first (name it ..._backup_before_fixes), then re-run the checks and report.
1. Overwrite the 31/12/23 balance sheet (Data column S, 2023H2) with the revised comparative in the H1-24 and H2-24 letters: retained earnings 2,601,282; total equity 3,150,867; payables to merchants 5,953,563; current tax payable 63,063; total current liabilities 6,235,689 (EUR k); check other lines of that column against the comparative; cell notes with old and new values.
2. Restricted cash: two rows (other banks; central banks from H2-24: 120,519k at 31/12/24), total as formula from H2-24.
3. Load "Number of transactions" (Data row 32) from the comparison files: 2018 2.5/3.0/5.5; 2019 3.6/4.7/8.3; 2020 4.8/6.3/11.1; 2021 7.2/8.5/15.7 (H1/H2/FY); H1-22 9.0; H1-25 15.7; H2-25 18.3; FY25 34.0; H1-26 19.3; check H2-22 and FY22 in the sources, otherwise leave blank with a note.
4. CapEx 2020: use printed FY20 plant and equipment 17,097 and CapEx 21,892; H2-20 P&E 12,044 and H2-20 CapEx 15,629 (FCF H2-20 down 32k; FY20 FCF 371,149); note.
5. Type printed reported growth Q1-23 25% and Q2-23 18% in the YoY growth KPI row (note: no 2022 quarterly revenue); add half-year and FY constant-currency growth rows from the comparison files.
6. UC customers in multiple regions Q3-23 = 468 (559 less 91), derived, note.
7. OPEX tab, FY2016 column: "% of OPEX" cells divide by row 70; change to row 8 like the other columns.
8. 2018 and H1-19: derive missing restated pieces and mark derived: comprehensive income + net income difference (H1-18 +7,473; H2-18 +12,295); current tax + tax difference (H1-18 +1,800; H2-18 +2,965); EPS = restated net income / original weighted shares. Keep 2018 cash flow and half-year balance sheets on the original basis with notes; exempt 2019-20 retained-earnings roll.
9. FTE: H1-20 total to the printed 1,448 via the "other" office row (-1) with note; Amsterdam H2-20 stays 1,011 with note.
10. Shares outstanding 31/12/18 keep 29,553,891, note.
11. Notes on cash flow classification change from 2024 (contract-asset amortisation and cash-settled SBC move from receivables / SBC to other working capital).
12. No action on rounding items.
13. Add a Digital POS volume row (0.1bn Q3-25 and Q3-26; 0.0-0.2 elsewhere from the comparison files); CapEx as % of net revenue as a formula row in Profitability. Leave the H2-24 / H2-25 wage, tax and finance-result sub-lines blank unless I supply annual-report pages.
14. Reword notes that cite cell D219 to refer to the accepted-flags cell in the checks section (now D322).
Then: update the README change log and Sources restatement log, rerun the full data check, report results. Keep the same conventions: values stored in euros, blue input / black formula, cell notes on every change, restated figures overwritten with a note.
