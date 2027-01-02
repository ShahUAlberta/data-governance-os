---
name: osfi-e21
description: Use for OSFI Guideline E-21 (operational risk management and resilience) work in DGOS - section 4.7 data risk, data risk appetite and KRIs, critical operations and disruption tolerances, data incidents, or an E-21 gap check or catalogue change.
---

# OSFI Guideline E-21 Operational Risk Management and Resilience, the DGOS way

E-21 is OSFI's guideline on operational risk management and operational resilience. DGOS maps only the parts that bear on **data**: section 4.7 (data risk management) in full, plus the governance, appetite, critical operations, tolerance and incident expectations that data risk inherits from sections 1 to 3. Business continuity, disaster recovery, crisis and change management (4.1 to 4.4) are operational risk programmes in their own right and stay out of scope unless data is the subject.

Use this skill together with the `dgos` skill, which covers the general catalogue workflow. This one adds what is specific to E-21.

## Status and dates
Never quote dates from memory. Read the `OSFI-E21` entry in `catalogue/frameworks.yaml` (`status`, `effective`, `notes`, `last_reviewed`). As of the last review the adherence is phased: sections 1 and 2 on publication (2024-08-22); section 4, including 4.7, by 2025-09-01; full guideline by 2026-09-01, with critical operations mapped, tolerances set and scenario testing started; scenario testing complete for all critical operations by 2027-09-01. Before changing the entry, re-check OSFI's E-21 page and implementation letter and update `last_reviewed`.

## Answer "what covers E-21 section X?"
1. Run `python tools/dgos.py trace OSFI-E21` for the whole chain, or `trace REQ-OSFI-E21-<section>-<nn>` for one requirement.
2. Use [reference.md](reference.md) to find which section a topic sits in, which DGOS requirements map to it, and which sections are deliberately out of scope.
3. Open the documents the trace names. The main ones: POL-02 and STD-GOV-02 (data risk framework, assessment, appetite), PRC-OPS-01 (critical data mapped to critical operations and tolerances), STD-GOV-03 (data incidents), STD-GOV-04 (training), STD-ARC-01 and STD-MDL-03 (architecture and lineage), STD-CLS-01 (classification and protection), and `templates/data-risk-appetite-statement.md`.

## Run an E-21 data gap check for an institution
Work section by section through the 4.7 programme elements in [reference.md](reference.md), then the inherited expectations (1.1 to 1.4, 2.1 to 2.4, 3.1 to 3.3). For each, ask for evidence of the DGOS control named there (its `test` and `evidence` fields in `catalogue/controls.yaml` say what to look for). Record results in a copy of `docs/generated/maturity-assessment.csv`. `python tools/dgos.py assess <file>` scores the whole programme, not one guideline, and counts empty rows as not met. For a gap check on one guideline, report by section. Separate "no evidence" from "out of DGOS scope"; never report an out-of-scope section as a gap in the data programme.

## Add or change an E-21 requirement
- ID: `REQ-OSFI-E21-<section>-<nn>`, for example the next 4.7 item after `REQ-OSFI-E21-4.7-09` is `-10`. Use the section number E-21 itself uses (numbered, not lettered; only the overview is A1 to A6).
- `ref`: the section and its heading, for example `s.3.2 Establishing tolerances for disruption`. `domain`: the DGOS domain the obligation lands in (GOV for framework, appetite and incidents; OPS for critical operations; DQ, CLS, ARC, MDL and OWN for the 4.7 programme elements).
- Paraphrase. Write what OSFI expects the institution to do, in plain words. Keep the strength of the source: a "should" stays an expectation. Do not copy OSFI sentences.
- Close the chain in the same change (see the `dgos` skill): a control with a test, evidence and a metric; the policy or standard header tables; then `validate` and `generate`.
- Data risk KRIs belong to a POL-02 category. Those used for appetite also go in the appetite template; `validate` fails when a KRI in that template is not in the catalogue.

## How E-21 reads (paraphrased)
- **Three outcomes**: operational risk practice supports resilience; risk stays within approved appetite and limits; critical operations keep running through disruption.
- **Appetite versus tolerance**: appetite is what the institution chooses to accept; a tolerance for disruption is the most it can absorb in a severe but plausible event. Limits should typically sit below tolerances. Data loss is one of the dimensions a tolerance can be set on.
- **Data risk** is defined across the whole lifecycle: collecting, storing, processing, using, sharing and disposing of data. Section 4.7 asks for a specific data risk framework with a strategy and a programme, aligned to the general operational risk expectations in section 2.
- **Data that matters most**: data tied to critical operations, data used for decisions, personal information and proprietary data.
- **Three lines** (DGOS term): business and central functions own the risk, risk and compliance oversee and challenge it, internal audit or a similar function gives assurance.
- E-21 points to OSFI Guideline B-13 for classification and protection detail, to OSFI Guideline B-10 for third parties, and to the Corporate Governance Guideline for board and appetite expectations. Use the `osfi-b10` skill for third-party data.

## Pitfalls
- The section 4 deadline (2025-09-01) is earlier than the full-guideline date; do not describe 4.7 as "coming".
- Scenario testing (3.3) is distinct from scenario analysis (2.3.4). DGOS only covers the data side of both (restore tests within tolerance under CTL-OPS-001).
- Do not call DGOS content OSFI's words or legal advice.
