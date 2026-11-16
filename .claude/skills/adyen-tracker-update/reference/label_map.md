# Document label -> metric key (use key_map.tsv for the full list)

Sign and unit rules
- Stored in euros; the reader writes the document unit (EUR k, EUR bn, counts, fractions) and the scripts convert.
- Income statement and non-IFRS costs: as printed with the tracker's sign: costs, interest expense, financial expense, taxes negative. `opex_da` negative; `ebitda_da` positive; `ebitda_ebit` positive.
- CapEx lines (`capex_ppe`, `capex_intangibles`, `capex_total`, `fcf_capex`) and `fcf_leases` are NEGATIVE although the non-IFRS table prints them positive. `fcf_ebitda` positive.
- Cash flow: outflows negative as in the statement. Balance sheet: positive.
- Percentages are fractions (23% = 0.23). Volumes in EUR bn as printed.

Comparison files and letters (income statement and non-IFRS table)
| Document line | Key |
|---|---|
| Non-interest revenue / Gross revenue | grossrev_total |
| Costs incurred from financial institutions | cos_fin_institutions |
| Costs of goods sold | cos_goods_sold |
| Net non-interest revenue | netrev_noninterest |
| Interest income / Interest expense / Net interest income | interest_income / interest_expense / netinterest_total |
| Net revenue | netrev_total |
| Digital / Unified Commerce / Platforms (net revenue contributions) | netrev_digital / netrev_uc / netrev_platforms |
| Wages and salaries; Social securities and pension costs; Amortization and depreciation; Other operating expenses | opex_wages_total; opex_social_total; opex_da; opex_other_total |
| Other income/(expense) | other_income |
| Income before net finance income and income taxes | ebit |
| Finance income; Finance expense; Other financial results; Net finance income | fin_income; fin_expense; fin_other_total; netfin_total |
| Income before income taxes; Income taxes; Net income for the period | pbt; tax; net_income |
| EBITDA; EBITDA margin (%) | ebitda; ebitda_margin (the sheet computes margins: only output printed ones as check values, status=printed) |
| Purchases of plant and equipment; Capitalization of intangible assets; CapEx | capex_ppe; capex_intangibles; capex_total (negative) |
| Processed volume (EUR bn); Of which POS processed volume | tpv_total; tpv_pos_total |
| Digital (EUR bn); of which POS | tpv_digital; tpv_digital_pos |
| Unified Commerce (EUR bn); of which POS | tpv_uc; tpv_uc_pos |
| Platforms (EUR bn); of which POS | tpv_platforms; tpv_platforms_pos |
| Number of transactions (bn) | transactions |
| Total FTEs | fte_total |
| Net revenue YoY growth; growth on a constant currency basis | kpi_netrev_yoy; kpi_netrev_yoy_cc |
| Net revenue by region (Europe/EMEA, North America, Latin America, Asia-Pacific, Rest of World) | netrev_geo_emea / _na / _latam / _apac / _row |
| Gross revenue by region | grossrev_geo_* |
| FTEs by office | fte_<region>_<city> (see key_map.tsv) |

Business update text (quarterly)
| Statement | Key |
|---|---|
| Transacting terminals: Unified Commerce / Platforms / total platform | kpi_terminals_uc / kpi_terminals_platforms / kpi_terminals_total |
| Platform business customers (renamed active business customers) | kpi_platform_customers |
| Platform customers processing over EUR 1bn annually | kpi_platforms_over_1bn |
| UC customers processing in multiple regions / across channels at scale | kpi_uc_multi_region / kpi_uc_across_channels |
| Net new FTEs: underlying vs acquired | derived by formula from fte_total; acquired -> kpi_fte_acquired |
Year-ago figures quoted in brackets ("+70 YoY") imply the year-ago quarter: output them as `derived` rows (value minus increase) with the arithmetic in `note`.

Guidance statements do not go in this table: list them verbatim in the report (the Guidance tab is edited by hand).
