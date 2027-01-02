# STD-MDL-03 Metadata and Lineage Standard

| Field | Value |
|---|---|
| Parent policy | POL-07 |
| Approver | Data Owner Council |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual |
| Controls | CTL-MDL-003 |
| Supports | REQ-BCBS239-P2-02, REQ-BCBS239-P3-02, REQ-OSFI-E21-4.7-08, REQ-DMBOK-MD-01 |

This standard sets the metadata every CDE must have and the lineage required for CDEs that feed critical reports. It extends [STD-MDL-02](STD-MDL-02-lineage-provenance-minimum.md), which stays the minimum for model and AI inputs: a lineage record that meets this standard also meets STD-MDL-02.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Metadata types and owners
| Type | Examples | Maintained by | Where |
|---|---|---|---|
| Business | Term, definition, owner, steward, business rules, approved uses, classification | Steward, approved by owner | Business glossary |
| Technical | System, table, field, type, physical location, interfaces and jobs | Custodian | Metadata catalogue |
| Operational | Load times, volumes, DQ results, failed runs | Automated | Run logs and DQ tool |
| Lineage | Hops and transformations from source to use | Steward with custodian | Lineage record or tool |

## 2. Business glossary
2.1 Every active CDE has one glossary term with: name, definition (what it is, not how it is computed), unit and format, owner, steward, classification, the critical uses from the CDE inventory, related terms and synonyms, and approval date.
2.2 Definitions are written so someone outside the team can tell what the data means. Derivations go in the lineage record, not the definition.
2.3 A term used by more than one domain has one owner. Disagreements on meaning go to the Data Owner Council (STD-GOV-01 §3).
2.4 Definitions are reviewed with the CDE inventory (STD-MDL-01) and whenever a related report or model changes.

## 3. Technical metadata
3.1 Each glossary term for a CDE is linked to every physical field that holds it in the system of record and in each system on its path to a critical report.
3.2 Technical metadata is captured by the change process: a change that adds, moves or redefines a CDE field is not closed until the catalogue is updated (STD-ARC-01 sign-off).

## 4. Lineage for critical reports
4.1 For every CDE that feeds a critical report, the lineage record meets STD-MDL-02 §3 and also shows, at attribute level:
1. the source field in the authoritative system;
2. each hop and the field it lands in;
3. each transformation as plain-language logic, with a reference to the code or rule;
4. manual steps and end-user computing tools on the path (STD-RPT-01 §5);
5. the report line or figure it ends in;
6. the reconciliation points on the path (CTL-DQ-003).
4.2 Lineage is verified by the steward with the custodian: on creation; after any change to a hop, transformation or EUC on the path; and at least annually (semi-annually under the enhanced tier, and for inputs to high-rated models as in STD-MDL-02 §6; DGOS defaults; calibrate). Verification includes tracing at least one value end to end for each report.
4.3 Lineage gaps (unknown hops, undocumented logic, untraced manual steps) are logged as DQ issues against the CDE and owned by the data owner until closed or accepted (POL-07 §8).

## 5. Data dictionary for aggregation
For each critical report, the report owner keeps a data dictionary listing its figures, the CDEs behind each figure, the aggregation rules and any approximations. The dictionary links to the glossary and the lineage records (DGOS rule; BCBS 239 principle 3 asks for the dictionary).

## 6. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Lineage scope | Attribute level for critical report CDEs | Attribute level for all CDEs |
| Verification | Annual, plus on change | Semi-annual, plus on change, with automated reconciliation to run logs |
| Glossary scope | CDEs | All shared business terms |
| Machine-readable contracts | Optional | Data contracts (ODCS) for CDE interfaces feeding critical reports, run by `dgos.py dqcheck` or an equivalent tool |
