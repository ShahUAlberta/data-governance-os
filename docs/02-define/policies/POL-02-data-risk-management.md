# POL-02 Data Risk Management Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer, with the Chief Risk Officer for §5 and §6 |
| Approver | Executive Risk Committee (the appetite statement in §5 goes to the Board Risk Committee) |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material regulatory change; appetite statement annually |
| Parent | POL-01 §3 principle 6 and §5.4, §5.7 |
| Standards | STD-GOV-02 Data Risk Assessment |
| Controls | CTL-GOV-003, CTL-GOV-005, CTL-GOV-006, CTL-OPS-001 |
| Satisfies | REQ-OSFI-E21-4.7-01, REQ-OSFI-E21-4.7-04, REQ-OSFI-E21-2.2-01, REQ-OSFI-E21-1.2-01, REQ-OSFI-CG-II-01, REQ-OSFI-CG-II-02 |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Set how [Institution] identifies, assesses, limits, monitors and reports data risk as part of its operational risk management framework, so that data supporting critical operations, decisions, customers and regulatory reporting stays accurate, complete, timely, secure and protected.

## 2. Scope
All data in scope of POL-01, across the whole data lifecycle: collection or creation, storage, processing, use, sharing, and retention and disposal. It covers data held or processed by third parties on [Institution]'s behalf.

This policy does not replace the enterprise operational risk policy. It adds the data-specific rules; where the two differ, the stricter rule applies, and the operational risk system of record, rating scales and taxonomy stay the enterprise ones.

## 3. Definitions
- **Data risk:** the risk of loss or harm (financial, customer, regulatory, operational or reputational) from data that is inaccurate, incomplete, late, unavailable, lost, corrupted, disclosed, misused or kept too long, at any point in its lifecycle.
- **Data risk appetite:** the amount and type of data risk [Institution] is willing to accept to meet its objectives, set within the enterprise risk appetite framework.
- **Key risk indicator (KRI):** a metric in `catalogue/metrics.yaml` with thresholds that gives early warning of data risk. The KRIs in the appetite statement show if data risk is within appetite. Amber is the early warning trigger; red means outside appetite.
- **Critical operation** and **disruption tolerance:** as defined in the institution's operational resilience framework under OSFI Guideline E-21.

## 4. Data risk categories
Every data risk assessment and the appetite statement use these categories. Each maps to an operational risk taxonomy entry chosen by Operational Risk.

| # | Category | What goes wrong | Main DGOS domain | Where DGOS covers it |
|---|---|---|---|---|
| 1 | Quality | Data is inaccurate, incomplete, inconsistent or late for its use | DQ | POL-03, STD-DQ-01 |
| 2 | Accountability | No one answers for a critical domain or element | OWN | STD-OWN-01 |
| 3 | Availability and loss | Data cannot be reached, or is lost, when a critical operation needs it | OPS | PRC-OPS-01, CTL-OPS-001 |
| 4 | Integrity | Data is changed or corrupted without authorisation | OPS, CLS | PRC-OPS-01 (restore integrity); STD-CLS-01 |
| 5 | Confidentiality and privacy | Data is disclosed, accessed or used without authority, including privacy breaches | CLS, PRV | STD-GOV-03, PB-PRV-01; POL-04, STD-CLS-01, POL-05, STD-PRV-01 |
| 6 | Traceability and aggregation | Critical data cannot be traced to source or aggregated quickly and correctly | MDL, ARC, RPT | STD-MDL-01; STD-ARC-01; POL-07, STD-MDL-03, STD-RPT-01 |
| 7 | Inappropriate use | Data is used outside its purpose, consent or fitness (including models and AI) | PRV, AIM | POL-09, STD-AIM-01, STD-AIM-02, PB-AIM-01; POL-05, STD-PRV-01 |
| 8 | Third-party data | A third party mishandles, loses or fails to return data | SHR | POL-08, STD-SHR-01, PB-SHR-01 |
| 9 | Retention and disposal | Data is kept too long, or disposed of before a legal or business need ends | RET | POL-06, STD-RET-01, PB-RET-01 |

## 5. Data risk appetite
5.1 The Board Risk Committee approves a data risk appetite statement at least annually, as part of, or consistent with, the enterprise risk appetite framework. The template is [templates/data-risk-appetite-statement.md](../../../templates/data-risk-appetite-statement.md).
5.2 The statement gives a qualitative appetite level (low, moderate or higher) for each category in §4, and at least one KRI per category that DGOS can measure today, or the reason why none is yet available.
5.3 KRI thresholds are proposed by the Data Governance Office, challenged by Operational Risk and approved by the Executive Risk Committee (STD-GOV-01 §3).
5.4 Appetite limits for data that supports a critical operation typically sit below that operation's disruption tolerance. An exception is explained in the appetite statement (DGOS rule). DGOS rule: act when a limit is close, so that a breach of appetite is not the first signal that a tolerance is at risk.
5.5 **Baseline:** qualitative appetite with KRI thresholds set at enterprise level. **Enhanced:** adds quantitative limits by business unit or legal entity for at least categories 1, 3, 5 and 6, and quarterly reporting to the Board Risk Committee.

## 6. Assessment, monitoring and escalation
6.1 Data owners assess data risk for each critical data domain at least annually, and whenever a STD-GOV-02 trigger occurs, using the STD-GOV-02 method. Results are recorded in the operational risk system of record (CTL-GOV-003).
6.2 Operational Risk independently challenges every assessment of a critical domain and records its view (REQ-OSFI-E21-1.2-01).
6.3 The Data Governance Office measures every appetite KRI each quarter and reports them to the Executive Risk Committee after Operational Risk review (CTL-GOV-006).
6.4 A KRI at red, or a residual rating above appetite, is escalated to the Executive Risk Committee within 10 business days (DGOS default; calibrate) with an owner and a remediation plan or a request to accept the risk. The plan, or the request, goes to the Board Risk Committee at its next meeting (DGOS default; calibrate; STD-GOV-01 §6).
6.5 Accepting data risk follows STD-GOV-01 §3: the Data Owner Council within appetite, the Executive Risk Committee beyond appetite. Acceptances are time-bound (at most 12 months; DGOS default; calibrate) and recorded in the decision log.

## 7. Strategy and programme
7.1 The CDO maintains a data risk management strategy and a programme to deliver it, with milestones, resources and named owners. The Executive Risk Committee approves both at least annually (CTL-GOV-005).
7.2 The strategy gives priority to data supporting critical operations, data needed for decision-making (including regulatory reports), personal information and proprietary information.

## 8. Accountabilities
| Role | Accountability under this policy |
|---|---|
| Board Risk Committee | Approves the data risk appetite statement; receives the annual (enhanced: quarterly) data risk report |
| Executive Risk Committee | Approves this policy, the data risk strategy and KRI thresholds; decides on breaches and acceptances beyond appetite |
| Chief Risk Officer | Owns the enterprise operational risk framework into which data risk is integrated; sponsors Operational Risk's challenge |
| Chief Data Officer | Owns this policy, the strategy and programme; proposes the appetite statement |
| Data owners | Assess, own and treat data risk in their domain; propose acceptances |
| Data Governance Office | Runs the assessment calendar; measures and reports KRIs; keeps the KRI catalogue |
| Operational Risk (2nd line) | Challenges assessments and KRI reports; proposes and challenges thresholds |
| Internal Audit (3rd line) | Gives independent assurance over this policy's design and operation |

## 9. Exceptions
As POL-01 §6. An exception that leaves data risk above appetite is decided by the Executive Risk Committee.

## 10. Related documents
POL-01; STD-GOV-01; STD-GOV-02; STD-GOV-03 (data incidents); STD-GOV-04 (training); STD-ARC-01 (architecture); [data risk appetite statement template](../../../templates/data-risk-appetite-statement.md); [RACI](../../01-establish/raci.md).
