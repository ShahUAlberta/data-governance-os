# POL-01 Enterprise Data Governance Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer |
| Approver | Board Risk Committee |
| Status | Draft v0.3 (revised 2027-01-01) |
| Review cycle | Every 2 years, or on material regulatory change |
| Satisfies | REQ-OSFI-E21-4.7-01, REQ-OSFI-E21-1.2-01, REQ-BCBS239-P1-01, REQ-NISTPF-GVPO-01, REQ-DMBOK-DG-01, REQ-OSFI-CG-II-01, REQ-OSFI-CG-II-02 |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Establish how [Institution] governs data as a strategic asset and manages data risk, so that data is trustworthy, protected, used appropriately and compliant with legal and regulatory obligations.

## 2. Scope
All data created, acquired, stored, processed, shared or disposed of by [Institution], its subsidiaries and third parties acting on its behalf, in any format, across the full data lifecycle.

## 3. Principles
1. **Data is owned.** Every critical data domain has an accountable executive owner.
2. **Data is fit for purpose.** Quality is defined by business need, measured and managed.
3. **Data is understood.** Critical data is defined, catalogued and traceable from source to use.
4. **Data is protected.** Data is classified and handled according to its sensitivity.
5. **Data is used appropriately.** Use, sharing and retention respect purpose, consent and law.
6. **Data risk is managed.** Data risk is identified, assessed, controlled and reported within the operational risk framework and risk appetite.

## 4. Accountabilities
| Role | Accountability |
|---|---|
| Board Risk Committee | Approves this policy, the privacy policy (POL-05) and the data risk appetite statement (as part of the enterprise risk appetite framework); oversees data risk against that appetite |
| Executive Risk Committee | Approves the other subordinate policies and the data risk strategy; receives data risk reporting; decides risk acceptance beyond council authority |
| Chief Data Officer | Owns the framework, the data risk strategy and the programme that delivers it; chairs the Data Owner Council; reports on programme effectiveness |
| Data Owner Council | Approves standards; resolves cross-domain issues; accepts data risk within delegated authority |
| Data owners | Accountable for the quality, protection and appropriate use of data in their domain |
| Data stewards | Operate governance processes for assigned data elements |
| Data custodians | Operate technical controls in line with owner requirements |
| Operational Risk (2nd line) | Independent oversight and challenge of data risk. Its challenge role is kept separate from the CDO's delivery role: it reports through the CRO (or equivalent), not the CDO, wherever the Data Governance Office sits (DGOS rule, based on OSFI's independence expectation) |
| Internal Audit (3rd line) | Independent assurance over this framework |

## 5. Mandatory requirements
5.1 Critical data domains and CDEs are identified and recorded in the authoritative inventory (STD-MDL-01).
5.2 Each critical domain has an owner who has formally accepted the role (STD-OWN-01).
5.3 Data quality for CDEs is measured against owner-approved thresholds (POL-03, STD-DQ-01).
5.4 Data risks are assessed and recorded in the operational risk system of record.
5.5 Data incidents are reported and managed per the data incident standard.
5.6 Exceptions to this policy require a time-bound, documented exception approved per §6.
5.7 A data risk management strategy and a programme to deliver it are approved, resourced and reviewed at least annually, alongside the board-approved data risk appetite (POL-02, CTL-GOV-005).
5.8 Data architecture and infrastructure for critical data can collect, aggregate, trace the lineage of and report that data across the enterprise (STD-ARC-01, CTL-ARC-001). Lineage and metadata standards are STD-MDL-02 and STD-MDL-03 (CTL-MDL-002, CTL-MDL-003).
5.9 Data is classified by sensitivity and protected in line with its classification across its lifecycle (POL-04). The scheme and handling rules are in STD-CLS-01 (CTL-CLS-001, CTL-CLS-003 to CTL-CLS-005).
5.10 Data incidents, including privacy breaches, are escalated and responded to under the data incident standard (STD-GOV-03), with severity-based timelines and external notification checks (CTL-GOV-007).
5.11 Everyone who manages or oversees data, including owners, stewards and custodians, completes role-based training (STD-GOV-04, CTL-GOV-008; stewards CTL-OWN-002).
5.12 Critical data is mapped to the critical operations it supports, so that data loss and corruption are considered when setting disruption tolerances, and restore tests show it can be recovered within them (PRC-OPS-01, CTL-OPS-001).

## 6. Exceptions
Exceptions are requested through the DGO, risk-assessed, approved by the data owner and the CDO (or the Executive Risk Committee if beyond appetite), limited to 12 months, and tracked to closure, following [PRC-GOV-03](../../04-operate/PRC-GOV-03-policy-exceptions.md).

## 7. Monitoring and reporting
Data risk is measured against the approved appetite. The CDO reports programme KPIs and data KRIs quarterly to the Executive Risk Committee and annually to the Board Risk Committee (MET-GOV-01, MET-GOV-03, MET-GOV-04, MET-OWN-01, MET-DQ-01, MET-DQ-04).

## 8. Related documents
POL-02 to POL-10; STD-GOV-01; STD-GOV-03; STD-GOV-04; STD-ARC-01; STD-OWN-01; STD-DQ-01; STD-MDL-01. The full list is in the [policy pack index](../../generated/policy-pack.md).
