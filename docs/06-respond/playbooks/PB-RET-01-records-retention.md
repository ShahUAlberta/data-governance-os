# PB-RET-01 Premature destruction or over-retention of records

**Incident type:** INC-RET-01 · **Default severity:** S3 (S2 if records required by FINTRAC, a regulator, litigation or a legal hold are lost, or over-retained personal information was breached) · **Controls:** CTL-RET-001, CTL-RET-002, CTL-RET-003, CTL-SHR-004

## 1. Detect and triage (hour 0–4)
- Sources: disposal run review, retrieval test, regulator or court request that cannot be met, legal hold check, discovery scan, audit finding.
- Confirm what happened: which record classes, stores, period and volume; whether any legal hold applied; whether a regulator or court request is pending.
- Rate severity with the [matrix](../severity-matrix.md). Notify the data owner, Legal and Compliance (and the Chief Anti-Money Laundering Officer for FINTRAC records).
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record each answer in the [incident report](../../../templates/data-incident-report.md): Must a regulator or court be told (Legal and Compliance decide)? Does over-retained data involve a privacy breach (run [PB-PRV-01](PB-PRV-01-privacy-breach.md))? Was a third party responsible? Were FINTRAC records lost or destroyed too soon (Compliance decides whether to send FINTRAC a voluntary self-declaration of non-compliance; FINTRAC says you should send one)? Could it be reportable to OSFI (its incident form counts destruction of information as a type of incident)?

## 2. Contain
- Premature destruction: stop further disposal runs on affected stores; secure any remaining copies (backups, archives, third-party copies) before they expire.
- Over-retention: restrict access to the over-retained records until disposal is approved.

## 3. Diagnose
Root cause categories: record class missing from the schedule · wrong period or trigger · legal hold not applied · automation fault · manual deletion · third party · backup expiry.

## 4. Resolve
- Recover what can be recovered from backups, archives or third parties; reconstruct records from other sources where allowed, and document what cannot be recovered.
- If a regulator's request is affected, Compliance tells the regulator early and agrees the response and timing. The time in the request or notice stands unless the regulator agrees to change it.
- Over-retention: approve and run disposal under STD-RET-01 §5, with evidence.

## 5. Close and learn
Update the schedule, store mapping or retention configuration; fix the hold process; log actions in the improvement backlog. S1 and S2: post-incident review (STD-GOV-03 §7).

## Closure criteria
Losses recovered or documented; regulator or court response agreed where needed; over-retained records disposed of with evidence; root cause fixed or accepted.
