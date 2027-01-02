# STD-MDL-01 Critical Data Element Identification and Inventory Standard

| Field | Value |
|---|---|
| Parent policy | POL-07; POL-01 §5.1 |
| Approver | Data Owner Council |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual |
| Controls | CTL-MDL-001 (inventory), CTL-OWN-001 (domain register ownership) |
| Supports | REQ-BCBS239-P4-01, REQ-OSFI-B13-2.2-01, REQ-NISTCSF2-IDAM-01 |
| Templates | [Domain register](../../../templates/domain-register.csv), [CDE inventory](../../../templates/cde-inventory.csv) |

A critical data element (CDE) is a data element whose error, loss, delay or misuse would materially affect the institution's regulatory obligations, financial position, critical operations, risk decisions or customers. This standard sets how critical domains and CDEs are identified, approved, recorded and kept current. Data quality requirements for CDEs are in [STD-DQ-01](STD-DQ-01-data-quality-cde.md).

Frequencies, test windows, sample sizes, counts, scoring rules and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Critical data domains

1. The institution keeps one **domain register** listing every data domain, whether it is critical, and why.
2. A domain is critical if it feeds any of the uses in §2.1 rated 3, or two or more uses rated 2.
3. Each critical domain has one accountable owner (STD-OWN-01) and at least one lead steward.
4. The DGO proposes changes to the register; the Data Owner Council approves additions, removals and changes to criticality (STD-GOV-01 §3).
5. The council reviews the whole register at least every 12 months, and whenever a business line, critical operation or material system is added or retired.

## 2. Identifying CDEs

### 2.1 Criteria

Score each candidate element against these uses. An element is a CDE if it scores 3 on any criterion, or 5 or more in total.

| Criterion | Score 3 | Score 2 | Score 1 |
|---|---|---|---|
| Regulatory reporting | Directly reported, or a direct input to a reported figure | Indirect input through an aggregation | Used only in supporting analysis |
| Financial statements | Directly drives a line item or disclosure | Input to a reconciliation or reserve | n/a |
| Capital, liquidity and risk measurement | Input to a capital, liquidity or limit calculation | Input to internal risk reporting | n/a |
| Critical operations | Loss or corruption would breach a disruption tolerance | Would degrade a critical operation within tolerance | n/a |
| Material models and AI | Model input or target for a material model | Input to a non-material model | n/a |
| Customer outcome | Drives pricing, eligibility, disclosures or payments to customers | Drives customer communications | n/a |
| Personal or sensitive information | Sensitive personal information, or used in an automated decision about a person | Other personal information | n/a |

### 2.2 Approach

1. Start top down from the outputs: regulatory reports, financial statements, capital and liquidity calculations, material models and critical operations. Trace back to the elements that feed them.
2. Then add elements bottom up from known pain points (interview findings, incidents, audit findings).
3. Baseline: aim for 10 to 20 CDEs per critical domain in year one. Enhanced: every element feeding a regulatory report or material model, traced to source.

### 2.3 Designation

| Step | Who | Output |
|---|---|---|
| Propose candidate CDEs with scores | Steward | Candidate list |
| Confirm scores and business definition | Data owner | Owner-approved list |
| Check consistency across domains (shared elements, duplicates) | DGO | Consolidated list |
| Approve designation | Data Owner Council (domain council in enhanced tier, under delegation) | Decision log entry |
| Record in the CDE inventory within 10 business days | Steward | Inventory record |

## 3. Minimum metadata

| Attribute | Baseline | Enhanced |
|---|---|---|
| CDE ID, name and business definition | ● | ● |
| Domain, data owner and steward | ● | ● |
| Criticality score and the criteria met | ● | ● |
| System of record and physical location (system, table, field) | ● | ● |
| Classification (STD-CLS-01) | ● | ● |
| Consumers: reports, models and critical operations that use it | ● | ● |
| For CDEs used by a critical operation: maximum tolerable data loss, maximum unavailability and latest restore test ([PRC-OPS-01](../../03-implement/PRC-OPS-01-critical-operations-data-mapping.md)) | ● | ● |
| Data quality dimensions, rules and thresholds (STD-DQ-01) | ● | ● |
| Lineage from source to each consuming report or model | Key hops (source, transformation, report) | Full lineage at field level, kept in a lineage tool |
| Retention rule | ○ | ● |
| Known limitations | ○ | ● (required for CDEs in critical reports, POL-03 2.8) |
| Last reviewed date | ● | ● |

● required · ○ recommended. MET-MDL-01 measures the share of CDEs with definition, owner, source and lineage recorded.

## 4. Keeping the inventory current

1. Stewards confirm their CDEs every six months and owners attest to them (CTL-MDL-001; DGOS default; calibrate).
2. Changes go through change management. A change to a system of record, transformation or consuming report must update the inventory before go-live.
3. A CDE is retired only with owner approval and a council decision log entry; its record is kept, marked retired, with the date and reason.
4. A new regulatory report, material model or critical operation triggers a CDE review for its inputs before first use.
5. Any data incident traced to an element that is not a CDE triggers a criticality review of that element.

## 5. Testing and metrics

- CTL-MDL-001 tests that every regulatory report and material model traces to inventoried CDEs with definition, owner and source (MET-MDL-01).
- CTL-OWN-001 tests that every critical domain in the register has an accepted owner (MET-OWN-01), and that the council reviewed the register in the last 12 months (DGOS default; calibrate).
- CTL-CLS-001 tests that every CDE carries a classification under §6 and that access to its system of record matches it (MET-CLS-01).

## 6. Classification

Every CDE is classified under [STD-CLS-01](STD-CLS-01-classification-handling.md) (POL-04), which on 2026-12-17 replaced the interim scheme first set out here. The four levels (Public, Internal, Confidential, Restricted) are unchanged, so existing classifications stay valid. The data owner sets the level when the CDE is designated and records it in the CDE inventory (`classification`); the domain register records the highest level in the domain. Any CDE containing personal information is at least Confidential (CTL-CLS-001).
