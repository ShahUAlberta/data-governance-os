# POL-07 Metadata, Lineage and Critical Data Elements Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer |
| Approver | Executive Risk Committee |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material regulatory change |
| Parent | POL-01 §5.1 and §5.8 |
| Standards | STD-MDL-01 CDE Identification and Inventory; STD-MDL-02 Minimum Lineage and Provenance; STD-MDL-03 Metadata and Lineage; STD-ARC-01 Data Architecture Principles |
| Controls | CTL-MDL-001, CTL-MDL-002, CTL-MDL-003, CTL-ARC-001 |
| Satisfies | REQ-OSFI-E21-4.7-08, REQ-BCBS239-P2-02, REQ-BCBS239-P3-02, REQ-BCBS239-P4-01, REQ-DMBOK-MD-01, REQ-OSFI-E23-D-03 |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Make [Institution]'s important data findable, understood and traceable: which data is critical, what it means, where it lives, where it came from and how it was changed on the way to a report, a model or a decision. OSFI Guideline E-21 §4.7 expects architecture that can trace the lineage of critical data, and lineage remains a challenging part of BCBS 239 for banks (Basel Committee Newsletter 36, 2026-01-06).

## 2. Scope
All data in scope of POL-01. The rules are strictest for critical data elements (CDEs), for data feeding regulatory and risk reports, and for data feeding models and AI.

## 3. Definitions
- **Critical data element (CDE):** as defined in STD-MDL-01.
- **Business metadata:** names, definitions, owners, business rules and approved uses (the business glossary).
- **Technical metadata:** where data is stored and how it is structured (systems, tables, fields, types, jobs).
- **Operational metadata:** what happened when data was processed (run times, volumes, results of quality checks).
- **Lineage:** the path data takes from its authoritative source to its point of use, including each hop and transformation (STD-MDL-02 §2).
- **Critical report:** a regulatory return or a board or senior management risk report listed in the report inventory (STD-RPT-01 §2).

## 4. Principles
1. **Critical data is named.** Critical domains and CDEs are identified and kept current by a single method (STD-MDL-01).
2. **One meaning per term.** Each CDE has one approved business definition, owned by the data owner, used across the group.
3. **Lineage before reliance.** Data is not relied on for a critical report, a material model or an AI use until its lineage meets the applicable standard.
4. **Metadata is an asset.** Metadata is captured as part of change, not after it, and is governed like the data it describes.
5. **Proportionate depth.** Data set level lineage for most data; attribute level for CDEs feeding critical reports (STD-MDL-03).

## 5. Requirements
5.1 Data owners identify, approve and keep current their CDEs under STD-MDL-01 (CTL-MDL-001).
5.2 Every CDE has an approved glossary definition linked to its technical metadata (STD-MDL-03 §2, §3).
5.3 CDEs feeding critical reports have attribute-level lineage from authoritative source to report line, verified on the cycle in STD-MDL-03 (CTL-MDL-003).
5.4 Inputs to in-scope models and registered AI uses meet at least STD-MDL-02 (CTL-MDL-002).
5.5 Changes that affect CDEs or their lineage go through architecture sign-off (STD-ARC-01, CTL-ARC-001) and update metadata before go-live.
5.6 Identifiers and taxonomies for shared entities (legal entity, counterparty, customer, account, product) follow POL-10.

## 6. Accountabilities
| Role | Accountability under this policy |
|---|---|
| Executive Risk Committee | Approves this policy; receives lineage coverage for critical reports (MET-MDL-03) |
| Chief Data Officer | Owns this policy and its standards; owns the metadata and lineage tooling strategy |
| Data owners | Approve CDEs and definitions; accept lineage gaps in their domain |
| Data stewards | Maintain glossary entries and lineage records; verify them on cycle |
| Data custodians and technology | Capture technical and operational metadata; keep lineage current through change |
| Report owners | Confirm the CDEs and lineage behind their reports (STD-RPT-01) |
| Data Governance Office | Runs the glossary, the CDE inventory and coverage reporting |
| Internal Audit | Independent assurance, including end-to-end trace testing |

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Lineage depth | Attribute level for critical report CDEs; data set level elsewhere | Attribute level for all CDEs |
| Capture | Documented and verified by stewards | Automated capture with reconciliation to run logs |
| Glossary | CDEs only | All shared business terms |

## 8. Exceptions
As POL-01 §6. A critical report relying on CDEs without verified lineage needs a time-limited exception approved by the data owner and the report owner, with compensating controls (for example extra reconciliation) and a date for closing the gap. This is a DGOS rule. Supervisors can still require the gap to be fixed.

## 9. Related documents
POL-01; POL-03; POL-09; POL-10; STD-MDL-01; STD-MDL-02; STD-MDL-03; STD-ARC-01; STD-RPT-01; [BCBS 239 pack](../../../frameworks/bcbs-239.md).
