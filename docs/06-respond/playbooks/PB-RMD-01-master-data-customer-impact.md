# PB-RMD-01 Master or reference data duplication or corruption with customer impact

**Incident type:** INC-RMD-01 · **Default severity:** S3 (S2 if customers are wrongly charged, contacted, refused or reported, or regulatory reporting, anti-money laundering monitoring or sanctions screening is affected) · **Controls:** CTL-RMD-001, CTL-GOV-007

## 1. Detect and triage (day 0–1)
- Sources: duplicate or match-rate monitoring (MET-RMD metrics), customer complaints (two statements, wrong address, merged accounts), returned mail, reconciliation breaks, failed screening matches, a reference data load error (rates, code sets, hierarchies).
- Establish: which entity or code set, how many records and customers, since when, which downstream systems and reports consumed it.
- Rate severity with the [matrix](../severity-matrix.md). Notify the master or reference data owner, the DGO, and the business lines serving the affected customers.
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record the answer to each question in STD-GOV-03 §5, with who decided. If a wrong merge exposed one customer's information to another, run [PB-PRV-01](PB-PRV-01-privacy-breach.md). If a filed report is affected, run [PB-DQ-02](PB-DQ-02-regulatory-report-error.md). If anti-money laundering monitoring or sanctions screening may have missed a match, tell the Chief Anti-Money Laundering Officer at once. Record decisions in the [incident report](../../../templates/data-incident-report.md).

## 2. Contain
- Stop the bad load or merge; freeze automatic merges or survivorship rules if they caused it.
- Flag affected records so that downstream processes (statements, collections, marketing, screening) skip or hold them.
- Restore reference data from the golden source (CTL-RMD-001) and redistribute.

## 3. Diagnose
Root cause categories: matching rule too loose (false merge) or too strict (duplicates) · onboarding without duplicate check · source system creating its own records outside the golden source · reference data change not approved or not distributed · migration or integration error.

## 4. Resolve
- Unmerge or merge records with steward review; correct downstream copies and reconcile them to the golden source.
- Remediate customers: reverse wrong charges, correct credit bureau reporting, re-send correct communications, apologise; track to completion with the business line.
- Check complaint duties with Compliance. Record each complaint.
- Re-run sanctions screening and anti-money laundering monitoring on the corrected records if either was affected. Send any match to the Chief Anti-Money Laundering Officer at once.

## 5. Close and learn
Log actions in the issue log (PRC-GOV-02); tune matching rules through the master data change process. S2: post-incident review (STD-GOV-03 §7), including customer remediation results.

## Closure criteria
Records corrected in the golden source and downstream; customer remediation complete; notifications made or ruled out with reasons; matching or distribution cause fixed or accepted as an exception.
