# STD-GOV-02 Data Risk Assessment Standard

| Field | Value |
|---|---|
| Parent policy | POL-02 §6 |
| Approver | Data Owner Council, after Operational Risk agrees §3 and §4 so the scales match the enterprise ones |
| Status | Draft v0.2 (revised 2027-01-01) |
| Review cycle | Annual, or when the enterprise operational risk scales change |
| Controls | CTL-GOV-003, CTL-GOV-005, CTL-GOV-006, CTL-OPS-001 |
| Supports | REQ-OSFI-E21-4.7-01, REQ-OSFI-E21-4.7-04, REQ-OSFI-E21-2.2-01, REQ-OSFI-E21-1.2-01 |

This standard sets the minimum method for assessing data risk in a critical data domain, so that results are comparable across domains and can be rolled up against the data risk appetite. If the institution already has an operational risk assessment method (for example an RCSA), use it, and apply this standard as the data-specific additions.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Assessment unit

| Tier | Unit | Minimum frequency |
|---|---|---|
| Baseline | Each critical data domain in the [domain register](../../../templates/domain-register.csv) | Annual, plus triggers in §6 |
| Enhanced | Each critical data domain, and separately each set of CDEs that supports a critical operation or a material regulatory report | Annual full assessment; quarterly refresh of ratings from KRIs and incidents, plus triggers in §6 |

## 2. Steps
1. **Scope.** The data owner confirms the domain's CDEs, the systems and third parties that hold them, and the critical operations, decisions and reports they support.
2. **Identify.** For each POL-02 §4 category, record the risks that apply, with cause, event and effect. Use incidents, DQ issues, audit findings and KRIs from the last 12 months as inputs.
3. **Rate inherent risk** using §3, before controls.
4. **Map controls.** Link each risk to the DGOS controls (`CTL-*`) and local controls that treat it, with their latest test result.
5. **Rate control effectiveness and residual risk** using §4.
6. **Compare to appetite.** Compare each residual rating to the appetite level for its category in the approved appetite statement.
7. **Treat.** For each residual rating above appetite: remediate (with owner and date), or request acceptance under POL-02 §6.5.
8. **Challenge.** Operational Risk reviews and records its view within 20 business days (§5).
9. **Record.** Enter the result in the operational risk system of record with the fields in §7.

## 3. Inherent rating

The 1 to 4 scores, the impact descriptions, the likelihood cut-offs (5%, 20% and 50%) and the rating bands below are DGOS starting points to calibrate to the enterprise operational risk scales. OSFI Guideline E-21 does not set them.

**Impact** (take the highest dimension that applies):

| Score | Financial | Customer | Regulatory | Critical operations |
|---|---|---|---|---|
| 4 Severe | Above the institution's severe loss threshold | Widespread harm, or a privacy breach with real risk of significant harm to many people | Material misstatement filed, or sanction likely | Could breach a disruption tolerance |
| 3 Major | Above the major loss threshold | Harm to a group of customers | Reportable incident, or restatement needed | Disrupts a critical operation within tolerance |
| 2 Moderate | Above the moderate loss threshold | Limited, correctable harm | Finding likely, no filing affected | Degrades a non-critical operation |
| 1 Minor | Below the moderate threshold | No customer effect | No regulatory effect | No operational effect |

Loss thresholds are the enterprise operational risk ones; DGOS does not set them.

**Likelihood** over the next 12 months: 4 almost certain (more than 50%), 3 likely (more than 20% to 50%), 2 possible (5% to 20%), 1 unlikely (less than 5%), informed by incident and issue history.

**Inherent rating** = impact × likelihood: 12 to 16 Critical, 8 to 9 High, 4 to 6 Medium, 1 to 3 Low.

## 4. Control effectiveness and residual rating

The three effectiveness levels and the number of bands each one lowers the rating are also DGOS starting points to calibrate.

| Effectiveness | Basis | Residual rating |
|---|---|---|
| Effective | All mapped key controls tested in the last cycle with no exceptions | Inherent rating lowered two bands (not below Low) |
| Partly effective | Key controls tested with minor exceptions, or one key control untested | Lowered one band |
| Ineffective | A key control failed its test, or key controls are missing or untested | Same as inherent |

A rating above Low for categories 3 or 4 in a domain that supports a critical operation is checked against that operation's disruption tolerance (POL-02 §5.4).

## 5. Second-line challenge
- Operational Risk reviews every assessment of a critical domain, and may change a rating only by recording a dissent; the dissent goes with the assessment to the Data Owner Council, and to the ERC if it concerns a rating above appetite.
- Operational Risk does not perform the assessment, so its challenge stays independent (STD-GOV-01 §5).

## 6. Reassessment triggers
Reassess the affected categories within 30 days of any of:
1. An S1 or S2 data incident, or any privacy breach, in the domain.
2. A KRI for the domain turning red, or amber for two quarters in a row.
3. A new or replaced system, data platform, or third party holding the domain's CDEs.
4. A merger, acquisition, divestiture or major reorganisation affecting the domain.
5. A new or changed regulatory requirement mapped to the domain in `catalogue/requirements.yaml`.
6. A change to the critical operations the domain supports, or to their disruption tolerances (for this trigger, within 30 days of the updated data map, PRC-OPS-01).

## 7. Minimum record

| Field | Example |
|---|---|
| Risk ID (operational risk system) | ORM-DR-0142 |
| Domain and CDEs in scope | Customer; CDE-CUS-001 to 014 |
| POL-02 category | 1 Quality |
| Cause, event, effect | Manual entry at onboarding → wrong date of birth → failed identity checks and KYC finding |
| Inherent impact, likelihood, rating | 3, 3, High |
| Mapped controls and last test result | CTL-DQ-001 (pass), CTL-DQ-002 (exceptions) |
| Effectiveness and residual rating | Partly effective, Medium |
| Appetite level and within appetite? | Low, no |
| Treatment, owner, due date | Validation at capture; data owner; 2027-03-31 |
| Operational Risk view | Agreed / dissent recorded |
| Assessment date and next due date | 2026-12-15, 2027-12-15 |

## 8. Testing and metrics
- CTL-GOV-003 samples assessments for currency, method and challenge (MET-GOV-03).
- CTL-GOV-005 tests that the appetite statement and strategy are approved and current (MET-GOV-24, MET-GOV-06).
- CTL-GOV-006 tests KRI reporting and escalation of breaches (MET-GOV-06, MET-GOV-07).
