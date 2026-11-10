# S3 notes (H1-24, H2-24, H1-25, H2-25, H1-26)

## 1. Documents read
- H1-24, H2-24, H1-25, H2-25 shareholder letters: text extracts (scratchpad/extract/E/*, step1/dl/h2_25.txt), statements and notes fully readable.
- H1-26 letter: the uploaded PDF (/root/.claude/uploads/.../Adyen_H1_2026_Shareholder_Letter.pdf) has scrambled text; I rendered pages 18-46 to PNG and read the statements visually (printed pp18-22, notes 1, 6, 7, 9, 12, 13, 17). Numbers read from images; all arithmetic checks tie, so no misreads detected.
- AR2024 and AR2025 (compressed, Drive 3.5 MB / 3.2 MB): NOT read. download_file_content would return ~4.7 MB base64 into context (previously crashed MCP); no usable text copy exists beyond printed p80. Consequence: H2 tax current/deferred and H2 ETR are empty (H2 letters carry no tax note); FY-minus-H1 not possible without AR notes.
- Units: all EUR thousand as printed; shares in units; EPS in EUR; ETR in %.

## 2. Mapping decisions
- bs_receivables = Receivables from merchants/FIs + Trade and other receivables. bs_other_current_assets = Other financial assets at amortized cost (+ H1-26 Prepaid acquisition consideration 655,214). bs_other_nc_assets = Other financial assets at FVPL. bs_other_nc_liab = derivative liabilities (H1-24 1,424) + cash-settled SBP plan. No borrowings, other current liabilities, treasury shares, dividends: left empty.
- Net revenue incl. NII from 2024 (not a schema key). cf_purchase_ppe = cash-flow-statement figure incl. POS rental terminals (H1-26 68,394 vs non-IFRS CapEx 63,000; H2-25 77,906 vs 68,921; H2-24 57,430 vs 48,762; H1-24/H1-25 equal CapEx).
- cf_net_finance = interest income/expense, finance income/expense, other financial results, other income/expense adjustments. cf_interest_paid = interest expense paid + finance expense paid; cf_interest_received = interest income + finance income received. cf_wc_other = contract-asset amortization + cash-settled SBP adjustment. cf_sbc = equity-settled only.
- cf_other_investing = net of FVPL/amortized-cost financial asset purchases and redemptions. cf_acquisitions H1-26 = (655,214) Prepaid acquisition consideration (Talon.One/Orb), printed as its own investing line (note 17); the BS carries it in current assets.
- cf_lease_payments: H1-25/H1-26 labelled "excluding interest"; H2 letters "Lease payments"; same basis.
- cf_da = IS "Amortization and depreciation"; da_* = CF adjustment lines (positive); sums differ from IS by -1 (H2-24), +1 (H2-25), -1 (H1-26) rounding.
- bs_restricted_cash: H1-24 106,339 and H1-25 102,503 are other-banks only (as printed then). H2-24 = 112,638 + 120,519 (central-bank part given only in H2-25 letter comparative); H2-25 189,065+183,350; H1-26 145,114+185,744. Not like-for-like for H1 columns.
- tax_current/deferred: positive = expense, deferred (income) negative, as in tax note. rev_point_in_time/over_time = gross non-interest revenue (revenue from contracts with customers) by timing.
- H2 flows: H2 letters print stand-alone six-month IS and CF, used directly (no FY-H1 derivation).

## 3. Restatements seen
- No numeric restatement of comparatives in the P&L/CF/BS rows used (H1-24 vs H1-25 letter comparatives, H2-24 vs H2-25, H1-25 vs H1-26 identical). Dec-24 restricted cash central-bank portion appeared only in H2-25 letter. H1-24 CapEx non-IFRS (40,790) not restated for POS rental exclusion ("no impact on comparatives"). H1-24 letter EPS "23,4546 shares issued" typo irrelevant.

## 4. Self-checks (all passed unless stated)
Total assets = total equity + liabilities; NC/C asset and liability subtotals, equity components sum; CFO from lines = printed (cash generated + interest/tax); CFI, CFF sums; CFO+CFI+CFF = net change; open + change + FX = close; close = BS cash: all zero differences in all five periods. Only deviation: D&A CF-split vs IS rounding of 1 (H2-24, H2-25, H1-26).

## 5. Gaps
Tax current/deferred and ETR for H2-24, H2-25 (not printed in H2 letters; ARs not read). bs_treasury_shares, borrowings, dividends, treasury, other financing: none disclosed. cf_borrowings etc empty.
