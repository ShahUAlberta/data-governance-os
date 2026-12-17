# NIST Cybersecurity Framework 2.0: DGOS mapping

| Field | Value |
|---|---|
| Framework | NIST Cybersecurity Framework (CSF) 2.0, published 2024-02-26 |
| Register entry | `NIST-CSF2` |
| Role in DGOS | Control vocabulary: a cross-reference that lets security and risk teams see where DGOS controls meet CSF outcomes. It is not a full CSF profile. |
| Status checked | 2026-12-17 (GV.OC-03 and GV.OV-01 added in v0.9) |

DGOS maps only the CSF outcomes that are about data. Security operations outcomes (for example identity management, detection engineering and incident response tooling) belong to the institution's information security programme. Outcome names are paraphrased.

| CSF outcome | Paraphrase | DGOS requirement | DGOS controls |
|---|---|---|---|
| GV.OC-03 | Legal, regulatory and contractual requirements, including privacy, understood and managed | REQ-NISTCSF2-GVOC-03 | CTL-GOV-009 |
| GV.OV-01 | Risk management strategy outcomes reviewed and used to adjust direction | REQ-NISTCSF2-GVOV-01 | CTL-GOV-010 |
| GV.RR (Roles, responsibilities and authorities) | Roles and authorities set, communicated and enforced, with leadership accountable | REQ-NISTCSF2-GVRR-01 | CTL-OWN-001, CTL-GOV-008 |
| ID.AM-07 | Inventories of data and its metadata for designated data types | REQ-NISTCSF2-IDAM-01 | CTL-MDL-001 |
| ID.AM-08 | Systems, services and data managed across their lifecycles, including disposal | REQ-NISTCSF2-IDAM-08 | CTL-RET-001, CTL-RET-002 |
| PR.DS-01, PR.DS-02, PR.DS-10 | Data protected at rest, in transit and in use | REQ-NISTCSF2-PRDS-01 | CTL-CLS-004 |
| PR.DS-11 | Backups created, protected, maintained and tested | REQ-NISTCSF2-PRDS-11 | CTL-OPS-001 |

Run `python tools/dgos.py trace NIST-CSF2` for the live chain.
