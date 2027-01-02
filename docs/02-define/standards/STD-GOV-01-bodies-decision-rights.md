# STD-GOV-01 Data Governance Bodies and Decision Rights Standard

| Field | Value |
|---|---|
| Parent policy | POL-01 §4 |
| Approver | Data Owner Council; the Executive Risk Committee approves the decision rights in §3, because they delegate its authority |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual, or when the operating model changes |
| Controls | CTL-GOV-001, CTL-GOV-002, CTL-GOV-004, CTL-GOV-009, CTL-GOV-010, CTL-GOV-012, CTL-GOV-013, CTL-GOV-014 |
| Procedures | [PRC-GOV-01](../../07-improve/PRC-GOV-01-regulatory-change.md), [PRC-GOV-02](../../04-operate/PRC-GOV-02-data-issue-management.md) (issues), [PRC-GOV-03](../../04-operate/PRC-GOV-03-policy-exceptions.md) (exceptions) |
| Supports | REQ-OSFI-E21-1.2-01, REQ-OSFI-CG-II-01, REQ-OSFI-CG-II-02, REQ-BCBS239-P1-01, REQ-DMBOK-DG-01 |

This standard sets the minimum requirements for the bodies that make data governance decisions, what each body may decide, and how decisions are recorded and escalated. The operating model choice behind it is recorded in the [operating model decision record](../../01-establish/operating-model-decision-record.md). How to stand up the council is in [data-owner-council.md](../../01-establish/data-owner-council.md).

Frequencies, test windows, sample sizes, counts, scoring rules and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Governance bodies

| Body | Role in data governance | Chair | Baseline | Enhanced |
|---|---|---|---|---|
| Board Risk Committee (BRC) | Approves POL-01 and the data risk appetite (within the enterprise risk appetite framework); oversees data risk against appetite | Board member | Required | Required |
| Executive Risk Committee (ERC), or an Enterprise Data and AI Committee reporting to it | Approves subordinate policies (except POL-05, which the BRC approves) and the data risk strategy; decides risk acceptance beyond council authority | CRO or CEO | Required | Required |
| Data Owner Council | Approves standards; sets cross-domain priorities; resolves disputes; accepts data risk within delegated authority | CDO or Head of Data Governance | Required: one enterprise council | Required |
| Domain data councils | Decide domain matters delegated by the council (domain CDE thresholds, domain issue priorities, domain-only definitions) | The domain's data owner | Optional | Required for each domain group with more than about 50 CDEs or more than one material regulatory report |
| Stewardship working groups | Operate stewardship day to day; prepare issues and proposals for decision | Lead steward | Required for each critical domain (may be one combined group) | One per domain |
| Data Governance Office (DGO) | Secretariat to the council; owns the framework and its documents; reports KPIs and KRIs | Head of Data Governance | Required | Required |

Operational Risk (second line) and Internal Audit (third line) are not decision bodies under this standard. They attend as advisor and observer so they can challenge and give assurance without owning the decisions they later review (§5).

## 2. Minimum requirements for every body

| Requirement | Baseline | Enhanced |
|---|---|---|
| Terms of reference | Approved by the body it reports to; states mandate, membership, quorum, delegation and escalation | Plus annual self-assessment of effectiveness, reported to the parent body |
| Quorum | Chair (or delegate) plus at least half the voting members (DGOS default; calibrate) | Same, and at least one member from each affected domain for domain decisions |
| Delegation | A voting member may name one standing deputy, no more than one level below | Deputy named in the ToR; attendance by deputy more than twice in a row is reported to the sponsor |
| Papers | Circulated at least 3 business days ahead | 5 business days for standards and risk acceptances |
| Decision log | Every decision recorded with the fields in §4 within 5 business days | Within 2 business days, in a system the second line can read |
| Actions | Owner and due date for every action; overdue actions reviewed at each meeting | Same, with automatic escalation (§6) |
| Meeting cadence | Council monthly in the first year, then at least quarterly | Council monthly; domain councils at least quarterly |
| Conflicts | Members declare conflicts; a conflicted member does not vote on that item | Same, recorded in the decision log |

## 3. Decision rights

A = approves (one per decision), R = prepares and recommends, C = consulted before the decision, I = informed after it.

| Decision | BRC | ERC | Council | Domain council | Data owner | CDO / DGO | Operational Risk |
|---|---|---|---|---|---|---|---|
| Approve POL-01 and the data risk appetite | A | R | C | | C | R | C |
| Approve subordinate data policies (POL-02 to POL-10, except POL-05) | I | A | C (endorse) | | C | R | C |
| Approve the privacy policy (POL-05) | A | C | C (endorse) | | C | C (the Chief Privacy Officer prepares it, R) | C |
| Approve data risk strategy and programme | I | A | C | | C | R | C |
| Approve or change a data standard (after any expert named in it agrees) | | I | A | C | C | R | C |
| Approve a procedure under a standard | | | I | | C | A (process owner) | I |
| Set CDE quality thresholds | | | I | A (enhanced) | A (baseline) / R (enhanced) | C | I |
| Designate a domain as critical, or a data element as a CDE | | | A | R (enhanced) | R | C | C |
| Appoint a data owner | | I | A | | R (accepts) | R | I |
| Resolve a cross-domain definition or ownership dispute | | | A | C | C | R | I |
| Accept data risk within appetite | | I | A | A (domain only, if delegated) | R | C | C (challenge) |
| Accept data risk beyond appetite | I | A | R | | C | C | C (challenge) |
| Approve a policy exception (POL-01 §6) | | A (beyond appetite) | I | | A (within appetite, with CDO) | A (within appetite, with owner) | C |
| Prioritise cross-domain remediation and governance investment | | I | A | C | C | R | I |
| Set data KRI thresholds | I | A | C | | C | R | R (proposes and challenges) |

Rules:
1. Each decision has one approver for a given tier and situation. Where a row shows more than one A, the note in the cell says which applies (baseline or enhanced, within or beyond appetite). Policy exceptions within appetite are the one joint approval: the data owner and the CDO both sign, as POL-01 §6 requires.
2. A body may not approve a decision outside its row without written delegation from the body above it, recorded in the decision log.
3. Domain councils decide only what the council delegates in writing. Anything affecting more than one domain goes to the council.
4. Data risk appetite limits are set by the ERC and BRC, not by the council or the CDO.

## 4. Decision log

Each body keeps a decision log with at least these fields:

| Field | Example |
|---|---|
| Decision ID | `DOC-2026-014` |
| Date | 2026-12-15 |
| Body and quorum met (yes/no) | Data Owner Council, yes |
| Decision type (row in §3) | Approve a data standard |
| Decision and rationale | Approved STD-DQ-01 v0.3; thresholds unchanged |
| Data risk impact | None, or the risk ID in the operational risk system |
| Second-line view | Operational Risk had no objection / challenge recorded |
| Conflicts declared | None |
| Actions, owners, due dates | ACT-2026-031, DGO, 2027-01-31 |
| Escalated to | Not escalated, or the body and date |

The decision log is the evidence for CTL-GOV-002 and the source for MET-GOV-02.

## 5. Independence of challenge

1. Operational Risk's challenge of data risk reports through the CRO (or equivalent), not through the CDO, wherever the DGO sits (POL-01 §4; DGOS rule, based on OSFI's independence expectation).
2. Second-line staff do not design or operate the first-line controls they assess. If the DGO sits in the second line (option B in the decision record), first-line control operation stays with data owners and custodians, and the DGO does not assess its own framework documents; Internal Audit covers that gap.
3. Operational Risk may record a dissent on any council or domain council decision. A dissent on a risk acceptance is escalated to the ERC with the decision.
4. Internal Audit attends as observer only and is never counted in quorum.

## 6. Escalation

| Trigger | Escalates to | Timing |
|---|---|---|
| Quorum missed twice in a row | Sponsor (ERC chair) | Next ERC meeting |
| Action overdue for two council meetings in a row (DGOS default; calibrate) | ERC, through the CDO's report | Next ERC meeting |
| Dispute unresolved after two council meetings | ERC | Next ERC meeting |
| Data risk beyond appetite | ERC; the plan goes to the BRC at its next meeting | ERC within 10 business days (DGOS default; calibrate) |
| S1 or S2 data incident needing an owner decision | Ad hoc council meeting | Within 5 business days (DGOS default; calibrate; see [STD-GOV-03](STD-GOV-03-data-incident-management.md) §4) |
| Operational Risk dissent on a risk acceptance | ERC | With the decision |

## 7. Testing and metrics

- CTL-GOV-001 tests that POL-01 is approved by the right body and reviewed on cycle (MET-GOV-01).
- CTL-GOV-002 tests a sample of meetings for quorum, logged decisions and escalation of overdue actions (MET-GOV-02, MET-GOV-26).
- CTL-GOV-004 tests that the data governance charter is approved by the ERC, has a named sponsor, is reviewed annually and reports progress against its objectives (MET-GOV-05, MET-GOV-25).
- Under the enhanced tier, the annual self-assessment in §2 is reviewed by Operational Risk.
