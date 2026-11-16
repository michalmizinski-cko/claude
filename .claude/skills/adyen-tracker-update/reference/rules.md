# Rules for updating the tracker

Target: the playground copy (Adyen metrics tracker_CLAUDE, id 1TDFLR5F_Gl1KglmfTiJoF-01sKhVtHjxpHXRcUU2-KY) unless the user names another file. NEVER touch the production tracker (1MBHpvL538c9OzyVDO4L0Ewlmt9tyGBcHPv0h5BhbMRM) without an explicit instruction.
Data sources: only the user's Drive folder 1swmdgKsIUAFr-uvy_79QOiKv35BXYVMb and files the user uploads. Do not look elsewhere for numbers.

1. Units: store euros (EUR k x 1,000; EUR bn x 1e9; counts as counts; EPS in EUR; ratios as fractions). The scripts convert; never type scaled numbers by hand.
2. Restated figures: overwrite with the new value and a cell note (old value, new value, source). List every restatement for the user before writing.
3. Derived figures: where Adyen published nothing but the documents allow it (Q2 = H1 - Q1; Q4 = H2 - Q3; H2 = FY - H1; year-ago values from "+X YoY"), derive it and say so in the cell note. Blank = not disclosed (never zero); 0 only if printed as zero or dash.
4. Basis: 2018 to H1-20 on the restated basis; Q1-18 and Q2-18 original basis (accepted flags). 2023 onwards gross revenue is net of pass-through settlement fees (not comparable with 2022). Net revenue includes net interest income from 2024; CapEx excludes POS rental terminals from 2024. Note any new definition change in the cell note and on the Sources tab.
5. Colours: blue = typed input, black = formula. Never overwrite formulas (FY columns, Q2/Q4 pointers, ratios, check rows, totals such as restricted cash total).
6. Every change gets a cell note; every document used gets a row on the Sources tab (and every restatement a line in its restatement log); Guidance rows are added by hand when targets change.
7. Take a Drive copy before writing (name `<file>_backup_before_<release>`).
8. After writing: re-dump Data, run checks.py and diff_dumps.py; the diff must show only the intended cells. Data!D2 must read "Checks: OK"; if flags rose, find the cause before finishing.
9. Do not guess. If a figure is missing or conflicting, ask the user.

Limiting permission prompts (the user has to approve each Google Sheets / Drive action once per session unless the tool is allow-listed in `.claude/settings.json`):
- One Drive copy (backup). One `get_spreadsheet` read of the whole Data tab (saved to a file by the tool), not many range reads.
- All Drive reads are done inside the reader agent (one call per document). Do not re-read documents in the main session.
- All writes go in ONE `update_spreadsheet` call (or one per `build_writes.py` part), built by `build_writes.py`; do not write cell by cell.
- Use one final `get_spreadsheet` read to verify.
