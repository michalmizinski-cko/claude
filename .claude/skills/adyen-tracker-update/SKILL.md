---
name: adyen-tracker-update
description: Update the Adyen metrics tracker (Google Sheet) when Adyen publishes new results (Q1/Q3 business update, H1 letter, H2 letter and annual report). Extracts the new numbers with a reader agent, compares them with stored values, flags restatements, writes the cells with notes, runs the checks. Use when the user says things like "update the Adyen tracker for Q4 2026" or "load the H1 2026 results".
---
# Adyen tracker update

You act as a Strategic Finance Associate. Read `reference/rules.md` first and follow it (target file, units in euros, restated figures overwritten with a note, derived figures noted, never touch production, minimise Google permission prompts). All paths below are relative to this skill folder; run scripts with `python3 scripts/<name>.py` from here. Keep scratch files in the session scratchpad.

## Inputs
Which release (Q1 / Q3 update, H1 letter, H2 letter) and period, e.g. "Q4 2026 / H2 2026". Locate the files in the Drive folder (ids in `reference/release_types.md`, "Release files") unless the user gives ids. Confirm with the user in one message: period, files found, target sheet (default: playground), and whether new columns must be added.

## Workflow
1. **Backup and baseline (2 Google calls).** `copy_file` of the target sheet named `<title>_backup_before_<period>`. One `get_spreadsheet` of `Data!A1:CC400` (includeGridData, fields `sheets.data.rowData.values.effectiveValue`, `...userEnteredValue.formulaValue`, `...note`): the tool saves the big result to a file; run `scripts/build_dump.py <saved file> before.json`. This dump is the baseline for every later step.
2. **New period columns.** If the period columns do not exist (`before.json` cols): build the requests with `scripts/new_period.py` (see `reference/release_types.md`, "Adding the period columns"), apply them in ONE `update_spreadsheet` call per column, re-dump (one read) and continue. Do the same for TPV-NR and FTE (quarters / halves / FY) and OPEX / Profitability (halves / FY).
3. **Extraction with the reader agent.** Start the `adyen-release-reader` agent (one agent per release, or one per document set if there are more than ~4 files; run several in parallel in ONE message). Give it: file ids and titles, release type, output path `<scratchpad>/reader_<period>.tsv`, and the expected periods. It reads the documents (this is where the Drive read permissions are used; the main session does not re-read them) and returns the table and a short report.
4. **Compare.** `scripts/compare_release.py before.json reader.tsv reference/key_map.tsv compared.tsv`. Classes: new / same / rounding / restated / unknown_key / no_column. Show the user: counts, every `restated` row (old vs new, source), unknown keys, the reader's self-check failures and definition changes. Rows with action `review` need a decision: set `action` to `overwrite` (restatement accepted) or `skip`.
5. **Derive.** `scripts/derive.py before.json compared.tsv reference/key_map.tsv approved.tsv` adds derived rows (Q2, Q4, H2, period-end stocks). Review them with the user in the same message as step 4's decisions. Do not derive over printed values.
6. **Write (minimum calls).** `scripts/build_writes.py before.json approved.tsv reference/key_map.tsv <Data sheetId> writes.json` creates `writes.part1.json ...` (400 cells each). Send each part as the `requests` of ONE `update_spreadsheet` call. Typed values only: never write FY columns, Q2/Q4 pointer cells, ratios, totals or check rows (they are formulas). Items the scripts do not cover (KPIs typed by hand, FTE office split, Sources rows, README status) go into the same call(s) as extra `updateCells` requests.
7. **Verify.** One `get_spreadsheet` read of Data again -> `after.json`; `scripts/checks.py after.json --periods <new periods>` and `scripts/diff_dumps.py before.json after.json` (only the intended cells may differ; formulas must have produced values in the new columns). Read `Data!D2`. Explain any new breach (`reference/checks.md`). Add the notes the scripts cannot (definition changes, basis changes) and update Sources: one row per document, restatement log lines for each overwrite; README status line.
8. **Report** to the user: periods loaded, counts (new / restated / derived), restatements list, flags, open items (blank cells, annual-report-only items), and the backup file name.

## Reader agent vs main session
- The reader agent extracts only; it never writes to Sheets. All decisions (restatements, bases, definition changes) are made in the main session with the user.
- If the reader returns self-check failures, resolve them (re-read the page, or ask the user) before step 6.

## When something is not covered
Ask the user instead of guessing: new metrics (add a key row first: label, unit, key in column A, section; update `reference/key_map.tsv` and `label_map.md`), new definitions, documents that cannot be read, Guidance tab changes (done by hand with the user).
