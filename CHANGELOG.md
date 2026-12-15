# Changelog

## v0.2.0 (2026-12-15)
Establish stage complete (PR #7).
- Standards: STD-GOV-01 Data Governance Bodies and Decision Rights (bodies, minimum rules, decision rights matrix, decision log, second-line independence, escalation) and STD-MDL-01 CDE Identification and Inventory (critical domain rules, seven-criterion CDE score, designation route, minimum metadata) written and set to draft.
- Establish documents: operating model decision record ODR-01 (hybrid, independence safeguards); full RACI across twelve roles and the seven lifecycle stages, with a one-page baseline and an enhanced domain council variant; accountability map rules; funding note (funding models, year-one cost lines, benefits case).
- Templates: data governance charter with the stakeholder interview guide as Appendix A; domain register (8 example domains); CDE inventory; accountability map.
- Controls and metrics: new CTL-GOV-004 (charter approved, sponsored, reviewed annually) and KPI MET-GOV-05 (charter objectives on track); CTL-OWN-001 test checks the domain register and its annual review. 11 controls, 13 metrics.
- Tooling: `dgos.py scorecard` (programme scorecard by audience), `dgos.py selfcheck` (short maturity self-check, one question per control, with a "not yet assessable" list) and `dgos.py generate` (all generated outputs). CI checks every generated output, including new files.
- Register: Corporate Governance entry re-checked 2026-12-15 (senior leader regime consultation closed 2026-10-31; final pending).

## v0.1.1 (2026-12-15)
Review release: v0.1 checked against the 2026-12-06 roadmap validation research. No new lifecycle stage yet (that is v0.2).
- Framework register: added OSFI Integrity and Security Guideline, OSFI generative and agentic AI bulletin (July 2026) and the Consumer-Driven Banking Act (tracked); refreshed B-13, B-10, Corporate Governance, E-23, BCBS 239, Bill C-36, Alberta PIPA and NIST Privacy Framework entries. Corrected E-21 §4 adherence date (2025-09-01) and E-23 section references (§D.2).
- Requirements: new `REQ-OSFI-CG-II-01`, `REQ-OSFI-CG-II-02`, `REQ-OSFI-B13-2.2-01` (18 in total).
- Policies and standards: POL-01 clauses 5.7 to 5.12 for E-21 §4.7; updates to STD-OWN-01, POL-03 and STD-DQ-01; planned standards catalogued; PRC-OWN-01 catalogued.
- Controls and metrics: new CTL-GOV-003, MET-GOV-03, MET-GOV-04; controls move from draft to review.
- Playbooks: regulatory notification checks in PB-DQ-01 and PB-DQ-02; operational resilience dimension in the severity matrix; PB-OWN-01 enhanced-tier timing.
- Validator: `review_by` field; warns on applicable frameworks with no requirements and on passed review dates; checks procedure and policy-to-standard references.
- Roadmap rewritten by regulatory deadline (model and AI data to v0.4, lineage and BCBS 239 to v0.5, privacy to v0.6).
- Research: roadmap validation prompt and report in `docs/research/`.

## v0.1.0 (2026-12-05)
- Lifecycle structure (00 Start here to 07 Improve) and architecture decisions.
- Catalogue schema: frameworks, requirements, policies/standards, controls, metrics, incidents.
- `tools/dgos.py` validator, crosswalk generator and coverage report; CI workflow.
- Slice 1: Data Owner Council playbook, operating model options, POL-01, POL-03, STD-OWN-01, STD-DQ-01, 9 controls, 10 metrics, 3 incident types with playbooks, severity matrix.
