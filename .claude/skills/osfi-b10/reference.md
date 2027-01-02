# OSFI Guideline B-10 section map (paraphrased)

A navigation aid, not the guideline. Summaries are DGOS's own paraphrase; read OSFI's text (URL in `catalogue/frameworks.yaml`, entry `OSFI-B10`) before relying on any point. Coverage is as of 2026-12-17; confirm with `python tools/dgos.py trace OSFI-B10`. `validate` fails if a requirement, control, metric, incident, playbook, policy, standard or procedure ID here stops existing.

Scope key: **Mapped** = DGOS requirement and control exist. **Data side only** = DGOS covers how the expectation applies to data. **Out of scope** = third-party risk function work DGOS does not build.

## A. Overview
| Section | What it expects | DGOS |
|---|---|---|
| A. Overview | The institution stays accountable for outsourced work; gives OSFI information on arrangements on request; tells OSFI promptly of substantive issues affecting critical operations; OSFI's powers are not limited by outsourcing. | Data side only: regulator access in REQ-OSFI-B10-2.3.2-02 and REQ-OSFI-B10-2.3.3-01. Prompt notice to OSFI of substantive third-party issues: not covered. |
| A1, A2 | Applies to all federally regulated institutions including branches; intensity scales with each arrangement's risk and criticality and the institution's own profile; non-negotiable or absent contracts still need risk management. | Data access tiers in STD-SHR-01 §1 |
| A3 | Definitions: cloud portability, concentration (institution-specific and systemic), contingency and exit plans, criticality, subcontractor, third-party arrangement (broad; excludes customers and employment contracts), third-party risk (including data loss, corruption and breaches at the institution, at the third party or in transit). | Used in POL-08 |
| A4, A5 | Six outcomes; read with OSFI Guideline E-21, OSFI Guideline B-13 and the Corporate Governance Guideline. | Context only |

## 1. Governance
| Section | What it expects | DGOS |
|---|---|---|
| 1.1 Accountability (P1) | Institution accountable for outsourced activities, for data exchanged with or accessible to third parties, and for the resulting risk; senior management satisfied it is safe, compliant and within appetite. | Data side only: POL-08 accountability; CTL-SHR-002 |
| 1.2 Framework (P2) | Enterprise-wide framework across the lifecycle (sourcing to exit), reviewed regularly, and including as appropriate: accountabilities, roles, appetite and KRIs, risk and criticality method, policies, an inventory by risk and criticality, contract compliance, risks by arrangement, aggregate exposure. | Mapped for the inventory: REQ-OSFI-B10-1.2.2-01 (CTL-SHR-002, third-party data register) |

## 2. Management of third-party risk
| Section | What it expects | DGOS |
|---|---|---|
| 2.1 Risk-based approach | Comprehensive, periodically reviewed criteria; criticality (severity, substitutability, support of critical operations, exit impact) and risk (failure likelihood, ability to assess controls, financial health and step-in, subcontracting, concentration, **information, data, cyber and privacy practices**); effort matches risk. | Data side only: tiering in STD-SHR-01 §1 |
| 2.2.1 Risk assessment (P3) | Assess before entry, through the lifecycle and on material change; confirm fit with appetite, document criticality and risk, plan mitigation and monitoring. | Data side only: REQ-OSFI-B10-2.2.1-01 (CTL-SHR-002) |
| 2.2.1.2 Consumer-driven banking | Rely on federal accreditation of participants instead of own assessment and contracting; still manage residual operational resilience risk such as data integrity and cyber. | Mapped (dormant until an order starts s.76 of the Act and the institution takes part): REQ-OSFI-B10-2.2.1-02 (CTL-SHR-007), STD-SHR-01 §10 |
| 2.2.2 Due diligence (P4) | Documented process with escalation, approval and acceptance; before entry, at renewal and periodically; Annex 1 factors for high-risk and critical; review laws and risks of jurisdictions outside Canada. | Mapped, data side: REQ-OSFI-B10-2.2.2-01 (CTL-SHR-002), STD-SHR-01 §3 |
| 2.2.3 Concentration | Assess concentration by geography, supplier and subcontractor, within units and enterprise-wide, before entry and ongoing; understand systemic concentration where possible. | Mapped in part: REQ-OSFI-B10-2.2.3-01 (CTL-SHR-002), STD-SHR-01 §11 (check before a contract, yearly report). Not covered: concentration by subcontractor in the baseline tier, and within business units. |
| 2.2.4 Subcontracting (P5) | Understand number and criticality of subcontractors and the third party's own risk programme before entry; get ongoing updates; contract terms to prohibit, be told of, refuse or audit subcontractors as risk warrants. | Mapped in part: REQ-OSFI-B10-2.2.4-01 (CTL-SHR-002 before contract, CTL-SHR-003 for contract terms), STD-SHR-01 §5. Not tested: bans on subcontracting and audits of subcontractors. |
| 2.3.1 Written agreements (P6) | Written agreement reviewed by legal counsel, with Annex 2 provisions for high-risk and critical arrangements. | Data side only: `templates/third-party-data-clause.md` |
| 2.3.2.1 Data security (P7) | Agreement covers scope of protected data, access for the institution and OSFI, controls over the third party's use of institution systems and information, security responsibilities, breach liability and notice; segregation from other clients and equivalent protection where appropriate. | Mapped: REQ-OSFI-B10-2.3.2-01 (CTL-SHR-003) |
| 2.3.2.2 Record keeping | Statutory records current to each business day, detailed enough for OSFI examination and resolution, reproducible in readable form without extra cost, kept in Canada, with immediate, direct, complete and ongoing access for OSFI where an exemption applies. | Mapped: REQ-OSFI-B10-2.3.2-02 (CTL-SHR-004), STD-SHR-01 §6 |
| 2.3.3 Information and audit (P8) | Agreed reporting content and frequency; timely notice of material events; institution and OSFI may evaluate or audit the service and see audit reports; use a range of assurance methods. | Data side only: REQ-OSFI-B10-2.3.3-01 (CTL-SHR-003) |
| 2.3.4 Continuity and testing (P9) | Third party maintains and tests continuity and recovery, shares results and fixes gaps; institution's own plans cover severe, prolonged and simultaneous failure and keep the records needed to carry on and satisfy OSFI. | Data side only: record availability in REQ-OSFI-B10-2.3.2-02; backup and recovery of data in the third-party data clause, row 10. Wider continuity planning is out of scope |
| 2.3.5 Contingency and exit | Plans scaled to risk, with triggers, stressed and non-stressed exit playbooks, contract terms affecting exit, enough detail to act fast, and regular review. | Data side only: REQ-OSFI-B10-2.3.5-01 (CTL-SHR-005), STD-SHR-01 §8. The wider contingency and exit plan stays with the third-party risk function. |
| 2.4.1 Monitoring (P10) | Monitor delivery and financial soundness, current and emerging risks and acceptances, individually and in aggregate; metrics and thresholds that alert senior management. | Data side only: STD-SHR-01 §7; metrics under CTL-SHR-002 and CTL-SHR-003 |
| 2.4.2 Incidents (P11) | Third parties have incident processes and notify promptly (including subcontractor incidents), fast enough for the institution's OSFI incident reporting; internal escalation and tracking; root cause analysis shared and remediation monitored. | Mapped: REQ-OSFI-B10-2.4.2-01 (CTL-SHR-003); INC-SHR-01, PB-SHR-01 |

## 3. Special arrangements
| Section | What it expects | DGOS |
|---|---|---|
| 3.1 Standardized contracts | Manage risk through assessment, formal risk acceptance and resilience measures where terms cannot be negotiated. | Data side only: STD-SHR-01 §4 (record gaps and acceptance) |
| 3.2 No written contract | The absence of a contract does not remove the arrangement or its risk; the programme still covers it. | Data side only: data sharing agreements, STD-SHR-01 §9 (CTL-SHR-006) |
| 3.3 External auditor | Check auditor independence before buying consulting; do not buy actuarial or internal audit services from the external auditor unless the results will not be audited. | Out of scope |

## 4. Technology and cyber risk at third parties
| Section | What it expects | DGOS |
|---|---|---|
| 4.1 Roles and responsibilities | Clear, and where needed granular, split of technology and cyber control duties. | Out of scope (B-13) |
| 4.2 Third parties meet the institution's standards | Higher-risk third parties meet institution or recognized standards, notably for access management and data security and protection. | Data side only: classification handling in STD-CLS-01 applied through the contract clause |
| 4.3 Cloud requirements | Cloud-specific requirements for data protection, key management and containers, with cloud governance. | Out of scope (B-13), except data location and protection in CTL-SHR-003 and CTL-SHR-004 |
| 4.4 Cloud portability | Consider portability at entry and in design; weigh multi-cloud to reduce provider concentration. | Mapped in part: STD-SHR-01 §3 item 8 (export formats, lock-in) and §8.2 (portability in the exit plan). Not covered: portability in cloud design, and multi-cloud. |

## Annex 1 due diligence factors: data-relevant items
| Item | Factor (paraphrased) | Where in DGOS |
|---|---|---|
| f | Can manage technology and cyber risk to B-13 and give timely incident information | STD-SHR-01 §3 |
| g | Information security programme strength and alignment | STD-SHR-01 §3 |
| h | Continuity and recovery capacity (data backup and restore) | STD-SHR-01 §3 item 8 |
| i, j | Subcontractor management; concentration impact | STD-SHR-01 §5 and §11 |
| k, p | Locations of the third party and subcontractors; political and legal risk there | STD-SHR-01 §3 items 3, 4 and 7, and §6 |
| m | Portability of applications and services (DGOS adds: data) | STD-SHR-01 §3 item 8 and §8 |
Items a to e, l, n and o (experience, finances, compliance, reputation, risk management, substitutability, insurance, culture) belong to the third-party risk function.

## Annex 2 contract provisions: data-relevant items
| Item | Provision (paraphrased) | Where in DGOS |
|---|---|---|
| b | Roles and responsibilities, including tech and cyber controls | Third-party data clause (who does what for data security, technology and cyber controls) |
| c | Subcontractor parameters and notice | Third-party data clause; STD-SHR-01 §5. Due diligence on a new subcontractor goes with the right to refuse it. |
| f | Ownership of assets including data; the third party's rights to use institution data; institution's access | Third-party data clause |
| g | Confidentiality, integrity, security and availability of records and data | Third-party data clause; REQ-OSFI-B10-2.3.2-01 |
| h | Notice of incidents (including cyber, for OSFI reporting), ownership changes, major changes, regulatory breaches | Third-party data clause rows 7 and 9; REQ-OSFI-B10-2.4.2-01 (incidents) |
| j | Regulatory compliance including records location and client privacy | REQ-OSFI-B10-2.3.2-02; STD-PRV-01 |
| k | Continuity and recovery measures and testing | Third-party data clause (data restore) |
| l | Default and termination; data and records returned in a usable format without unreasonable cost; no terms that hinder resolution | Data return: REQ-OSFI-B10-2.3.5-01 and the third-party data clause row on exit. Default terms and terms that hinder resolution: with Legal and the third-party risk function, not covered in DGOS |
Items a, d, e, i, m and n (scope, pricing, performance, dispute resolution, insurance, other) belong to the third-party risk function and legal, except the location part of item a, which is in the third-party data clause, row 4.
