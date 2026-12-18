# Data Governance OS (DGOS)

**An open, end-to-end operating system for standing up and running a data governance office in a Canadian financial institution.**

DGOS takes a data governance specialist from *"we've been asked to start a data governance office"* to *"we run a measured, audit-ready programme that improves every quarter"*. Each policy statement traces down to the control that implements it, the metric that shows it works, the incident it prevents, and the playbook for when it fails. It also traces up to the regulatory or industry requirement it satisfies.

> Status: **v1.2 (2026-12-18), packs and mappings.** All seven lifecycle stages, 22 framework entries, 108 requirements, 58 controls, 84 metrics and 12 incident types, with operating procedures, an Alberta jurisdiction pack, OSFI Guideline B-15 climate data, ISO and CDMC mappings, a browser maturity self-assessment, exports, a starter dashboard and a web site build. See [ROADMAP.md](ROADMAP.md) and [CHANGELOG.md](CHANGELOG.md).

---

## Who this is for

| You are... | Start here |
|---|---|
| A new Head of Data Governance / CDO office lead | [Start here](docs/00-start-here/README.md) → [Establish](docs/01-establish/README.md) |
| Setting up a Data Owner Council | [Data Owner Council playbook](docs/01-establish/data-owner-council.md) |
| Writing or refreshing policies | [Policy architecture](docs/02-define/README.md) |
| Preparing for an OSFI review or internal audit | [Generated crosswalk](docs/generated/crosswalk.md) |
| Reporting programme KPIs and KRIs | [Generated scorecard](docs/generated/scorecard.md) |
| Running BAU governance | [Operate](docs/04-operate/README.md) (calendar, issues, exceptions, change control) and [Monitor](docs/05-monitor/README.md) |
| Onboarding a data domain | [Domain onboarding procedure](docs/03-implement/PRC-OWN-02-domain-onboarding.md) |
| Handling a data incident right now | [Respond](docs/06-respond/README.md) |

## The lifecycle

DGOS is organised around the seven stages a data governance office actually lives through:

```
 00 START HERE ─► 01 ESTABLISH ─► 02 DEFINE ─► 03 IMPLEMENT ─► 04 OPERATE
                                                                   │
                     07 IMPROVE ◄── 06 RESPOND ◄── 05 MONITOR ◄────┘
                         │
                         └──────────► (feeds back into 02 DEFINE)
```

| Stage | Question it answers | Key outputs |
|---|---|---|
| **01 Establish** | Who decides, and with what authority? | Charter, operating model, Data Owner Council, RACI |
| **02 Define** | What are the rules? | Policies → Standards → Procedures |
| **03 Implement** | How do we get from paper to practice? | Domain onboarding playbooks, 30/90/180/365-day plan |
| **04 Operate** | What runs every week, month and quarter? | Governance calendar, issue management, change control |
| **05 Monitor** | Is it working, and can we prove it? | KPIs, KRIs, control testing, attestation |
| **06 Respond** | What happens when it breaks? | Incident taxonomy, severity matrix, resolution playbooks |
| **07 Improve** | Are we getting better? | Maturity assessment, lessons learned, regulatory change |

## The traceability chain (what makes this different)

Everything in DGOS links to everything else through stable IDs held in a machine-readable [catalogue](catalogue/):

```
Framework requirement  REQ-OSFI-E21-4.7-01  "Manage data risk across the data lifecycle"
        │ satisfied by
Control                CTL-OWN-001          "Every critical data domain has an accountable owner"
        │ mandated by          │ measured by          │ failure raises
Policy / Standard      Metric               Incident type
POL-01 §4 / STD-OWN-01 MET-OWN-01           INC-OWN-01 → Playbook PB-OWN-01
```

Run `python tools/dgos.py validate` and it fails on any requirement with no control, any control with no metric, and any incident with no playbook. Run `python tools/dgos.py generate` to regenerate the audit-ready [crosswalk](docs/generated/crosswalk.md), the programme [scorecard](docs/generated/scorecard.md), the [maturity self-check](docs/generated/maturity-selfcheck.md), the [governance calendar](docs/generated/governance-calendar.md) and the [control self-assessment workbook](docs/generated/control-self-assessment.md). Run `python tools/dgos.py trace <ID>` to walk the chain from any framework, requirement, control, metric, incident or document ID. Run `python tools/dgos.py dqcheck <contract> <data.csv>` to run an ODCS data contract's quality rules on an extract (see [examples](examples/README.md)). Run `python tools/dgos.py assess <workbook.csv>` to score a completed [maturity assessment](docs/generated/maturity-assessment.md); the [regulatory horizon](docs/generated/regulatory-horizon.md) lists every framework by its next review date. Run `python tools/dgos.py export` for an Excel workbook, CSV files and a Word [policy pack](docs/generated/policy-pack.md) in `dist/`, and `python tools/dgos.py dashboard <values.csv>` for a starter HTML dashboard. New to DGOS? Start with [DGO in a box](docs/00-start-here/dgo-in-a-box.md). Claude Code sessions in this repo also get a thin [DGOS skill](.claude/skills/dgos/SKILL.md) that wraps these commands and the catalogue conventions, and guideline skills for [OSFI Guideline E-21](.claude/skills/osfi-e21/SKILL.md), [OSFI Guideline E-23](.claude/skills/osfi-e23/SKILL.md) and [OSFI Guideline B-10](.claude/skills/osfi-b10/SKILL.md) that map each section to DGOS IDs.

## Frameworks aligned

| Framework | Type | Role in DGOS |
|---|---|---|
| DAMA-DMBOK (2nd ed.) | Body of knowledge | Organising taxonomy of knowledge areas |
| OSFI Guideline E-21: Operational Risk Management & Resilience (incl. §4.7 Data risk management) | Prudential guideline | Primary regulatory anchor for data risk |
| OSFI Guideline B-13: Technology & Cyber Risk Management | Prudential guideline | Data security, technology controls |
| OSFI Guideline B-10: Third-Party Risk Management | Prudential guideline | Third-party data and data sharing |
| OSFI Guideline E-23: Model Risk Management (effective May 1, 2027) | Prudential guideline | Data for models and AI |
| OSFI Corporate Governance Guideline | Prudential guideline | Board and senior management accountability |
| OSFI Integrity and Security Guideline | Prudential guideline | Data classification, confidentiality and access to sensitive data |
| OSFI Technology Risk Bulletin: Generative and Agentic AI (July 2026) | Supervisory bulletin | Data rules for AI tools: approved sources, provenance, leakage |
| OSFI Technology and Cyber Security Incident Reporting (Advisory, 2021) | Supervisory advisory | 24-hour incident reporting that data incidents feed |
| BCBS 239: Principles for effective risk data aggregation and risk reporting | International standard | Risk data aggregation and reporting (enhanced tier for D-SIBs; OSFI has not adopted it by guideline) |
| PIPEDA (Part 1) and Breach of Security Safeguards Regulations | Federal statute | Personal information |
| PCMLTFA and Regulations: record keeping (FINTRAC) | Federal statute and regulations | Five-year record retention and 30-day production |
| Bill C-36: Protecting Privacy and Consumer Data Act (before Parliament) | Proposed statute | Horizon scanning: replaces PIPEDA Part 1 if passed |
| Consumer-Driven Banking Act and proposed regulations | Federal statute (regulations pending) | Horizon scanning: consent, data sharing and records for open banking |
| Alberta PIPA | Provincial statute | Jurisdiction pack for provincially regulated private-sector institutions, including Alberta credit unions ([pack](frameworks/alberta-pack.md); off by default) |
| NIST Cybersecurity Framework 2.0 | Voluntary framework | Govern / Identify / Protect / Detect / Respond / Recover |
| NIST Privacy Framework 1.1 | Voluntary framework | Privacy risk engineering |
| OSFI Guideline B-15: Climate Risk Management | Prudential guideline | Climate risk and disclosure data (enhanced tier, STD-RPT-01 §9) |
| ISO/IEC 42001, ISO/IEC 27701:2025, CDMC, ISO 8000 | Voluntary standards and industry framework | Mappings only, by clause or control name ([frameworks/](frameworks/README.md)); no text reproduced, no conformity claimed |

Full register with status, applicability and review dates: [catalogue/frameworks.yaml](catalogue/frameworks.yaml) and [frameworks/](frameworks/).

## Repository map

```
docs/            The playbook, one folder per lifecycle stage
catalogue/       Single source of truth: frameworks, requirements, controls, metrics, incidents (YAML)
frameworks/      Plain-language summaries of each framework and how DGOS applies it
templates/       Ready-to-use charters, policy shells, registers, agendas, reports
tools/           Validator and generators (Python)
docs/generated/  Outputs built from the catalogue. Do not edit by hand.
examples/        Worked examples the tools run on (data contract, maturity assessment, dashboard values)
dist/            Build outputs from export, dashboard and the site build (not committed)
```

## Important notice

DGOS is a practitioner's reference model, not legal advice. Requirement summaries are paraphrased interpretations; always read the source text and confirm applicability with your compliance and legal teams. Framework status is current as of the `last_reviewed` date on each entry.

## Licence

Content is licensed under [CC BY 4.0](LICENSE). Code in `tools/` is MIT-licensed.
