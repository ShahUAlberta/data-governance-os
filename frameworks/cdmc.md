# CDMC (Cloud Data Management Capabilities): DGOS mapping

| Field | Value |
|---|---|
| Framework | EDM Council Cloud Data Management Capabilities (CDMC), 2021, with its 14 key controls |
| Register entry | `CDMC` (`applicable: false`: mapping only) |
| Role in DGOS | Cross-reference for institutions whose critical data sits on cloud platforms, so cloud controls can be checked against the DGOS control set |
| Status checked | 2026-12-18 |

CDMC content belongs to the EDM Council and is not reproduced here. This page names CDMC key controls by their name only and says, in DGOS's own words, which DGOS controls carry the same intent. DGOS controls are platform-neutral; CDMC asks for many of them to be **automated** in the cloud platform, which corresponds to DGOS's enhanced tier.

| CDMC key control (name) | DGOS standard | DGOS controls | Note |
|---|---|---|---|
| Data control compliance | STD-GOV-02, STD-DQ-01 | CTL-GOV-006, CTL-GOV-014 | DGOS reports control results through metrics and the control self-assessment |
| Ownership field | STD-OWN-01 | CTL-OWN-001, CTL-OWN-002 | Record the owner in the catalogue entry for each data asset |
| Authoritative data sources and provisioning points | POL-10, STD-MDL-03 | CTL-RMD-001, CTL-MDL-003 | Golden sources for master and reference data; approved sources for reports |
| Data sovereignty and cross-border movement | STD-SHR-01 | CTL-SHR-004, CTL-PRV-006 | OSFI Guideline B-10 records in Canada; PIPA s.13.1 under the Alberta pack |
| Cataloguing | STD-MDL-01, STD-MDL-03 | CTL-MDL-001, CTL-CLS-003 | Enhanced: automated harvesting |
| Classification | STD-CLS-01 | CTL-CLS-001, CTL-CLS-003 | Enhanced: automated discovery and labelling |
| Entitlements and access for sensitive data | STD-CLS-01 | CTL-CLS-005, CTL-CLS-002 | Includes AI agent access |
| Data consumption purpose | STD-PRV-01, STD-SHR-01 | CTL-PRV-002, CTL-SHR-006 | Purpose recorded for personal and shared data |
| Security controls | STD-CLS-01 | CTL-CLS-004 | Encryption and key management by classification |
| Data protection impact assessments | STD-PRV-01, PRC-ARC-01 | CTL-PRV-004, CTL-ARC-001 | Triggered by the data impact assessment |
| Data retention, archiving and purging | STD-RET-01 | CTL-RET-001, CTL-RET-002 | |
| Data quality measurement | STD-DQ-01 | CTL-DQ-001 | ODCS data contracts can carry the rules (`dgos.py dqcheck`) |
| Data lineage | STD-MDL-02, STD-MDL-03 | CTL-MDL-002, CTL-MDL-003 | |
| Cost metrics | (not covered) | none | Cloud cost allocation is a FinOps matter outside DGOS's scope |

DGOS does not claim alignment with CDMC; for a cloud-specific assessment use the EDM Council's own materials.
