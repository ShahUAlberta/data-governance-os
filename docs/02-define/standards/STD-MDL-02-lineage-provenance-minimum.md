# STD-MDL-02 Minimum Lineage and Provenance Standard

| Field | Value |
|---|---|
| Parent policy | POL-07 (moved from POL-09 on 2026-12-17); used by POL-09 for model and AI inputs |
| Approver | Data Owner Council |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual; extended for critical reports by STD-MDL-03 |
| Controls | CTL-MDL-002 |
| Supports | REQ-OSFI-E23-D-03, REQ-OSFI-AI-BULLETIN-01 |

This is a minimum standard. It sets the least lineage and provenance that must exist for data feeding models and AI uses, so that the lineage and provenance expectations in OSFI Guideline E-23 and the sound practices in the OSFI AI bulletin can be addressed first, before enterprise-wide lineage is in place. [STD-MDL-03](STD-MDL-03-metadata-lineage.md) extends it to the full metadata and lineage standard.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Scope
Every input data set of an in-scope model (STD-AIM-01) and every data source used by a registered AI use (STD-AIM-02), including sources used for training, fine-tuning, retrieval or grounding.

## 2. Definitions
- **Lineage:** the path data takes from its authoritative source to the point of use, including each system it passes through and each transformation.
- **Provenance:** where data originally came from and on what terms: the creator or supplier, collection method, date, licence or consent, and any generation method (for synthetic data).
- **Hop:** a move of data between systems or stores.

## 3. Minimum lineage record
Each in-scope input data set has a record with:
1. Data set name and the CDEs it contains (STD-MDL-01 inventory IDs where they exist).
2. Authoritative source system and its owner.
3. Each hop to the point of use, with the system, the job or interface, and its frequency.
4. Each transformation that changes meaning (filter, join, aggregation, derivation, imputation), described in plain words.
5. Refresh frequency at the point of use.
6. Classification level (STD-CLS-01).
7. Last verified date and who verified it.

A record may be a diagram plus a table, or an extract from a lineage tool. It must be readable by someone outside the team.

## 4. Approved data sources
4.1 The Data Governance Office keeps an approved data source list. A source is approved when it has an owner, a classification, a lineage record to its origin and, for external data, the provenance items in §5.
4.2 Models and AI uses use only approved sources. A new source is added before its first use, not after.

## 5. Provenance for external, synthetic and proxy data
For data from outside [Institution], record supplier, collection method, licence and use limits, period covered and update frequency. For synthetic data, record the generator, the source data and the version. For proxy data, record what it stands in for and why (STD-AIM-01 §6).

## 6. Verification
Records are verified by the data steward: on creation, after any change to a hop or transformation, and at least annually (semi-annually for inputs to high-rated models). An unverified record past its date counts as missing in MET-MDL-02.

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Granularity | Data set level | Attribute level for CDEs |
| Capture | Documented manually | Captured automatically by lineage tooling and reconciled |
| Coverage | Inputs to in-scope models and registered AI uses | All CDEs (STD-MDL-03) |
