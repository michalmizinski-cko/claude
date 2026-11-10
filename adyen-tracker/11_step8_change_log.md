# Step 8 – Remove old tabs (playground sheet)

Backup: `Adyen metrics tracker_CLAUDE_backup_before_step8` (17VfzXt1ZxKiT7U6ToYdXM6K5_eiSKcCV1oFAXfCPlKQ), still contains the three tabs.

- Searched all formulas in Data, TPV-NR, OPEX, FTE, Profitability, README, Guidance and Sources for references to the old tabs: none.
- Checked the content of the old tabs against Data: Quarterly Overview - H2-25 (Q1-23 to Q2-26) was loaded in step 4; H1-26 Financials (a copy of the H2-25 comparison layout, H1-26 column blank) is covered by the half-year columns in Data; Fin Highlights held one metric not in the tracker, net take rate by pillar.
- Added TPV-NR section 4.1 (rows 298-305): pillar net revenue and net take rate (bps) for halves, FY and quarters, from Data keys netrev_digital / netrev_uc / netrev_platforms. Values equal the Fin Highlights figures for Q1-25 to Q2-26 (spot-checked: Q2-26 16.8 / 17.1 / 12.5 bps).
- Deleted Fin Highlights, Quarterly Overview - H2-25, H1-26 Financials. README updated.
- Result: 0 error cells in all remaining tabs.
