# ISO/IEC 27701: DGOS mapping

| Field | Value |
|---|---|
| Framework | ISO/IEC 27701:2025, privacy information management system (PIMS) |
| Register entry | `ISO-27701` (`applicable: false`: mapping only) |
| Role in DGOS | Cross-reference for institutions that run, or plan to certify, a PIMS |
| Status checked | 2026-12-18 (2025 edition, published October 2025, is standalone; it no longer needs ISO/IEC 27001 as its base) |

ISO/IEC 27701 is copyrighted. This page maps by topic in DGOS's own words and does not reproduce control text or numbering; read the standard for the requirements. DGOS covers personal information **as data** (inventory, purposes, consent, quality, retention, sharing, breach). Security controls themselves stay with the information security management system.

| PIMS topic (DGOS paraphrase) | Role | DGOS standard | DGOS controls |
|---|---|---|---|
| Management system: context, leadership, roles, risk assessment, internal audit and improvement | Controller and processor | POL-05, STD-GOV-01, STD-GOV-02 | CTL-GOV-001, CTL-GOV-003, CTL-GOV-010 |
| Identifying and documenting purposes and the lawful basis for processing | Controller | STD-PRV-01 | CTL-PRV-002 |
| Consent: obtaining, recording and honouring withdrawal | Controller | STD-PRV-01 | CTL-PRV-003 |
| Privacy impact assessment before new or changed processing | Controller | STD-PRV-01, PRC-ARC-01 | CTL-PRV-004, CTL-ARC-001 |
| Obligations to individuals: notice, access, correction, complaints | Controller | STD-PRV-01 | CTL-PRV-005 |
| Privacy by design and default: limiting collection, keeping data accurate, retention and disposal | Controller | STD-PRV-01, STD-DQ-01, STD-RET-01 | CTL-DQ-001, CTL-RET-001, CTL-RET-002 |
| Records of processing and personal information inventories | Controller and processor | STD-PRV-01 | CTL-PRV-002 |
| Sharing, transfer and disclosure, including cross-border and to processors | Controller and processor | STD-SHR-01, STD-PRV-01 | CTL-PRV-006, CTL-SHR-003, CTL-SHR-006 |
| Processing only on the customer's instructions; returning or deleting data at the end of a contract | Processor (when the institution processes for others) | STD-SHR-01 §8 | CTL-SHR-005 |
| Breach handling and notification | Controller and processor | STD-GOV-03, PRC-PRV-01 | CTL-PRV-001, CTL-GOV-007 |
| Classification and protection of personal information | Controller and processor | STD-CLS-01 | CTL-CLS-001, CTL-CLS-004, CTL-CLS-005 |

PIPEDA (and, with the Alberta pack, PIPA) requirements stay the binding ones; this mapping helps a PIMS reuse DGOS evidence.
