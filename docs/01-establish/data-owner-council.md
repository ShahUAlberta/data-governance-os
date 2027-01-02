# Setting up the Data Owner Council

The Data Owner Council is where data accountability becomes real. It is the forum where the people who own the institution's most important data agree on standards, resolve cross-domain issues, accept or escalate data risk, and are held to account for results.

**Controls supported:** CTL-GOV-002, CTL-OWN-001 · **Metrics:** MET-GOV-02, MET-GOV-26, MET-OWN-01

Frequencies, test windows, sample sizes, counts, scoring rules and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

---

## 1. Purpose and mandate

The council:

1. Approves data standards and endorses data policies before they go to executive or board approval.
2. Sets priorities for data quality remediation and governance investment across domains.
3. Resolves cross-domain disputes (definitions, ownership boundaries, authoritative sources).
4. Accepts data risk within appetite, or escalates it to the Executive Risk Committee.
5. Reviews the governance dashboard (KPIs and KRIs) and holds owners to their commitments.

It does **not** run day-to-day stewardship. That belongs to domain stewardship working groups.

## 2. Where it sits

```
Board Risk Committee
   └── Executive Risk Committee (or Enterprise Data & AI Committee)
          └── DATA OWNER COUNCIL  ◄── chaired by CDO / Head of Data Governance
                 ├── Domain stewardship working groups (Customer, Product, Finance, Risk, HR, ...)
                 └── Data Governance Office (secretariat)
```

## 3. Membership

| Role | Who | Voting |
|---|---|---|
| Chair | Chief Data Officer or Head of Data Governance | Yes (casting) |
| Data owners | One executive-level owner per critical domain (VP or equivalent, a DGOS default, see STD-OWN-01 §1; accountable for the business process that creates the data) | Yes |
| Standing advisors | Chief Privacy Officer, CISO delegate, Head of Operational Risk, Model Risk lead, Enterprise Architecture | No |
| Observer | Internal Audit | No |
| Secretariat | Data Governance Office | No |

**Quorum:** the chair (or delegate) plus at least half the voting members (STD-GOV-01 §2). Owners may name one standing deputy, no more than one level below (STD-GOV-01 §2).

## 4. Stand-up sequence (first 90 days)

| Week | Step | Output |
|---|---|---|
| 1–2 | Confirm executive sponsor and where the council reports | Sponsor memo |
| 2–4 | Draft the critical data domain list (start with 6–10 domains, not 40) | Domain register v0 |
| 3–5 | Nominate owners: one per domain, accountable for the process that *creates* the data, not the system that stores it | Nomination list |
| 4–6 | One-on-one onboarding with each owner: what accountability means, time commitment (~2–4 hrs/month), support from the office | Signed owner acceptance ([template](../../templates/data-owner-acceptance.md)) |
| 6 | Approve terms of reference at the sponsor's committee | Approved ToR ([template](../../templates/data-owner-council-tor.md)) |
| 7–8 | Inaugural meeting: approve ToR, domain register, first-year priorities | Decision log entry 001 |
| 9–12 | Each owner names stewards and confirms their top 10–20 critical data elements | CDE inventory v0 |

## 5. Meeting rhythm

| Cadence | Format | Standing agenda |
|---|---|---|
| Monthly (first year), then quarterly; monthly in the enhanced tier | 60–100 min | 1. Dashboard (KRIs red/amber) · 2. Issues for decision · 3. Standards for approval · 4. Risk acceptances · 5. Action review |
| Ad hoc | Within 5 business days | S1/S2 data incidents needing owner decisions |
| Annual | Half-day | Maturity assessment results, policy review, next-year plan |

## 6. Decision rights (RACI)

This is the council's view. The full, authoritative decision rights matrix for all bodies is in [STD-GOV-01 §3](../02-define/standards/STD-GOV-01-bodies-decision-rights.md).

| Decision | Council | Data owner | DGO | Exec Risk Cttee |
|---|---|---|---|---|
| Approve data standard | A | C | R | I |
| Approve data policy (POL-01 and POL-05 go to the Board Risk Committee) | C (endorse) | C | R | A |
| Set CDE quality thresholds | I | A | C | n/a |
| Resolve cross-domain definition dispute | A | C | R | n/a |
| Accept data risk within appetite | A | R | C | I |
| Accept data risk beyond appetite | R (recommend) | C | C | A |

## 7. Common failure modes, and how to avoid them

| Failure | Prevention |
|---|---|
| Owners send junior delegates and decisions stall | Delegation limited in the ToR; attendance tracked in MET-GOV-02 and reported to the sponsor |
| Council becomes a status meeting | Agenda papers circulated at least 3 business days ahead (enhanced tier: 5 for standards and risk acceptances); meeting time reserved for decisions |
| Ownership assigned to IT system owners | The test is "who is accountable for the business process that creates or materially changes this data?" |
| Too many domains too early | Start with domains feeding regulatory reports, capital/liquidity and material models |
| No consequences for red metrics | Overdue actions escalate automatically to the Executive Risk Committee after two council meetings in a row (DGOS default; calibrate) |
