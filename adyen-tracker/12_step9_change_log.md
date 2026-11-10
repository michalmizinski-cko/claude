# Step 9 – Q3-26 verification (playground sheet)

Q3-26 had already been loaded in steps 4 and 5, so this step checked it instead of loading it.

Checked against `2026-Q3_Adyen_Quarterly Comparison.xlsx` (Drive) and the Q3-26 business update:
- Net revenue 738,122k and Q3-25 598,365k; pillar net revenue 387,403 / 250,482 / 100,237 (and Q3-25 comparatives); growth 23% reported, 22% constant currency (Q3-25: 20% / 23%).
- Processed volume 451.1bn (Q3-25 346.9bn); volumes by pillar 235.5 / 135.0 / 80.6; POS 103.8bn, UC POS 78.0, Platforms POS 25.7 (Q3-25: 79.5, 62.7, 16.7); FTEs 5,596 (Q3-25 4,654; 5,020 + 177 underlying + 399 acquired).
- KPIs: terminals 878k, active business customers 312k, Platforms customers above EUR 1bn 46, UC customers across channels 499.
- Guidance rows for Q3-26 on the Guidance tab (EBITDA margin 50%, CapEx 7%, FTEs 1,000-1,100 incl. acquisitions, growth 21-23%).
- All agree; the Q3-25 comparatives show no restatement.

Fix found during the check: Data row 206 (Platform customers over EUR 1bn) had quarterly values misplaced (Q4-22 value in Q1-23, Q2/Q4 formulas missing). Rewritten: Q4-22 10, Q3-23 17, Q4-23 18, Q1-24 19, Q2-24 22, Q3-24 25, Q4-24 28, Q1-25 30, Q2-25 32, Q3-25 31, Q4-25 31, Q1-26 34, Q2-26 37, Q3-26 46. All other typed KPI rows were re-read for alignment and agree with the source lists.

Known gap: Digital POS volume (0.1bn in Q3-25 and Q3-26) has no row in Data. Note on Data BX5. Checks: Data!D2 "OK (8 known source-rounding flags)".
