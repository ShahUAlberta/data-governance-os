# STD-GOV-03 Data Incident Management and Escalation Standard

| Field | Value |
|---|---|
| Parent policy | POL-01 §5.5 and §5.10 |
| Approver | Data Owner Council, with Operational Risk, the Privacy Office and Information Security consulted |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual, after any S1 incident, or when an external reporting rule changes |
| Controls | CTL-GOV-007, CTL-PRV-001 |
| Supports | REQ-OSFI-E21-4.7-06, REQ-OSFI-TCSIR-01, REQ-OSFI-E21-1.2-01 |

This standard sets how data incidents are recognised, logged, rated, escalated, notified outside the institution, resolved and learned from. It sits alongside the enterprise operational risk event, technology incident and cyber incident processes. A data incident that is also a technology or cyber incident is run as **one** incident with one lead; this standard adds the data steps, and the stricter timeline applies.

## 1. Definitions
- **Data incident:** an event, actual or suspected, in which data is inaccurate, incomplete, late, unavailable, lost, corrupted, disclosed, accessed, used or disposed of in a way that breaches a policy, standard, control threshold or legal duty. Incident types are in [catalogue/incidents.yaml](../../../catalogue/incidents.yaml).
- **Privacy breach:** loss of, or unauthorised access to or disclosure of, personal information under [Institution]'s control, because safeguards failed or were not in place (PIPEDA calls this a breach of security safeguards). Run under the privacy breach playbook [PB-PRV-01](../../06-respond/playbooks/PB-PRV-01-privacy-breach.md) (CTL-GOV-007 and CTL-PRV-001).
- **Reportable incident:** an incident that meets an external notification rule in §5.
- **Confirmed:** the point at which the incident lead, or anyone in §3's notify list, has reasonable grounds to believe the incident is real. External clocks do not all start here. OSFI's English text does not say when its 24 hours start. Its French text counts from the incident. DGOS default: report as soon as possible, and no later than 24 hours after the institution first detects the incident or is first told about it. Do not wait for confirmation. The PIPEDA clock starts when the breach is determined to have occurred. Neither waits for final severity.

## 2. Severity
The [severity matrix](../../06-respond/severity-matrix.md) forms part of this standard. Rate on every dimension and take the highest. Re-rate whenever new facts arrive; record each rating with time and who decided.

## 3. Timelines
These times are DGOS defaults to calibrate. The external clocks in §5 are not.

| Step | S1 Critical | S2 High | S3 Medium | S4 Low |
|---|---|---|---|---|
| Log in the incident record (§6) after confirmation | 1 hour | 4 hours | 1 business day | 5 business days |
| Notify (roles as in the severity matrix) | 2 hours | 1 business day | 2 business days | At closure |
| Notification check (§5) completed | 4 hours | 4 hours | 4 hours | 4 hours |
| Containment target | 24 hours | 3 business days | 10 business days | 30 days |
| Logged in the operational risk event system | 2 business days | 5 business days | If loss or near miss above the event threshold | Not required |
| Post-incident review (§7) | Within 30 days of closure, presented to the ERC | Within 30 days of closure, presented to the Data Owner Council | Lessons noted at closure | Not required |

## 4. Escalation
1. The incident lead is the data owner for S1 and S2, and the steward for S3 and S4 (severity matrix). If the incident is also a cyber incident, Information Security leads it and the data owner runs the data part.
2. S1 and S2 incidents that need an owner decision trigger an ad hoc council meeting within 5 business days (DGOS default; calibrate; STD-GOV-01 §6).
3. An S1 incident, or any reportable incident, is reported to the ERC and to the BRC, each at its next meeting (DGOS default; calibrate).
4. If containment misses its target, escalate one level (steward → data owner → CDO → ERC).
5. Every S1 and S2 incident, and every privacy breach, triggers a data risk reassessment of the affected categories (STD-GOV-02 §6).

## 5. External notification register
Run the notification check for every incident, suspected ones too, as soon as it is detected. Complete it within the time in §3. If it could be reportable to OSFI, do not wait for confirmation. Record each answer with the decider and time, and keep it with the incident record. If the check is done before the incident is logged, note the answers and copy them into the record. Compliance (and the Privacy Office for personal information) decides whether to notify. The role named in the table sends the notice. The incident lead gets the facts to them in time.

| Rule | Applies when (summary) | Who notifies | Clock |
|---|---|---|---|
| OSFI Technology and Cyber Security Incident Reporting Advisory | A technology or cyber incident that meets the advisory's definition and criteria, including one that could have an impact. The criteria include impact to customer data, a data centre or business outage, disaster recovery invoked, a report to the Privacy Commissioner or police, or a high or critical rating by the institution. Any one can make an incident reportable. When unsure, consult the Lead Supervisor or report as a precaution | Technology Risk, with Compliance, in writing to OSFI's Technology Risk Division and the Lead Supervisor, using OSFI's incident form | Initial report within 24 hours, or sooner if possible, counted as in §1. Do not wait for all the facts: mark what is missing as "information not yet available" and give best estimates; regular updates until contained or resolved; report on the post-incident review and lessons learned after closure |
| PIPEDA breach of security safeguards | A breach involving personal information that creates a real risk of significant harm | Privacy Office, to the Privacy Commissioner, affected individuals and any organisation that can reduce the harm | As soon as feasible after determining the breach occurred; all breaches recorded and kept for 24 months after that day (PB-PRV-01) |
| Regulatory report error | A filed or about-to-be-filed regulatory return contains wrong data. OSFI expects returns to be error free | Regulatory Reporting, with Compliance | Per the return's instructions and the regulator's expectations (PB-DQ-02) |
| OSFI Guideline B-10, Overview | A substantive issue at a third party affects [Institution]'s critical operations | Third-Party Risk Management, with Compliance, to OSFI | Promptly |
| OSFI Integrity and Security Guideline s.4.6 | A report goes to the RCMP, CSIS or another authority about undue influence, foreign interference or malicious activity | Compliance, with Corporate Security, to OSFI | At once |
| Third-party contract | The contract asks [Institution] to tell the third party of an incident | Third-Party Risk Management | Contract notice period (contract term, not an OSFI duty) |
| FCAC reporting guide for banks (including federal credit unions) and authorized foreign banks | A breach of a consumer protection rule, code of conduct or public commitment that FCAC oversees, that would normally go to the compliance division, and that affects more than 250 consumers, takes more than 120 calendar days to fix and remediate, or ran for more than 1 year before it was detected | Compliance, to FCAC, using FCAC's template | Within 60 days of the issue being reported to the compliance division |
| Other regimes, as they apply | For example FINTRAC, provincial privacy law (jurisdiction packs), Consumer-Driven Banking Act (once in force: the Bank of Canada, immediately after the breach is determined) | Compliance | Per the regime |

## 6. Minimum incident record
Use the [incident report template](../../../templates/data-incident-report.md). At least: incident ID; type (`INC-*`); whether actual, potential or a near miss; operational risk category; date and time occurred (if known), detected and confirmed; who reported; domains, CDEs and critical operations affected; severity and each re-rating; incident lead; notification check answers and any notices sent, with times; containment actions and time contained; root cause category; records, customers and value affected; resolution and verification; links to the operational risk event and any technology or cyber incident record.

## 7. Post-incident review
The review covers timeline, what worked and did not, root cause, whether controls in `catalogue/controls.yaml` failed or were missing, whether thresholds or the severity matrix need to change, and actions with owners and dates. Actions are tracked in the improvement backlog (Stage 07) and overdue ones count in MET-GOV-04.

## 8. Baseline and enhanced

| Topic | Baseline | Enhanced |
|---|---|---|
| Incident record | Shared log or ticket queue with §6 fields | Incident tool linked to the operational risk event system and technology incident tool |
| Notification check | Checklist in the playbook | Automated prompt when an incident is logged, with Compliance acknowledgement tracked |
| Exercises | Walk through one data incident scenario a year (DGOS default; calibrate) with the incident leads | Annual exercise (DGOS default; calibrate) including an OSFI 24-hour report and a privacy breach notification, joined with cyber exercises |
| Reporting | S1, S2 and reportable incidents in the quarterly ERC data risk report (DGOS default; calibrate) | Plus trend analysis by type and root cause |

## 9. Testing and metrics
- CTL-GOV-007 samples incidents for logging, rating, escalation, notification timeliness and post-incident review (MET-GOV-08, MET-GOV-09).
