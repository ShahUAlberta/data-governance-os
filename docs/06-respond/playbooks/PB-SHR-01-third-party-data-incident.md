# PB-SHR-01 Third-party data incident or unauthorised data sharing

**Incident type:** INC-SHR-01 · **Default severity:** S3 (S2 if Confidential or Restricted data, critical data or personal information is involved, a tier 1 third party is affected, or the incident may be reportable) · **Controls:** CTL-SHR-002 to CTL-SHR-007

## 1. Detect and triage (hour 0–4)
- Sources: notice from the third party, its subcontractor or a regulator; security monitoring; unmapped outbound flow found in transfer or API logs; failed exit or data return; location change found in oversight; media or customer report.
- Confirm what happened: which third party (and subcontractor), what data and classification, how many records and customers, which critical operations, whether data is still exposed.
- Rate severity with the [matrix](../severity-matrix.md). Notify the business owner, Third-Party Risk Management, the data owner, the CISO, and the Privacy Office if personal information may be involved.
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Run the check when the third party first tells us. Do not wait for its investigation. Record each answer in the [incident report](../../../templates/data-incident-report.md): Is it a reportable technology or cyber incident under the OSFI advisory (24 hours)? Is personal information involved (run [PB-PRV-01](PB-PRV-01-privacy-breach.md))? Is it consumer-driven banking data? Once the Act applies, a breach of the safeguards that involves consumer data must be reported to the Bank of Canada immediately after the breach is determined (s.82), and consumers told as soon as feasible where there is a real risk of significant harm. Accountability stays with [Institution] even if the third party caused it.

## 2. Contain
- Ask the third party for its incident report, timeline and containment steps under the contract; escalate through the business owner if it is slow.
- Suspend or restrict data feeds, API keys and accounts the third party uses; rotate shared credentials.
- Unauthorised sharing: stop the flow, ask the recipient to return or delete the data and confirm in writing.

## 3. Diagnose
Root cause categories: third-party control failure · subcontractor · data sent beyond need · contract gap (no notice time, no audit right) · location change · sharing without agreement · unaccredited recipient · exit or return failure.

## 4. Resolve
- Agree remediation with the third party and check it (evidence, not assurance alone); use audit rights where needed.
- Correct data that was corrupted and reconcile it with the source; recover data that was not returned.
- Fix the contract, register entry, tier or data sharing agreement; decide with Third-Party Risk Management whether to continue, restrict or exit (STD-SHR-01 §8).

## 5. Close and learn
Update the register and due diligence for the third party; log contract and control actions in the improvement backlog. S1 and S2: post-incident review (STD-GOV-03 §7), including whether the notice time was met (MET-SHR-09).

## Closure criteria
Exposure stopped; notifications made or ruled out with reasons; data corrected, returned or deleted with evidence; contract or register gaps fixed or accepted; decision on the arrangement recorded.
