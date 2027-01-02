# Data Risk Appetite Statement: template

> Replace text in [brackets]. Approved by the [Board Risk Committee] under POL-02 §5, at least annually, as part of or consistent with the enterprise risk appetite framework. KRI thresholds below are DGOS starting points; the [Executive Risk Committee] approves the calibrated values (STD-GOV-01 §3). Approval, review and reporting intervals are DGOS defaults to calibrate.

| Field | Value |
|---|---|
| Version and date | [v1.0, YYYY-MM-DD] |
| Approved by | [Board Risk Committee], [date, minute reference] |
| Proposed by | [Chief Data Officer], challenged by [Operational Risk] |
| Next review | [YYYY-MM-DD] |
| Tier | [Baseline / Enhanced] |

## 1. Overall statement
[Institution] relies on accurate, complete, timely and protected data to serve customers, run its critical operations, make decisions and meet its regulatory reporting obligations. It has a **low** appetite for data risk that could harm customers, misstate regulatory or board reports, or disrupt a critical operation beyond its tolerance. It accepts **moderate** data risk in non-critical data where the cost of control outweighs the harm, provided the risk is owned, assessed and visible.

## 2. Appetite by category

Appetite levels: **Low** (avoid; act at once on any breach), **Moderate** (accept within limits, with active treatment), **Higher** (accept, monitor).

| POL-02 category | Appetite | Statement (edit to fit) | KRIs (DGOS ID) |
|---|---|---|---|
| 1 Quality | Low for CDEs; moderate elsewhere | Critical data meets owner-approved quality thresholds; quality failures in regulatory reports are not tolerated | MET-DQ-01, MET-DQ-03, MET-DQ-04 |
| 2 Accountability | Low | Every critical domain has an accepted, in-role owner | MET-OWN-01 |
| 3 Availability and loss | Low for data supporting critical operations | Data supporting a critical operation can be restored within that operation's disruption tolerance | MET-OPS-02, MET-OPS-01 |
| 4 Integrity | Low | Unauthorised change to critical data is prevented or detected | MET-OPS-02 (integrity checks after restore); MET-CLS-06 (protection coverage) |
| 5 Confidentiality and privacy | Low | No privacy breach with real risk of significant harm through a control failure we could have prevented | MET-PRV-02, MET-GOV-08, MET-CLS-01 |
| 6 Traceability and aggregation | Low for critical reports; moderate elsewhere | Critical reports can be traced to source and aggregated on demand | MET-ARC-01, MET-MDL-02 (model and AI input lineage), MET-MDL-03 (critical report lineage) |
| 7 Inappropriate use | Low | Data is used only for its approved purpose and fitness | MET-AIM-04 (model data changes used before review), MET-CLS-02 (sensitive data exposed to unapproved AI tools); MET-PRV-04 (consent withdrawals actioned on time) |
| 8 Third-party data | Moderate | Third parties holding critical data are under contract terms that protect it | MET-SHR-04, MET-SHR-06, MET-SHR-09 |
| 9 Retention and disposal | Moderate | Data is kept and disposed of on the approved schedule | MET-RET-02, MET-RET-04 |
| All | Low | Data risk is assessed, incidents are contained and reported on time, and findings are fixed on time | MET-GOV-03, MET-GOV-04, MET-GOV-08, MET-GOV-09 |

## 3. KRI limits

Amber is the early warning trigger and red is outside appetite. A red KRI is escalated to the ERC within 10 business days (DGOS default; calibrate; POL-02 §6.4). The default thresholds come from `catalogue/metrics.yaml`; calibrate them here.

| KRI | Name | Amber (trigger) | Red (limit) | Calibrated value | Owner |
|---|---|---|---|---|---|
| MET-OWN-01 | Ownership coverage | < 100% | < 95% | [ ] | [CDO] |
| MET-DQ-01 | CDE quality score | < 98% | < 95% | [ ] | [Data owners] |
| MET-DQ-03 | DQ issue ageing | 1–3 | > 3 | [ ] | [Data owners] |
| MET-DQ-04 | Regulatory report restatements | 1 | > 1 | [ ] | [CFO / CRO] |
| MET-OPS-02 | Critical data restore tests within tolerance | < 100% | < 90% | [ ] | [Head of Data Governance] |
| MET-PRV-02 | Reportable privacy breaches (rolling 12 months) | 1–2 | > 2 | [ ] | [Chief Privacy Officer] |
| MET-GOV-08 | Reportable data incidents notified on time | n/a | < 100% | [ ] | [Chief Compliance Officer] |
| MET-GOV-03 | Data risk assessment currency | < 100% | < 90% | [ ] | [DGO] |
| MET-GOV-04 | Overdue data-related findings | 1–2 | > 2 | [ ] | [DGO] |

For data supporting a critical operation, limits typically sit below the operation's disruption tolerance, so they are reached first. Explain any exception here (POL-02 §5.4).

## 4. Enhanced tier: limits by business unit
Complete for at least categories 1, 3, 5 and 6.

| Business unit or legal entity | Category | KRI | Red limit | Notes |
|---|---|---|---|---|
| [Retail Banking] | 1 Quality | MET-DQ-01 | [ ] | [ ] |
| [Wealth] | 5 Confidentiality and privacy | MET-PRV-02 | [ ] | [ ] |

## 5. Reporting
- **Baseline:** quarterly KRI report to the ERC after Operational Risk review; annual data risk report to the BRC.
- **Enhanced:** quarterly KRI report to both the ERC and the BRC.
- The board summary uses MET-GOV-06 (data KRIs within appetite) as the headline measure.
