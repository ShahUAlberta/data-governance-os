# Frameworks

How DGOS aligns to external frameworks, with a page for each one that needs a pack, mapping or tracking note. The machine-readable register is [catalogue/frameworks.yaml](../catalogue/frameworks.yaml).

## Alignment logic

| Layer | Framework(s) | DGOS uses it for |
|---|---|---|
| Taxonomy | DAMA-DMBOK | Organising knowledge areas and domain codes, and five REQ-DMBOK requirements |
| Regulatory obligations and expectations | OSFI Guideline E-21, OSFI Guideline B-13, OSFI Guideline B-10, OSFI Guideline E-23 (in effect 2027-05-01), OSFI Guideline B-15 (climate data), Corporate Governance, Integrity and Security; PIPEDA; FINTRAC record keeping; one provincial pack (Alberta, off by default) | `REQ-` entries. The validator gives an error when one has no control, and only a warning when the framework is switched off |
| Supervisory standard | BCBS 239 | Risk data aggregation and reporting requirements |
| Control vocabulary | NIST CSF 2.0, NIST Privacy Framework | Cross-referencing controls to widely understood outcomes |
| Mappings only | ISO/IEC 42001, ISO/IEC 27701, CDMC, ISO 8000 | Showing where DGOS evidence serves a management system or industry framework; `applicable: false`, no requirements |
| Supervisory guidance | OSFI Generative and Agentic AI bulletin; OSFI Technology and Cyber Security Incident Reporting Advisory | AI bulletin sets out sound practices that align with existing guidelines (mapped with model and AI data); the incident reporting advisory sets the 24-hour OSFI report (mapped in STD-GOV-03) |
| Horizon | Bill C-36 (PPCDA); Consumer-Driven Banking Act and its proposed Regulations | Tracked but not enforced until in force; `review_by` sets the next check |

Written: [bcbs-239.md](bcbs-239.md) (v0.5 pack with principle map and self-assessment); [bill-c36-delta.md](bill-c36-delta.md) (v0.6 tracking table); [nist-csf-2.md](nist-csf-2.md) (v0.7 data outcome mapping); [consumer-driven-banking.md](consumer-driven-banking.md) (v0.8 tracking note and switch-on checklist); [alberta-pack.md](alberta-pack.md) (v1.2 Alberta PIPA jurisdiction pack); mappings [iso-iec-42001.md](iso-iec-42001.md), [iso-iec-27701.md](iso-iec-27701.md), [cdmc.md](cdmc.md) and [iso-8000.md](iso-8000.md) (v1.2). B-15 climate data is in [STD-RPT-01 §9](../docs/02-define/standards/STD-RPT-01-regulatory-reporting-euc.md#9-climate-risk-and-disclosure-data-osfi-guideline-b-15).

Frameworks without a page here are covered by their register entry in `catalogue/frameworks.yaml`, their requirements and the [crosswalk](../docs/generated/crosswalk.md); OSFI Guidelines E-21, E-23 and B-10 also have section maps in `.claude/skills/`.
