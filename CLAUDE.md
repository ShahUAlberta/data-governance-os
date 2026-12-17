# Working agreement for Claude sessions on DGOS

## At the start of every session
1. Read `ROADMAP.md`, the latest entries in `docs/project-log.md`, and `ARCHITECTURE.md`.
2. Run `python tools/dgos.py validate` to see the current state.

## While working
- Follow the conventions in `ARCHITECTURE.md` §5: stable IDs, paraphrase only (no copied framework text), Canadian English, ISO dates.
- Any new requirement must be covered by a control, and any new control needs a metric and a test, before the session ends. `validate` must pass.
- Verify regulatory status (in force, effective dates, bills) with a fresh search before adding or changing a framework entry; update `last_reviewed`.
- Regenerate outputs with `python tools/dgos.py generate` (crosswalk, scorecard, maturity self-check and assessment workbook, regulatory horizon, policy pack index) after catalogue changes.

## At the end of every session
1. Add an entry to `docs/project-log.md`: date, what changed, decisions, open questions, next steps.
2. Add the same entry to the Google Drive project log: "DGOS Project Log" in the Drive folder "Data Governance OS".
3. Update `CHANGELOG.md` if a release milestone was reached.
4. Commit with a descriptive message and push.
