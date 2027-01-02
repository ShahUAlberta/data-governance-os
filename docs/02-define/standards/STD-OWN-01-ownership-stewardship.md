# STD-OWN-01 Data Ownership and Stewardship Standard

| Field | Value |
|---|---|
| Parent policy | POL-01 §5.2 |
| Approver | Data Owner Council |
| Status | Draft v0.3 (revised 2027-01-02) |
| Review cycle | Annual |
| Controls | CTL-OWN-001, CTL-OWN-002, CTL-OWN-003 |
| Procedures | [PRC-OWN-01](../../01-establish/PRC-OWN-01-owner-appointment.md) (appointment and vacancy), [PRC-OWN-02](../../03-implement/PRC-OWN-02-domain-onboarding.md) (domain onboarding) |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Role definitions and minimum requirements

| Requirement | Baseline (all institutions) | Enhanced (D-SIB / complex) |
|---|---|---|
| Owner seniority | VP or equivalent, accountable for the creating process | SVP/EVP for enterprise domains |
| Owner acceptance | Signed acceptance on appointment | Plus annual re-attestation |
| Stewards per domain | ≥1 named steward (DGOS default; calibrate) | Lead steward plus element-level stewards for all CDEs |
| Steward training | Within 90 days of appointment, refreshed every 2 years (DGOS default; calibrate) | Annually |
| Owner and custodian training | Owners briefed on their accountabilities on appointment; custodians trained on the controls they operate; both refreshed every 2 years (STD-GOV-04) | Refreshed annually, with completion reported to the Data Owner Council |
| Accountability map | Owner accountabilities recorded in the ownership register | A responsibility map linking each senior leader to the data domains and data risks they answer for, kept current with role changes ([RACI §5](../../01-establish/raci.md#5-accountability-map-enhanced-tier)) |
| Vacancy handling | Interim owner named within 10 business days | Within 5 business days, with an automatic HR-triggered alert |
| Objectives | Data accountabilities documented in role description | Included in performance scorecard |

## 2. Owner responsibilities
1. Approve definitions, quality thresholds and classification for the domain's CDEs.
2. Appoint and support stewards.
3. Prioritise and fund remediation of domain data issues.
4. Approve access and sharing for the domain's data where not delegated.
5. Accept, or escalate, data risk for the domain.
6. Attend the Data Owner Council, or delegate per its terms of reference.
7. Identify which critical operations depend on the domain's critical data, and confirm the mapping at least annually (DGOS default; calibrate. Supports OSFI Guideline E-21 §3.1).

## 3. Steward responsibilities
1. Maintain definitions and metadata in the catalogue.
2. Monitor DQ results and triage issues.
3. Coordinate root-cause analysis and fixes with custodians.
4. Act as the domain's subject-matter contact for data consumers.

## 4. Assigning ownership: decision test
Ask in order: (1) Which business process creates the data? (2) Who is accountable for that process's outcomes? That executive is the owner. If several processes create it, the owner of the *system of record* process is the owner and others are contributors. Unresolved disputes go to the Data Owner Council.
