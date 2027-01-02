# DGO in a box

A practical route for a new Data Governance Office (DGO) at a Canadian federally regulated financial institution to stand up a credible programme with DGOS in its first year. It strings together what is already in this repository; nothing here adds new rules. Adapt the timing to your size: a small institution can compress it, a large one will run several domains in parallel.

Frequencies, test windows, sample sizes, counts, scoring rules and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## What you need before you start
- **A sponsor** at executive level (for example the CRO, CFO or COO) and a named Chief Data Officer or head of data governance.
- **Three to five people** in the DGO to begin with (indicative, see the sizing table in [operating-model.md](../01-establish/operating-model.md)): a lead, one or two governance analysts, and access to a data engineer for the tooling.
- **A copy of this repository** (fork or download), Python 3.12 and `pip install -r requirements.txt`. Replace `[Institution]` throughout.

## The toolkit at a glance
| You need | Command or file | Output |
|---|---|---|
| Check the catalogue is consistent | `python tools/dgos.py validate` | Errors and warnings |
| Regenerate the audit pack | `python tools/dgos.py generate` | Crosswalk, scorecard, maturity self-check, assessment workbook and browser tool, regulatory horizon, policy pack index, governance calendar, control self-assessment workbook in `docs/generated/` |
| Hand documents to people who don't use Git | `python tools/dgos.py export` | `dist/dgos-catalogue.xlsx`, `dist/csv/`, `dist/dgos-policy-pack.docx` |
| Report metrics each period | `python tools/dgos.py dashboard values.csv` | `dist/dashboard.html` |
| Score a maturity assessment | `python tools/dgos.py assess workbook.csv` | Level by capability, gaps to target |
| Show the chain behind any item | `python tools/dgos.py trace CTL-DQ-001` | Requirement → control → metric → incident → playbook |
| Run data quality rules on an extract | `python tools/dgos.py dqcheck contract.yaml data.csv` | Rule results; exit 1 if a rule fails (skipped rules are listed and do not fail the run) |

## Days 0 to 30: mandate and baseline
1. Agree the mandate and draft the [charter](../../templates/dg-charter.md); run the stakeholder interviews in its appendix.
2. Confirm which frameworks apply in the [register](../../catalogue/frameworks.yaml); set `applicable` and mark anything you treat differently. Run `validate`.
3. Choose the operating model ([decision record](../01-establish/operating-model-decision-record.md)) and fill in the [RACI](../01-establish/raci.md).
4. Run the [short self-check](../generated/maturity-selfcheck.md) for a quick baseline (one question per control). It takes a few hours and tells you where you stand.
5. Pick 6 to 10 critical data domains and draft owners in the [domain register](../../templates/domain-register.csv).

**Exit:** charter signed by the sponsor; baseline self-check reported.

## Days 30 to 90: foundation
1. Constitute the [Data Owner Council](../01-establish/data-owner-council.md) using the [terms of reference](../../templates/data-owner-council-tor.md); hold the first meeting.
2. Take POL-01 and POL-02 (and the data risk appetite statement) through approval; use `export` to produce the Word policy pack for reviewers.
3. Get owners to accept their domains ([owner acceptance](../../templates/data-owner-acceptance.md)) and name stewards (STD-OWN-01).
4. Start the [CDE inventory](../../templates/cde-inventory.csv) for the domains that feed regulatory reporting (STD-MDL-01).
5. Set up the regulatory change routine ([PRC-GOV-01](../07-improve/PRC-GOV-01-regulatory-change.md)) and the [improvement backlog](../../templates/improvement-backlog.csv).
6. Publish the first [dashboard](../05-monitor/README.md) from whatever metrics you can measure; "not reported" is an honest starting point.

**Exit:** Council chartered; POL-01 approved; ownership coverage (MET-OWN-01) at least 80% for priority domains (indicative first step, see the [phased plan](../03-implement/README.md#phased-plan-indicative); the metric target is 100%).

## Months 3 to 6: pilot one or two domains end to end
1. CDEs, definitions and minimum lineage (STD-MDL-01, STD-MDL-02).
2. Data quality rules and thresholds (STD-DQ-01), ideally as a data contract run by `dqcheck` ([example](../../examples/README.md)).
3. Issue management and the incident playbooks (06 Respond), with the notification check rehearsed in a tabletop exercise.
4. Classification of the pilot domains' stores (STD-CLS-01) and retention mapping (STD-RET-01).

**Exit:** pilot dashboards live; first issues closed; one incident exercise done.

## Months 6 to 12: scale and prove
1. Roll the pilot pattern out to all critical domains.
2. Bring in the standards that matter most for your risk profile: privacy (POL-05), third parties (POL-08), models and AI (POL-09; the 2027 version of OSFI Guideline E-23 applies from 2027-05-01, and the 2017 version is still current for banks and trust and loan companies until then), risk data aggregation and reporting (STD-RPT-01).
3. First-line control self-assessment on the controls in scope, then second-line testing on a risk-based rotation (05 Monitor).
4. Run the full [maturity assessment](../07-improve/maturity-model.md) with second-line challenge; agree targets with the Executive Risk Committee; put the gaps in the backlog.

**Exit:** all critical domains onboarded; core policies approved; first full maturity assessment reported.

## Year 2: embed
Governance by design in change and projects; attestation; automation of the metrics feeding the dashboard; enhanced tiers where the risk justifies them; a clean internal audit.

## Common traps
- **Policy first, owners later.** Rules without accepted owners are not followed. We suggest naming owners before you write most standards.
- **Measuring everything.** Report the few metrics the Council can act on; the scorecard lists all of them so you can choose.
- **Copying framework text.** Paraphrase and point to the source (ARCHITECTURE §5); framework text changes and copied text goes stale.
- **Treating the catalogue as compliance.** The crosswalk shows coverage, not compliance. The frameworks and your legal and compliance teams remain the authority.
