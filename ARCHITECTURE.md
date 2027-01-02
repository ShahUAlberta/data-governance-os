# DGOS Architecture

This document records the design decisions behind DGOS so the structure stays coherent as it grows.

## 1. Design principles

1. **Traceable by construction.** Every artefact has a stable ID. Relationships are declared in the catalogue, not implied in prose. An auditor should be able to start anywhere (a regulation, a policy clause, a metric, an incident) and walk the chain in both directions.
2. **Lifecycle first, framework second.** Practitioners think in stages (set up, write rules, roll out, run, measure, fix, improve), not in regulation chapters. Frameworks are mapped *onto* the lifecycle through the crosswalk.
3. **Proportionate.** OSFI expects practices proportional to size, strategy, risk profile, the nature, scope and complexity of operations, and interconnectedness (OSFI Guideline E-21, A4). Every standard defines a *baseline* tier (any institution) and an *enhanced* tier (D-SIBs and complex institutions).
4. **Minimum viable governance, then mature.** DGOS has a first 90 days plan for a new office (stage 01 for the council, stage 03 for the programme, and the DGO in a box guide), so it can show value quickly. The maturity model (stage 07) shows the path from there, by capability.
5. **Machine-readable core, human-readable surface.** YAML is the source of truth; Markdown docs explain; generated outputs (crosswalk, scorecard, maturity self-check and assessment workbook, regulatory horizon, policy pack index, coverage); build outputs (Excel, CSV and Word exports, dashboard, web site) go to `dist/` and `build/` and are not committed are never hand-edited.
6. **Jurisdiction packs.** The core is regulator-neutral where possible. Canadian federal (OSFI, PIPEDA), Alberta, and future packs (e.g., Ontario FSRA, US) add requirements without changing the core structure.
7. **Continuously current.** Each framework entry carries `status`, `effective` and `last_reviewed`. Regulatory change is itself a governed process (Stage 07).

## 2. Artefact hierarchy

| Level | Prefix | Approved by | Review cycle | Says |
|---|---|---|---|---|
| Policy | `POL-nn` | Board committee or executive risk committee | Every 2 years (DGOS default; calibrate), or on material change | *Why* and *what*: principles, accountabilities, mandatory outcomes |
| Standard | `STD-xxx-nn` | Data Owner Council, after any expert named in the standard agrees | Annual | *Minimum measurable requirements* |
| Procedure | `PRC-xxx-nn` | Process owner | Annual or on change | *How*: step by step, with roles |
| Guideline | `GDL-xxx-nn` | Data Governance Office | As needed | Recommended practice (not mandatory) |
| Control | `CTL-xxx-nnn` | Control owner, validated by second line | Tested per frequency | The specific check that makes a requirement true |
| Metric | `MET-xxx-nn` | Data Governance Office | Reported per cadence | KPI (performance) or KRI (risk) with thresholds |
| Incident type | `INC-xxx-nn` | Data Governance Office and Operational Risk | Annual | A category of failure, with severity criteria |
| Playbook | `PB-xxx-nn` | Incident owner | Annual and after each use | How to contain, resolve, report and learn |
| Requirement | `REQ-<FW>-<ref>-nn` | n/a (external) | On framework change | A paraphrased obligation from a framework |

Review cycles are DGOS defaults to calibrate.

### Domain codes (`xxx`)

| Code | Domain | Nearest DAMA-DMBOK knowledge area (DGOS choice) |
|---|---|---|
| GOV | Governance and operating model | Data Governance |
| OWN | Ownership and stewardship | Data Governance |
| DQ | Data quality | Data Quality |
| MDL | Metadata, lineage and critical data elements | Metadata Management |
| CLS | Classification and handling | Data Security |
| PRV | Privacy and personal information | Data Security (+ Governance) |
| RET | Records and retention | Document & Content Management |
| SHR | Data sharing and third parties | Data Integration & Interoperability |
| ARC | Architecture and design | Data Architecture; Data Modeling & Design |
| RMD | Reference and master data | Reference & Master Data |
| RPT | Risk data aggregation and reporting | Data Warehousing & BI |
| AIM | Data for models and AI | (cross-cutting) |
| OPS | Storage, operations and resilience | Data Storage & Operations |

## 3. Catalogue data model

```
frameworks.yaml   1 ──< requirements.yaml
requirements.yaml >──< controls.yaml        (controls.satisfies[])
controls.yaml     >──  policies.yaml        (controls.policy, controls.standard)
controls.yaml     >──< metrics.yaml         (controls.metrics[])
controls.yaml     >──< incidents.yaml       (controls.incident_types[])
incidents.yaml    1 ── playbook (docs/06-respond/playbooks/PB-*.md)
```

Conventions for references that the validator does not force to agree:

- A control's ID code names the policy domain that owns it; its `domain` field names the domain it mainly acts on. They usually match but may differ (for example CTL-DQ-003 is a data quality control applied to risk reporting, `domain: RPT`; CTL-PRV-006 is a privacy control on data sharing, `domain: SHR`).
- A control's `policy` is the policy it gives effect to; its `standard` is the standard that sets the detail. The standard may sit under a different policy (for example CTL-PRV-001 gives effect to POL-05 through the incident standard STD-GOV-03, which sits under POL-01).
- Incident types name the next severity up in their escalation key: `escalate_to_S2_if` for types that start at S3, `escalate_to_S1_if` for types that start at S2.
- IDs never change once published, even when the ID's number or code no longer matches its content (for example REQ-NISTCSF2-IDAM-01 maps ID.AM-07); a comment in the catalogue says so. The reference and summary behind an ID can be corrected or moved to a new version. The CHANGELOG records it.

### Validation rules (enforced by `tools/dgos.py validate`)

| Rule | Severity |
|---|---|
| Every ID is unique and matches its prefix pattern | error |
| Every reference points to an existing ID | error |
| Every requirement of an *applicable* framework is satisfied by at least 1 control that is not retired | error (warning if every such control is a draft) |
| Every control has ≥1 metric and a test procedure | error |
| Every incident type has a playbook file | error |
| Every control has a named owner role, frequency and test; blank or "TBD" does not count | error |
| The BCBS 239 and NIST CSF mapping pages, the BCBS 239 self-assessment template and the KRIs in the appetite template match the catalogue | error |
| Every framework has a `last_reviewed` date | error |
| Every catalogue ID cited in a Claude skill (`.claude/skills/**/*.md`) exists | error |
| A requirement covered only by controls in `draft` status | warning |
| A framework whose `last_reviewed` is older than 180 days | warning |
| A framework whose `review_by` date has passed | warning |
| An *applicable* framework with no requirements mapped | warning |

## 4. Operating model reference (three lines)

| Line | Role in data governance |
|---|---|
| 1st line: business and technology | Data owners (accountable), data stewards (operate), data custodians (technical) |
| 2nd line: oversight | Data Governance Office (framework owner), Operational Risk (data risk oversight per OSFI Guideline E-21), Privacy Office, Information Security |
| 3rd line: internal audit | Independent assurance over the framework and its operation |

Where the Data Governance Office sits is a deliberate design choice (CDO in 1st line vs. 2nd-line oversight). [docs/01-establish/operating-model.md](docs/01-establish/operating-model.md) sets out the options and trade-offs.

## 5. Conventions

- Requirement summaries are paraphrased in our own words with a section reference. Never paste source text from copyrighted frameworks (DAMA-DMBOK, ISO).
- Dates in data fields, tables and document headers use ISO 8601. Running text may use a month and a year in words, and the proposals paper uses plain dates. Canadian English spelling, with these house choices: "-ise" verbs and nouns (organisation, authorise, anonymise), "programme" for a governance programme, "licence" as the noun, "behaviour". Keep a source's own defined term when quoting a name (for example the "Organizations in the Province of Alberta Exemption Order").
- Name OSFI guidelines in full on first mention in a page ("OSFI Guideline E-21", "OSFI Corporate Governance Guideline"), then short ("E-21").
- `status` values: `draft` → `review` → `approved` → `retired`.
- "Satisfies" and "supports" mean that a control or document covers all or part of a requirement. Where a requirement lists several controls, read them together.
- `owner_role`: the role that runs the control and can show its evidence. It can differ from the role that raci.md marks as accountable (A) for the work itself.
- Framework entries may carry `review_by` (ISO date): the date by which a tracked or changing framework must be checked again, typically a known trigger such as an effective date or the expected end of a consultation. The validator warns once it passes.
- Framework entries may carry `effective_note`: text shown in the regulatory horizon instead of `effective`, when one date would mislead (for example a phased guideline).
- Metrics may carry `note`: what the colour or the count does not tell you, or the law behind the number. The scorecard and exports show it.
- Numbers that no law or guideline sets are labelled as DGOS defaults, with one line at the top of the file, or beside the number in files that also hold legal limits.
- When the text of a document changes, update the version and date in its Status row.
- Decision records (`ODR-nn`, for example the operating model choice) are documents in `docs/01-establish/`, not catalogue entries.
- Generated files carry a "do not edit" header.
