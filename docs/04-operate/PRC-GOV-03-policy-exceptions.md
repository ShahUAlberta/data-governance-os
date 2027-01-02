# PRC-GOV-03 Policy and Standard Exception Procedure

| Field | Value |
|---|---|
| Parent | STD-GOV-01 §3 (decision rights); POL-01 §5.6 and §6 |
| Owner | Head of Data Governance |
| Status | Draft v0.2 (revised 2027-01-02) |
| Used by | CTL-GOV-013 (MET-GOV-20, MET-GOV-21) |
| Supports | REQ-OSFI-E21-4.7-04, REQ-NISTPF-GVPO-01, REQ-DMBOK-DG-01 |
| Templates | [Exception request](../../templates/policy-exception-request.md), [exception register (CSV)](../../templates/policy-exception-register.csv) |

An exception is a decision, made in advance and on the record, that a named requirement of a data policy or standard will not be met for a limited time, with the risk understood and accepted by someone with the authority to accept it. Unrecorded non-compliance is not an exception: it is an issue (PRC-GOV-02), and if it caused harm, an incident.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. When to ask
- A new system, product or change cannot meet a requirement by go-live (the data impact assessment, PRC-ARC-01, should show this).
- An issue's fix will take longer than the POL-03 §3 time, and the gap needs to be accepted meanwhile.
- A requirement does not fit a specific case and the owner believes a different control achieves the same outcome (record this as an exception until the standard is changed).

Not allowed: exceptions to legal or regulatory obligations themselves (for example PIPEDA breach reporting, FINTRAC record keeping, OSFI incident reporting), and open-ended exceptions.

## 2. Steps
1. **Request (requester, through the DGO).** Use the [request form](../../templates/policy-exception-request.md): requirement (document and section), scope, reason, risk if not met, compensating controls, remediation plan, requested expiry.
2. **Assess (DGO, with the data owner, within 10 business days).** Rate the residual risk with the STD-GOV-02 method and compare it with the data risk appetite. Ask for the views of the Privacy Office (personal information), Information Security (classification and protection), Third-Party Risk Management (third parties) or the model risk function (models) where they are affected. Operational Risk records its challenge.
3. **Approve.** Within appetite: the data owner and the CDO both sign (STD-GOV-01 §3). Beyond appetite: the Executive Risk Committee. Expiry: no more than 12 months from approval (POL-01 §6). Record the decision in the [decision log](../../templates/council-decision-log.csv) and the exception in the [register](../../templates/policy-exception-register.csv).
4. **Check compensating controls (exception owner, each quarter).** Confirm they operate; record the check in the register (MET-GOV-21). If they fail, the exception lapses and the gap becomes an issue.
5. **Before expiry (DGO, 30 days ahead).** Ask the owner to close (requirement now met, with evidence), renew (fresh request and approval; a second renewal goes to the Executive Risk Committee whatever the risk), or escalate. An exception past expiry and not renewed is reported as overdue (MET-GOV-20) and its gap is logged as an issue.
6. **Report.** The DGO reports the register to every Data Owner Council meeting (count by policy, by domain, near expiry, overdue). Exceptions beyond appetite go to the Executive Risk Committee within 10 business days (STD-GOV-01 §6), and the open ones are listed in its quarterly report.

## 3. Learning
Many exceptions against one requirement mean the requirement may be wrong or unaffordable. The DGO reviews the register at each annual standard review (CTL-GOV-001) and proposes changes to the standard where that is the better answer.

## 4. Records
Requests, assessments, approvals, compensating control checks and closure evidence, kept for 7 years after closure (DGOS default; follow the retention schedule).
