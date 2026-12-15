# Roadmap

Each release adds a vertical slice: requirements → policy/standard → controls → metrics → incidents → playbooks, all passing `dgos.py validate`.

Revised 2026-12-06 after the [roadmap validation research](docs/research/2026-12-06-roadmap-validation-report.md) and the piece-by-piece review of v0.1 (see [project log](docs/project-log.md), session 4). Releases are ordered by regulatory deadline, then by dependency. Regulatory dates are as of last review; check `catalogue/frameworks.yaml` for current status.

| Release | Theme | Scope | Regulatory driver | Baseline vs enhanced |
|---|---|---|---|---|
| **v0.1** ✅ | Foundation | Lifecycle structure, catalogue schema, validator, crosswalk; slice 1: ownership, council, CDEs, data quality. Reviewed 2026-12-06: register refreshed (Integrity and Security, AI bulletin, Consumer-Driven Banking Act), Corporate Governance and B-13 requirements, policy clauses for E-21 §4.7, CTL-GOV-003, playbook notification checks | E-21 §4 (due 2025-09-01) | n/a |
| **v0.2** ✅ | Establish, complete | Charter (stakeholder interview guide as an appendix); data domain register; operating model decision record (including second-line independence); RACI and accountability map; STD-GOV-01 (bodies and decision rights) and STD-MDL-01 (CDE identification) written; programme scorecard and funding note; short maturity self-check built from DGOS controls | Corporate Governance; E-21 §4 | Baseline: single council, simple RACI. Enhanced: domain councils, accountability map per senior leader |
| v0.3 | Data risk (E-21) | POL-02 and STD-GOV-02 (data risk assessment); data risk appetite and KRIs, with board approval as a control; full E-21 §4.7 requirement set; critical data mapped to critical operations and disruption tolerances; STD-GOV-03 data incident standard; privacy breach incident type and playbook; OSFI Technology and Cyber Security Incident Reporting Advisory (register entry, requirement, control); STD-GOV-04 training and literacy; STD-ARC-01 data architecture principles; thin DGOS Claude skill wrapping the catalogue and `dgos.py` | E-21 §4 overdue; full E-21 2026-09-01; scenario testing 2027-09-01; PIPEDA breach reporting | Baseline: qualitative appetite, annual assessment. Enhanced: quantitative limits by business unit, quarterly board reporting |
| v0.4 | Model and AI data | POL-09; STD-AIM-01 model data standard (E-23 §D.2: fitness, representativeness, bias, provenance, development-production consistency, drift); STD-AIM-02 AI tool data use (OSFI AI bulletin requirements); minimum lineage and provenance standard; synthetic and proxy data controls; vendor model data clause | E-23 effective 2027-05-01; OSFI AI bulletin (July 2026) | Baseline: inventory data fields, DQ checks. Enhanced: bias testing, drift monitoring, representativeness evidence |
| v0.5 | Metadata, lineage and BCBS 239 | POL-07; full lineage and metadata standards; BCBS 239 pack; STD-RPT-01 regulatory reporting and end-user computing controls; POL-10 reference and master data; runnable DQ checks for each DQ metric; ODCS data contract example for one CDE | BCBS 239 (ongoing; most persistent supervisory finding) | Baseline: governance, lineage, accuracy, completeness, timeliness for critical reports. Enhanced: all 14 principles, ad hoc and crisis reporting tests |
| v0.6 | Privacy | POL-05; PIPEDA ten principles; real risk of significant harm assessment; 24-month breach record (extends the v0.3 playbook); short Bill C-36 delta table (tracked, not enforced) | PIPEDA (in force); Bill C-36 timing uncertain | Baseline: principles and breach handling. Enhanced: PIAs, cross-border PIA readiness, automated decision inventory |
| v0.7 | Classification, security and retention | POL-04; POL-06; B-13 classification and protection requirements; Integrity and Security requirements; NIST CSF 2.0 mapping; retention schedule incl. FINTRAC record-keeping; records management | B-13, Integrity and Security, FINTRAC (in force) | Baseline: four-level scheme, FINTRAC five-year rules. Enhanced: discovery scans, DLP metrics, foreign-interference lens |
| v0.8 | Third parties, sharing and open banking | POL-08; B-10 requirements (contract data provisions, records in Canada, subcontracting, exit and data return); data sharing agreement template; consumer-driven banking consent and records (switch on when final regulations set start dates) | B-10 (amended 2026-11); Consumer-Driven Banking regulations pending | Baseline: contract clauses. Enhanced: concentration and subcontractor data mapping |
| v0.9 | Maturity and improvement | Full maturity model and assessment workbook (aligned to DCAM by capability name only); regulatory change procedure using `review_by`; culture and literacy measures | n/a | Baseline: short self-check (from v0.2). Enhanced: full assessment with evidence |
| v1.0 | Usable toolkit | Generated policy pack; starter dashboard; web site (GitHub Pages); "DGO in a box" guide; Excel, CSV and Word exports | n/a | n/a |

## Ideas backlog

- Alberta jurisdiction pack, scoped to provincially regulated private-sector institutions (not ATB Financial, which falls under ATIA).
- Mappings: ISO/IEC 42001 (with v0.4), ISO/IEC 27701:2025, CDMC (by capability name), ISO 8000 (with the DQ standard).
- NIST Privacy Framework: remap when version 1.1 is final.
- Climate data quality guideline (OSFI B-15), enhanced tier.
- Maturity self-assessment web tool.

Dropped on 2026-12-06: Ontario pack (unless a target institution needs it) and ISO/IEC 38505 mapping.
