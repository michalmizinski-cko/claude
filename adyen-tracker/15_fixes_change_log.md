# Fixes after the data check (playground sheet, Data and analysis tabs)

Backup: `Adyen metrics tracker_CLAUDE_backup_before_fixes` (1wFfheX7ZfWNxeh1_0P4E_r5Ga_bbu3C9dr-P0bG7UWc). Step 10 not started.

Applied (numbers are the check report items):
1. 31/12/23 balance sheet (Data col Q, FY2023 follows): retained earnings 2,601,282; equity 3,150,867; payables to merchants 5,953,563; current tax payable 63,063; total current liabilities 6,235,689; total liabilities 6,417,504 (derived). Notes on each cell.
2. Restricted cash split: rows 251 (other banks), 252 (central banks, disclosed from H2-24: 120,519 / 183,350 / 185,744), 253 total (formula, from H2-24). H2-24 other banks 112,638; H2-25 189,065; H1-26 145,114. Two rows inserted; rows from 254 shifted down by 2 (checks now start at row 303; accepted-flags cell D324).
3. Transactions (row 32): H1-18 to H1-22, FY18-FY21, H1-25, H2-25, FY25, H1-26 loaded. H2-22 and FY22 stay blank (not published in the documents provided; note on O32).
4. CapEx 2020: H2-20 P&E 12,044 (CapEx 15,629); FY20 P&E 17,097, CapEx 21,892, FCF 371,149 now equal printed; H2-20 FCF -32.
5. Growth: Q1-23 25% and Q2-23 18% typed (row 199); constant-currency growth for H1-24, H2-24, FY24, H1-25, H2-25, FY25, H1-26 added to row 200 (not printed before H1-24). Note on Q3-23 cc (26% vs 26.8% implied).
6. UC customers in multiple regions Q3-23 = 468 (derived).
7. OPEX tab FY16 column: "% of OPEX" cells now divide by row 8 (19 formulas).
8. 2018 restated-basis derivations: comprehensive income 55,472 / 96,064; current tax 17,169 / 24,419; EPS basic 1.89 / 3.23, diluted 1.83 / 3.11; ETR 20.37% / 20.19% (all derived, with notes). 2018 cash flow and half-year balance sheets stay on the original basis.
9. FTE H1-20: other-offices row -1, total 1,448 as printed; Amsterdam H2-20 1,011 note.
10. Shares outstanding 31/12/18: note only.
11. Cash-flow classification notes (SBC, receivables, other working capital).
13. Digital POS volume row added (Data row 29, H1-23 to H1-26, FY23-FY25, quarters Q1-23 to Q3-26); POS pillar check now includes it; CapEx as % of net revenue added to Profitability (row 86). H2-24 and H2-25 wage, tax and finance-result sub-lines stay blank (annual-report pages not supplied).
14. Notes no longer cite cell addresses for the accepted-flags cell.
README, Sources (rows 88-94) updated.

Recheck: 125 Data key/period values changed, all intended (diff of every key x period against the pre-fix dump); 0 error cells in all tabs; Data!D2 "Checks: OK (8 known source-rounding flags)"; tax = current + deferred, EPS = NI / shares, capex P&E vs cash flow (2020) breaches gone; retained-earnings roll H2-23 and H1-24 residuals now -0.6m and -5.5m (were +8.1m and -14.3m... H1-24 -14.3m); remaining breaches are the documented ones (FY15/16 regions, H2-24 POS plug, FY full-stack 2019-21, 2018 cash-flow PBT vs restated, 2019-20 RE roll).
