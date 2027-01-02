# 02 · Define

**Question:** What are the rules?

## Policy architecture

```
POL-01 Enterprise Data Governance Policy   (umbrella, board-level)
 ├── POL-02 Data Risk Management            ├── POL-07 Metadata, Lineage and CDEs
 ├── POL-03 Data Quality                    ├── POL-08 Data Sharing and Third-Party Data
 ├── POL-04 Classification and Handling     ├── POL-09 Data for Models and AI
 ├── POL-05 Privacy and Personal Information└── POL-10 Reference and Master Data
 └── POL-06 Records and Retention
        each ──► Standards (STD-) ──► Procedures (PRC-) ──► Controls (CTL-)
```

Keep policies short (principles, accountabilities, mandatory outcomes) and put the measurable detail in standards, so standards can change annually without board re-approval.

| ID | Title | Status |
|---|---|---|
| [POL-01](policies/POL-01-enterprise-data-governance.md) | Enterprise Data Governance Policy | draft |
| [POL-02](policies/POL-02-data-risk-management.md) | Data Risk Management Policy | draft |
| [POL-03](policies/POL-03-data-quality.md) | Data Quality Policy | draft |
| [POL-04](policies/POL-04-classification-handling.md) | Data Classification and Handling Policy | draft |
| [POL-05](policies/POL-05-privacy-personal-information.md) | Privacy and Personal Information Policy | draft |
| [POL-06](policies/POL-06-records-retention.md) | Records and Data Retention Policy | draft |
| [POL-07](policies/POL-07-metadata-lineage-cde.md) | Metadata, Lineage and Critical Data Elements Policy | draft |
| [POL-08](policies/POL-08-data-sharing-third-party.md) | Data Sharing and Third-Party Data Policy | draft |
| [POL-09](policies/POL-09-data-for-models-ai.md) | Data for Models and AI Policy | draft |
| [POL-10](policies/POL-10-reference-master-data.md) | Reference and Master Data Policy | draft |
| [STD-GOV-01](standards/STD-GOV-01-bodies-decision-rights.md) | Data Governance Bodies and Decision Rights Standard | draft |
| [STD-GOV-02](standards/STD-GOV-02-data-risk-assessment.md) | Data Risk Assessment Standard | draft |
| [STD-GOV-03](standards/STD-GOV-03-data-incident-management.md) | Data Incident Management and Escalation Standard | draft |
| [STD-GOV-04](standards/STD-GOV-04-training-literacy.md) | Data Training and Literacy Standard | draft |
| [STD-ARC-01](standards/STD-ARC-01-data-architecture-principles.md) | Data Architecture Principles Standard | draft |
| [STD-MDL-01](standards/STD-MDL-01-cde-identification.md) | CDE Identification and Inventory Standard | draft |
| [STD-MDL-02](standards/STD-MDL-02-lineage-provenance-minimum.md) | Minimum Lineage and Provenance Standard | draft |
| [STD-MDL-03](standards/STD-MDL-03-metadata-lineage.md) | Metadata and Lineage Standard | draft |
| [STD-RPT-01](standards/STD-RPT-01-regulatory-reporting-euc.md) | Regulatory Reporting and End-User Computing Standard | draft |
| [STD-CLS-01](standards/STD-CLS-01-classification-handling.md) | Data Classification and Handling Standard | draft |
| [STD-RET-01](standards/STD-RET-01-retention-disposal.md) | Retention Schedule and Disposal Standard | draft |
| [STD-SHR-01](standards/STD-SHR-01-third-party-data-sharing.md) | Third-Party Data and Data Sharing Standard | draft |
| [STD-PRV-01](standards/STD-PRV-01-personal-information-handling.md) | Personal Information Handling Standard | draft |
| [STD-AIM-01](standards/STD-AIM-01-model-data.md) | Model Data Standard | draft |
| [STD-AIM-02](standards/STD-AIM-02-ai-tool-data-use.md) | AI Tool Data Use Standard | draft |
| [STD-OWN-01](standards/STD-OWN-01-ownership-stewardship.md) | Data Ownership and Stewardship Standard | draft |
| [STD-DQ-01](standards/STD-DQ-01-data-quality-cde.md) | Data Quality Standard for CDEs | draft |

Procedures sit with the stage where they are used:

| ID | Title | Stage |
|---|---|---|
| [PRC-OWN-01](../01-establish/PRC-OWN-01-owner-appointment.md) | Data Owner Appointment, Acceptance and Vacancy Procedure | 01 Establish |
| [PRC-OPS-01](../03-implement/PRC-OPS-01-critical-operations-data-mapping.md) | Critical Operations Data Mapping Procedure | 03 Implement |
| [PRC-OWN-02](../03-implement/PRC-OWN-02-domain-onboarding.md) | Domain Onboarding Procedure | 03 Implement |
| [PRC-PRV-01](../03-implement/PRC-PRV-01-rrosh-assessment.md) | Real Risk of Significant Harm Assessment Procedure | 03 Implement |
| [PRC-GOV-02](../04-operate/PRC-GOV-02-data-issue-management.md) | Data Issue Management Procedure | 04 Operate |
| [PRC-GOV-03](../04-operate/PRC-GOV-03-policy-exceptions.md) | Policy and Standard Exception Procedure | 04 Operate |
| [PRC-ARC-01](../04-operate/PRC-ARC-01-data-change-control.md) | Data Change Control Procedure | 04 Operate |
| [PRC-GOV-01](../07-improve/PRC-GOV-01-regulatory-change.md) | Regulatory Change Procedure | 07 Improve |

New documents start from the [policy, standard and procedure shells](../../templates/policy-shell.md). The full list with status is in [catalogue/policies.yaml](../../catalogue/policies.yaml).

## Policy lifecycle

Draft (DGO) → Consult (owners, Privacy, InfoSec, ORM, Legal) → Endorse (Data Owner Council) → Approve (committee per hierarchy) → Publish and attest → Monitor → Review on cycle or on trigger (regulatory change, incident, audit finding).
