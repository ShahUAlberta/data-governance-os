# 00 · Start here

You have been asked to set up a data governance office. This page tells you what to do first and how to use DGOS.

Frequencies, test windows, sample sizes, counts, scoring rules and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## Your first 30 days

| # | Do this | Why | DGOS resource |
|---|---|---|---|
| 1 | Find your mandate: who asked, what problem they want solved, what authority you have | Governance without a mandate is advice | [Establish › Charter](../01-establish/README.md) |
| 2 | List the regulatory drivers that apply (OSFI Guideline E-21 §4.7, BCBS 239, PIPEDA, ...) | It shows what your regulators expect, and how urgent it is | [Framework register](../../catalogue/frameworks.yaml) |
| 3 | Interview 10–15 senior stakeholders: their top data pain points | You need early wins people care about | [Stakeholder interview guide](../../templates/dg-charter.md#appendix-a-stakeholder-interview-guide) |
| 4 | Run a baseline maturity assessment | You can't show improvement without a baseline | [Improve › Maturity](../07-improve/README.md) |
| 5 | Pick 6–10 critical data domains and draft the owner list | Ownership is the foundation for everything else | [Data Owner Council](../01-establish/data-owner-council.md) |
| 6 | Draft a one-page operating model and a 12-month roadmap | Gets sponsor sign-off on scope and resourcing | [Operating model](../01-establish/operating-model.md) |

For the full first-year route and the toolkit commands, read [DGO in a box](dgo-in-a-box.md).

## How to use DGOS

- **Reading path:** follow the stage folders in order, 01 to 07. Each stage README says what the stage produces and links to the documents.
- **Adopting path:** copy `templates/`, replace `[Institution]`, and adjust thresholds in `catalogue/metrics.yaml` to your risk appetite.
- **Audit path:** start at [docs/generated/crosswalk.md](../generated/crosswalk.md) and walk from any requirement to its evidence.

## Glossary (core terms)

| Term | Meaning in DGOS |
|---|---|
| Data owner | Executive accountable for a data domain's quality, risk and appropriate use. In DGOS this is the executive accountable for the business process that creates the data (STD-OWN-01 §4). |
| Data steward | Subject-matter expert who runs day-to-day governance for specific data elements on the owner's behalf. |
| Data custodian | Technology role that operates the systems that store and move the data. |
| Critical data element (CDE) | A data element whose error would materially affect regulatory reporting, financial statements, risk measurement, material models or customers. |
| Data domain | A logical grouping of data with a single owner (e.g., Customer, Product, General Ledger). |
| Data risk | Risk of loss from the collection, storage, processing, use, sharing or disposal of data (aligned to E-21). |
