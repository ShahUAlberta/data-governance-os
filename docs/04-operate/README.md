# 04 · Operate

**Question:** What runs every week, month, quarter and year?

## Governance calendar

The full calendar, every control by frequency and every metric by reporting cadence, is generated from the catalogue: [governance calendar](../generated/governance-calendar.md) (`python tools/dgos.py calendar`; the CSV holds the controls only). The core rhythm:

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

| Cadence | Activity | Owner | Control / metric |
|---|---|---|---|
| Daily | DQ rules run; red breaches alerted | Stewards | CTL-DQ-001 · MET-DQ-01 |
| Weekly | DQ and data issue triage; exception and issue status updated. Triage is weekly. The controls run monthly | Lead stewards | CTL-DQ-002, CTL-GOV-012 |
| Monthly | Governance dashboard published; ownership reconciliation to HR; overdue issues reported; drift monitoring (High-rated models) | DGO, model owners | MET-OWN-01, MET-GOV-18, CTL-AIM-003 |
| Per change | Data impact assessment (G1) and data sign-off before go-live (G2). The control is tested quarterly | Requester, data architect, owner | CTL-ARC-001 · PRC-ARC-01 |
| Per report | Pre-submission reconciliation and attestation | Report owners | CTL-DQ-003, CTL-RPT-001 |
| Quarterly | Data Owner Council; KRIs against appetite to ERC; regulatory horizon; exception register; incident review; access and third-party checks; AI use register (enhanced tier) | CDO / DGO | CTL-GOV-002, CTL-GOV-006, CTL-GOV-007, CTL-GOV-009, CTL-GOV-013 |
| Semi-annual | CDE inventory and steward attestation; control self-assessment; classification, lineage and retention checks | Owners, control owners | CTL-MDL-001, CTL-OWN-002, CTL-GOV-014 |
| Annual | Policy and standard review; AI use register check; charter; risk appetite and data risk assessments; maturity assessment; culture and literacy; restore tests; third-party contracts and exit plans; board report | CDO | CTL-GOV-001, CTL-GOV-004, CTL-GOV-005, CTL-GOV-003, CTL-GOV-010, CTL-GOV-011, CTL-OPS-001 |

Run each Council meeting with the [agenda and minutes template](../../templates/council-agenda.md) and record decisions in the [decision log](../../templates/council-decision-log.csv).

## Procedures

| ID | Title | Use it when |
|---|---|---|
| [PRC-GOV-02](PRC-GOV-02-data-issue-management.md) | Data Issue Management | A gap needs a planned fix, whatever found it (DQ, testing, audit, regulator, incident follow-up). Log: [template](../../templates/data-issue-log.csv) |
| [PRC-GOV-03](PRC-GOV-03-policy-exceptions.md) | Policy and Standard Exception | A requirement will knowingly not be met for a time. [Request](../../templates/policy-exception-request.md), [register](../../templates/policy-exception-register.csv) |
| [PRC-ARC-01](PRC-ARC-01-data-change-control.md) | Data Change Control | A project or change touches CDEs, critical operations' data, personal information, models, third parties or retention. [Data impact assessment](../../templates/data-impact-assessment.md) |
