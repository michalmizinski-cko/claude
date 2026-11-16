# Statement mapping (balance sheet, cash flow, per share, tax) - decisions made when the tracker was built

Balance sheet (keys bs_*): period-end values; EUR thousand.
- bs_receivables = receivables from merchants and financial institutions + trade and other receivables (summed).
- bs_other_nc_assets = other financial assets at FVPL; bs_other_current_assets = other current assets (incl. prepaid consideration for acquisitions, e.g. Talon.One / Orb 655,214 at 30/6/26).
- bs_other_nc_liab = derivative liabilities (eBay warrants) + cash-settled share-based payment plan + provisions. bs_payables_merchants = payables to merchants and financial institutions.
- bs_other_reserves = all other equity reserves (translation, share-based payment, treasury shares). bs_total_liab is not printed: non-current + current liabilities.
- Restricted cash: `bs_restricted_cash_other_banks` and `bs_restricted_cash_central_banks` (from H2-24); the total row is a formula (do not write it). Cash memo split: `bs_cash_central_banks`, `bs_cash_other_banks`.
- Balance sheets restated later (e.g. 31/12/22 IAS 12, 31/12/23 revision): use the LATEST comparative column and report the old value as restated.

Cash flow (keys cf_*): H2 = stand-alone six months as printed in the H2 letter. FY columns are formulas (H1 + H2).
- cf_da = depreciation P&E + right-of-use + amortisation (sum). cf_sbc = equity-settled share-based payments (to H2-23 also cash-settled; see label note). cf_net_finance = net finance result and other non-cash adjustments. cf_wc_receivables includes inventories and contract assets; cf_wc_other = other operating items (from H1-24 also contract-asset amortisation and cash-settled SBC).
- cf_purchase_ppe is the cash-flow-statement figure INCLUDING POS rental terminals (CapEx in the non-IFRS table excludes them from 2024). cf_acquisitions = acquisition / prepaid consideration line.
- cf_lease_payments = repayment of lease liabilities. cf_cash_open / cf_cash_close = cash and cash equivalents.

Per share, tax and other: eps_basic / eps_diluted (EUR), shares_wtd_* (units), tax_current / tax_deferred as printed in the tax note (expense positive, deferred income negative), tax_etr as a fraction, rev_point_in_time / rev_over_time (contract revenue timing note), da_ppe / da_rou / da_intangibles, oci_translation, oci_total (total comprehensive income).
Wage sub-lines (opex_salaries, opex_sbc_*, opex_social_security, opex_pension), other financial result components, tax split and ETR for H2 periods come from the annual report notes; the H2 letters often omit them (leave blank, never plug).
