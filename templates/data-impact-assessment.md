# Data impact assessment (gate G1)

Use under [PRC-ARC-01](../docs/04-operate/PRC-ARC-01-data-change-control.md) at project initiation or change request, before design is approved. The requester completes it; the data steward and the DGO review it. A "yes" triggers the follow-on assessment shown; all must be done before data sign-off (G2).

| Field | Entry |
|---|---|
| Change or project ID | |
| Title and short description | |
| Requester; planned go-live | |
| Systems, feeds and end-user computing tools changed | |
| Data domains affected; data owners | |

## Screening questions

| # | Does the change... | Yes / No | If yes, follow-on | Done (date, reference) |
|---|---|---|---|---|
| 1 | Add, move, transform, retire or redefine a CDE? | | CDE inventory, definitions, DQ rules, lineage (STD-MDL-01, STD-MDL-03, STD-DQ-01) | |
| 2 | Change a system, feed or tool behind a critical operation? | | Critical operations data map and restore test plan (PRC-OPS-01) | |
| 3 | Feed or change a regulatory or risk report? | | Parallel run and reconciliation before cut-over (STD-RPT-01) | |
| 4 | Collect, use or share personal information in a new way? | | Privacy impact assessment ([template](privacy-impact-assessment.md); CTL-PRV-004) | |
| 5 | Change the classification of data, or where Confidential or Restricted data is stored? | | Classification and protection review (STD-CLS-01) | |
| 6 | Feed or change a model, or add or change an AI tool, feature or agent? | | Significant data change review; AI use register (STD-AIM-01, STD-AIM-02) | |
| 7 | Add or change a third party with access to institution data? | | Third-party data register, tier and contract data provisions (STD-SHR-01) | |
| 8 | Change how long data is kept, or how it is disposed of? | | Retention schedule mapping (STD-RET-01) | |
| 9 | Use production data in development or test environments? | | Masking or approval (STD-CLS-01) | |

If every answer is No, record "no data impact" with the steward's initials; the DGO samples these each quarter.

## Data sign-off (gate G2, before go-live)

| Check | Result |
|---|---|
| Follow-on assessments complete | |
| STD-ARC-01 principles A1 to A9 met, or gaps under an approved exception (ID) | |
| DQ rules and reconciliations built in and passing | |
| Lineage, CDE inventory and domain register updated | |

| Role | Name | Decision | Date |
|---|---|---|---|
| Data architect (or DGO, baseline) | | | |
| Data owner | | | |
