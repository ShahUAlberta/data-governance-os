# POL-03 Data Quality Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer |
| Approver | Executive Risk Committee |
| Status | Draft v0.3 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material change |
| Satisfies | REQ-OSFI-E21-4.7-03, REQ-BCBS239-P3-01, REQ-BCBS239-P4-01, BCBS 239 principles 5 to 11 through STD-RPT-01, REQ-PIPEDA-4.6-01, REQ-DMBOK-DQ-01 |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Ensure data is accurate, complete, timely and fit for its intended uses, especially for regulatory reporting, risk measurement, financial reporting, models and customer outcomes.

## 2. Requirements
2.1 **Define.** Data owners set quality requirements for each CDE across the applicable dimensions: completeness, accuracy, validity, consistency, timeliness and uniqueness.
2.2 **Measure.** Automated DQ rules monitor CDEs against owner-approved thresholds (STD-DQ-01).
2.3 **Report.** DQ results are visible to owners and stewards and reported to the Data Owner Council monthly.
2.4 **Remediate.** Breaches are logged as issues, root-caused and fixed within SLA by severity.
2.5 **Prevent.** Recurring issues are fixed at source; new systems and changes include DQ requirements by design.
2.6 **Reconcile.** Regulatory and risk reports are reconciled to authoritative sources before submission.
2.7 **Personal information.** Personal information is kept as accurate, complete and current as its purpose requires, and corrected when individuals show it is wrong.
2.8 **Disclose limitations.** Known data quality limitations in critical risk, regulatory and management reports (including legal limits on sharing data between countries) are quantified where possible, disclosed to report users, and tracked to remediation.

## 3. Remediation SLAs (default, calibrate to appetite)
| Severity | Response | Fix or interim control |
|---|---|---|
| Critical | 4 hours | 5 business days |
| High | 1 business day | 20 business days |
| Medium | 5 business days | 60 business days |
| Low | 10 business days | Next planned release |

## 4. Controls and metrics
CTL-DQ-001, CTL-DQ-002, CTL-DQ-003, CTL-AIM-001, CTL-RPT-001 to CTL-RPT-004 · MET-DQ-01 to MET-DQ-05, MET-AIM-01, MET-RPT-01 to MET-RPT-04, MET-RPT-07. Regulatory reporting and end-user computing rules are in STD-RPT-01.
