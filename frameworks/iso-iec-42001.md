# ISO/IEC 42001: DGOS mapping

| Field | Value |
|---|---|
| Framework | ISO/IEC 42001:2023, artificial intelligence management system |
| Register entry | `ISO-42001` (`applicable: false`: mapping only) |
| Role in DGOS | Cross-reference for institutions that run, or plan to certify, an AI management system, so their data controls for AI can point to DGOS evidence |
| Status checked | 2027-01-01 (2023 edition current; no ISO revision under way) |

ISO/IEC 42001 is copyrighted. This page names Annex A areas by number and describes them in DGOS's own words only; read the standard itself for the requirements. The topics are DGOS's own summary and were not checked against the text of the standard. DGOS does not claim conformity: it supplies **data** controls that an AI management system can use. Management system clauses 4 to 10 (context, leadership, planning, support, operation, performance evaluation, improvement) are the AI governance function's work, and DGOS's governance controls can evidence parts of them.

| ISO/IEC 42001 Annex A area | What it covers (DGOS paraphrase) | DGOS standard | DGOS controls |
|---|---|---|---|
| A.2 Policies related to AI | An AI policy aligned with other organisational policies | POL-09 | CTL-GOV-001 |
| A.3 Internal organisation | AI roles and responsibilities; reporting concerns | POL-09, STD-AIM-02 | CTL-AIM-005, CTL-AIM-006 |
| A.4 Resources for AI systems, including data resources | Documenting the data, tools and computing resources each AI system uses | STD-AIM-01 §4, STD-AIM-02 | CTL-AIM-002, CTL-AIM-005 |
| A.5 Assessing impacts of AI systems | Assessing effects on individuals and groups | STD-AIM-01 (bias), STD-PRV-01 (PIA with automated decision fields) | CTL-AIM-001, CTL-PRV-004 |
| A.6 AI system life cycle | Requirements, design, verification, deployment, operation and monitoring | STD-AIM-01 | CTL-AIM-001, CTL-AIM-003 |
| A.7 Data for AI systems | Data management for development and use: acquisition, quality, provenance and preparation | STD-AIM-01, STD-MDL-02 | CTL-AIM-001, CTL-AIM-004, CTL-MDL-002 |
| A.8 Information for interested parties | Information for users and affected people, incident communication | STD-AIM-02, STD-GOV-03 | CTL-AIM-006, CTL-GOV-007 |
| A.9 Use of AI systems | Responsible use within intended purpose | STD-AIM-02 | CTL-AIM-005, CTL-CLS-002 |
| A.10 Third-party and customer relationships | Responsibilities shared with suppliers and customers | STD-AIM-01 §10, STD-SHR-01 | CTL-SHR-001, CTL-SHR-003 |

## Using the mapping
- Evidence for A.7 comes straight from the model data card and the AI use register (`templates/model-data-card.md`, `templates/ai-use-register.csv`).
- The incident type INC-AIM-01 and its playbook serve the standard's expectations on AI incidents for the data side.
- For OSFI Guideline E-23 (in effect from 2027-05-01) and the OSFI AI bulletin, use the `REQ-OSFI-E23-` and `REQ-OSFI-AI-BULLETIN-` requirements. E-23 sets OSFI's expectations. The bulletin is OSFI sound practice, optional. This mapping replaces neither.
