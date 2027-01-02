# STD-AIM-02 AI Tool Data Use Standard

| Field | Value |
|---|---|
| Parent policy | POL-09 |
| Approver | Data Owner Council, with Information Security, the Privacy Office and Model Risk consulted |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual, or when OSFI updates its AI guidance |
| Controls | CTL-AIM-005, CTL-CLS-002, CTL-AIM-006 |
| Supports | REQ-OSFI-AI-BULLETIN-01 to -06 |

This standard sets the data rules for generative AI tools, AI features in software, and AI agents. It draws on OSFI's generative and agentic AI technology risk bulletin (July 2026). The bulletin sets out sound practices that align with OSFI Guidelines B-13, E-21 and B-10, and points to Guideline E-23 and the Corporate Governance Guideline. OSFI's statement of 2026-10-15 says that all of these apply to the use of AI. Security controls themselves (identity, logging platforms, network blocking) are covered by B-13. In DGOS, Information Security owns them; B-13 leaves that choice to the institution. This standard sets what they must achieve for data.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Scope
Any use of an AI tool, service or agent by [Institution] staff, contractors or systems on [Institution] data, including AI built into vendor products. If a use is also a model under the MRM policy, STD-AIM-01 applies as well.

## 2. Tool approval
2.1 Information Security, the Privacy Office and the Data Governance Office keep an **approved AI tool list**. Each tool on it has a maximum data classification it may receive (its ceiling), a data residency and retention position, and a record of whether the provider trains on [Institution] data (it must not, unless approved).
2.2 Public or consumer AI tools not on the list may receive Public data only.

## 3. AI use register
Every AI use is registered in the [AI use register](../../../templates/ai-use-register.csv) before it starts. Required fields: use ID; description; business owner; tool or service; provider; risk tier (§5); classification ceiling for the use; approved data sources (STD-MDL-02 §4); whether outputs feed material decisions; critical operation supported, if any; third-party dependencies (models, data, APIs); whether it is an agent, and its identity; MRM inventory ID if it is also a model; approval date and next review.

## 4. Data rules
4.1 Only approved data sources may be used as inputs, for grounding or retrieval, or for training and fine-tuning.
4.2 Data entered into a tool must not exceed the lower of the tool's ceiling and the use's ceiling. Confidential and Restricted data never go to a public or unapproved tool.
4.3 Personal information is used only for purposes identified to the individual at or before collection, or later with consent, and only where the Privacy Office has approved the use.
4.4 Outputs inherit the highest classification of their inputs until reviewed. Prompts, outputs and logs are kept and disposed of under the records schedule and stored at the classification of their content.
4.5 Information Security operates technical controls (blocking, data loss prevention or equivalent) for the rule in 4.2 (CTL-CLS-002).

## 5. Risk tiers and approval checkpoints
| Tier | Example | Approval |
|---|---|---|
| High | Agent that can act on systems or data; any use feeding a material or customer decision; any use on Restricted data | Data owner, Information Security, Privacy Office (if personal information) and Model Risk before go-live; review annually |
| Medium | Internal assistant on Confidential data with human review of every output | Data owner and Information Security; review every 2 years |
| Low | Drafting or summarising Public or Internal data | Business owner, registered only |

High-risk actions by an agent (for example changing records, sending data outside the institution, approving transactions) require a human approval step defined in the register entry.

## 6. Human accountability and monitoring
6.1 AI output is one input to a decision. For each material or high-impact decision made with AI assistance, the record names the accountable person and shows the output used, its data sources and how it was weighed (CTL-AIM-006).
6.2 For high-tier uses, prompts and outputs are monitored for anomalies and policy breaches (for example sensitive data in prompts, unexpected outputs, attempts to override instructions). The limit to high-tier uses is a DGOS choice by risk; OSFI's bulletin sets none. The enhanced tier adds medium uses (§10). Flags are reviewed within 5 business days, or 1 business day if personal or Restricted data may be involved.

## 7. AI agents
7.1 Each agent has its own non-human identity, not a shared or personal account.
7.2 Its access is limited to the data sets in its register entry, granted for a limited period, and recertified by the data owner at least every 6 months (quarterly for agents that can write or send data).
7.3 Agent activity and tool use are logged and reviewed with the same monitoring as §6.2.

## 8. Third parties and resilience
8.1 AI dependencies, internal and external (models, data and APIs), are recorded in the register and, where they support a critical operation, added to that operation's map (PRC-OPS-01).
8.2 Third-Party Risk Management asks providers whether and how they use AI to deliver services to [Institution]. Tier 1 and tier 2 contracts carry a duty to tell [Institution] this, and to tell it of changes. Contracts for external AI services also include the [vendor model data clause](../../../templates/vendor-model-data-clause.md) (CTL-SHR-001).

## 9. Incidents
Sensitive data entered into an unapproved tool, leakage through prompts, outputs, logs, agents or vendors, or an agent acting beyond its data scope is incident type INC-AIM-01 under STD-GOV-03, handled with [PB-AIM-01](../../06-respond/playbooks/PB-AIM-01-ai-model-data-incident.md).

## 10. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Blocking | Policy ban, approved tool list, network block of known public tools | Content-aware DLP on prompts and uploads |
| Monitoring | High-tier uses sampled monthly | All high and medium uses monitored continuously, feeding security monitoring |
| Agents | Individual identities, 6-month recertification (quarterly for agents that can write or send data) | Just-in-time access, quarterly recertification for all agents |
| Register discovery | Annual survey plus procurement records | Quarterly reconciliation with identity, network and expense data |
