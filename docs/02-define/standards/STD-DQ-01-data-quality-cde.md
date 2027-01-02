# STD-DQ-01 Data Quality Standard for Critical Data Elements

| Field | Value |
|---|---|
| Parent policy | POL-03 |
| Approver | Data Owner Council |
| Status | Draft v0.5 (revised 2027-01-02) |
| Review cycle | Annual |
| Controls | CTL-DQ-001, CTL-DQ-002, CTL-DQ-003 (model data: see STD-AIM-01) |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Required dimensions by CDE use

| CDE used in... | Completeness | Validity | Accuracy | Consistency | Timeliness | Uniqueness |
|---|---|---|---|---|---|---|
| Regulatory reporting | ● | ● | ● | ● | ● | ○ |
| Capital / liquidity / risk measurement | ● | ● | ● | ● | ● | ○ |
| Material models and AI | ● | ● | ● | ● | ● | ○ |
| Customer communications and decisions | ● | ● | ● | ○ | ● | ● |
| Financial statements | ● | ● | ● | ● | ● | ○ |

● required · ○ recommended

## 2. Threshold setting
- Owners set thresholds per rule with a green/amber/red band. Default starting point: green ≥ 98%, amber 95% to under 98%, red < 95%.
- Regulatory reporting CDEs: accuracy and completeness green ≥ 99.5% (enhanced tier; DGOS default; calibrate).
- Thresholds are reviewed annually, or after any incident traced to the CDE.

### 2.1 Weighting for the CDE quality score (MET-DQ-01)
Each CDE is weighted by its most critical use in the table in §1: regulatory reporting, financial statements, and capital, liquidity or risk measurement weight 3; material models and AI weight 2; other uses weight 1. Within a CDE, each required dimension counts equally. Owners may set a different scheme if it is documented and approved by the Data Owner Council.

## 3. Rule management
- Rules are catalogued with ID, CDE, dimension, logic, threshold, owner approval date.
- Rules run at least as often as the data is refreshed for its critical use.
- Rule changes follow change control and are approved by the steward and owner.

### 3.1 Machine-readable rules (optional, recommended for critical reports)
Rules may be kept as data contracts in Open Data Contract Standard (ODCS) format, one per interface carrying CDEs. `python tools/dgos.py dqcheck` runs the contract's library rules on an extract and reports the inputs to MET-DQ-01 and MET-DQ-02. See the [worked example](../../../examples/README.md).

## 4. Issue management
Breaches create issues in the DQ issue register with severity per POL-03 §3. Issues past SLA escalate to the Data Owner Council (MET-DQ-03). Reports reconciled before submission are measured by MET-DQ-05 (CTL-DQ-003). A red breach on a regulatory reporting CDE opens incident INC-DQ-01 automatically.

## 5. Baseline and enhanced

| Topic | Baseline | Enhanced |
|---|---|---|
| Dimensions | The required dimensions in §1 | Plus the recommended dimensions in §1 |
| Thresholds | The default thresholds in §2 | 99.5% for accuracy and completeness of regulatory reporting data |
| Running rules | As in §3 | Same |

## 6. Model and AI data
The quality dimensions in §1 for "material models and AI" apply to model data. Everything else about model data (fitness assessment, representativeness and bias, cleansing, synthetic and proxy data, development-to-production consistency and drift) is in [STD-AIM-01 Model Data Standard](STD-AIM-01-model-data.md), which replaced the interim text of this section on 2026-12-17.
