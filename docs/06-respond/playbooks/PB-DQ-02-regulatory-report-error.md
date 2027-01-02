# PB-DQ-02 Regulatory or risk report data error

**Incident type:** INC-DQ-02 · **Default severity:** S2 (S1 if filed and material) · **Controls:** CTL-DQ-003, CTL-MDL-001 · **Potentially reportable**

## 1. Immediate (within 2 hours of discovery)
- Report owner informs the data owner, Regulatory Reporting lead, Compliance and the DGO.
- Establish: filed, sent to the board, or not yet? Which return or report, which periods, which CDEs? Late or wrong?
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record the answer to each question, with who decided, in the [incident report](../../../templates/data-incident-report.md) (STD-GOV-03 §5 lists the rules and clocks):
  - Could this be reportable to OSFI under the Technology and Cyber Security Incident Reporting Advisory (initial report within 24 hours, or sooner if possible, when the incident meets the advisory's definition and criteria; STD-GOV-03 §1 says when the clock starts)? Engage Technology Risk and Compliance.
  - Does it involve personal information, for example data disclosed to the wrong customer? Hand it to the Privacy Office to assess real risk of significant harm under PIPEDA. Run [PB-PRV-01](PB-PRV-01-privacy-breach.md) alongside this playbook.
  - Was it caused by a third party? Invoke the contract's incident notification terms and inform Third-Party Risk Management (OSFI Guideline B-10).

## 2. Assess materiality (within 1 business day)
- Quantify the misstatement against the return's materiality and any regulatory thresholds or ratios.
- Compliance and Regulatory Reporting decide whether to notify the regulator and whether a resubmission is needed. Record the decision and rationale. If an OSFI return fails a validation rule, correct it at once: OSFI counts it as not filed.

## 3. Correct
- Trace the error through lineage to its source CDE(s).
- Correct, re-reconcile and obtain sign-off at the same level as the original submission.
- Resubmit if required, through the regulator's normal channel, or send the board or committee a corrected report with a note on what changed.

## 4. Root cause and prevention
- Run [PB-DQ-01](PB-DQ-01-dq-threshold-breach.md) steps 3–5 for each source CDE.
- Check whether the CDE was in the inventory and covered by DQ rules. If not, that is a CTL-MDL-001 gap: add it.
- Update MET-DQ-04 and report at the next Executive Risk Committee.

## Closure criteria
Corrected filing accepted (if resubmitted), or corrected report received by the board or committee; root cause fixed; inventory and rule gaps closed; regulator correspondence filed.
