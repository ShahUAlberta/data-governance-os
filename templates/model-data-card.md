# Model data card

Use with [STD-AIM-01](../docs/02-define/standards/STD-AIM-01-model-data.md) §4. One card per in-scope model, stored with the model documentation and challenged by Model Risk before approval (CTL-AIM-001). Low-rated models complete sections 1 to 5 and 9.

| Field | Value |
|---|---|
| Model ID (MRM inventory) | |
| Model name and intended use | |
| Model owner | |
| Model risk rating | High / Medium / Low |
| Origin | Internal / vendor / third party / foreign office |
| Card version and date | |
| Model Risk challenge (name, date, outcome) | |

## 1. Input data sets
| Data set | Source system and owner | CDE IDs | Lineage record (STD-MDL-02) | Classification | Refresh frequency |
|---|---|---|---|---|---|
| | | | | | |

## 2. Development data
Selection rules, period, sampling, exclusions, transformations and features; how the development data set was created, where it is kept and who can access it.

## 3. Quality results
| Input | Dimension | Rule or check | Result | Threshold | Pass? |
|---|---|---|---|---|---|
| | | | | | |

Checks run: outliers, missing values, out-of-range values, consistency with source totals.

## 4. Known limitations
Gaps, excluded periods, known errors, coverage limits, and how each is handled in the model's use.

## 5. Legal and privacy check
Personal information used? Purpose consistent with what individuals were told? External data licence limits? Privacy Office reference.

## 6. Target population and representativeness
Population the model will be used on; comparison of development data with it on key variables; differences and their treatment.

## 7. Bias analysis
(Required for AI and ML models and models with customer impact.) Groups examined; findings (representation, historical decisions, label quality, proxies for prohibited grounds); treatment of each: fixed, mitigated, or accepted with rationale.

## 8. Cleansing, synthetic data and proxy data
| Item | Type | Method and rationale | Records affected | Provenance | Fidelity or validity check | Approved by |
|---|---|---|---|---|---|---|
| | Cleansing / synthetic / proxy | | | | | |

## 9. Monitoring set-up
| Input | Drift measure | Amber | Red | Frequency | Contingency plan |
|---|---|---|---|---|---|
| | | | | | |

Development-to-production consistency check (STD-AIM-01 §8): date, result, any differences accepted by Model Risk.

## 10. Change history
| Date | Change | Minor or significant (STD-AIM-01 §7) | Rating review | Model review | Approved by |
|---|---|---|---|---|---|
| | | | | | |
