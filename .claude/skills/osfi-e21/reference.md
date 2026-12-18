# OSFI Guideline E-21 section map (paraphrased)

A navigation aid, not the guideline. Summaries are DGOS's own paraphrase; read OSFI's text (URL in `catalogue/frameworks.yaml`, entry `OSFI-E21`) before relying on any point. Coverage is as of 2026-12-17; confirm with `python tools/dgos.py trace OSFI-E21`. `validate` fails if an ID here stops existing.

Scope key: **Mapped** = DGOS requirement and control exist. **Data side only** = DGOS covers how the expectation applies to data. **Out of scope** = an operational risk programme DGOS does not try to build.

## A. Overview
| Section | What it expects | DGOS |
|---|---|---|
| A1 | Operational risk management reduces how often and how badly things go wrong; resilience assumes disruption will happen and focuses on response and recovery end to end. | Context only |
| A2 to A4 | Applies to all federally regulated institutions, including branches, proportionate to size, strategy, risk profile, complexity and interconnectedness. | Proportionality: baseline and enhanced tiers in every standard |
| A5 | Definitions, including data risk across collection, storage, processing, use, sharing and disposal, and tolerance for disruption (which can include data loss). | Used in POL-02 and STD-GOV-02 definitions |
| A6 | Three outcomes: practice supports resilience; risk stays within appetite; critical operations continue through disruption. | Context only |

## 1. Governance (Principle 1)
| Section | What it expects | DGOS |
|---|---|---|
| 1.1 Senior management | Accountable for the framework and resilience approach: programmes, scenario work, roles, resources, board reporting, timely fixes, escalation of tolerance breaches, culture, freedom to challenge. | Data side only: REQ-OSFI-E21-4.7-01 (CTL-GOV-001); board reporting through CTL-GOV-005 and CTL-GOV-006 |
| 1.2 Business and central functions | Own the risk: follow the framework, assess risks and keep controls, stay within appetite, escalate events, identify critical operations and set tolerances, train staff. | Mapped: REQ-OSFI-E21-1.2-01 (CTL-OWN-001, CTL-GOV-003) |
| 1.3 Independent oversight | Risk and compliance set and police the framework, review action plans, keep tools and records, keep escalation channels working. | Mapped: REQ-OSFI-E21-1.2-01 (CTL-GOV-002, CTL-GOV-006, CTL-GOV-007) |
| 1.4 Independent assurance | Internal audit (or similar) tells senior management and the board whether controls are designed and working. | Mapped within REQ-OSFI-E21-1.2-01; DGOS control `test` fields are written so audit can rerun them |

## 2. Operational risk management (Principles 2 to 5)
| Section | What it expects | DGOS |
|---|---|---|
| 2.1 Framework | Approved appetite statement with limits, maintained policies, a risk taxonomy (people, processes and systems, external events), assessment and monitoring tools. | Data side only: REQ-OSFI-E21-4.7-04 (POL-02, STD-GOV-02) |
| 2.2 Appetite | Appetite sits in the enterprise risk appetite framework, mixes qualitative and quantitative measures, looks forward, sets explicit limits below tolerances; near or actual breaches force a decision to accept, avoid, mitigate or revisit; regular review. | Mapped: REQ-OSFI-E21-2.2-01 (CTL-GOV-005, CTL-GOV-006); `templates/data-risk-appetite-statement.md` |
| 2.3.1 Risk and control assessment | Self-assessment of inherent risk, controls and residual risk; action plans when residual risk exceeds limits; reassess on significant change or events. | Data side only: STD-GOV-02 (CTL-GOV-003) |
| 2.3.2 Key risk indicators | Leading and lagging KRIs at business unit and enterprise level, with escalation as limits are approached. | Data side only: data KRIs in `catalogue/metrics.yaml` (type KRI) under CTL-GOV-006 |
| 2.3.3 Event data | Capture events above thresholds with root cause, whether actual, potential or near miss, category and corrective action. | Data side only: REQ-OSFI-E21-4.7-06 (CTL-GOV-007); STD-GOV-03 record fields |
| 2.3.4 Scenario analysis | Severe but plausible scenarios at business unit and enterprise level, improving over time and feeding resilience testing. | Out of scope (operational risk programme); data scenarios can be added to STD-GOV-02 |
| 2.4 Monitoring and reporting | Risk-based monitoring against appetite, limits and tolerances; timely, forward-looking reports to senior management and the board, including scenario results and resilience assessment. | Data side only: `docs/generated/scorecard.md`, CTL-GOV-006 |

## 3. Operational resilience (Principles 6 to 8)
| Section | What it expects | DGOS |
|---|---|---|
| 3.1 Identification and mapping | Identify critical operations, assess them (including loss estimates), and map each end to end across people, technology, processes, information, facilities and third parties to find weak points. | Mapped: REQ-OSFI-E21-3.1-01 (CTL-OPS-001, PRC-OPS-01) for the information dependencies |
| 3.2 Tolerances for disruption | Set the most disruption each critical operation can absorb in severe but plausible scenarios, considering shared resources, suppliers, other institutions and time-of-day or seasonal peaks. Tolerances are wider than appetite. | Mapped: REQ-OSFI-E21-3.2-01 (CTL-OPS-001), data loss and restore time dimensions |
| 3.3 Scenario testing | Regular, increasingly sophisticated tests (concurrent and long scenarios such as outages, cyber incidents, third-party failure) to see when tolerances would break; table-top, simulation and live tests; coordinate with critical third parties. | Data side only: restore tests in CTL-OPS-001 and REQ-OSFI-E21-4.7-05 |

## 4. Key areas that strengthen resilience
| Section | What it expects | DGOS |
|---|---|---|
| 4.1 Business continuity | Business impact analysis, continuity plans (invocation, roles, backups for people, safety, recovery targets, communications), staff training and testing that includes long, simultaneous and third-party disruptions. | Out of scope |
| 4.2 Disaster recovery | Plans with roles and invocation; failover and backup plans developed and tested for technology behind critical operations (detail in OSFI Guideline B-13). | Out of scope, except data restore in CTL-OPS-001 |
| 4.3 Crisis management | Crisis plan with escalation, invocation criteria and communication; lessons learned; regular testing. | Out of scope; data incidents escalate under STD-GOV-03 |
| 4.4 Change management | Significant changes (products, acquisitions, markets, systems, process redesign) get project discipline, appetite review, tested fallback, pre-release testing and post-implementation metrics. | Data side only: architecture sign-off for changes touching CDEs (CTL-ARC-001) |
| 4.5 Technology and cyber | Points to B-13. | See B-13 entries in `catalogue/requirements.yaml` |
| 4.6 Third parties | Critical third parties can disrupt operations or lose or corrupt critical data; points to OSFI Guideline B-10. | See the `osfi-b10` skill |
| 4.7 Data risk management | See the next table. | Mapped in full |

## 4.7 Data risk management, element by element
| Element (paraphrased) | Requirement | Control(s) | Main document |
|---|---|---|---|
| Data risk managed within operational risk, across the lifecycle | REQ-OSFI-E21-4.7-01 | CTL-GOV-001, CTL-GOV-003, CTL-GOV-005 | POL-02 |
| A specific framework with a strategy and programme | REQ-OSFI-E21-4.7-04 | CTL-GOV-005, CTL-GOV-006 | POL-02, STD-GOV-02 |
| Governance with clear roles and responsibilities | REQ-OSFI-E21-4.7-02 | CTL-OWN-001, CTL-OWN-002 | STD-OWN-01 |
| Data accurate, complete and timely | REQ-OSFI-E21-4.7-03 | CTL-DQ-001, CTL-DQ-002 | STD-DQ-01 |
| Architecture and infrastructure that collect, aggregate, trace lineage and report critical data | REQ-OSFI-E21-4.7-08 | CTL-ARC-001, CTL-MDL-003 | STD-ARC-01, STD-MDL-03 |
| Classifying, aggregating and protecting data | REQ-OSFI-E21-4.7-09 | CTL-CLS-001, CTL-CLS-003 | STD-CLS-01 |
| Integrity, adaptability, confidentiality and availability over the lifecycle | REQ-OSFI-E21-4.7-05 | CTL-OPS-001 | PRC-OPS-01 |
| Escalating and responding to breaches and data incidents | REQ-OSFI-E21-4.7-06 | CTL-GOV-007, CTL-PRV-001 | STD-GOV-03 |
| Training for people who manage and oversee data | REQ-OSFI-E21-4.7-07 | CTL-GOV-008 | STD-GOV-04 |

Candidate additions if a user needs them: data scenarios in scenario analysis (2.3.4), data-specific change risk assessment (4.4).
