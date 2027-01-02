---
name: dgos
description: Use when working in the Data Governance OS (DGOS) repo, or when asked what covers a regulation, requirement, control, metric, incident or playbook, or to add or change a catalogue entry (REQ, CTL, MET, INC, POL, STD, PRC) the DGOS way.
---

# DGOS: working with the catalogue

DGOS is a data governance toolkit for Canadian financial institutions. Its source of truth is the YAML in `catalogue/`; Markdown in `docs/` explains it; `docs/generated/` is produced by `tools/dgos.py` and is never edited by hand. This skill tells you how to use those, not what they say: always read the current files rather than relying on anything remembered.

## Start of a session
1. Read `ROADMAP.md` and `ARCHITECTURE.md`.
2. Run `python tools/dgos.py validate`. Note the counts and warnings before you change anything.

## Answer "what covers X?"
Run `python tools/dgos.py trace <ID>` with any framework, requirement, control, metric, incident, policy, standard, procedure or playbook ID. It prints the chain:

framework → requirement → control → policy / standard / procedure → metric → incident type → playbook

Then open the documents it names (paths are in `catalogue/policies.yaml`; playbooks are in `docs/06-respond/playbooks/`). For a whole framework's coverage, use `python tools/dgos.py coverage` or `docs/generated/crosswalk.md`. Tracked and mapping-only frameworks have no requirements, so they are not listed there. If you don't know the ID, search `catalogue/*.yaml` for the topic word first.

To run data quality rules kept as an ODCS data contract, use `python tools/dgos.py dqcheck <contract.yaml> <extract.csv> [object]` (worked example in `examples/`).

To score a completed maturity assessment workbook (a copy of `docs/generated/maturity-assessment.csv`), use `python tools/dgos.py assess <file.csv>`; capabilities and targets live in `catalogue/maturity.yaml`. `docs/generated/maturity-tool.html` is the same assessment as a browser page. `docs/generated/regulatory-horizon.md` lists frameworks by next review date; follow PRC-GOV-01 for regulatory change. `docs/generated/governance-calendar.md` lists every control by frequency and every metric by cadence; `docs/generated/control-self-assessment.csv` is the workbook control owners fill in each cycle. Issues, exceptions and changes that touch data follow PRC-GOV-02, PRC-GOV-03 and PRC-ARC-01. For people who don't use Git, `python tools/dgos.py export` builds `dist/dgos-catalogue.xlsx`, `dist/csv/` and `dist/dgos-policy-pack.docx`; `python tools/dgos.py dashboard <values.csv>` builds `dist/dashboard.html`.

## Add or change a catalogue entry
Follow `ARCHITECTURE.md` §2 (ID prefixes and domain codes) and §5 (conventions). In short:

1. **Check the regulation first.** Before adding or changing a framework or requirement, search for its current status (in force, effective dates, amendments, bills) from the regulator's own site. Update the framework's `last_reviewed` (and `notes`, `review_by` where relevant) in `catalogue/frameworks.yaml`.
2. **Paraphrase only.** Write requirement `summary` text in your own words with a section `ref`. Never paste text from DAMA-DMBOK, ISO or other copyrighted sources. Canadian English; ISO dates.
3. **Close the chain in the same change.** A new requirement needs a control that `satisfies` it. A new control needs `owner_role`, `frequency`, a `test` someone could run, `evidence`, at least one metric, and links to its policy and standard. A new incident type needs a playbook file `PB-xxx-nn-*.md`. Use the next free number in the right domain.
4. **Keep the docs in step.** Update the policy or standard's header table (Controls, Supports), any "planned" tags the change resolves, `docs/02-define/README.md` and `templates/README.md` lists, and the data risk appetite template if a new KRI belongs to a POL-02 category.
5. **New controls start at `review`** when they are written to the same level as existing ones; use `draft` only when the content is a placeholder (`validate` warns when a requirement is covered only by draft controls).
6. Run `python tools/dgos.py validate` (must show 0 errors; explain any new warning), then `python tools/dgos.py generate` and commit the generated files. CI fails if they are stale.

## Guideline skills
For work on a specific OSFI guideline, also load its skill. Each has a SKILL.md (scope, status, workflows, how the guideline reads, pitfalls) and a reference.md (section-by-section map to DGOS IDs, with what is out of scope):
- `osfi-e21`: Operational Risk Management and Resilience, especially §4.7 data risk.
- `osfi-e23`: Model Risk Management (2027), model and AI data.
- `osfi-b10`: Third-Party Risk Management, third-party data.

To add a skill for another framework, copy one of these, keep paraphrase only, and cite catalogue IDs exactly: `validate` fails on any full requirement, control, metric, incident, playbook, policy, standard or procedure ID in a skill that the catalogue doesn't have. It does not check framework IDs or short forms such as -02.

## Jurisdiction packs and mappings
Provincial packs (for example `frameworks/alberta-pack.md`) are framework entries with `applicable: false` whose requirements are already mapped; an institution switches one on by setting `applicable: true`. Mappings to copyrighted standards (ISO/IEC 42001, ISO/IEC 27701, ISO 8000) and industry frameworks (CDMC) are pages in `frameworks/` that go by control name, annex area, clause number, part number or topic, with descriptions in DGOS's own words; they have no `REQ-` entries.

## Proportionality
Standards give a **baseline** tier (any institution) and an **enhanced** tier (D-SIBs and complex institutions). When you add requirements to a standard, say which tier they belong to.

## End of a session
Update `CHANGELOG.md` at a release milestone, then commit and push.

## Don't
- Edit anything in `docs/generated/` by hand.
- Mark a framework `applicable: true` without requirements and controls ready, or the validator will fail or warn.
- Present DGOS content as legal advice or as the regulator's own words.
