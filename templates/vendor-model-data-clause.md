# Vendor model and AI data clause (checklist)

Use with [STD-AIM-01](../docs/02-define/standards/STD-AIM-01-model-data.md) §10 and [STD-AIM-02](../docs/02-define/standards/STD-AIM-02-ai-tool-data-use.md) §8 for any contract for a vendor or third-party model, or an external AI service, that uses or produces [Institution] data (CTL-SHR-001). This is a checklist of outcomes for Legal and Third-Party Risk Management to express in contract language. It is not legal advice or contract wording. It adds to, and does not replace, the [third-party data clause](third-party-data-clause.md) (OSFI Guideline B-10 provisions: audit rights, subcontracting, records, exit and data return).

These outcomes are DGOS's own. E-23 sets no contract terms.

| # | Outcome the contract must secure | Why | In contract? (Y / N / plan date) |
|---|---|---|---|
| 1 | The provider documents the sources and time periods of data used to train or calibrate the model, and its known limitations, at a level that lets [Institution] complete a model data card | OSFI letter on Guideline E-23 (vendor documentation); STD-AIM-01 §4 | |
| 2 | The provider gives advance notice of material changes to training data, data processing or model versions that could change outputs | DGOS rule, so that a significant data change can be reviewed in time (E-23 D.2, model review); STD-AIM-01 §7 | |
| 3 | The provider shares the results of its bias and representativeness testing, or supports [Institution]'s own testing | DGOS rule, so that the institution can assess bias (E-23 D.2, model data); STD-AIM-01 §5 | |
| 4 | [Institution] data, prompts and outputs are not used to train or improve the provider's models without written approval | DGOS rule (STD-AIM-02 §2), for the leakage risk named in the AI bulletin | |
| 5 | Data location, retention and deletion of [Institution] data, prompts, outputs and logs are stated, with deletion on request and at exit, and confirmation in writing | B-10 Annex 2 (location); STD-AIM-02 §4.4 (retention); deletion and confirmation are DGOS rules | |
| 6 | The provider discloses whether and how it uses AI (including subcontracted AI services) to deliver the service, and tells [Institution] of changes | AI bulletin third-party risk | |
| 7 | Incidents affecting [Institution] data, including leakage through prompts, outputs, logs or agents, are notified within an agreed time short enough for [Institution] to meet the OSFI 24-hour advisory and PIPEDA duties | STD-GOV-03 §5; PB-AIM-01 | |
| 8 | Access, logging and least-privilege requirements apply to any provider agent that touches [Institution] data | AI bulletin agent access; STD-AIM-02 §7 | |
| 9 | [Institution] (and OSFI) may obtain information needed to validate and monitor the model, including performance and input data statistics | E-23 third-party models; B-10 | |

Where the provider cannot agree an item, record it as a limitation on the model data card or AI use register entry, with the controls that make up for it. Model Risk (models) or the data owner (AI uses) agrees, and Third-Party Risk Management accepts the gap in its risk assessment under OSFI Guideline B-10.
