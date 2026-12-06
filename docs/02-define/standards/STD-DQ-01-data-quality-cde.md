# STD-DQ-01 Data Quality Standard for Critical Data Elements

| Field | Value |
|---|---|
| Parent policy | POL-03 |
| Approver | Data Owner Council |
| Status | Draft v0.2 (revised 2026-12-06) |
| Controls | CTL-DQ-001, CTL-DQ-002, CTL-DQ-003, CTL-AIM-001 |

## 1. Required dimensions by CDE use

| CDE used in... | Completeness | Validity | Accuracy | Consistency | Timeliness | Uniqueness |
|---|---|---|---|---|---|---|
| Regulatory reporting | ● | ● | ● | ● | ● | ○ |
| Capital / liquidity / risk measurement | ● | ● | ● | ● | ● | ○ |
| Material models and AI | ● | ● | ● | ● | ○ | ○ |
| Customer communications and decisions | ● | ● | ● | ○ | ○ | ● |
| Financial statements | ● | ● | ● | ● | ● | ○ |

● required · ○ recommended

## 2. Threshold setting
- Owners set thresholds per rule with a green/amber/red band. Default starting point: green ≥ 98%, amber 95–98%, red < 95%.
- Regulatory reporting CDEs: accuracy and completeness green ≥ 99.5% (enhanced tier).
- Thresholds are reviewed annually, or after any incident traced to the CDE.

### 2.1 Weighting for the CDE quality score (MET-DQ-01)
Each CDE is weighted by its most critical use in the table in §1: regulatory reporting, financial statements, and capital, liquidity or risk measurement weight 3; material models and AI weight 2; other uses weight 1. Within a CDE, each required dimension counts equally. Owners may set a different scheme if it is documented and approved by the Data Owner Council.

## 3. Rule management
- Rules are catalogued with ID, CDE, dimension, logic, threshold, owner approval date.
- Rules run at least as often as the data is refreshed for its critical use.
- Rule changes follow change control and are approved by the steward and owner.

## 4. Issue management
Breaches create issues in the DQ issue register with severity per POL-03 §3. Issues past SLA escalate to the Data Owner Council (MET-DQ-03). A red breach on a regulatory reporting CDE opens incident INC-DQ-01 automatically.

## 5. Model and AI data (interim)
Before approval, model owners complete a data fitness assessment covering quality against this standard, lineage to authoritative sources, representativeness and known limitations (supports OSFI E-23).

This section is an interim measure until the model data standard (STD-AIM-01, planned) is written. OSFI E-23 §D.2 (model lifecycle: model data, development, deployment and monitoring; effective 2027-05-01) also expects: biases in data understood and managed; controls over data cleansing, synthetic data and proxy data; production data consistent with development data; and monitoring of input data drift. These are not yet covered here.
