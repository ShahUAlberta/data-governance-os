---
name: osfi-e23
description: Use for OSFI Guideline E-23 (model risk management, 2027) work in DGOS - model or AI/ML data, model inventory fields, data in model risk ratings, synthetic or proxy data, drift, vendor models, or an E-23 gap check or catalogue change.
---

# OSFI Guideline E-23 Model Risk Management (2027), the DGOS way

E-23 sets OSFI's expectations for enterprise-wide model risk management, including AI and machine learning models, using a risk-based approach across the model lifecycle. DGOS maps the parts that concern **data**: model data (D.2), data fields in the inventory (C.1 and Appendix 1), data reliability in risk ratings (C.2), development-to-production data consistency and input drift (D.2 deployment and monitoring), model development and review, for data (D.2), third-party models and data (B.2) and staff skills (B.1). Model review independence, approval authority and decommissioning are model risk management functions; DGOS points to them but does not build them.

Use this skill together with the `dgos` skill (general catalogue workflow). For AI tools that are not models, also see STD-AIM-02 and the `OSFI-AI-BULLETIN` entry.

## Status and dates
Read the `OSFI-E23` entry in `catalogue/frameworks.yaml`; do not rely on memory. As of the last review: final 2025-09-11, effective 2027-05-01, applies to all federally regulated financial institutions, on a risk basis, and the entry has `review_by: 2027-05-01`. Before changing it, re-check OSFI's E-23 page and letter for FAQs, transition notes or a changed date, and update `last_reviewed`.

## Answer "what covers E-23 section X?"
1. Run `python tools/dgos.py trace OSFI-E23`, or `trace REQ-OSFI-E23-<section>-<nn>` for one requirement.
2. Use [reference.md](reference.md) to locate the section, its DGOS mapping, and what is out of scope.
3. Open the documents the trace names: POL-09, STD-AIM-01 (model data), STD-MDL-02 (minimum lineage and provenance), `templates/model-data-card.md`, `templates/vendor-model-data-clause.md` and `templates/ai-use-register.csv`. Model data incidents follow INC-AIM-01 and PB-AIM-01.

## Run an E-23 data readiness check
1. Inventory: check every model record holds the Appendix 1 fields; DGOS cares most about data sources and description, origin (internal or vendor), dependencies, and the dates that drive review.
2. For a sample of models in each risk rating, ask for the model data card and test the five data properties (fit for use with bias understood, relevant and representative, compliant, traceable, timely) against STD-AIM-01, with STD-MDL-02 for traceable and STD-DQ-01 for timely.
3. Check cleansing, synthetic and proxy data approvals, development-to-production comparison before deployment, and drift thresholds with a named response.
4. Check vendor and third-party model contracts against the model data clause.
Record results in a copy of `docs/generated/maturity-assessment.csv`. `python tools/dgos.py assess <file>` scores the whole programme, not one guideline, and counts empty rows as not met. For a gap check on one guideline, report by section. Scale expectations with the model's risk rating: E-23 is explicit that intensity follows inherent model risk.

## Add or change an E-23 requirement
- E-23 uses **lettered sections** (A to D, plus Appendix 1) and numbered principles (1.1 to 3.6). IDs follow the section: `REQ-OSFI-E23-<section>-<nn>`, for example `REQ-OSFI-E23-C.2-01`. The D.2 model data items use the short form `REQ-OSFI-E23-D-<nn>`; the next is `-08`.
- `ref`: section and heading, for example `s.D.2 Components of the model lifecycle: Model data`. Mention the principle where it helps.
- `domain`: AIM for model and AI data; MDL for lineage and provenance; SHR for vendor data; GOV for skills.
- Paraphrase only, then close the chain (control, test, evidence, metric, document headers), `validate`, `generate`.

## How E-23 reads (paraphrased)
- **Model** is broad: any application of theory, statistics, judgement or AI/ML that turns input data into results. It has a data input part, a processing part and a result part, so data is a component of the model, not a side issue.
- **Three outcomes**: model risk is understood and managed enterprise-wide; managed risk-based; governed across the whole lifecycle.
- **Inventory** holds every model with non-negligible inherent risk, kept current, at enterprise level, including recently decommissioned models. Lighter tracking applies to all identified models.
- **Risk rating** uses quantitative and qualitative factors; reliability of data inputs is a named qualitative factor, and a material change in data is a trigger to re-rate.
- **Model data** should be governed under enterprise data governance and be accurate and fit for use (bias understood and managed), relevant and representative, compliant with law and internal rules on ethics and privacy, traceable (lineage and provenance) and timely. Run routine quality checks; control cleansing; document and control synthetic and proxy data.
- **Review triggers** include significant data changes such as new sources, changed definitions or shifts in quality.
- **Deployment** checks that production data matches development data; **monitoring** tracks input data and drift against thresholds, with contingency and escalation.
- **Third parties**: the framework covers models and data from vendors and foreign offices (with OSFI Guideline B-10); vendor models get their own standalone rating.

## Pitfalls
- Do not cite model data as s.3.2. It is in s.D.2, under Principle 3.2. Use D.2 in `ref`.
- Do not stretch DGOS into model validation methodology, approval authority or capital overlays; flag those as model risk function work.
- Do not call DGOS content OSFI's words or legal advice.
