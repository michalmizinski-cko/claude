# Step 10 - update skill, reader agent and dry run

Files (committed on branch claude/nice-cannon-3kioyb):
- `.claude/skills/adyen-tracker-update/` : `SKILL.md` (workflow), `reference/` (rules, key map of 283 keys, label map, statement mapping, release types, checks), `scripts/` (build_dump, compare_release, derive, build_writes, new_period, checks, diff_dumps, tracker_lib).
- `.claude/agents/adyen-release-reader.md` : read-only extraction agent (Drive read tools only).
- `.claude/settings.json` : pre-approves Drive read/search and Sheets read tools and the skill scripts, so only writes (and the backup copy) prompt.

Dry run (Drive copy "Adyen metrics tracker_DRYRUN_skill_test"): removed the Q3-26 quarter column (Data, TPV-NR, FTE), the H1-26 typed values and the Q2-26 typed values; then reloaded with the skill: reader agents on the Q3-26 (2 files) and H1-26 (2 files) releases, compare, derive, build_writes, new_period (quarter column), verify.
Result vs the hand-loaded playground: 14 of 6,500+ values differ, all explained: Q2-26 net revenue 682,147 and volume 421.7 (xlsx prints 682,147/682,148 and 421.7/421.8; hand-load chose the values that make Q1+Q2 = H1) and their knock-on (take rate, growth, 4 check cells); cf_da H1-26 77,195 (sum of components) vs 77,196; netrev_pillars_total Q2-26 (a typed constant in the hand-loaded version); kpi_terminals_total Q2-26 (derive rule fixed: stock KPIs now derive Q2/Q4 from the half-year value). 0 error cells, checks.py 0 breaches for the reloaded periods.
Fixes made during the dry run: findReplace with regex backreferences returned "Internal error" in the same call as insertDimension (now plain-text replace in a second call); derive only for the periods the release adds; scripts refuse formula cells; reader notes only when needed; the reader agent registers only in a new session (fallback: general-purpose agent reading the agent file).
Prompt budget in the dry run (Google calls needing approval unless allow-listed): 1 Drive copy, 3 Data reads, ~5 write calls (column add, findReplace, Q3 values, H1 values in 2 parts) plus the readers' own Drive reads (one per document).
