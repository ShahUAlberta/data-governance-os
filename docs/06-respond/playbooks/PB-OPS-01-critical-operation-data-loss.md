# PB-OPS-01 Critical operation disrupted by data loss or corruption

**Incident type:** INC-OPS-01 · **Default severity:** S2 (S1 if the critical operation is disrupted, its disruption tolerance is at risk or breached, or data cannot be restored to a known good point within the recovery target) · **Controls:** CTL-OPS-001, CTL-ARC-001, CTL-GOV-007

This playbook covers the **data** response. The institution's business continuity, disaster recovery and crisis plans lead the overall response; the data owner and the DGO work inside them.

## 1. Detect and triage (hour 0–2)
- Sources: failed batch or reconciliation, application errors, ransomware or other cyber alert, customer complaints, a failed restore test, a third-party notice.
- Confirm which critical operation is affected and which data: use the [critical operations data map](../../03-implement/PRC-OPS-01-critical-operations-data-mapping.md) to find the CDEs, systems and third parties behind it.
- Establish the last known good point for the data and how much has changed since (the recovery point), and how long until the disruption tolerance is breached.
- Rate severity with the [matrix](../severity-matrix.md) (operational resilience row). Notify the operational resilience lead, the CISO if a cyber cause is possible, the data owner and the DGO.
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record in the [incident report](../../../templates/data-incident-report.md): Is it a reportable technology or cyber incident under the OSFI advisory (24 hours)? Is personal information lost, corrupted or exposed (run [PB-PRV-01](PB-PRV-01-privacy-breach.md))? Is a third party involved (contract notice terms, [PB-SHR-01](PB-SHR-01-third-party-data-incident.md))? Record it as an operational risk event.

## 2. Contain
- Stop the spread: pause feeds, batch jobs and interfaces that would copy corrupted data downstream; isolate affected systems if a cyber cause is suspected (Information Security decides).
- Protect the good copies: confirm backups and replicas are intact and not reachable by the cause (for example ransomware); take a forensic copy before restoring if Information Security asks.
- Tell downstream users, report owners and model owners which data not to rely on, and since when.

## 3. Diagnose
Root cause categories: cyber attack (ransomware, destructive malware) · failed or faulty change · batch or interface failure · storage or replication fault · human error · third-party failure · backup not restorable.

## 4. Resolve
- Restore from the last known good point, then reprocess or re-enter transactions since then; reconcile record counts and control totals with sources before the operation resumes.
- The data owner confirms the restored data is complete and accurate for the operation's needs before sign-off; for CDEs, run the DQ rules (STD-DQ-01) on the restored data.
- If data cannot be fully restored, the owner decides with the business how to rebuild it (sources, customers, third parties) and how to deal with customers affected.

## 5. Close and learn
- Post-incident review within 30 days of closure for S1 and S2 (STD-GOV-03 §3 and §7; DGOS default), covering: was the tolerance met; did the restore work as tested (CTL-OPS-001); was the change process followed if a change was the cause (PRC-ARC-01, MET-ARC-02).
- Update the critical operations data map, restore test plan and scenario library; log actions in the issue log (PRC-GOV-02).

## Closure criteria
Operation running normally on reconciled data; notifications made or ruled out with reasons; downstream users told the data is reliable again; root cause fixed or accepted as an exception; restore and tolerance lessons recorded.
