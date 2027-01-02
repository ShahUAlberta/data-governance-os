# PB-CLS-02 Data misclassified or handled below its classification

**Incident type:** INC-CLS-02 · **Default severity:** S3 (S2 if Restricted data or personal information was reachable by people or parties without a need to know, or the mishandling was systemic) · **Controls:** CTL-CLS-001, CTL-CLS-003, CTL-GOV-007

## 1. Detect and triage (day 0–1)
- Sources: discovery scans (CTL-CLS-003), data loss prevention alerts with no transfer, access reviews, audit, staff reports, AI use register reviews.
- Establish: what data, its correct classification under [STD-CLS-01](../../02-define/standards/STD-CLS-01-classification-handling.md), where it is, since when, how labelled, and who could reach it.
- Check access logs. **If anyone without a need to know actually opened or copied the data, or it left the institution, switch to [PB-CLS-01](PB-CLS-01-unauthorised-access-exfiltration.md)**; if personal information may have been accessed, also run [PB-PRV-01](PB-PRV-01-privacy-breach.md).
- Rate severity with the [matrix](../severity-matrix.md). Notify the data owner and the DGO; Information Security for Restricted data.
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record the answer to each question in STD-GOV-03 §5, with who decided, in the [incident report](../../../templates/data-incident-report.md).

## 2. Contain
- Move the data to a store approved for its classification, or restrict access to the people who need it; remove copies from the wrong location (keep one secured copy if an investigation needs it).
- Correct the label and apply the protection rules for the right level (encryption, sharing settings, retention).
- If the data was entered into an unapproved AI tool, switch to [PB-AIM-01](PB-AIM-01-ai-model-data-incident.md) (Track A).

## 3. Diagnose
Root cause categories: label set wrongly at creation · data combined or aggregated into a higher level without relabelling · copied to a lower-level store (file share, collaboration site, test environment) · classification rule unclear · tool default too permissive · no discovery scan coverage.

## 4. Resolve
- Fix the cause: retrain the team, change the tool default, add a discovery rule, mask data in non-production, or clarify STD-CLS-01 through the Council.
- Systemic cases: scan the same pattern across other stores and record the results.

## 5. Close and learn
Log actions in the issue log (PRC-GOV-02); report trends in misclassification to the Council with MET-CLS metrics. S2: post-incident review (STD-GOV-03 §7).

## Closure criteria
Data correctly labelled and held under the right controls; access logs reviewed and exposure ruled out (or the incident moved to PB-CLS-01); cause fixed or accepted as an exception.
