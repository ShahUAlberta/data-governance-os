# POL-09 Data for Models and AI Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer, with the head of Model Risk Management for §5 and §6 |
| Approver | Executive Risk Committee |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material regulatory change (for example an OSFI FAQ on Guideline E-23, if one is issued, or a new OSFI AI guideline) |
| Parent | POL-01; POL-02 §4 category 7 (inappropriate use) |
| Standards | STD-AIM-01 Model Data; STD-AIM-02 AI Tool Data Use; uses STD-MDL-02 Minimum Lineage and Provenance (under POL-07) |
| Controls | CTL-AIM-001 to CTL-AIM-006, CTL-MDL-002, CTL-CLS-002, CTL-SHR-001 |
| Supports | OSFI Guideline E-23 data expectations (REQ-OSFI-E23-D-01 to D-07, C.1-01, C.2-01, B.2-01, B.1-01), OSFI generative and agentic AI bulletin, sound practice (REQ-OSFI-AI-BULLETIN-*) |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Set the rules for data that feeds models and AI systems at [Institution], so that the data is fit for its use, traceable to approved sources, fair to the people it describes, monitored once in production, and not exposed through AI tools. This policy is the data half of model risk management: the enterprise model risk management (MRM) policy under E-23 stays the parent for model governance, and this policy adds the data rules it relies on.

## 2. Scope
- **Models:** every model in scope of the MRM policy, whatever its method (statistical, rules-based, machine learning, generative AI) and wherever it comes from (built in house, vendor, third party, foreign office). The 2027 version of E-23 takes effect for all federally regulated financial institutions on 2027-05-01. Until then the 2017 version is still current for banks and federally regulated trust and loan companies.
- **AI uses that are not models:** generative AI tools, AI assistants, AI features inside vendor software and AI agents, whether or not the MRM policy treats them as models. These are covered by STD-AIM-02.
- **Data:** all data used to develop, train, fine-tune, validate, prompt, ground or run a model or AI use, including external, synthetic, proxy and cleansed data, and the outputs and logs those systems produce.

## 3. Definitions
- **Model data:** data used to develop, calibrate, validate or run a model.
- **In-scope model:** a model in the MRM inventory. Its model risk rating sets the depth of the data rules (STD-AIM-01 §2).
- **AI use:** a registered use of an AI tool, service or agent for a business purpose (STD-AIM-02 §3).
- **Approved data source:** a source on the approved data source list kept by the Data Governance Office (STD-MDL-02 §4).
- **Significant data change:** a change to a model's data that could change its outputs materially, as defined in STD-AIM-01 §7.

## 4. Principles
1. **Fit for the use.** Model data must be accurate, complete, relevant and suited to the decision the model supports, and governed under the same enterprise data standards as other critical data (POL-03, STD-DQ-01).
2. **Representative and fair.** Model data must represent the population the model will be used on, and unwanted bias must be looked for, understood and treated, especially for AI and ML models and any model that affects customers.
3. **Traceable.** Every model input and AI data source has documented lineage and provenance back to an approved source (STD-MDL-02).
4. **Consistent from development to production.** A model runs in production on data that is consistent with what it was built on, and input drift is monitored so that it can be dealt with early.
5. **Declared and controlled.** Cleansing, synthetic data and proxy data are allowed but never silent: each is documented, justified and approved.
6. **Kept in bounds.** Sensitive data never goes into public or unapproved AI tools. It is used only in approved tools, within a classification ceiling, and AI agents see only the data their register entry allows.
7. **Human accountability.** A named person is accountable for every material or high-impact decision made with AI assistance, with a record of how the AI output was used.
8. **Third parties included.** Vendor and third-party models and AI services meet the same data expectations, secured through contract (OSFI Guideline B-10).

## 5. Requirements
5.1 Model owners complete a model data card (STD-AIM-01 §4) before a model is approved or materially changed. Model Risk challenges it as part of validation (CTL-AIM-001).
5.2 The MRM model inventory records each model's origin, data sources and data dependencies, and every significant data change triggers a review of the model risk rating and of the model before the changed data is used in production (CTL-AIM-002).
5.3 Before deployment, production data is checked against development data; once deployed, input drift is monitored against thresholds with escalation (CTL-AIM-003).
5.4 Cleansing, synthetic data and proxy data are documented on the model data card and approved (CTL-AIM-004).
5.5 Lineage and provenance for model inputs and AI data sources meet STD-MDL-02 (CTL-MDL-002).
5.6 Every AI use is registered and approved before use, with an owner, approved tool, approved data sources and a classification ceiling (CTL-AIM-005).
5.7 Confidential and Restricted data never enter a public or unapproved AI tool; AI agents have their own identities and least-privilege, logged and recertified access (CTL-CLS-002).
5.8 Material or high-impact AI-assisted decisions have a named accountable person and an auditable record. Prompts and outputs of all high-tier uses are monitored (STD-AIM-02 §6.2) (CTL-AIM-006).
5.9 Contracts for vendor and third-party models and external AI services include the model data clause (DGOS rule). Items a provider will not agree to follow the route at the end of the clause (CTL-SHR-001).
5.10 Staff who build, validate or own models, and owners of AI uses, get the model and AI data content of STD-GOV-04 training (CTL-GOV-008).
5.11 A failure of any of these rules that puts data or decisions at risk is handled as incident type INC-AIM-01 under STD-GOV-03, using [PB-AIM-01](../../06-respond/playbooks/PB-AIM-01-ai-model-data-incident.md).

## 6. Accountabilities
| Role | Accountability under this policy |
|---|---|
| Executive Risk Committee | Approves this policy; receives AI and model data KRIs; decides exceptions beyond appetite |
| Model Risk Committee | Oversees model data KRIs; approves material exceptions to STD-AIM-01 |
| Chief Data Officer | Owns this policy, STD-AIM-02 and STD-MDL-02; owns the controls that keep sensitive data out of unapproved AI tools |
| Head of Model Risk Management (2nd line) | Owns the MRM policy; challenges model data cards, data change classifications and drift handling; co-owns STD-AIM-01 |
| Model owners (1st line) | Accountable for their models' data: data card, inventory fields, consistency checks, drift monitoring, vendor documentation |
| Data owners and stewards | Supply source data, quality evidence and lineage; approve their data's use in models and AI |
| AI use owners (1st line) | Register and run AI uses within their approved scope; keep decision records |
| Data Governance Office | Keeps the AI use register, the approved data source list and the KRI reporting |
| Privacy Office and Information Security | Approve uses of personal information and synthetic data derived from it; run the technical guardrails |
| Third-Party Risk Management | Assesses vendor model and AI arrangements under B-10 and keeps the contract clause current |
| Internal Audit (3rd line) | Independent assurance over this policy and the MRM framework |

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Data fitness | Data card with quality, lineage and limitations for every in-scope model | Adds quantitative representativeness tests and documented bias metrics for all AI, ML and customer-impact models |
| Bias | Bias review for AI, ML and customer-impact models | Bias testing on protected-ground proxies with thresholds and remediation tracking |
| Monitoring | Drift measured on key inputs at the frequency set by the model rating (STD-AIM-01 §2) | Automated drift monitoring on all material inputs, monthly or faster for high-risk models (DGOS default; calibrate) |
| AI tools | Register, approved tool list, written ban on sensitive data in public or unapproved tools, network block of known public tools, own identity for each agent, monitoring of high-tier uses | Content-aware data loss prevention, continuous monitoring of high and medium uses, just-in-time access for agents |

## 8. Exceptions
As POL-01 §6. An exception that lets a model use unapproved data (a DGOS rule), or delays a review after a significant data change, needs Model Risk's agreement, is limited to specific uses and has an end date. OSFI's letter of 2025-09-11 on Guideline E-23 allows an exceptions policy for limited and specific use before validation is complete. It does not allow the review to be skipped, and a model change is still approved before it goes live.

## 9. Related documents
POL-01; POL-02; POL-03; STD-AIM-01; STD-AIM-02; STD-MDL-02; STD-DQ-01; STD-GOV-03; STD-GOV-04; [model data card](../../../templates/model-data-card.md); [AI use register](../../../templates/ai-use-register.csv); [vendor model data clause](../../../templates/vendor-model-data-clause.md); the enterprise model risk management policy.
