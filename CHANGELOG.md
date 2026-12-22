# Changelog

## Unreleased
Clean-up after the 2026-12-22 completeness check. Catalogue unchanged.
- `frameworks/README.md`: dropped the backlog of 11 framework summaries; the register, requirements, crosswalk and guideline skills cover that ground.
- Wording that described finished work as still to come corrected in POL-01, STD-MDL-02, the data risk appetite template (lineage and privacy KRIs now named) and the generated maturity self-check, which now lists only real gaps.
- ROADMAP: the v1.2 row is back inside the table.

## v1.2.0 (2026-12-18)
Packs and mappings: the ideas backlog. Requirements 97 → 108, controls 57 → 58, metrics 82 → 84; framework entries 17 → 22.
- Alberta jurisdiction pack (`frameworks/alberta-pack.md`): eight REQ-ABPIPA- requirements (compliance designate and policies, service providers outside Canada, 45-day access, accuracy, security, notice to the Commissioner, notice to individuals, retention), mapped to existing privacy, classification, DQ and retention controls. `AB-PIPA` stays `applicable: false` until an institution switches it on; the pack lists the playbook and register changes to make then. Breach duties checked against OIPC Alberta guidance (April 2024) and section numbers against the King's Printer consolidation; reform consultation tracked, no bill. OSFI Guideline B-15 is `applicable: true` by default because it applies to every bank and federally regulated insurer, DGOS's core audience; its controls sit in the enhanced tier.
- OSFI Guideline B-15 climate data: register entry `OSFI-B15` (in force, phased disclosure); three requirements on climate data, aggregation and disclosure data; STD-RPT-01 §9; CTL-RPT-005 with MET-RPT-05 (exposure on reported, not proxied, data) and MET-RPT-06 (disclosed figures traced to source).
- Mappings (register entries with `applicable: false`, no requirements, no text reproduced): ISO/IEC 42001:2023 (Annex A areas), ISO/IEC 27701:2025 (by topic), CDMC (14 key controls by name; cost metrics out of scope), ISO 8000 (by part).
- Browser maturity self-assessment: `dgos.py maturity` also writes `docs/generated/maturity-tool.html`, a single page that scores capabilities as you answer (same rule as `assess`), keeps answers in the browser, and imports or exports the workbook CSV.
- Horizon watch adds Alberta PIPA reform and the deferred B-15 AUM emissions disclosure. Ideas backlog now empty.

## v1.1.0 (2026-12-18)
Operating procedures: the Implement, Operate and Monitor stages now have the procedures and templates the README promised. Requirements unchanged (97); controls 53 → 57, metrics 73 → 82, incident types 7 → 12.
- Procedures: PRC-OWN-01 data owner appointment, acceptance and vacancy (was planned); PRC-OWN-02 domain onboarding (11 steps from kick-off to signed handover); PRC-GOV-02 data issue management (one log for every source, rating, due-date change approval, independent closure validation); PRC-GOV-03 policy and standard exceptions (no exceptions to legal obligations, 12-month limit, quarterly compensating control checks, second renewal to the ERC); PRC-ARC-01 data change control (data impact assessment at initiation, data sign-off before go-live, emergency changes, post-change incident tagging).
- Controls and metrics: CTL-OWN-003 domain onboarding (MET-OWN-04); CTL-GOV-012 issue management (MET-GOV-18, MET-GOV-19); CTL-GOV-013 exceptions (MET-GOV-20, MET-GOV-21); CTL-GOV-014 control self-assessment with second-line sample (MET-GOV-22, MET-GOV-23); MET-OWN-03 owner vacancies covered on time (CTL-OWN-001); MET-ARC-02 changes causing data incidents (CTL-ARC-001, which now uses PRC-ARC-01). New controls map to existing E-21 §4.7, NIST and DAMA-DMBOK requirements; no framework entries changed.
- Incident types and playbooks: INC-OPS-01 critical operation disrupted by data loss or corruption (S2, reportable); INC-CLS-01 unauthorised access to or exfiltration of sensitive data (S2, reportable); INC-CLS-02 misclassification or handling below classification (S3); INC-MDL-01 lineage break or undocumented change (S3); INC-RMD-01 master or reference data duplication or corruption with customer impact (S3). Linked to their controls and to CTL-GOV-007.
- Generated outputs: `dgos.py calendar` (governance calendar: every control by frequency, every metric by cadence and audience) and `dgos.py csa` (control self-assessment workbook), both in `generate` and on the site. The Operate page now shows the core rhythm for all controls, not only the v0.1 ones.
- Templates: policy, standard and procedure shells; Council agenda and minutes; Council decision log; domain onboarding checklist; data issue log; policy exception request and register; data impact assessment.
- Conventions: OSFI guidelines named in full on first mention in each page ("OSFI Guideline E-21"), then by number, across 35 pages (F-045). CHANGELOG history left as written.

## v1.0.2 (2026-12-18)
Remaining fixes from the v1.0 pre-public verification (F-007 to F-022, F-025 to F-048). Catalogue counts unchanged: 97 requirements, 53 controls, 73 metrics, 7 incident types.
- Requirements: corrected section references and summaries for E-21 (s.A5 definitions, s.2.2 appetite, s.3.2 tolerances, s.2.3.3 event data, "timely" data), E-23 (C.1 Model identification, C.2 Model risk rating, Appendix 1 scope), the Corporate Governance Guideline (what the board approves), the AI bulletin heading, B-10 subcontracting (s.2.2.4.2, scaled to risk) and record keeping headings, and PIPEDA consent withdrawal limits. No IDs changed.
- Register: Alberta credit unions are under PIPA (OIPC Alberta decisions; SOR/2004-219), UNVERIFIED tag removed; consumer-driven banking notes give royal assent (2026-03-26), the Act's own breach and complaint record duties, the 99.5% proposed availability level and the Bank of Canada consultation on complaint handling and data sharing (comments to 2027-01-31; `review_by` moved to 2027-02-15); URLs added for PIPEDA, Alberta PIPA and NIST CSF 2.0; E-21, B-13, Corporate Governance and NIST CSF 2.0 notes corrected; every entry `last_reviewed` 2026-12-17 or later.
- Bill C-36 delta: bill clause column checked against the bill text; penalty and private right of action figures marked as reported, not yet checked.
- Retention: FINTRAC report copies split by trigger (suspicious transaction and listed person or entity property reports from submission; large cash, large virtual currency and EFT reports from creation), STD-RET-01 and the retention schedule (new RC-AML-004).
- Conventions: metrics header and scorecard explain target versus green band; incidents header and ARCHITECTURE §3 explain escalation keys, control ID code versus domain, policy versus standard parents and stable IDs; ARCHITECTURE §5 records the spelling and OSFI guideline naming choices; RACI maps three extra role names; DGOS default values labelled where they could read as regulatory.
- Docs: README frameworks table adds the OSFI incident reporting advisory and FINTRAC record keeping, "audit-ready" replaces "regulator-ready"; ROADMAP says DCAM is named for orientation only; planned framework summaries marked as backlog.
- Tools: `dashboard` exits 1 and writes nothing when a values file has unknown metric IDs; unknown commands are named; the dashboard notes that qualitative threshold conditions need `rag_override`; exports keep `escalate_to_S1_if`; the policy pack index marks planned documents.
- Site and CI: README links to Claude skills become plain text on the site; CI now builds the site; GitHub Actions moved to Node 24 majors (checkout v7, setup-python v7, upload-pages-artifact v5, deploy-pages v5); `mkdocs<2` and `mkdocs-material<10` pinned (Material reaches end of life 2027-05-05).

## v1.0.1 (2026-12-17)
Fixes from the v1.0 pre-public verification (top findings F-001 to F-006). Catalogue counts unchanged: 97 requirements, 53 controls, 73 metrics, 7 incident types.
- REQ-DMBOK-DG-01 rewritten in DGOS's own words (it tracked the DAMA-DMBOK definition too closely).
- NIST Privacy Framework 1.1 is final (2026-12-08): register entry renamed and updated, REQ-NISTPF-GVPO-01 remapped to 1.1 (GV.PO-P keeps its ID and title), roadmap backlog item removed.
- BCBS 239 in Canada: register notes, `frameworks/bcbs-239.md` and README now say what the sources support (no OSFI guideline adopts BCBS 239 as a whole; OSFI's 2022 operational risk capital data note expects standardized approach banks to apply the principles to that data; Basel RMA10 calls them a minimum standard for systemically important banks). UNVERIFIED tag removed. Newsletter 36 paraphrase softened.
- Severity matrix aligned with INC-PRV-01: a reportable privacy breach is S1 only when many individuals or highly sensitive information are involved, otherwise S2.
- README status line updated to v1.0.
- Web site now includes `templates/` (MkDocs excludes that folder name by default).
- Research notes (`docs/research/`) and the working project log (`docs/project-log.md`) moved out of the repository to the maintainers' Drive; `CLAUDE.md` and the DGOS skill now point sessions to the Drive log only (F-023, F-024).

## v1.0.0 (2026-12-17)
Usable toolkit. DGOS now covers all seven lifecycle stages and can be handed to people who don't use Git.
- Exports: `dgos.py export` builds `dist/dgos-catalogue.xlsx` (read-me sheet, the six catalogue tables, crosswalk, scorecard, maturity workbook and self-check), `dist/csv/` and `dist/dgos-policy-pack.docx` (every written policy, standard and procedure in one Word document for review). New dependencies: openpyxl, python-docx.
- Policy pack: `docs/generated/policy-pack.md` lists every policy, standard and procedure with status, approver or parent, controls and the requirements they satisfy (part of `generate`).
- Starter dashboard: `dgos.py dashboard VALUES.csv` builds `dist/dashboard.html` with RAG computed from metric thresholds (icon and label with every colour, light and dark), by audience and by metric; example values in `examples/dashboard/`.
- DGO in a box: `docs/00-start-here/dgo-in-a-box.md`, a first-year route (0 to 30 days, 30 to 90 days, pilot, scale, embed) using the toolkit.
- Web site: `mkdocs.yml`, `tools/build_site.py`, `requirements-site.txt` and a manual-only GitHub Pages workflow (`.github/workflows/pages.yml`). Pages is not switched on; publishing is the owner's decision.
- CI builds the exports and the example dashboard. Build outputs go to `dist/` and `build/` (ignored by Git).
- Catalogue unchanged from v0.9.0: 97 requirements, 53 controls, 73 metrics, 7 incident types.

## v0.9.0 (2026-12-17)
Maturity and improvement slice.
- Maturity model: `catalogue/maturity.yaml` with 14 capabilities (one per domain plus data culture and literacy), five staged levels tied to the catalogue (level 2 documents and scope, level 3 controls operating, level 4 tests passed and metrics reported, level 5 enhanced criteria and learning), and targets (4 for governance, ownership, data quality and risk reporting; 3 elsewhere). Method in `docs/07-improve/maturity-model.md`; comparable industry model components named for orientation only.
- Tooling: `dgos.py maturity` generates the full assessment workbook (263 criteria); `dgos.py assess FILE.csv` scores a completed copy against targets; `dgos.py horizon` generates the regulatory horizon by next review date; all three run in `generate`. `validate` checks that every control sits in exactly one capability. CI scores an example assessment (`examples/maturity/`).
- Regulatory change: PRC-GOV-01 (sources, 10-day triage, 90-day mapping, review dates); CTL-GOV-009; MET-GOV-11, MET-GOV-12.
- Culture and literacy: STD-GOV-04 §4 (literacy assessment, culture survey, self-identified issue ratio); CTL-GOV-011; MET-GOV-15 to 17; culture survey template.
- Maturity assessment control CTL-GOV-010; MET-GOV-13, MET-GOV-14; improvement backlog template.
- Requirements: NIST CSF 2.0 GV.OC-03 and GV.OV-01; Integrity and Security principle 2 (culture). 97 requirements, 53 controls, 73 metrics.

## v0.8.0 (2026-12-17)
Third parties, data sharing and open banking slice (OSFI B-10, Integrity and Security principle 9; consumer-driven banking tracked).
- Policy and standard: POL-08 Data Sharing and Third-Party Data (accountability stays with the institution, data access tiers, contract before data, data back at exit); STD-SHR-01 (tiers, third-party data register, data due diligence with foreign interference factors, contract data provisions, subcontractors, records location and OSFI access, incident notice, exit and data return, data sharing agreements, consumer-driven banking, concentration).
- Requirements: B-10 §1.2.2, §2.2.1 (with the 2026-11 consumer-driven banking amendment), §2.2.2, §2.2.3, §2.2.4, §2.3.2 (two), §2.3.3, §2.3.5, §2.4.2; Integrity and Security principle 9; DAMA-DMBOK data sharing. 94 requirements.
- Register: B-10 (amendment in s.2.2.1.2, 2026-11-19), Integrity and Security, PIPEDA (OPC third-party guidance still the consultation version) and consumer-driven banking (no final regulations; Bank of Canada accreditation guideline consultation closed 2026-12-08) re-checked 2026-12-17. The validator now shows no warnings.
- Controls and metrics: CTL-SHR-002 to 007 (CTL-SHR-007 dormant until the institution participates in consumer-driven banking); MET-SHR-02 to 09. 50 controls, 66 metrics.
- Respond: INC-SHR-01 (third-party data incident or unauthorised data sharing) and PB-SHR-01.
- Templates and packs: third-party data register, third-party data clause checklist, data sharing agreement; consumer-driven banking tracking note and switch-on checklist in `frameworks/`.

## v0.7.0 (2026-12-17)
Classification, security and retention slice (B-13, Integrity and Security Guideline, NIST CSF 2.0, FINTRAC record keeping).
- Policies and standards: POL-04 Data Classification and Handling and STD-CLS-01 (four levels kept from the interim scheme, handling matrix, data store register, discovery scans, Restricted access reviews); POL-06 Records Retention and Disposal and STD-RET-01 (retention schedule, FINTRAC record classes, legal holds, disposal methods and evidence, regulatory retrieval within 10 business days). STD-MDL-01 §6 now points to STD-CLS-01.
- Requirements: B-13 §2.2, §2.9, §3.1.4, §3.2.2, §3.2.5; Integrity and Security principle 8 (two); NIST CSF 2.0 ID.AM-08, PR.DS-01, PR.DS-11; FINTRAC record keeping (two). 81 requirements.
- Register: FINTRAC added (applicable, record keeping only); B-13, Integrity and Security and NIST CSF 2.0 re-checked 2026-12-17. The Integrity and Security warning is cleared; B-10 remains (v0.8).
- Controls and metrics: CTL-CLS-003 to 005, CTL-RET-001 to 003; MET-CLS-04 to 07, MET-RET-01 to 04; CTL-CLS-001 moves under POL-04 and STD-CLS-01. 44 controls, 58 metrics.
- Respond: INC-RET-01 (retention or disposal failure) and PB-RET-01.
- Templates and packs: retention schedule (with FINTRAC example rows); NIST CSF 2.0 mapping in `frameworks/nist-csf-2.md`.

## v0.6.0 (2026-12-17)
Privacy slice (PIPEDA; Bill C-36 tracked).
- Policies, standards and procedures: POL-05 Privacy and Personal Information (ten principles mapped to practice and controls); STD-PRV-01 Personal Information Handling (sensitivity, personal information inventory and notices, consent and withdrawal, privacy impact assessment triggers, access, correction and complaints, service provider due diligence); PRC-PRV-01 Real Risk of Significant Harm Assessment (sensitivity and probability scoring, decision and record). PB-PRV-01 and the privacy breach register now use PRC-PRV-01.
- Requirements: PIPEDA principles 4.1.3, 4.2 (with s.5(3)), 4.3 (with s.6.1), 4.4, 4.5, 4.7, 4.8, 4.9, 4.10 added; all ten principles and the breach duties now covered. 69 requirements.
- Register: PIPEDA, Bill C-36 (second reading, not in committee) and Alberta PIPA (no amending bill) re-checked 2026-12-17.
- Controls and metrics: CTL-PRV-002 to 006; MET-PRV-03 to 08; CTL-PRV-001 moves under POL-05 and PRC-PRV-01; CTL-CLS-001 also covers safeguards (principle 4.7). 38 controls, 50 metrics.
- Templates and packs: personal information inventory (with automated decision fields), privacy impact assessment; Bill C-36 delta table in `frameworks/`.

## v0.5.0 (2026-12-17)
Metadata, lineage and BCBS 239 slice.
- Policies and standards: POL-07 Metadata, Lineage and CDEs (now parent of STD-MDL-01, STD-MDL-02, STD-MDL-03, STD-ARC-01); POL-10 Reference and Master Data (register, golden sources, enterprise identifiers, controlled reference data changes, hierarchies); STD-MDL-03 Metadata and Lineage (glossary, technical metadata, attribute-level lineage for critical report CDEs, verification, data dictionary); STD-RPT-01 Regulatory Reporting and End-User Computing (report inventory, attestation, report content, EUC risk rating and controls, ad hoc and crisis exercises, annual self-assessment).
- BCBS 239 pack (`frameworks/bcbs-239.md`): principle map for principles 1 to 11, baseline and enhanced tiers, self-assessment template. OSFI's application to D-SIBs and smaller institutions is still unverified.
- Requirements: BCBS 239 principles 1 to 11 complete (11 new), DAMA-DMBOK metadata and reference and master data. 60 requirements.
- Register: BCBS 239 re-checked 2026-12-17 (no newer progress report than 2023; Newsletter 36, January 2026).
- Controls and metrics: CTL-MDL-003, CTL-RPT-001 to 004, CTL-RMD-001; MET-MDL-03, MET-MDL-04, MET-RPT-01 to 04, MET-RMD-01, MET-RMD-02; CTL-ARC-001 also covers principle 2. 33 controls, 44 metrics.
- Runnable DQ checks: `dgos.py dqcheck` runs ODCS v3.x library quality rules (and required, unique and type checks) on a CSV extract, reports the MET-DQ-01 and MET-DQ-02 inputs and exits 1 on failure; worked ODCS v3.2.0 data contract for CDE-DOM03-001 in `examples/`, run in CI.

## v0.4.0 (2026-12-17)
Model and AI data slice (OSFI E-23, effective 2027-05-01; OSFI generative and agentic AI bulletin, July 2026).
- Policies and standards: POL-09 Data for Models and AI (eight principles, requirements, accountabilities, exceptions consistent with E-23's limited-use allowance); STD-AIM-01 Model Data (proportionality by model risk rating, fitness, model data card, representativeness and bias, cleansing, synthetic and proxy data, significant data changes, development-to-production consistency, drift thresholds and escalation, vendor models); STD-AIM-02 AI Tool Data Use (approved tool list with classification ceilings, AI use register, risk tiers and approval checkpoints, human accountability, prompt and output monitoring, agent identity and access); STD-MDL-02 Minimum Lineage and Provenance (lineage record, approved data source list, provenance for external, synthetic and proxy data). STD-DQ-01 §5 interim model data text replaced; STD-GOV-04 adds a model and AI data module.
- Requirements: full E-23 data set (B.1, B.2, C.1, C.2, D.2 model data, development, review, deployment and monitoring) and six OSFI AI bulletin requirements. 47 requirements.
- Register: E-23 and the AI bulletin re-checked 2026-12-17 (no change to dates; the frontier AI bulletin and fall risk update add no data requirements). The AI bulletin warning is cleared.
- Controls and metrics: CTL-AIM-001 rewritten; new CTL-AIM-002 to 006, CTL-MDL-002, CTL-CLS-002, CTL-SHR-001; MET-AIM-02 to 09, MET-MDL-02, MET-CLS-02, MET-CLS-03, MET-SHR-01. CTL-GOV-008 also covers E-23 skills. 27 controls, 36 metrics.
- Respond: incident type INC-AIM-01 (AI or model data incident) and playbook PB-AIM-01 with exposure and unfit-data tracks.
- Templates: model data card, AI use register, vendor model and AI data clause checklist; appetite statement category 7 now has KRIs.

## v0.3.0 (2026-12-15)
Data risk (OSFI E-21) slice.
- Policies and standards: POL-02 Data Risk Management (nine data risk categories, appetite, escalation within 10 business days), STD-GOV-02 Data Risk Assessment (4×4 inherent rating, control effectiveness, residual rating, comparison to appetite, second-line challenge, six reassessment triggers), STD-GOV-03 Data Incident Management and Escalation (timelines by severity, external notification register, incident record, post-incident review), STD-GOV-04 Data Training and Literacy, STD-ARC-01 Data Architecture Principles (nine principles and sign-off); interim four-level classification scheme in STD-MDL-01 §6; procedure PRC-OPS-01 Critical Operations Data Mapping.
- Requirements: full E-21 §4.7 set (framework and strategy, integrity and availability, incidents, training, architecture, classification), E-21 §2.2 appetite, §3.1 critical operations mapping and §3.2 disruption tolerances; PIPEDA s.10.1, s.10.2 and s.10.3 breach duties; OSFI Technology and Cyber Security Incident Reporting Advisory (24-hour report). 31 requirements.
- Register: new `OSFI-TCSIR` entry; E-21 and PIPEDA re-checked 2026-12-15.
- Controls and metrics: CTL-GOV-005 to 008, CTL-OPS-001, CTL-PRV-001, CTL-ARC-001, CTL-CLS-001; MET-GOV-06 to 10, MET-OPS-01 and 02, MET-PRV-01 and 02, MET-ARC-01, MET-CLS-01. 19 controls, 24 metrics.
- Respond: privacy breach incident type INC-PRV-01 and playbook PB-PRV-01 (OSFI 24-hour check first, harm decision within 72 hours, 24-month register); DQ playbooks and severity matrix point to STD-GOV-03.
- Templates: data risk appetite statement, data incident report and post-incident review, privacy breach register; CDE inventory gains data loss, unavailability and restore test columns.
- Tooling: `dgos.py trace <ID>` prints the chain from any ID; thin DGOS Claude skill in `.claude/skills/dgos/`.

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
