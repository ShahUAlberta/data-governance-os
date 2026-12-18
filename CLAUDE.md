# Working agreement for Claude sessions on DGOS

## At the start of every session
1. Read `ROADMAP.md`, `ARCHITECTURE.md` and the latest entries in the project log. The project log and research notes are kept outside this repository, in the maintainers' Google Drive folder "Data Governance OS" (log: "DGOS Project Log"; research notes: "Research" subfolder). If you have no Drive access, ask the maintainer for the latest entries.
2. Run `python tools/dgos.py validate` to see the current state.

## While working
- Follow the conventions in `ARCHITECTURE.md` §5: stable IDs, paraphrase only (no copied framework text), Canadian English, ISO dates.
- Any new requirement must be covered by a control, and any new control needs a metric and a test, before the session ends. `validate` must pass.
- Verify regulatory status (in force, effective dates, bills) with a fresh search before adding or changing a framework entry; update `last_reviewed`.
- Regenerate outputs with `python tools/dgos.py generate` (crosswalk, scorecard, maturity self-check and assessment workbook, regulatory horizon, policy pack index) after catalogue changes.

## At the end of every session
1. Add an entry to the Drive project log ("DGOS Project Log"): date, what changed, decisions, open questions, next steps. Do not add a project log or research notes to the repository.
2. Save any research report or prompt to the Drive "Research" subfolder, not to `docs/`.
3. Update `CHANGELOG.md` if a release milestone was reached.
4. Commit with a descriptive message and push.
