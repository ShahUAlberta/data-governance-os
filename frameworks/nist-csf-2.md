# NIST Cybersecurity Framework 2.0: DGOS mapping

| Field | Value |
|---|---|
| Framework | NIST Cybersecurity Framework (CSF) 2.0, published 2024-02-26 |
| Register entry | `NIST-CSF2` |
| Role in DGOS | Control vocabulary: a cross-reference that lets security and risk teams see which DGOS controls support CSF outcomes, for data. A control covers all or part of an outcome, so one passed control does not show that the outcome is met. It is not a full CSF profile. |
| Status checked | 2026-12-17 (GV.OC-03 and GV.OV-01 added in v0.9) |

DGOS maps some of the CSF outcomes that bear on data or its governance. It is not a complete list. DGOS covers access to sensitive data (CTL-CLS-005) and data incidents (CTL-GOV-007). Security operations outcomes (for example identity management, detection engineering and incident response tooling) belong to the institution's information security programme. Outcome statements are paraphrased. Where several controls are listed, read them together.

| CSF outcome | Paraphrase | DGOS requirement | DGOS controls |
|---|---|---|---|
| GV.OC-03 | Understand and manage the legal, regulatory and contractual requirements that apply to data, including privacy obligations (NIST: requirements regarding cybersecurity, including privacy and civil liberties; DGOS applies it to data). | REQ-NISTCSF2-GVOC-03 | CTL-GOV-009 (laws and rules; duties in contracts are not tested) |
| GV.OV-01 | Review the outcomes of the risk management strategy and use them to inform and adjust strategy and direction (NIST: the cybersecurity risk management strategy; DGOS applies it to data risk). | REQ-NISTCSF2-GVOV-01 | CTL-GOV-005, CTL-GOV-006, CTL-GOV-010 |
| GV.RR-01, GV.RR-02 | Establish, communicate and enforce roles, responsibilities and authorities, including leadership accountability (NIST: for cybersecurity risk; DGOS applies it to data). | REQ-NISTCSF2-GVRR-01 | CTL-OWN-001, CTL-OWN-002, CTL-GOV-008 (training part) |
| ID.AM-07 | Inventories of data and its metadata for designated data types | REQ-NISTCSF2-IDAM-01 | CTL-MDL-001, CTL-PRV-002, CTL-CLS-003 |
| ID.AM-08 | Manage systems, hardware, software, services and data throughout their life cycles, including secure disposal. | REQ-NISTCSF2-IDAM-08 | CTL-RET-001, CTL-RET-002 (data part only: keeping and disposal) |
| PR.DS-01, PR.DS-02, PR.DS-10 | Confidentiality, integrity and availability of data protected at rest, in transit and in use | REQ-NISTCSF2-PRDS-01 | CTL-CLS-004 (at rest and in transit; controls for data in use are set by risk), CTL-OPS-001 (availability) |
| PR.DS-11 | Backups created, protected, maintained and tested | REQ-NISTCSF2-PRDS-11 | CTL-OPS-001 (data of critical operations) |

Run `python tools/dgos.py trace NIST-CSF2` for the live chain.
