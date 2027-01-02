# STD-ARC-01 Data Architecture Principles Standard

| Field | Value |
|---|---|
| Parent policy | POL-01 §5.8; POL-07 |
| Approver | Data Owner Council, with the Enterprise Architecture review board consulted |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual |
| Controls | CTL-ARC-001 |
| Supports | REQ-OSFI-E21-4.7-08, REQ-BCBS239-P4-01, REQ-BCBS239-P2-01 |

This standard sets the principles that systems holding or moving critical data must follow, so that critical data can be collected, aggregated, traced and reported reliably, including under stress. It applies to new systems and to material changes to existing ones. Existing systems that feed critical reports are checked against A1 to A9 once within 12 months, and then every 3 years (DGOS defaults; calibrate). Gaps go into the IT plan with an owner and a date. Metadata and lineage requirements are in STD-MDL-02 and STD-MDL-03.

## 1. Principles

| # | Principle | Minimum requirement (baseline) | Enhanced |
|---|---|---|---|
| A1 | **Authoritative sources** | Each CDE has one system of record named in the CDE inventory; downstream uses read from it or from an approved copy, not from a local extract | Approved distribution points (for example a governed data platform) published and enforced |
| A2 | **One definition** | Each CDE has one approved business definition (STD-MDL-01); a system that calculates it differently names the difference | Definitions linked to physical fields in a catalogue tool |
| A3 | **Traceable** | For critical data, key lineage hops (source, main transformations, report or model) are documented when a change goes live | Field-level lineage captured automatically in a lineage tool |
| A4 | **Aggregable** | Critical risk data can be aggregated by legal entity, business line and risk type using shared reference data (identifiers for customers, counterparties, products, legal entities) | Plus by geography, industry and asset type, on demand within the timelines the institution sets for stress or crisis reporting |
| A5 | **Controlled by design** | DQ rules (STD-DQ-01) and reconciliations for CDEs are built into the change, not added afterwards | Automated controls at each key lineage hop |
| A6 | **Minimise manual handling** | A new end-user computing tool (spreadsheet, script) in a critical data flow is registered with an owner and an exit plan | No new end-user computing tools in critical flows without council approval |
| A7 | **Resilient** | Backup and recovery design meets the data loss and unavailability tolerances of the critical operations served (PRC-OPS-01) | Tested at design stage, including corrupted-backup scenarios |
| A8 | **Protected** | Data is stored and accessed in line with its classification (STD-CLS-01) | Data-centric protection (for example encryption and tokenisation) for Restricted data |
| A9 | **Retire cleanly** | When a system is decommissioned, its critical data is migrated or archived with retention rules applied, and the CDE inventory is updated | Migration reconciled and signed off by the data owner |

## 2. Data architecture sign-off
1. Any change that adds, moves, transforms or retires a CDE, or changes a system that a critical operation's data depends on, needs data architecture sign-off before go-live.
2. Sign-off checks the change against A1 to A9, and confirms the CDE inventory and domain register are updated. The reviewer is a data architect (or the DGO, in the baseline tier where no data architect role exists) and the data owner.
3. Gaps are either fixed before go-live or accepted as a time-bound exception under POL-01 §6, recorded with a risk ID.
4. Change management records the sign-off; changes without it are reported to the Data Owner Council.
5. [PRC-ARC-01](../../04-operate/PRC-ARC-01-data-change-control.md) sets the steps: a data impact assessment at initiation (G1) and this sign-off before go-live (G2).

## 3. Testing and metrics
- CTL-ARC-001 samples changes that touched CDEs or critical operations' data and checks for sign-off against the principles (MET-ARC-01), and tracks data incidents caused by recent changes (MET-ARC-02).
