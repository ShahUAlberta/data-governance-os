# Operating model decision record

| Field | Value |
|---|---|
| Record | ODR-01 Data governance operating model |
| Status | Worked example (draft v0.1, 2026-12-15). An institution copies this record, replaces the context and records its own decision. |
| Decided by | Executive Risk Committee, on the CDO's recommendation, with Operational Risk consulted |
| Review | Every 2 years with POL-01, or on a trigger in §6 |
| Related | [Operating model options](operating-model.md), [STD-GOV-01](../02-define/standards/STD-GOV-01-bodies-decision-rights.md), POL-01 §4, CTL-GOV-001, CTL-GOV-002 |
| Supports | REQ-OSFI-E21-1.2-01, REQ-OSFI-CG-II-02 |

The options and their trade-offs are in [operating-model.md](operating-model.md). This record states which option was chosen, why, and what keeps the second line independent.

## 1. Context (example)

A mid-sized federally regulated deposit-taking institution with about $40B in assets. Data platforms are being consolidated under a newly appointed Chief Data Officer, who reports to the COO. Operational Risk sits under the CRO and already owns the operational risk taxonomy and system of record. OSFI Guideline E-21 expects data risk to be managed within operational risk, with clear ownership, independent oversight and assurance (the three lines). The 2025 internal audit raised a finding that no one independently challenges data quality thresholds.

## 2. Decision

Adopt **option C, hybrid**:

- The **CDO (first line)** owns the data governance framework, policies, standards and programme. The CDO runs the Data Governance Office and chairs the Data Owner Council.
- **Data owners (first line)** own data risk in their domains and operate controls with stewards and custodians.
- **Operational Risk (second line, under the CRO)** owns data risk oversight. It sets the data risk taxonomy, proposes and challenges KRI thresholds, reviews data risk assessments (CTL-GOV-003) and reports independently to the ERC and BRC.
- **Internal Audit (third line)** gives assurance over the framework and its operation.

## 3. Rationale

| Criterion | A. CDO only | B. Second line only | C. Hybrid |
|---|---|---|---|
| Independent challenge of data risk | Weak: the CDO would challenge its own delivery | Strong | Strong: challenge sits under the CRO |
| Ability to fund and deliver remediation and tooling | Strong | Weak | Strong |
| Fit with existing operational risk framework | Needs a separate link | Strong | Strong |
| Clarity of roles | Simple | Simple | Needs a crisp RACI (STD-GOV-01 §3) |
| Fit for this institution's size | Possible | Too thin for a platform consolidation | Best fit |

Option C was chosen because the audit finding asks for independent challenge and the platform programme needs a delivery owner. The cost is a RACI that must be kept clear, which STD-GOV-01 provides.

## 4. Second-line independence safeguards

| Safeguard | How it is met | Evidence |
|---|---|---|
| Reporting line | Operational Risk's data risk lead reports to the CRO, not the CDO | Organisation chart |
| No self-review | Operational Risk does not design or operate data controls; the DGO does not assess its own framework | Role descriptions; STD-GOV-01 §5 |
| Thresholds and appetite | KRI thresholds are proposed and challenged by Operational Risk and approved by the ERC, not set by the CDO alone | Decision log; ERC minutes |
| Right to dissent | Operational Risk may record a dissent on any council decision; a dissent on a risk acceptance goes to the ERC | Decision log |
| Independent reporting | Operational Risk reports its own view of data risk to the ERC and BRC, separate from the CDO's programme report | ERC and BRC papers |
| Resourcing | Operational Risk's data risk role is funded from the second-line budget, not the CDO programme budget | Budget allocation |
| Assurance | Internal Audit covers the framework, including the DGO's own documents, on a risk-based cycle | Audit plan |

If an institution chooses option B instead, add one safeguard: first-line data owners keep control operation, and Internal Audit reviews the DGO's framework, because the second line would otherwise approve its own standards.

## 5. Consequences

- The CDO's programme report and Operational Risk's data risk report go to the ERC as two papers.
- The council includes the Head of Operational Risk as a standing, non-voting advisor.
- A crisp RACI is needed and is maintained in STD-GOV-01 §3 and the full RACI (v0.2).
- Funding for the DGO and stewardship is set out in the funding note (v0.2).

## 6. Review triggers

Revisit this record when any of these happens: the CDO's reporting line changes; a merger or major reorganisation; an OSFI or internal audit finding on data governance independence; OSFI publishes final guidance on senior leader accountability; the institution becomes, or stops being, a D-SIB.

## 7. Sign-off (example)

| Role | Name | Date | Decision |
|---|---|---|---|
| Chief Data Officer | [name] | [date] | Recommends option C |
| Chief Risk Officer | [name] | [date] | Agrees second-line safeguards |
| ERC chair | [name] | [date] | Approves |
