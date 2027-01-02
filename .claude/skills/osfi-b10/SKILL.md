---
name: osfi-b10
description: Use for OSFI Guideline B-10 (third-party risk management) work in DGOS - vendor, outsourcing or cloud data, contract data clauses, records in Canada, subcontractors, concentration, exit and data return, third-party incidents, consumer-driven banking access, or a B-10 gap check or catalogue change.
---

# OSFI Guideline B-10 Third-Party Risk Management, the DGOS way

B-10 sets OSFI's expectations for managing risk from every kind of third-party arrangement, scaled to each arrangement's risk and criticality. The institution stays accountable for outsourced activities **and for data exchanged with, or reachable by, third parties**. DGOS maps the data side: the third-party inventory and data access tiers, risk assessment and due diligence of data handling, concentration, subcontractors, contract data provisions, records location and regulator access, information and audit rights, exit and data return, incident notice, and the consumer-driven banking carve-out. Commercial, financial, external auditor and general continuity expectations stay with the third-party risk function (DGOS covers only backup and recovery of the data).

Use this skill together with the `dgos` skill (general catalogue workflow). For third-party models and model data, also use `osfi-e23`; for critical third parties in operational resilience, `osfi-e21`.

## Status and dates
Read the `OSFI-B10` entry in `catalogue/frameworks.yaml`; do not rely on memory. As of the last review: final April 2023, in force since 2024-05-01 (branches by 2025-03-31), with a targeted consumer-driven banking amendment in s.2.2.1.2 announced November 2026 and in effect immediately. Before changing the entry, re-check OSFI's B-10 page for amendments and update `last_reviewed`. Consumer-driven banking sharing steps stay dormant until an order brings s.76 of the Act into force and [Institution] is a participating entity (see the `CDBA` entry and `frameworks/consumer-driven-banking.md`). The B-10 amendment itself already applies.

## Answer "what covers B-10 section X?"
1. Run `python tools/dgos.py trace OSFI-B10`, or `trace REQ-OSFI-B10-<section>-<nn>`.
2. Use [reference.md](reference.md) to locate the section, its DGOS mapping, and the Annex 1 and Annex 2 items DGOS covers.
3. Open the documents the trace names: POL-08 and STD-SHR-01 (tiers, register, due diligence, contracts, subcontractors, records, oversight, exit, concentration), `templates/third-party-data-register.csv`, `templates/third-party-data-clause.md`, `templates/data-sharing-agreement.md`. Third-party data incidents follow INC-SHR-01 and PB-SHR-01.

## Review a third-party arrangement or contract for data
1. Set the data access tier under STD-SHR-01 §1 and record the arrangement in the register.
2. Run the data due diligence in STD-SHR-01 §3 (Annex 1 items f, g, h, i, j, k, m and p are the data-relevant ones; item j is in §11). For locations outside Canada, including subcontractors, also review the laws that apply there and the political, legal, security and other risks that could stop the service (B-10 s.2.2.2.3).
3. Check the contract against `templates/third-party-data-clause.md` (Annex 2 items b, c, f, g, h, j and k, and the data parts of l). Check default and resolution terms (l) with Legal and Third-Party Risk Management. Where terms are standard and not negotiable (s.3.1), record missing outcomes, compensating controls and the business owner's risk acceptance, and have Third-Party Risk Management take the gap into its risk assessment, rather than calling it a failure.
4. Tier 1: confirm an exit plan for planned and stressed exit, with its triggers, data return format and deletion confirmation, reviewed regularly, and tested on the STD-SHR-01 §8 cycle (a DGOS rule).
5. Confirm the incident notice terms are fast enough for the institution's own OSFI incident reporting (see the `OSFI-TCSIR` entry).

## Run a B-10 data gap check for an institution
Work through [reference.md](reference.md). For each mapped section, ask for the evidence in the named control's `evidence` field (`catalogue/controls.yaml`). Record results in a copy of `docs/generated/maturity-assessment.csv`. `python tools/dgos.py assess <file>` scores the whole programme, not one guideline, and counts empty rows as not met. For a gap check on one guideline, report by section. Report out-of-scope sections separately, not as data governance gaps.

## Add or change a B-10 requirement
- B-10 uses **numbered sections** to four levels. IDs use the section to the third level: `REQ-OSFI-B10-<section>-<nn>`, for example `REQ-OSFI-B10-2.3.2-02`; put the fourth level in `ref` (for example `s.2.3.2.2 Record keeping requirements`).
- `domain`: SHR for third-party and sharing items; RET for records; GOV for framework-level items.
- Paraphrase only, then close the chain (control, test, evidence, metric, STD-SHR-01 header table), `validate`, `generate`.

## How B-10 reads (paraphrased)
- **Scope is wide**: any business or strategic arrangement, contract or not, including affiliates, utilities, financial market infrastructures, consultants, brokers and any provider that stores, uses or exchanges data. Customer relationships and employment contracts are excluded.
- **Six outcomes**: clear governance; risks identified and assessed; managed within appetite; performance monitored and incidents handled; the whole range of relationships managed (including standard contracts and no contract); technology and cyber at third parties transparent, reliable and secure.
- **Criticality** is about impact regardless of likelihood; **risk** adds likelihood. Data, cyber and privacy practices of the third party and its subcontractors are named risk factors.
- **Data security (Principle 7)**: the agreement sets out which records and data are protected, timely access for the institution and OSFI, controls over the third party's use of institution systems and information, who does what on security, liability for breaches and breach notice; where appropriate, keep the institution's data separate from other clients and protect it to the institution's own standard.
- **Records**: statutory records accurate as at the end of each business day, reproducible in readable form without extra cost, and held in Canada. Where an exemption applies, OSFI gets immediate, direct, complete and ongoing access.
- **Exit**: playbooks for stressed and non-stressed exit; data and records come back in a usable format without unreasonable cost.
- **Consumer-driven banking (s.2.2.1.2)**: institutions should rely on the federal accreditation of participating entities in place of the risk assessment and contracting they would otherwise do. They should still identify, assess and mitigate residual risks, such as data integrity and cyber risk.
- **Cloud**: cloud-specific requirements (data protection, key management, containers) and portability considered at entry.

## Pitfalls
- No written contract does not mean no third-party arrangement (s.3.2).
- "Records in Canada" is a statute-driven rule; check the specific Act and any exemption before advising.
- Do not call DGOS content OSFI's words or legal advice.
