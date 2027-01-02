# POL-10 Reference and Master Data Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer |
| Approver | Executive Risk Committee |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material change |
| Parent | POL-01; POL-07 §5.6 |
| Controls | CTL-RMD-001 |
| Satisfies | REQ-DMBOK-RMD-01, REQ-BCBS239-P2-02 |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Make sure the entities [Institution] shares across systems (customers, counterparties, legal entities, accounts, products) and the code sets it uses to describe them (currencies, countries, industry codes, product codes, risk ratings) are consistent, authoritative and controlled, so that data can be aggregated across the group without manual mapping. BCBS 239 principle 2 expects integrated data taxonomies and consistent identifiers.

## 2. Scope
All master data domains and critical reference data sets listed in the register in §4, wherever they are held, including those received from third parties.

## 3. Definitions
- **Master data:** data about the core entities of the business, shared by many processes (for example customer, counterparty, legal entity, account, product).
- **Reference data:** controlled code sets used to classify other data (for example ISO currency and country codes, NAICS industry codes, internal product and risk rating codes).
- **Golden source:** the system designated as authoritative for a master domain or reference set; other systems take their values from it.

## 4. Register
The DGO keeps a register of master domains and critical reference data sets. Each entry has: owner, steward, golden source, consuming systems, identifier scheme (including external identifiers such as the Legal Entity Identifier where they apply), external source and licence for external reference data, and the CDEs that depend on it.

## 5. Requirements
5.1 Every master domain and critical reference set has one owner and one golden source. Consuming systems do not create or change these values locally.
5.2 Master records use one enterprise identifier per entity, with cross-references to local identifiers kept in the golden source.
5.3 Match and merge rules for master data are documented and approved by the owner. Suspected duplicates are measured monthly against thresholds (MET-RMD-01; DGOS default; calibrate).
5.4 Changes to critical reference data (new, changed or retired codes) are approved by the owner before their effective date and distributed to all consuming systems by that date (MET-RMD-02). External reference data is refreshed on the publisher's schedule.
5.5 Hierarchies used in aggregation (legal entity structure, counterparty groups, geography, and product, asset type and industry hierarchies) are treated as reference data under 5.4.
5.6 Quality rules from STD-DQ-01 apply to master and reference data CDEs.

## 6. Accountabilities
| Role | Accountability |
|---|---|
| Executive Risk Committee | Approves this policy |
| Chief Data Officer | Owns this policy and the register |
| Data owners | Own master domains and reference sets; approve changes and match rules |
| Data stewards | Run change and duplicate processes |
| Technology | Operates golden sources and distribution |

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Domains | Customer, counterparty and legal entity; reference sets feeding critical reports | All shared entities and code sets |
| Distribution | Documented feeds from golden sources | Central master data and reference data services with subscription and change notification |
| Identifiers | Enterprise customer and counterparty IDs; LEI where available | LEI and other global identifiers for all eligible counterparties |

## 8. Exceptions
As POL-01 §6.
