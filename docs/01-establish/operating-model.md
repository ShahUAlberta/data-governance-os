# Operating model options

Where the Data Governance Office (DGO) sits shapes everything that follows. There is no single right answer. Choose deliberately and record the rationale in an [operating model decision record](operating-model-decision-record.md) (worked example for option C).

## Placement options

The strengths, watch-outs and fits are the author's view from experience, not from a regulator.

| Option | DGO reports to | Strengths | Watch-outs | Fits |
|---|---|---|---|---|
| A. CDO in the business (1st line) | Chief Data / Digital Officer, under COO or CIO | Close to delivery; can fund and build tooling | Can't independently challenge itself; second-line oversight must sit elsewhere (Operational Risk) | Institutions investing heavily in data platforms |
| B. Second-line oversight | CRO, via Operational Risk | Independence; natural fit with OSFI Guideline E-21 data risk oversight | Can drift into "policy police"; weaker at driving remediation | Smaller institutions; strongly compliance-driven programmes |
| C. Hybrid (our recommendation for most institutions) | CDO (1st line) runs the programme; ORM (2nd line) owns data risk oversight and challenge | Clear three-lines separation; delivery plus independent challenge | Needs a crisp RACI between CDO and ORM | Mid to large FIs, D-SIBs |

## Hybrid model RACI (option C)

| Activity | CDO / DGO | Data owners | Operational Risk | Internal Audit |
|---|---|---|---|---|
| Own the data governance framework and policies | A/R | C | C | I |
| Operate controls in domains | C | A/R | I | I |
| Set data risk appetite metrics | R | C | A | I |
| Independent challenge of data risk | I | I | A/R | I |
| Assurance over the framework | I | I | I | A/R |

## Sizing the office (indicative starting point)

| Institution size | Core DGO team | Embedded stewards |
|---|---|---|
| < $10B assets | 3–5 FTE | Part-time stewards per domain |
| $10–100B | 6–15 FTE | 1 lead steward per domain, plus part-time stewards |
| D-SIB | 20+ FTE, plus a tooling/platform team | Dedicated stewardship teams per major domain |

Core DGO capabilities in DGOS: policy and standards, metadata and lineage, data quality, council secretariat and reporting, training and change, tooling administration.

## Funding note

In our view, a programme without a stable budget tends to end like a project. Decide how the Data Governance Office and stewardship are funded at the same time as placement, and record it in the charter (§8) and the [operating model decision record](operating-model-decision-record.md).

### Funding models

The strengths, watch-outs and fits are the author's view, not from a regulator.

| Model | How it works | Strengths | Watch-outs | Fits |
|---|---|---|---|---|
| Central budget | DGO, tooling and training funded from the CDO (or COO) budget; business lines fund only steward time | Simple; stable; the DGO can invest ahead of demand | Business lines may treat governance as "someone else's cost"; budget is exposed in cost-cutting rounds | Start-up years; smaller institutions |
| Chargeback | DGO and tooling costs allocated to business lines by a driver (CDEs owned, domains, users) | Makes the cost visible to data owners; scales with use | Allocation disputes; owners may resist designating CDEs to keep charges down, which undermines STD-MDL-01 | Mature programmes with stable demand |
| Hybrid (our recommendation) | Core DGO, council secretariat and second-line oversight funded centrally; domain-specific remediation and tooling funded by the owning business line | Keeps the framework independent of demand while owners pay for their own fixes | Needs a clear line between core and domain costs | Our suggestion for most institutions after year one |

Second-line oversight of data risk is funded from the second-line budget, never from the CDO programme budget (ODR-01 §4).

### Year-one cost lines (indicative starting point)

| Line | What it covers | Sizing guide |
|---|---|---|
| DGO team | Head of Data Governance, policy and standards, metadata, DQ, council secretariat, training and change | Table above ("Sizing the office") |
| Steward time | Lead and element stewards in each critical domain | 0.2 to 0.5 FTE per lead steward in year one; more during CDE onboarding |
| Tooling | Data catalogue and glossary, DQ rule engine, lineage; licences, integration and run cost | Often 30–50% of year-one spend if bought new; reuse existing platforms first |
| Remediation | Fixing priority data issues found during onboarding | Hold a contingency; in our view this cost is easy to underestimate |
| Training and change | Owner briefings, steward training (STD-OWN-01), awareness | Small, but cut last |
| Assurance | Second-line testing and internal audit coverage | Inside those functions' budgets |

### Benefits case

Tie benefits to things the executive sponsor already cares about, and measure them with the [scorecard](../generated/scorecard.md):

| Benefit | Evidence | Metric |
|---|---|---|
| Fewer regulatory report errors and restatements | Restatement history; supervisory letters | MET-DQ-04 |
| Audit and regulatory findings closed | Findings tracker | MET-GOV-04 |
| Less manual reconciliation and rework | Hours from the stakeholder interviews (charter Appendix A) | MET-DQ-03 (issue ageing) as a proxy |
| Data risk understood and within appetite | Risk assessments in the operational risk system | MET-GOV-03 |
| Accountability that holds up to supervisory scrutiny | Accepted owners; accountability map | MET-OWN-01 |
| Faster, safer model and AI delivery | Model data fitness evidence | MET-AIM-01 |

Avoid promising revenue benefits in year one. Lead with risk reduction and avoided cost, which are easier to evidence.
