# PRC-OPS-01 Critical Operations Data Mapping Procedure

| Field | Value |
|---|---|
| Parent | POL-02 §5.4 and categories 3 and 4; POL-01 §5.12; see also STD-GOV-02 (data risk assessment) |
| Process owner | Head of Data Governance, with the operational resilience lead |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual, or when the critical operations list or a disruption tolerance changes |
| Controls | CTL-OPS-001 |
| Supports | REQ-OSFI-E21-3.1-01, REQ-OSFI-E21-3.2-01, REQ-OSFI-E21-4.7-05, REQ-OSFI-B13-2.2-01 |

The institution's operational resilience framework owns the list of critical operations, their end-to-end maps and their disruption tolerances. This procedure supplies the **data** part of those maps and checks that critical data can be recovered within tolerance. It does not set tolerances itself.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. When to run it
- Once for every critical operation, before its next tolerance review.
- Again within 60 days when a critical operation is added or changed, a tolerance changes, or a system, platform or third party that holds its critical data changes.
- In full every year, timed so that results feed the annual tolerance review and scenario testing.

## 2. Steps

| # | Step | Who | Output |
|---|---|---|---|
| 1 | Get the current list of critical operations, their owners and disruption tolerances (maximum time, and any data or volume measures) | Operational resilience lead | Critical operations list with tolerances |
| 2 | For each operation, identify the data domains and CDEs it needs to run, from the [domain register](../../templates/domain-register.csv) and [CDE inventory](../../templates/cde-inventory.csv). Include data needed to restart and reconcile after a disruption, not just to run | Data owners, with the operation owner | `critical_operations` filled for each domain and CDE |
| 3 | For each CDE, record the system of record, its upstream sources, and any third party that stores or processes it | Stewards, custodians | System and third-party dependencies, linked to the operation's end-to-end map |
| 4 | With the operation owner, record how much data the operation can lose (maximum tolerable data loss, as a time window or a number of transactions) and how long the data can be unavailable, both inside the disruption tolerance | Operation owner, data owner | `max_tolerable_data_loss` and `max_data_unavailability` in the CDE inventory |
| 5 | Compare the tolerable values with the backup and recovery design of each system (recovery point and recovery time objectives). Record any gap as a data risk in the operational risk system (STD-GOV-02, categories 3 and 4) | Custodians, Operational Risk | Gap list, risk IDs |
| 6 | Run or obtain a restore test of the critical data for each operation at least annually. The test restores the data, checks its integrity (counts, totals, key checks against a reference) and records the actual data loss and time | Custodians, with stewards | Restore test record (`restore_test_ref`) |
| 7 | Include at least one data loss or data corruption scenario in each critical operation's scenario testing (for example, corrupted data replicated to backups, or a third party unable to return data) (DGOS rule). This is the data part of the range of scenarios OSFI expects | Operational resilience lead, data owner | Scenario test results |
| 8 | Report coverage and test results to the Data Owner Council and the operational resilience lead; escalate any operation whose data cannot be recovered within tolerance to the ERC under POL-02 §6.4 | Data Governance Office | Inputs to MET-OPS-01 and MET-OPS-02 |

## 3. Baseline and enhanced

| Topic | Baseline | Enhanced |
|---|---|---|
| Mapping depth | Domains and CDEs per critical operation, with systems of record | Plus upstream sources, data flows and third parties to the first sub-processor |
| Restore testing | Annual restore test of each critical operation's data | Semi-annual, and after any major change to the system or backup design |
| Integrity checks after restore | Record counts and control totals | Plus field-level reconciliation of a CDE sample against a reference copy |
| Scenario testing | DGOS default: at least one data loss or corruption scenario in each critical operation's scenario testing. This is only the data part. OSFI expects a range of scenarios, with testing started by 2026-09-01 and complete for all critical operations by 2027-09-01 (E-21 §3.3 and OSFI's letter of 2024-08-22) | Several, including a cyber scenario where backups are also corrupted |

## 4. Records
Keep the mapping, gap list, restore test records and scenario results for at least seven years (DGOS default; follow the retention schedule). They are the evidence for CTL-OPS-001.
