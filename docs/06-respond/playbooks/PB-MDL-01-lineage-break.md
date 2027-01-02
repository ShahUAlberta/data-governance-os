# PB-MDL-01 Lineage break or undocumented change on a critical data path

**Incident type:** INC-MDL-01 · **Default severity:** S3 (S2 if a regulatory report due or filed, a board risk report or a material model is affected and its output cannot be shown to be correct) · **Controls:** CTL-MDL-003, CTL-MDL-002, CTL-ARC-001, CTL-GOV-007

## 1. Detect and triage (day 0–1)
- Sources: lineage review or tool alert (a hop disappeared or changed), data contract schema check failing, reconciliation break with no known cause, a report or model owner who cannot explain a movement, a change found in production that skipped data sign-off.
- Establish: which critical reports, models and critical operations sit downstream (use the lineage and the CDE inventory), what changed and when, and whether outputs since then may be wrong.
- Rate severity with the [matrix](../severity-matrix.md). Notify the report or model owners, the data owner and the DGO.
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record the answer to each question in STD-GOV-03 §5, with who decided. If a filed report may be wrong, run [PB-DQ-02](PB-DQ-02-regulatory-report-error.md). If a model ran on changed data, run [PB-AIM-01](PB-AIM-01-ai-model-data-incident.md). Record the decisions in the [incident report](../../../templates/data-incident-report.md).

## 2. Contain
- Hold or caveat outputs that depend on the broken path until they are verified; tell recipients.
- If an unapproved change caused it, decide with the change owner whether to roll back.

## 3. Diagnose
Root cause categories: source system change not communicated · transformation changed without data sign-off (PRC-ARC-01) · end-user computing step added or changed · lineage tool not harvesting a platform · documentation not updated after an approved change · third-party feed change.

## 4. Resolve
- Re-trace the path from source to output and document it to [STD-MDL-02](../../02-define/standards/STD-MDL-02-lineage-provenance-minimum.md) (models and AI) or [STD-MDL-03](../../02-define/standards/STD-MDL-03-metadata-lineage.md) (critical reports).
- Re-run reconciliations for the affected period; confirm outputs were correct, or correct them through PB-DQ-02 or PB-AIM-01.
- Put the change through data sign-off retroactively, and update data contracts and the CDE inventory.

## 5. Close and learn
Log actions in the issue log (PRC-GOV-02). Tag the incident with the change ID (MET-ARC-02). S2: post-incident review (STD-GOV-03 §7), including why change control did not catch it.

## Closure criteria
Lineage re-established and documented; affected outputs verified or corrected; the change approved or rolled back; the gap in change control or lineage coverage fixed or accepted as an exception.
