# STD-AIM-01 Model Data Standard

| Field | Value |
|---|---|
| Parent policy | POL-09 |
| Approver | Data Owner Council, after the Model Risk Committee agrees |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual, or when OSFI Guideline E-23 or the MRM policy changes |
| Controls | CTL-AIM-001, CTL-AIM-002, CTL-AIM-003, CTL-AIM-004, CTL-SHR-001 |
| Supports | REQ-OSFI-E23-D-01, -D-02, -D-04, -D-05, -D-06, -D-07, REQ-OSFI-E23-C.1-01, REQ-OSFI-E23-C.2-01, REQ-OSFI-E23-B.2-01 |

This standard sets the minimum data requirements across the model lifecycle in E-23 §D.2 (data, development, review, deployment, monitoring) and the data fields of the model inventory (§C.1, Appendix 1). It replaces the interim section 5 of STD-DQ-01. Lineage and provenance are in STD-MDL-02.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Who does what
The **model owner** is accountable for each requirement here. **Data stewards** supply the source evidence. **Model Risk** challenges and approves as set out below. Where a model is bought or built by a third party, the model owner still meets this standard, using the vendor's documentation (§10).

## 2. Proportionality
Depth follows the model risk rating from the MRM policy.

| Rating | Data card | Bias analysis | Drift monitoring | Data change review |
|---|---|---|---|---|
| High | Full card, challenged before approval | Required for AI, ML and customer-impact models; quantitative where data allows | Monthly or faster, all material inputs | Every significant change, before production use |
| Medium | Full card | Required for AI, ML and customer-impact models; qualitative minimum | Quarterly, key inputs | Every significant change, before production use |
| Low | Short card (§4 items 1 to 5, 9) | Screening question only | Annual, or on an observed performance change | Significant changes: short review before production use. Minor changes: at the next scheduled validation |

## 3. Data fitness
3.1 Model data meets STD-DQ-01 for the "material models and AI" use: completeness, validity, accuracy, consistency and timeliness are required, with thresholds set and evidenced.
3.2 Quality checks run on development data and on each production refresh, covering at least outliers, missing values, out-of-range values and consistency with source totals.
3.3 Data used in a model must be lawful for that purpose: the Privacy Office confirms that personal information is used within the purposes identified to the individual (PIPEDA), the model owner records a data ethics check (is this use of the data fair and explainable to the people it is about), and legal, contractual and licence limits on external data are recorded.
3.4 Known limitations (gaps, periods excluded, known errors, coverage limits) are written on the data card and considered when the model's use is approved. The reliability of the data inputs is a factor in the model risk rating.

## 4. Model data card
Every in-scope model has a data card using the [template](../../../templates/model-data-card.md), stored with the model documentation. It records:
1. Model ID (as in the MRM inventory), owner, risk rating and intended use.
2. Each input data set, with source, owner, the CDEs it contains and the STD-MDL-02 lineage record.
3. Development data: selection rules, period, sampling, exclusions, transformations and feature engineering, and how it was created, accessed and kept (E-23 model development).
4. Quality results against §3 and known limitations.
5. Legal, privacy and data ethics check result (§3.3).
6. Target population and the representativeness evidence (§5).
7. Bias analysis and the treatment of each finding (§5).
8. Cleansing, synthetic data and proxy data used (§6).
9. Refresh frequency for each input, and the drift thresholds set (§9).
10. Change history, including every data change and its classification (§7).

## 5. Representativeness and bias
5.1 The data card defines the target population: the customers, accounts, transactions or events the model will be used on.
5.2 Representativeness is shown by comparing the development data with the current target population on the variables that matter for the model (for example product, region, segment, channel, period). Differences beyond the owner's threshold are explained and either fixed or accepted by Model Risk.
5.3 For every model, the owner asks whether the data could hold unwanted bias and records the answer on the data card. For AI and ML models and any model that affects customers, the owner looks for: under- or over-representation of groups, historical decisions that encode unfair treatment, labels of uneven quality, and variables that act as proxies for prohibited grounds under human rights law. Each finding is treated (fixed, mitigated or accepted with rationale) and recorded.
5.4 Where bias analysis is required, it is reviewed again at each scheduled validation and after a significant data change.

## 6. Cleansing, synthetic data and proxy data
6.1 **Cleansing.** Imputation, capping, exclusion or correction of values is recorded with method, volume affected and rationale, and is repeatable. Material cleansing (affecting more than 5% of records for an input, or any target variable; DGOS default; calibrate) is approved by Model Risk.
6.2 **Synthetic data.** Use is recorded with the generator, the source data, the purpose and a fidelity check against real data. Synthetic data made from personal information is approved by the Privacy Office, including a re-identification risk check (DGOS rule). Synthetic data is never the only evidence of a model's performance on the real population (DGOS rule).
6.3 **Proxy data.** A proxy (a variable or data set standing in for one that is unavailable) is recorded with the reason, the evidence that it behaves like the real thing, its limits, and a plan to replace it if one exists. Proxies for prohibited grounds are not used to make decisions about individuals (DGOS rule, stricter than human rights law, which allows some exceptions; ask Legal before making one).
6.4 All three are approved before the model is approved (CTL-AIM-004).

## 7. Data changes
7.1 Model owners log every change to a model's data in the change history: new source, retired source, definition or derivation change, new period, vendor data update, or a quality shift beyond threshold.
7.2 A change is **significant** if it could change the model's outputs materially (POL-09 §3). These always count (DGOS list): it adds or removes a source, changes the definition of an input or target, changes the target population, follows a red data quality or drift breach, or comes from a vendor model update that changes training data. A smaller shift in data quality is judged by the same test, and the reason is recorded. Other changes are minor.
7.3 A significant change triggers a review of the model risk rating and a model review before the changed data is used in production. Minor changes are reviewed at the next scheduled validation (CTL-AIM-002).

## 8. Development-to-production consistency
Before deployment, and after each significant change, the owner runs a consistency check between development and production data: same definitions and derivations, same units and codes, distributions within set tolerance, and the same handling of missing values. Data-related deployment risks (infrastructure, cyber security, access, dependencies) are assessed with Technology Risk. Other operational risks are assessed under the MRM policy. Failed checks block deployment unless Model Risk accepts the difference (CTL-AIM-003).

## 9. Input drift monitoring
9.1 For each in-scope model, the owner sets a drift measure for material inputs (for example population stability index or a distribution distance), with amber and red thresholds and a frequency per §2.
9.2 An amber alert is reviewed by the owner within 10 business days. A red alert is escalated to Model Risk within 2 business days, with a decision within 10 business days: continue with an overlay, restrict use (E-23 allows limits on use), retrain or recalibrate, or switch to the contingency plan.
9.3 A red alert not handled within target is logged as incident INC-AIM-01 (PB-AIM-01).

## 10. Vendor and third-party models
The owner makes sure the vendor supplies enough documentation to manage the model's risk, and keeps it with the data card: training data sources, known limitations, material data changes and bias testing. Gaps are recorded as limitations with compensating controls, and accepted as the vendor model data clause sets out. Contracts include the [vendor model data clause](../../../templates/vendor-model-data-clause.md) (CTL-SHR-001).

## 11. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Inventory data fields | Origin, data sources, data card date | Adds field-level dependencies and automated feed from lineage tooling |
| Representativeness | Comparison on key variables | Formal statistical tests with thresholds |
| Bias | Review for AI, ML and customer-impact models | Quantitative fairness measures with thresholds and periodic retesting |
| Drift | Key inputs, at the frequency in §2 for the model rating | All material inputs, automated, monthly or faster for high-risk models; other models at the frequency in §2 |
