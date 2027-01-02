# PRC-ARC-01 Data Change Control Procedure

| Field | Value |
|---|---|
| Parent | STD-ARC-01 §2 (data architecture sign-off); POL-01 |
| Owner | Chief Data Officer (data architecture), with the head of change management |
| Status | Draft v0.2 (revised 2027-01-02) |
| Used by | CTL-ARC-001 (MET-ARC-01, MET-ARC-02) |
| Supports | REQ-OSFI-E21-4.7-08, REQ-OSFI-E21-4.7-01, REQ-BCBS239-P2-01, REQ-NISTCSF2-IDAM-08 |
| Template | [Data impact assessment](../../templates/data-impact-assessment.md) |

This procedure builds data governance into the institution's change and project lifecycle, so data rules are designed in rather than inspected afterwards. It adds one short data impact assessment and two gates to the existing change process. It does not create a separate change process: the institution's change management records the outcome, and the operational risk change management programme (OSFI Guideline E-21 §4.4) stays the parent for change risk in general.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Scope
Any project, release or configuration change that does one or more of these:
- adds, moves, transforms, retires or changes the definition of a CDE;
- changes a system, feed or end-user computing tool that a critical operation, a critical report or a material model depends on;
- starts collecting, using or sharing personal information in a new way;
- adds or changes a third party with access to institution data, or an AI tool or agent;
- changes where data is stored, or how long it is kept.

Standard changes pre-approved by change management (for example routine patches with no data change) are out of scope.

## 2. Gates
| Gate | When | Who | What |
|---|---|---|---|
| **G1 Data impact assessment** | At project initiation or change request, before design is approved | Requester completes; data steward and DGO review | Complete the [data impact assessment](../../templates/data-impact-assessment.md). It says which of the follow-on assessments below are needed. A "no data impact" answer is recorded and sampled. |
| **G2 Data sign-off** | Before go-live | Data architect (or DGO in the baseline tier) and the data owner | Confirm the follow-on assessments are done, STD-ARC-01 principles A1 to A9 are met, DQ rules and reconciliations are built in, lineage and the CDE inventory are updated, and any gap is an approved exception (PRC-GOV-03). Change management records the sign-off. |

## 3. Follow-on assessments triggered by G1
| If the change... | Then | Standard |
|---|---|---|
| Touches CDEs | Update the CDE inventory, definitions, DQ rules and lineage | STD-MDL-01, STD-MDL-03, STD-DQ-01 |
| Touches personal information | Privacy impact assessment before go-live (CTL-PRV-004) | STD-PRV-01 |
| Changes classification or where data sits | Classification and protection review | STD-CLS-01 |
| Feeds or changes a model or AI use | Significant data change review in the model inventory; AI use register update | STD-AIM-01, STD-AIM-02 |
| Involves a third party | Third-party data register, tier and contract data provisions | STD-SHR-01 |
| Affects a critical operation's data | Critical operations data map and restore test plan | PRC-OPS-01 |
| Changes retention or disposal | Retention schedule mapping | STD-RET-01 |
| Feeds a regulatory or risk report | Parallel run and reconciliation before cut-over | STD-RPT-01 |

## 4. Emergency changes
An emergency change may go live without G2. The data steward completes G1 and G2 within 5 business days afterwards; any gap is logged as an issue (PRC-GOV-02).

## 5. After go-live
- Data incidents in the 90 days after go-live are tagged with the change ID; the DGO reports the share of incidents caused by recent changes to the Council (MET-ARC-02).
- Changes that went live without G2 are reported to the Council (CTL-ARC-001), and the change management team is asked to fix the trigger that missed them.

## 6. Proportionality
Baseline: G1 as a short questionnaire in the change request form; G2 by the DGO for in-scope changes. Enhanced: G1 automated in the change tool with routing to reviewers; lineage and CDE inventory updated from the tool at go-live; G2 by a data architecture board for material changes.
