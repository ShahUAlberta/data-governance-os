# PRC-GOV-01 Regulatory Change Procedure

| Field | Value |
|---|---|
| Parent | STD-GOV-01; POL-01 |
| Owner | Head of Data Governance, with Compliance (regulatory change management) |
| Status | Draft v0.2 (revised 2027-01-02) |
| Used by | CTL-GOV-009 (MET-GOV-11, MET-GOV-12) |
| Supports | REQ-NISTCSF2-GVOC-03 |

This procedure keeps the framework register (`catalogue/frameworks.yaml`) and the requirements it drives current, so that a new obligation entered in the catalogue without a control, or an overdue review, shows up in `dgos.py validate` before a supervisor finds it. People have to find and assess changes to existing obligations. It feeds the institution's enterprise regulatory change process and does not replace it.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Sources to watch
| Source | What to look for | How often |
|---|---|---|
| OSFI guidance library, release schedule, letters, bulletins and consultations | New, revised or draft guidelines and advisories touching data, technology, models, third parties, reporting | Monthly |
| Office of the Privacy Commissioner; Parliament (LEGISinfo) | Privacy guidance, findings, bills (for example Bill C-36) | Monthly |
| Department of Finance; Bank of Canada; Canada Gazette | Consumer-driven banking regulations and supervisory guidelines | Monthly while pending |
| FINTRAC; Justice Laws and Canada Gazette | Record-keeping guidance; changes to the Act and the Regulations | Quarterly |
| Basel Committee; NIST; provincial regulators | BCBS 239 updates, NIST frameworks, provincial privacy law | Quarterly |
| Compliance's regulatory change log; industry associations | Items already logged by the enterprise process | Monthly |

## 2. Steps
1. **Log.** Record each item in the regulatory change log (in the [improvement backlog](../../templates/improvement-backlog.csv) with source "regulatory change"): source, date published, effective date, status (draft, final, in force), link.
2. **Triage (within 10 business days).** The DGO and Compliance decide: no data impact (close with a reason); watch only (set or move `review_by`); or act.
3. **Verify.** Before changing the register, confirm status and dates from the issuer's own page with a fresh search, and record what was checked in the framework's `notes`. Update `last_reviewed`.
4. **Assess impact.** For "act" items, list the obligations in plain language (paraphrase, never copy the text), compare them with existing `REQ-` entries using `dgos.py trace <framework>`, and decide what is new, changed or retired.
5. **Map.** Add or change `REQ-` entries; map each to a control, each new control to a metric and a test; add or update the standard or playbook. Run `dgos.py validate` (0 errors) and `dgos.py generate`.
6. **Approve.** The Data Owner Council approves changes to standards; policy changes follow POL-01. Owners of affected controls are told what changes for them and by when.
7. **Close.** Close the log item with the commit or pull request reference and the project log entry.

## 3. Timelines
- Triage within 10 business days of the day the item is found.
- Mapped to controls within 90 days of a final publication, or before the effective date if that is sooner (MET-GOV-12).
- Drafts and bills: tracked framework entry with `applicable: false` and a `review_by` date no more than 6 months away; a delta table (like `frameworks/bill-c36-delta.md`) when the change is large.

## 4. Review dates
- Every framework has `last_reviewed`. `validate` warns when it is more than 180 days old.
- Pending items have `review_by`. `validate` warns when it has passed.
- The [regulatory horizon](../generated/regulatory-horizon.md) (`dgos.py horizon`) lists every framework by its next review date; the DGO reviews it at each quarterly Council meeting (MET-GOV-11).

## 5. Records
The regulatory change log, the framework `notes`, catalogue commits and the project log together show what changed, when, why and who approved it.
