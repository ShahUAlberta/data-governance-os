# Data governance RACI and accountability map

| Field | Value |
|---|---|
| Status | Draft v0.2 (revised 2027-01-02) |
| Owner | Head of Data Governance |
| Endorsed by | Data Owner Council |
| Review | Annual, with STD-GOV-01 |
| Related | [STD-GOV-01](../02-define/standards/STD-GOV-01-bodies-decision-rights.md) (decision rights), [STD-OWN-01](../02-define/standards/STD-OWN-01-ownership-stewardship.md) (role definitions), [operating model decision record](operating-model-decision-record.md), [accountability map template](../../templates/accountability-map.csv) |
| Controls | CTL-GOV-002, CTL-OWN-001, CTL-OWN-002 |

STD-GOV-01 §3 says who approves governance *decisions*. This RACI covers who does what across the whole lifecycle, including the recurring work. Where the two overlap, STD-GOV-01 wins. The roles assume the hybrid operating model (option C). Under option A or B, move the second-line rows as the decision record explains.

A = accountable (exactly one per row), R = responsible (does the work), C = consulted before, I = informed after.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Roles

| Code | Role | Line |
|---|---|---|
| BRC | Board Risk Committee | Board |
| ERC | Executive Risk Committee (or Enterprise Data and AI Committee) | Executive |
| CDO | Chief Data Officer and the Data Governance Office | 1st |
| DOC | Data Owner Council (and domain councils, enhanced tier) | 1st |
| OWN | Data owner | 1st |
| STW | Data steward | 1st |
| CUS | Data custodian (technology) | 1st |
| ORM | Operational Risk | 2nd |
| PRV | Privacy Office | 2nd |
| SEC | Information Security | 2nd |
| MRM | Model Risk Management | 2nd |
| IA | Internal Audit | 3rd |

Other names used in the catalogue map to these roles:

| Name in the catalogue | Where | Maps to |
|---|---|---|
| Business Owner of the arrangement | Owner of a third-party control (STD-SHR-01) | OWN: the data owner, or the business executive who owns the third-party arrangement |
| Head of Open Banking | Owner of CTL-SHR-007 (dormant until the institution takes part in consumer-driven banking) | OWN for consumer-driven banking data sharing, with PRV and SEC consulted |
| Model Risk Committee | Audience for the model and AI data metrics | The committee through which MRM reports; where there is none, ERC |
| AI Use Owner | Owner of CTL-AIM-006, and of CTL-SHR-001 for an AI service that is not a model | OWN: the business owner named in the AI use register (STD-AIM-02 §3) |
| Chief Information Security Officer | Owner of CTL-CLS-004 | SEC |
| Data Custodian | Owner of CTL-RET-002 (runs the disposal and keeps the evidence; the data owner approves it) | CUS |

## 2. Baseline RACI (one page)

For a smaller institution with a single council and no domain councils. Privacy, Information Security and Model Risk are consulted through Operational Risk unless a row involves them directly.

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | IA |
|---|---|---|---|---|---|---|---|---|---|
| Approve POL-01 and data risk appetite | A | R | R | C | C | | | C | I |
| Run the data governance programme | I | I | A/R | C | C | | | I | I |
| Approve data standards | | I | R | A | C | C | | C | I |
| Own data and data risk in a domain | | | C | I | A | R | R | I | |
| Operate data quality and metadata controls | | | C | | A | R | R | I | |
| Oversee and challenge data risk | I | I | C | I | C | | | A/R | I |
| Report KPIs and KRIs | I | I | A/R | I | C | C | | R (own view) | I |
| Respond to data incidents | | I | C | I | A | R | R | C | I |
| Give independent assurance | I | I | I | I | I | | | I | A/R |

## 3. Full RACI by lifecycle stage

### 00 Start here and 01 Establish

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | PRV | SEC | MRM | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Interview stakeholders and baseline current state | | I | A/R | | C | C | C | C | C | C | C | C |
| Approve the data governance charter and name the sponsor | I | A | R | C | C | | | C | | | | I |
| Choose and record the operating model (ODR-01) | I | A | R | C | C | | | C | | | | I |
| Approve council terms of reference | | A | R | C | C | | | C | | | | I |
| Designate critical data domains | | I | R | A | C | | | C | C | C | C | I |
| Appoint and accept data owners | | I | R | A | R (accepts) | | | I | | | | |
| Appoint stewards | | | C | I | A | R | | | | | | |
| Maintain the accountability map (enhanced) | I | I | A/R | I | C | | | C | | | | I |
| Secure programme funding | I | A | R | C | C | | | I | | | | |

### 02 Define

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | PRV | SEC | MRM | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Draft and maintain POL-01 | A | C | R | C | C | | | C | C | C | | I |
| Approve subordinate data policies (except POL-05) | I | A | R | C | C | | | C | C | C | C | I |
| Approve the privacy policy (POL-05) | A | C | C | C | C | | | C | R | C | C | I |
| Approve data standards | | I | R | A | C | C | C | C | C | C | C | I |
| Approve procedures | | | A | I | C | R | R | I | | | | |
| Set data KRI thresholds and appetite limits | I | A | R | C | C | | | R | C | C | | I |
| Approve definitions and CDE thresholds for a domain | | | C | I | A | R | C | | | | | |

### 03 Implement

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | PRV | SEC | MRM | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plan and sequence domain onboarding | | I | A/R | C | C | | | I | | | | |
| Identify and inventory CDEs | | | C | I | A | R | C | | | | C | |
| Document lineage for CDEs | | | C | | A | R | R | | | | | |
| Build and deploy DQ rules | | | C | | A | R | R | | | | | |
| Select and run governance tooling | | I | A/R | C | C | C | R | | | C | | |
| Build governance into change and projects | | I | A | C | R | C | R | C | C | C | C | |

### 04 Operate

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | PRV | SEC | MRM | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run DQ rules and alert breaches | | | I | | A | R | R | | | | | |
| Triage and remediate DQ issues | | | C | I | A | R | R | I | | | | |
| Run the council and keep the decision log | | | R | A | R | | | C | | | | I |
| Reconcile ownership to HR changes | | | A/R | I | C | | | | | | | |
| Approve access and sharing for domain data | | | C | | A | C | R | | C | C | | |

Two operate activities are owned by first-line roles outside this table: the **report owner** is accountable for reconciling regulatory and risk reports before submission (CTL-DQ-003), for the report inventory entry, attestation and end-user computing controls (STD-RPT-01, CTL-RPT-001, CTL-RPT-002), with stewards and custodians responsible for the source data and lineage (CTL-MDL-003); the **Chief Privacy Officer** is accountable for the personal information inventory, PIAs, access requests and complaints and the harm decision on breaches (POL-05, STD-PRV-01, PRC-PRV-01), with data owners accountable for consent and PIAs on their changes; the **Chief Risk Officer** owns the ad hoc and crisis reporting exercise and the BCBS 239 self-assessment (CTL-RPT-003, CTL-RPT-004); the **model owner** is accountable for model data under STD-AIM-01 (data card, inventory data fields, consistency checks and drift monitoring: CTL-AIM-001 to CTL-AIM-004, CTL-SHR-001), with stewards supplying evidence and lineage (CTL-MDL-002) and Model Risk challenging. AI use owners are accountable for running registered AI uses within STD-AIM-02, with the Data Governance Office keeping the register (CTL-AIM-005) and the CDO owning the AI data guardrails (CTL-CLS-002). For third parties, the **Head of Third-Party Risk Management** is accountable for the third-party data register, tiering, due diligence and the contract data provisions (POL-08, STD-SHR-01, CTL-SHR-002, CTL-SHR-003); the **business owner** of each arrangement for oversight and the exit plan (CTL-SHR-005); the **Chief Compliance Officer** for records location and regulator access (CTL-SHR-004); data owners for approving data sharing agreements (CTL-SHR-006). For improvement, the **Head of Data Governance** is accountable for regulatory change tracking (PRC-GOV-01, CTL-GOV-009) and the culture and literacy measures (CTL-GOV-011), and the **Chief Data Officer** for the annual maturity assessment and improvement plan (CTL-GOV-010), with Operational Risk challenging the ratings.


### 05 Monitor

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | PRV | SEC | MRM | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Publish the governance dashboard | | | A/R | I | I | C | C | I | | | | |
| Report KPIs and KRIs to the ERC and BRC | I | I | A/R | C | C | | | C | | | | I |
| Report the independent view of data risk | I | I | C | I | C | | | A/R | C | C | C | I |
| First-line control self-assessment | | | C | I | A | R | R | I | | | | |
| Second-line control testing | | I | C | I | C | | | A/R | R | R | R | I |
| Assess data risk for each critical domain (CTL-GOV-003) | | I | C | I | A | R | C | C (challenge) | C | C | | |
| Independent assurance over the framework | I | I | I | I | I | | | I | I | I | I | A/R |

### 06 Respond

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | PRV | SEC | MRM | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Detect and log a data incident | | | I | | A | R | R | I | | | | |
| Rate severity | | | C | | A | R | | C | C | C | | |
| Check external notification duties (OSFI, PIPEDA, contracts) | | I | C | | C | | | A | R | R | | |
| Contain and resolve | | | C | I | A | R | R | I | C | C | C | |
| Escalate S1 and S2 incidents | I | I | R | I | A | R | | R | | | | I |
| Post-incident review and lessons learned | | I | R | I | A | R | R | C | C | C | | I |

### 07 Improve

| Activity | BRC | ERC | CDO | DOC | OWN | STW | CUS | ORM | PRV | SEC | MRM | IA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run the maturity self-check | | I | A/R | C | C | C | | C | | | | I |
| Track regulatory change and update the framework register | | I | A/R | I | I | | | C | C | C | C | |
| Review policies and standards on cycle | I | I | A/R | C | C | | | C | C | C | | |
| Track audit and regulatory findings to closure | I | I | A | I | R | R | R | C | | | | C |

## 4. Enhanced tier: domain councils

Where domain councils exist (STD-GOV-01 §1), add a DMC column between DOC and OWN. The domain council becomes accountable for these rows within its domain, and the Data Owner Council moves to I or C:

- Approve definitions and CDE thresholds for a domain (DMC A, OWN R).
- Designate a data element as a CDE (DMC R, DOC A stays).
- Triage and remediate DQ issues that affect only that domain (DMC C, OWN A stays).
- Accept data risk within appetite for that domain, if delegated in writing (DMC A).

## 5. Accountability map (enhanced tier)

The RACI shows roles. The accountability map shows *named people*: which senior leader answers for which domains, data risks and controls. It is kept in the [accountability map template](../../templates/accountability-map.csv) and maintained by the DGO.

Why: OSFI consulted in 2026 on a senior leader regime that would expect institutions to map the responsibilities of their senior leaders and have the board approve an accountability framework (consultation closed 2026-10-31; final regime pending, see `OSFI-CG` in the [framework register](../../catalogue/frameworks.yaml)). A data accountability map built now can slot into that framework when it lands.

Minimum content for each row:

| Column | Meaning |
|---|---|
| `leader_role` | Senior leader position, for example EVP Retail Banking |
| `leader_name` | Current incumbent |
| `effective_from` | Date the person took on the accountability |
| `data_domains` | Domains owned (from the domain register) |
| `data_risks` | Risk IDs in the operational risk system they own |
| `controls` | Control IDs they own (`owner_role`) |
| `bodies` | Governance bodies they sit on, with voting status |
| `delegate` | Named deputy under STD-GOV-01 §2 |
| `acceptance_ref` | Signed owner acceptance or annual re-attestation |
| `last_confirmed` | Date the row was last confirmed with the leader |

Rules:
1. Every critical domain in the domain register appears in exactly one row as owned.
2. The map is updated within 10 business days of a role change (5 under the enhanced vacancy timing in STD-OWN-01).
3. Each leader confirms their row at least annually, with the owner re-attestation.
4. The CDO reviews the map with the CRO before it goes into the annual board report.
