# POL-05 Privacy and Personal Information Policy

| Field | Value |
|---|---|
| Owner | Chief Privacy Officer |
| Approver | Board Risk Committee |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material change in privacy law (for example if Bill C-36 is passed) |
| Parent | POL-01 §3 principle 5 |
| Standards | STD-PRV-01 Personal Information Handling |
| Procedures | PRC-PRV-01 Real Risk of Significant Harm Assessment |
| Controls | CTL-PRV-001 to CTL-PRV-006, CTL-CLS-001 |
| Satisfies | REQ-PIPEDA-* (the parts of PIPEDA Part 1 and Schedule 1 that DGOS maps) |

## 1. Purpose
Set how [Institution] handles personal information so that it meets PIPEDA's ten fair information principles and breach duties, earns customers' and employees' trust, and is ready for changes in Canadian privacy law. This policy is a framework, not legal advice: the Privacy Office and Legal interpret the law for specific cases.

## 2. Scope
All personal information about identifiable individuals (customers, prospects, beneficial owners, guarantors and others) that [Institution] collects, uses or discloses in commercial activity, and all personal information about employees and job applicants where [Institution] is a federal work, undertaking or business (for example a bank), in any form, including information held by service providers for it. Provincial privacy laws can apply instead of or alongside PIPEDA. DGOS has a pack for Alberta only (PIPA, off by default). For other provinces, ask Legal.

## 3. Principles
[Institution] applies the ten PIPEDA principles. The table says what each means here and where the detail sits.

| # | Principle (PIPEDA Schedule 1) | What [Institution] does | Detail | Control |
|---|---|---|---|---|
| 1 | Accountability | Chief Privacy Officer designated; privacy programme with policies, training and monitoring; providers bound by contract | STD-PRV-01 §6; STD-GOV-04 | CTL-PRV-002, CTL-PRV-006 |
| 2 | Identifying purposes | Purposes identified, documented and appropriate before collection | STD-PRV-01 §2 | CTL-PRV-002 |
| 3 | Consent | Meaningful consent, in a form suited to sensitivity; withdrawal honoured | STD-PRV-01 §3 | CTL-PRV-003 |
| 4 | Limiting collection | Only what the purposes need, by fair and lawful means | STD-PRV-01 §4 | CTL-PRV-004 |
| 5 | Limiting use, disclosure and retention | Used only for identified purposes, or as the Act allows; kept only as long as needed, and kept while an access or correction request is open | STD-PRV-01 §2, §4; POL-06, STD-RET-01 | CTL-PRV-004, CTL-RET-001 |
| 6 | Accuracy | As accurate, complete and up to date as the purposes need | STD-DQ-01; STD-PRV-01 §5 | CTL-DQ-001, CTL-PRV-005 |
| 7 | Safeguards | Protection matched to sensitivity, including in disposal. Physical security of buildings, equipment and paper belongs to [Institution]'s security programme | STD-CLS-01; STD-PRV-01 §4 | CTL-CLS-001, CTL-PRV-004 |
| 8 | Openness | Privacy policy and notices readily available and plain | STD-PRV-01 §2 | CTL-PRV-002 |
| 9 | Individual access | Access within 30 days of receiving the request, unless extended as the Act allows; a written correction request answered within the same 30 days (PIPEDA s.8(1) and (3)), and the information corrected where shown to be wrong or incomplete | STD-PRV-01 §5 | CTL-PRV-005 |
| 10 | Challenging compliance | Simple complaint process with fixes where justified | STD-PRV-01 §5 | CTL-PRV-005 |

Breaches of security safeguards follow STD-GOV-03, [PB-PRV-01](../../06-respond/playbooks/PB-PRV-01-privacy-breach.md) and PRC-PRV-01 (CTL-PRV-001).

## 4. Requirements
4.1 Every processing activity involving personal information is in the personal information inventory with its purposes, consent form or the PIPEDA exception relied on, retention rule and owner (STD-PRV-01 §2).
4.2 A privacy impact assessment is completed before any new or changed processing that meets a STD-PRV-01 §4 trigger, including any use of personal information in a model or AI system (POL-09) and any transfer outside Canada. This is a DGOS rule based on guidance from the Office of the Privacy Commissioner. PIPEDA does not name privacy impact assessments.
4.3 Personal information is used in models, analytics and AI only for the purposes identified to the individual, with fresh consent for a new purpose, or where PIPEDA allows use without consent (s.7(2)). Synthetic data made from personal information follows STD-AIM-01 §6.2.
4.4 Every privacy breach is assessed for real risk of significant harm under PRC-PRV-01 and recorded. The record is kept for at least 24 months after the day the breach is determined to have occurred (Breach of Security Safeguards Regulations s.6(1)).
4.5 Staff who handle personal information complete privacy training (STD-GOV-04).

## 5. Accountabilities
| Role | Accountability |
|---|---|
| Board Risk Committee | Approves this policy; receives the annual privacy report (DGOS default; calibrate) |
| Chief Privacy Officer | Designated under principle 1; owns this policy, STD-PRV-01 and PRC-PRV-01; decides on real risk of significant harm |
| Data owners | Accountable for personal information in their domains: inventory entries, consent, PIAs for their changes |
| Data stewards and custodians | Operate consent, access, correction and disposal processes and safeguards |
| Third-Party Risk Management | Runs privacy due diligence with the Privacy Office for providers (CTL-PRV-006) |
| Information Security | Technical safeguards and breach containment |
| Data Governance Office | Links the CDE inventory, classification and lineage to the personal information inventory |
| Internal Audit | Independent assurance |

## 6. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Inventory | Processing activities for customer and employee data | Field-level mapping from the CDE inventory; automated discovery scans |
| PIA | Triggered changes, including transfers outside Canada | Plus periodic PIAs of high-risk processing |
| Automated decisions | Listed in the inventory | Automated decision inventory with explanation approach for each (readiness for Bill C-36) |
| Reporting | Annual privacy report to the BRC; privacy KRIs from the appetite statement to the ERC each quarter (POL-02 §6.3; DGOS default; calibrate) | Plus further privacy KRIs each quarter |

## 7. Exceptions
As POL-01 §6. No exception may permit a practice the Privacy Office or Legal considers unlawful.

## 8. Related documents
POL-01; POL-02; POL-09; STD-PRV-01; STD-GOV-03; PRC-PRV-01; PB-PRV-01; [Bill C-36 delta](../../../frameworks/bill-c36-delta.md); templates: [personal information inventory](../../../templates/personal-information-inventory.csv), [privacy impact assessment](../../../templates/privacy-impact-assessment.md), [privacy breach register](../../../templates/privacy-breach-register.csv).
