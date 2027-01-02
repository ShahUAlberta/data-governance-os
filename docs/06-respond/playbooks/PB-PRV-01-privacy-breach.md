# PB-PRV-01 Privacy breach

**Incident type:** INC-PRV-01 · **Default severity:** S2 (S1 if reportable and many individuals are affected, or highly sensitive information is involved) · **Control:** CTL-PRV-001 · **Standard:** [STD-GOV-03](../../02-define/standards/STD-GOV-03-data-incident-management.md)

**Lead:** Privacy Office (Chief Privacy Officer or delegate), with the data owner of the affected domain. Where the breach is also a cyber incident, Information Security leads the incident, the data owner runs the data part, and the Privacy Office runs this playbook inside it, as one incident (STD-GOV-03 §4).

This playbook covers PIPEDA's breach of security safeguards duties. The wider privacy programme is in POL-05 and STD-PRV-01, and the harm assessment method is PRC-PRV-01. Provincial privacy laws may add duties or apply instead of PIPEDA (see the Alberta pack; other provinces are not covered yet). This is not legal advice: involve Legal on every S1 and every case where the harm decision is unclear.

## 1. Confirm and log (hour 0 to 4)
- Anyone who suspects personal information was lost, accessed, used or disclosed without authority, or kept without proper safeguards, tells the Privacy Office at once.
- The Privacy Office confirms whether a breach of security safeguards involving personal information under [Institution]'s control has happened (including information held by a third party for us). Log it on the [incident report](../../../templates/data-incident-report.md) and add a line to the [privacy breach register](../../../templates/privacy-breach-register.csv), even if it later proves not reportable.
- If the information was misused but no safeguard was breached, stop the use, let the Privacy Office decide what is owed to the people affected, and log it. The PIPEDA breach steps below may not apply.
- Rate severity with the [matrix](../severity-matrix.md).
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI):**
  - Could it be reportable to OSFI under the technology and cyber incident reporting advisory (for example, customer data affected, or a cyber attack)? Engage Technology Risk and Compliance now: that clock is 24 hours, or sooner if possible, from when we first detected the incident or were first told about it (DGOS default; OSFI's English text gives no start, and its French text counts from the incident), and it may expire before the harm assessment ends.
  - Was a third party involved? Invoke the contract's notification terms and inform Third-Party Risk Management.
  - Is a crime suspected? Engage Legal and Corporate Security about informing police.

## 2. Contain (same day)
- Stop the cause: revoke access, recall or delete misdirected information where possible and get written confirmation from the recipient, isolate affected systems, change credentials.
- Preserve evidence (logs, emails, copies) for the investigation.
- Record each containment step with time and who did it.

## 3. Assess real risk of significant harm (target: decision within 72 hours of confirming; DGOS default; calibrate)
Follow [PRC-PRV-01](../../03-implement/PRC-PRV-01-rrosh-assessment.md), which scores sensitivity and probability of misuse and records the decision in the register. Record the assessment and who decided. Consider:

| Factor | Questions |
|---|---|
| Sensitivity | What information? Financial account or card data, government identifiers, credit, health, date of birth combined with identity data, and credentials are usually highly sensitive. Consider the context and the combination of fields, not each field alone |
| Probability of misuse | Was it stolen or merely misdirected? Is there evidence of misuse? Who has it (a trusted party who confirmed deletion, or unknown)? Was it encrypted with keys kept safe? How long was it exposed? |
| Significant harm | Could it lead to financial loss, identity theft, damage to credit, humiliation, damage to reputation or relationships, loss of employment, business or professional opportunities, bodily harm, damage to or loss of property, or other significant harm? |

Decision: **real risk of significant harm, yes or no**, with reasons. If no, the register records the brief reason. If the facts are incomplete, decide on what is known, and reassess as facts arrive. The law sets no fixed number of hours: "as soon as feasible after determining that the breach occurred" is the test, so do not wait for a complete investigation.

## 4. Report and notify (if yes; as soon as feasible after determining that the breach occurred)
Do not notify individuals where another law prohibits it. Ask Legal.

| Who | What | Owner |
|---|---|---|
| Privacy Commissioner of Canada | Breach report in writing, sent by a secure means (the Office of the Privacy Commissioner's form does this): circumstances and cause, date or period, information involved, number of individuals (or estimate), steps taken to reduce harm, notification plan, contact person. Add new facts in later updates | Privacy Office |
| Affected individuals | Direct notice (in person, phone, mail, email) describing what happened, when it happened (day, period or best estimate), the information involved, what we did, what they can do to reduce harm, and who to contact. Indirect notice (for example a public notice) only where direct notice would be likely to cause further harm to the individual or undue hardship for [Institution], or contact details are missing | Privacy Office, with the data owner and Communications |
| Other organisations or government institutions that we believe may be able to reduce the risk of harm or mitigate it | For example, card networks or payment processors for card data, credit bureaus, police | Privacy Office |
| OSFI | If the notification check found it reportable: initial report within 24 hours, or sooner if possible, then updates. Recipients, form and clock: STD-GOV-03 §5 | Technology Risk, with Compliance |

## 5. Resolve and record
- Fix the root cause; confirm the fix works.
- Complete the register entry: date or estimated date, circumstances, information involved, number affected, harm decision and reasons, whether and when the Commissioner, individuals and others were notified.
- Keep the register entry for at least 24 months after the day the breach was determined to have happened, or longer if the retention schedule requires it. Provide the register to the Commissioner on request.

## 6. Learn
- Post-incident review within 30 days of closure for S1 and S2 (STD-GOV-03 §3 and §7; DGOS default), including whether a control in `catalogue/controls.yaml` failed or is missing.
- Trigger a data risk reassessment for the confidentiality and privacy category in the affected domain (STD-GOV-02 §6).

## Closure criteria
Containment confirmed; harm decision recorded with reasons; all required notices sent and recorded; register entry complete; root cause fixed or accepted under POL-02; post-incident review done for S1 and S2.
