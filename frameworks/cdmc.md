# CDMC (Cloud Data Management Capabilities): DGOS mapping

| Field | Value |
|---|---|
| Framework | EDM Council Cloud Data Management Capabilities (CDMC), 2021, with its 14 key controls |
| Register entry | `CDMC` (`applicable: false`: mapping only) |
| Role in DGOS | Cross-reference for institutions whose sensitive or critical data sits on cloud platforms, so cloud controls can be checked against the DGOS control set |
| Status checked | 2027-01-01 |

CDMC content belongs to the EDM Council and is not reproduced here. CDMC is a trademark of EDM Council. This page shows the CDMC key controls by name only and says, in DGOS's own words, which DGOS controls cover the same topic, in full or in part. CDMC's controls apply to all sensitive data, and cataloguing and classification to all data. Several DGOS tests look only at critical data elements, critical reports or Restricted stores. Check the scope of each DGOS test before you rely on a row.

DGOS controls are platform-neutral. CDMC asks for automation in some controls. On its public page these are compliance notices, cataloguing, classification and privacy impact assessments. DGOS's enhanced tier has this for classification and privacy impact assessments, in part for cataloguing, and not for compliance notices.

| CDMC key control (name) | DGOS standard | DGOS controls | Note |
|---|---|---|---|
| Data control compliance | STD-GOV-01, STD-GOV-02 | CTL-GOV-006, CTL-GOV-014 | Part only. DGOS reports control results through metrics and the control self-assessment. No view for each data asset, and no automatic notices. |
| Ownership field | STD-OWN-01, STD-MDL-01, STD-CLS-01 | CTL-OWN-001, CTL-OWN-002, CTL-MDL-001, CTL-CLS-003 | Part only. Owners are tested for critical domains, critical data elements and data stores. For CDMC, also record the owner in the catalogue entry of each sensitive data asset. |
| Authoritative data sources and provisioning points | POL-10, STD-MDL-02, STD-MDL-03 | CTL-RMD-001, CTL-MDL-002, CTL-MDL-003 | Golden sources for master and reference data; approved source list for models and AI; lineage from an authoritative source for critical reports. Provisioning points: not covered. |
| Data sovereignty and cross-border movement | STD-SHR-01, STD-CLS-01 | CTL-SHR-004, CTL-PRV-006, CTL-SHR-002, CTL-SHR-003 | Part only. CTL-SHR-004 covers the records that the institution's governing statute requires in Canada (OSFI Guideline B-10). CTL-PRV-006 covers personal information with service providers. CTL-SHR-002 and CTL-SHR-003 record and check third-party locations. STD-CLS-01 §3 and §4 and STD-SHR-01 §7.1 set the rules on storage and location changes. No test yet checks where the institution's own data stores are, or logs moves across borders. With the Alberta pack: PIPA notice for service providers outside Canada. |
| Cataloguing | STD-MDL-01, STD-MDL-03, STD-CLS-01 | CTL-MDL-001, CTL-CLS-003 | Part only: critical data elements and the register of data stores. Enhanced: automated capture for the metadata and lineage of critical data elements (POL-07 §7). |
| Classification | STD-CLS-01 | CTL-CLS-001, CTL-CLS-003 | Part only: critical data elements and data stores, not each data asset. Enhanced: automated discovery and labelling (POL-04 §6). |
| Entitlements and access for sensitive data | STD-CLS-01, STD-AIM-02 | CTL-CLS-001, CTL-CLS-002, CTL-CLS-005 | Includes AI agent access. Part only: DGOS has no rule that access starts with the creator and owner. |
| Data consumption purpose | STD-PRV-01, STD-SHR-01 | CTL-PRV-002, CTL-SHR-006 | Purpose recorded for personal and shared data |
| Security controls | STD-CLS-01 | CTL-CLS-001, CTL-CLS-004, CTL-CLS-005 | Encryption, key management, data loss prevention and access, by classification. Masking of test data is a rule (STD-CLS-01 §3) and is not tested. |
| Data privacy impact assessments | STD-PRV-01, PRC-ARC-01 | CTL-PRV-004, CTL-ARC-001 | Started by the data impact assessment. Automatic only in the enhanced tier (PRC-ARC-01 §6). |
| Data quality measurement | STD-DQ-01 | CTL-DQ-001 | Part only: critical data elements. ODCS data contracts can carry the rules (`dgos.py dqcheck`). |
| Data retention, archiving and purging | STD-RET-01 | CTL-RET-001, CTL-RET-002, CTL-ARC-001 | Archives come in at the enhanced tier (POL-06 §7). CTL-ARC-001 covers archiving when a system is retired. |
| Data lineage | STD-MDL-02, STD-MDL-03 | CTL-MDL-002, CTL-MDL-003 | Part only: inputs of models and AI, and critical data elements in critical reports. |
| Cost metrics | (not covered) | none | Cloud cost allocation is a FinOps matter outside DGOS's scope |

DGOS does not claim alignment with CDMC; for a cloud-specific assessment use the EDM Council's own materials.
