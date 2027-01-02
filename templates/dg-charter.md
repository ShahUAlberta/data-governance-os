# Data Governance Charter

**[Institution]** · Version [x.x] · Approved by [Executive Risk Committee] on [date] · Next review [date + 12 months]

> How to use: replace the bracketed text. Keep the charter to 3–4 pages; detail belongs in POL-01, STD-GOV-01 and the RACI. The charter is the programme's mandate: it says why the programme exists, what it will achieve, who sponsors it and what authority it has. Control: CTL-GOV-004 · Metric: MET-GOV-05. Targets, counts, frequencies and time limits here are DGOS defaults to calibrate.

## 1. Mandate

[Institution] establishes a data governance programme to manage data as a strategic asset and to manage data risk within the operational risk framework and approved risk appetite. The programme gives effect to POL-01 Enterprise Data Governance Policy.

## 2. Executive sponsor

| Field | Value |
|---|---|
| Sponsor | [Name, role, for example COO or CRO] |
| Sponsor's commitments | Chairs or attends the [Executive Risk Committee] item on data governance; removes cross-business blockers; champions funding; reviews progress at least quarterly |
| Programme lead | [Chief Data Officer] |

## 3. Scope

- **In scope:** [all data created, acquired, stored, processed, shared or disposed of by the institution and its subsidiaries, and by third parties acting for it].
- **First-year focus:** [critical data domains that feed regulatory reporting, capital and liquidity, and material models; see the domain register].
- **Out of scope for now:** [for example unstructured records, which follow with POL-06].

## 4. Objectives and success measures

Set 4 to 8 objectives. Each has an owner, a measure and a target date. The DGO rates each objective quarterly as on track, at risk or off track; MET-GOV-05 reports the share on track.

| # | Objective | Owner | Measure (metric ID where one exists) | Target | Due |
|---|---|---|---|---|---|
| 1 | Accepted owners for all critical domains | CDO | MET-OWN-01 | 100% | [date] |
| 2 | Stewards named and trained for all CDEs | Data owners | MET-OWN-02 | ≥95% | [date] |
| 3 | CDEs for regulatory reports documented | Data owners | MET-MDL-01 | ≥90% | [date] |
| 4 | DQ rules running on regulatory CDEs | Data owners | MET-DQ-02 | ≥90% (first-year step; the metric target is ≥95%) | [date] |
| 5 | Data risk assessed for every critical domain | Data owners, with ORM challenge | MET-GOV-03 | 100% | [date] |
| 6 | [Institution-specific objective, for example close audit finding X] | [owner] | [measure] | [target] | [date] |

## 5. Authority

1. The programme acts under authority delegated by [Executive Risk Committee], which approves this charter.
2. The governance bodies, their decision rights and escalation routes are set out in STD-GOV-01. The operating model is recorded in ODR-01.
3. The CDO may require any business or technology area to provide information, nominate owners and stewards, and take part in governance processes within scope.
4. The programme does not override line management's accountability for its data, nor the second line's independent oversight of data risk.

## 6. Governance bodies (summary)

| Body | Role | Reference |
|---|---|---|
| [Board Risk Committee] | Approves POL-01 and data risk appetite | POL-01 §4 |
| [Executive Risk Committee] | Approves this charter, subordinate policies and the data risk strategy | STD-GOV-01 §3 |
| Data Owner Council | Approves standards; resolves cross-domain issues; accepts risk within delegated authority | ToR |
| Data Governance Office | Runs the programme and the council secretariat | RACI |

## 7. Principles

Use the six principles in POL-01 §3. Add no more than two programme principles, for example "start with regulatory data" or "measure before mandating".

## 8. Resources and funding

| Item | Year 1 | Year 2 | Source |
|---|---|---|---|
| DGO team (FTE) | [n] | [n] | [CDO budget] |
| Steward time (FTE equivalent) | [n] | [n] | Business lines |
| Tooling (catalogue, DQ, lineage) | [$] | [$] | [Technology budget] |
| Training and change | [$] | [$] | [CDO budget] |

See the [funding note](../docs/01-establish/operating-model.md#funding-note) for funding models, cost lines and the benefits case.

## 9. Reporting

The CDO reports progress against §4 quarterly to [Executive Risk Committee] and annually to [Board Risk Committee]. Operational Risk reports its own view of data risk separately (ODR-01 §4).

## 10. Review

The charter is reviewed at least every 12 months, and when the sponsor, operating model or regulatory driver changes. A lapsed review is a CTL-GOV-004 exception.

## 11. Approval

| Role | Name | Signature | Date |
|---|---|---|---|
| Executive sponsor | [name] | | |
| Chief Data Officer | [name] | | |
| [Executive Risk Committee] chair | [name] | | |

---

## Appendix A. Stakeholder interview guide

**Purpose:** baseline the current state, find the pain points that matter to leaders, and identify candidate domains, owners and early wins before the charter is drafted. Interview 10 to 15 people over 3 to 4 weeks.

### A.1 Before the interviews

- Agree the list with the sponsor: executives who own revenue, finance, risk and operations; likely data owners; key stewards and technology leads; Operational Risk, Privacy, Information Security, Model Risk and Internal Audit.
- Read recent audit findings, regulatory findings and incident logs touching data, so you can ask about them specifically.
- Send a short note in advance: why you are asking, 45 minutes, nothing is attributed by name.

### A.2 Opening (all interviewees, 5 minutes)

1. What is your role, and which decisions do you make that depend most on data?
2. Which data do you create, change or are accountable for?

### A.3 Questions by group

**Executives and likely data owners**
1. Where has bad, late or missing data cost you money, time, customers or credibility in the last year?
2. Which reports or decisions do you not fully trust? Why?
3. When two teams disagree about a number or a definition, how does it get resolved today?
4. Who do you think owns the data your business creates? Would you accept that accountability, and what support would you need?
5. What would success look like for you in 12 months?

**Stewards and analysts**
1. Which data do you spend the most time fixing or reconciling? How many hours a week?
2. Where are definitions unclear or inconsistent between systems or reports?
3. How do you find out that a data problem exists? How do you raise it, and does it get fixed?
4. Which spreadsheets or manual workarounds would cause a problem if they broke?

**Technology and architecture**
1. Which systems are the authoritative sources for customer, product, finance and risk data?
2. Where is lineage known, and where is it a black box?
3. Which data quality checks run today, and who sees the results?
4. What tooling exists for catalogue, quality and lineage, and who funds it?

**Second line (Operational Risk, Privacy, Information Security, Model Risk)**
1. How is data risk identified and recorded today? Is it in the operational risk taxonomy?
2. Which data-related incidents, breaches or near misses worry you most?
3. Where do you lack the information to challenge the first line effectively?
4. What would you need from a data governance programme to do your oversight role?

**Internal Audit**
1. What open or recent findings relate to data, reporting or models?
2. Which areas do you plan to audit in the next 12 to 24 months that depend on data?
3. What evidence would satisfy you that governance is working?

### A.4 Closing (all interviewees, 5 minutes)

1. If you could fix one data problem tomorrow, what would it be?
2. Who else should we speak to?

### A.5 Summarising the findings

Record each interview in the table below, then group the pain points into themes and present the top five to the sponsor with the draft charter.

| Interviewee role | Domain(s) | Top pain points | Impact (cost, risk, regulatory, customer) | Candidate owner? | Candidate early win | Follow-up |
|---|---|---|---|---|---|---|
| [role] | [domain] | [points] | [impact] | [yes/no, who] | [idea] | [action] |

Use the themes to choose the first-year focus (§3), the first objectives (§4) and the first entries in the domain register.
