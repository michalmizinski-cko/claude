# Checks and known accepted flags

`scripts/checks.py DUMP.json` re-tests: gross revenue lines, net revenue (non-interest + interest; pillars), wage/social lines, EBIT build, PBT, net income, EBITDA, CapEx, FCF, TPV pillars, POS pillars (incl. Digital POS), balance sheet foots and balance, cash flow sums and roll, cash = balance sheet cash, Q1+Q2 = H1, Q3+Q4 = H2, H1+H2 = FY for every flow key with quarterly values.
The sheet itself shows the result in Data!D2 (flags counted against the accepted-flags input in the checks section).

Known accepted breaches (checks.py output on the built tracker): POS pillars H2-24 and FY2024 (-0.2bn); Q1+Q2 vs H1-18 for net revenue (-9,273k), net income (-7,473k) and EBITDA (-9,273k) because Q1-18 and Q2-18 are on the original basis. The sheet also accepts FY15/FY16 regional sums (3 flags): total 8 accepted flags.
New breaches after an update must be explained or fixed before finishing. Do not raise the accepted count to hide a problem; explain any new accepted flag in the note on the accepted-flags cell.
