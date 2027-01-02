# PB-AIM-01 AI or model data incident

**Incident type:** INC-AIM-01 · **Default severity:** S3 (S2 if personal or Restricted data left the institution, a material model or customer decision was affected, or an agent acted beyond its data scope) · **Controls:** CTL-AIM-001 to CTL-AIM-006, CTL-MDL-002, CTL-CLS-002, CTL-SHR-001

Two tracks share this playbook. **Track A, exposure:** sensitive data entered into a public or unapproved AI tool, or leaked through prompts, outputs, logs, an agent or a vendor. **Track B, unfit data:** a model or AI use found running on unapproved, untraced or materially changed data, or a red drift alert not handled within target. Use both tracks if both apply.

## 1. Detect and triage (hour 0–4)
- Sources: DLP or blocking alert, prompt and output monitoring flag, drift alert, register reconciliation, staff report, vendor notice.
- Confirm it is real. Record the time of first detection or first notice, and the time of confirmation. STD-GOV-03 §1 says when each external clock starts.
- Identify the AI use or model (register ID, MRM inventory ID), its owner, the data involved and its classification.
- Rate severity with the [matrix](../severity-matrix.md). Notify the data owner, the model or AI use owner, and Model Risk (Track B) or Information Security (Track A).
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record each answer, with who decided, in the [incident report](../../../templates/data-incident-report.md):
  - Personal information involved? Hand to the Privacy Office and run [PB-PRV-01](PB-PRV-01-privacy-breach.md) in parallel.
  - Technology or cyber incident that meets the OSFI advisory's definition and criteria (for example an agent compromise or a provider breach)? Engage Technology Risk and Compliance on the OSFI 24-hour report.
  - A provider involved? Invoke the contract's notification terms and inform Third-Party Risk Management (OSFI Guideline B-10).

## 2. Contain
**Track A**
- Stop the flow: block the tool or account, revoke or suspend the agent's credentials, pause the integration.
- Ask the provider in writing to delete the data and confirm it was not used for training; keep the reply.
- Find and restrict copies in outputs, logs, shared links and downstream stores.

**Track B**
- Decide with Model Risk: continue with an overlay, restrict the model's use, switch to the contingency plan, or stop.
- Hold decisions or reports that relied on the affected outputs until the impact is known.

Record each containment decision, who made it and when.

## 3. Diagnose
- Root cause categories: tool not on the approved list · ceiling not enforced · user error or training gap · agent scope too wide · unregistered AI use · unapproved or untraced source · data change not classed as significant · drift threshold not set or ignored · vendor change not disclosed.
- Quantify: records and individuals affected, classification, period, decisions or customers affected.

## 4. Resolve
- Track A: confirm deletion or containment at the provider; fix the control gap (block, ceiling, agent access).
- Track B: complete the overdue review, re-approve the data source, or retrain or recalibrate; re-run the consistency check (STD-AIM-01 §8) before returning to normal use.
- Remediate affected customers through the customer remediation process where outcomes were harmed.

## 5. Close and learn
- Close with root cause, fix and verification evidence; update the register entry, data card or lineage record.
- Ask: should the approved tool list, a ceiling, a drift threshold, a significant-change rule or training change? Log actions in the improvement backlog.
- S1 and S2: post-incident review per STD-GOV-03 §7, and reassess data risk category 7 (inappropriate use) per STD-GOV-02.

## Closure criteria
Exposure contained and provider confirmation on file (Track A), or model back within thresholds and review complete (Track B); root cause recorded; register, data card or lineage updated; preventive action logged or justified as not needed.
