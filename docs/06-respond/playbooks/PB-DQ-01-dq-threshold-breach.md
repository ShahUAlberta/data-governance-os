# PB-DQ-01 Critical data quality threshold breach

**Incident type:** INC-DQ-01 · **Default severity:** S3 (S2 if customer, financial, regulatory or model impact) · **Controls:** CTL-DQ-001, CTL-DQ-002

## 1. Detect and triage (hour 0–4)
- Alert fires on a red breach, or the steward reports a pattern of amber breaches (the same CDE amber in three periods in a row; DGOS default; calibrate). Steward confirms it is real (not a rule or load fault).
- Identify downstream consumers using lineage: reports, models, customer processes.
- Rate severity with the [matrix](../severity-matrix.md). If S2 or above, notify the data owner and Operational Risk.
- If the CDE feeds a model, tell the model owner: a material data issue is a trigger for model review and monitoring under OSFI Guideline E-23.
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record the answer to each question, with who decided, in the [incident report](../../../templates/data-incident-report.md) (STD-GOV-03 §5 lists the rules and clocks):
  - Could this be reportable to OSFI under the Technology and Cyber Security Incident Reporting Advisory (initial report within 24 hours, or sooner if possible, when the incident meets the advisory's definition and criteria; STD-GOV-03 §1 says when the clock starts)? Engage Technology Risk and Compliance.
  - Does it involve personal information, for example data disclosed to the wrong customer? Hand it to the Privacy Office to assess real risk of significant harm under PIPEDA. Run [PB-PRV-01](PB-PRV-01-privacy-breach.md) alongside this playbook.
  - Was it caused by a third party? Invoke the contract's incident notification terms and inform Third-Party Risk Management (OSFI Guideline B-10).

## 2. Contain (same day for S2)
- Stop or flag downstream use: hold the report run, put a data-quality caveat on dashboards, pause the automated decision if customers could be harmed.
- Record the containment decision and who made it.

## 3. Diagnose
- Root cause categories: source system defect · interface or ETL failure · manual entry · reference data change · upstream third party · rule defect.
- Quantify affected records, period and value.

## 4. Resolve
- Correct data at source where possible; document any downstream correction.
- Re-run DQ rules to verify; owner signs off.
- If customers were affected, engage the customer remediation process.

## 5. Close and learn
- Close with root cause, fix, verification evidence.
- Ask: should the threshold, the rule, or a preventive control change? Log the action in the improvement backlog.

## Closure criteria
Rule back to green for 3 consecutive runs (DGOS default; calibrate); root cause recorded; preventive action logged or justified as not needed.
