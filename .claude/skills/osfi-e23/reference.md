# OSFI Guideline E-23 section map (paraphrased)

A navigation aid, not the guideline. Summaries are DGOS's own paraphrase; read OSFI's text (URL in `catalogue/frameworks.yaml`, entry `OSFI-E23`) before relying on any point. Coverage is as of 2026-12-17; confirm with `python tools/dgos.py trace OSFI-E23`. `validate` fails if a requirement, control, metric, incident, playbook, policy, standard or procedure ID here stops existing.

Scope key: **Mapped** = DGOS requirement and control exist. **Data side only** = DGOS covers how the expectation applies to data. **Out of scope** = a model risk management function DGOS does not build.

## A. Overview
| Section | What it expects | DGOS |
|---|---|---|
| A.1 to A.3 | Principles-based, risk-based expectations for all federally regulated financial institutions including branches, proportionate to size, strategy, risk profile, complexity and interconnectedness. | Baseline and enhanced tiers in STD-AIM-01 |
| A.4 Key terms | Model (data input, processing and result components), model risk (inherent) and residual model risk, risk rating, lifecycle, framework, inventory, and the owner, developer, reviewer, approver, user and stakeholder roles. AI follows the OECD definition. | Model owner role used in STD-AIM-01 §1; the other roles sit in the MRM policy |
| A.5 | Outcomes: understood and managed enterprise-wide; risk-based; governed across the lifecycle. | Context only |

## B. Enterprise-wide model risk management (Outcome 1)
| Section | What it expects | DGOS |
|---|---|---|
| B.1 Organizational enablement (P1.1) | Senior management sets roles and accountabilities, ensures skilled staff (especially for AI), reports to the board; multidisciplinary teams including legal or ethics; resources can be evidenced. | Mapped in part, for training: REQ-OSFI-E23-B.1-01 (CTL-GOV-008, STD-GOV-04). Experience and the multidisciplinary team are not tested. |
| B.2 Framework (P1.2) | Framework fits enterprise risk governance, reflects model risk appetite, defines identify-assess-manage-monitor-report processes, inventory and rating rules, reporting, periodic review, and covers models and data from third parties and foreign offices. | Mapped in part, for external data: REQ-OSFI-E23-B.2-01 (CTL-SHR-001, vendor model data clause). Foreign office models and data are recorded as an origin (CTL-AIM-002) and not tested further. Rest out of scope. |
| B.3 Use of models (P1.3) | Use models only where they add to decisions and are reliable for the intended use; purpose, adequate data, systems and technology are part of the risk discussion; change, replace or retire models that are no longer fit. | Data side only: data fitness in STD-AIM-01 |

## C. Risk-based approach (Outcome 2)
| Section | What it expects | DGOS |
|---|---|---|
| C.1 Identification and inventory (P2.1) | Periodic enterprise surveys (including vendor models), triage for non-negligible risk, provisional ratings; an enterprise inventory that is complete, current, controlled, updated promptly and keeps decommissioned models for a set time. | Mapped for data fields and data changes: REQ-OSFI-E23-C.1-01 (CTL-AIM-002). Surveys, triage, first ratings and decommissioned models are out of scope. |
| C.2 Risk rating (P2.2) | Clear measurable criteria, quantitative and qualitative (data input reliability is one), every model rated, re-rated on triggers such as a material change in data; negligible-risk exemptions tracked; vendor models rated standalone; remediation when outside appetite. | Mapped for data: REQ-OSFI-E23-C.2-01 (CTL-AIM-002; STD-AIM-01 §3.4) |
| C.3 Intensity (P2.3) | Rating drives review depth and frequency, documentation, approval level, monitoring and re-rating interval, and usage limits and mitigants; extensive AI use needs matching governance maturity. | Data side only: proportionality table in STD-AIM-01 |

## D. Model lifecycle (Outcome 3)
| Section | What it expects | DGOS |
|---|---|---|
| D.1 Policies, procedures and controls (P3.1) | Cover all models by risk, consistent enterprise-wide, explicit stakeholder roles, early involvement of data science, business, compliance, ethics, legal, IT and risk, independence, flexibility for AI and documented. | Data side only: POL-09 |
| D.2 Model rationale | Clear purpose, scope, use of outputs and use-case risk; for AI also explainability, alternative controls for opaque or autonomous models, bias, ethical and privacy risk. | Data side only: REQ-OSFI-E23-D-02 (bias and representativeness) |
| D.2 Model data (P3.2) | See the next table. | Mapped, except standards for collecting, storing and accessing model data, which are tested only through the enterprise data standards |
| D.2 Model development (P3.3) | Repeatable development standards, including documentation of how development data is created, accessed and maintained, methodology and data selection guidance, explainability, selection and monitoring criteria. | Mapped for data: REQ-OSFI-E23-D-05 (CTL-AIM-001 for the development data record, CTL-AIM-002 for changes) |
| D.2 Model review (P3.4) | Independent review of soundness and performance, scaled to rating; triggered by new models, changes, performance breaches, significant data changes and periodic schedule; may cover data quality and third-party components, including data and libraries. | Data side only: significant data change trigger in REQ-OSFI-E23-D-05; review independence out of scope |
| D.2 Model approval | Decide suitability for production and affirm rating and residual risk; approval with known limits needs mitigants or justification. | Out of scope |
| D.2 Model deployment (P3.5) | Controlled move to production: collaboration, development-production data consistency, production testing, documented procedures, related risk assessments (OSFI Guideline B-13, OSFI Guideline E-21), explainability communicated. | Mapped for data: REQ-OSFI-E23-D-06 (CTL-AIM-003) |
| D.2 Model monitoring (P3.6) | Standards by rating and type, quantitative and qualitative criteria, tracking changes in performance, usage, input data and dependencies, breach thresholds, contingency for failure, AI-specific drift and autonomy handling, prompt escalation. | Mapped for data: REQ-OSFI-E23-D-07 (CTL-AIM-003); incidents INC-AIM-01, PB-AIM-01 |
| D.2 Model decommission | Disciplined retirement: tell stakeholders, keep the model and documents for a set period, handle vendor model specifics, watch downstream effects. | Out of scope; retention of model records can follow STD-RET-01 |

## D.2 Model data, element by element
| Element (paraphrased) | Requirement | Control(s) | Main document |
|---|---|---|---|
| Model data governed under enterprise data governance; accurate and fit for use, compliant | REQ-OSFI-E23-D-01 | CTL-AIM-001 | STD-AIM-01 §3 (ethics check in §3.3) |
| Relevant and representative of the target population; bias understood and managed | REQ-OSFI-E23-D-02 | CTL-AIM-001 | STD-AIM-01 §5 (a bias question for every model; full bias analysis for AI, ML and customer-impact models, a DGOS choice) |
| Traceable (lineage and provenance) and timely | REQ-OSFI-E23-D-03 | CTL-MDL-002 (lineage, provenance, refresh frequency), CTL-AIM-001 (timeliness, through STD-DQ-01) | STD-MDL-02; STD-DQ-01 §1 |
| Controlled cleansing; documented, controlled synthetic and proxy data | REQ-OSFI-E23-D-04 | CTL-AIM-004 | STD-AIM-01 §6 |
| Development data documented; significant data changes trigger review | REQ-OSFI-E23-D-05 | CTL-AIM-001, CTL-AIM-002 | STD-AIM-01 §4 and §7 |
| Production data consistent with development data | REQ-OSFI-E23-D-06 | CTL-AIM-003 | STD-AIM-01 §8 |
| Input data and drift monitored against thresholds | REQ-OSFI-E23-D-07 | CTL-AIM-003 | STD-AIM-01 §9 |

## Appendix 1: information tracked per model
All identified models: ID, name and description, risk rating, owner, developer, origin. Inventory models also: version, production date, reviewer, approver, dependencies, **data sources and description**, approved uses, limitations, last review date, monitoring status, next review date. DGOS's model data card supplies the data fields; the rest belongs to the model risk function's inventory.

Candidate additions if a user needs them: retention of decommissioned model data (D.2 names the model and its documents; data is a DGOS addition) under STD-RET-01; data in negligible-risk exemption decisions (C.2).
