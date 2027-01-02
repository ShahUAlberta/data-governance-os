# PB-CLS-01 Unauthorised access to or exfiltration of sensitive data

**Incident type:** INC-CLS-01 · **Default severity:** S2 (S1 if Restricted data or many customers' personal information has left the institution's control to an unknown party, or the access is linked to fraud, coercion or foreign interference) · **Controls:** CTL-CLS-005, CTL-CLS-004, CTL-CLS-002, CTL-GOV-007

Information Security runs the security investigation under the cyber incident process that OSFI Guideline B-13 expects (§3.4). Who runs it is a DGOS choice. Information Security is the incident lead (STD-GOV-03 §4). This playbook covers what the data owner and the DGO must do alongside it.

## 1. Detect and triage (hour 0–4)
- Sources: data loss prevention or access monitoring alerts, privileged access review, unusual downloads or emails, AI agent logs, a tip from staff or a third party, data found outside the institution.
- Establish: which data (classification, CDEs, customers affected), who or what accessed it (employee, contractor, compromised account, AI agent, external actor), whether it left the institution's control, and whether access is continuing.
- Rate severity with the [matrix](../severity-matrix.md). Notify the CISO, the data owner, the DGO and, if personal information may be involved, the Privacy Office. Involve Legal, HR and Corporate Security for insider cases.
- **Notification check (within 4 hours of confirming the incident, and at once if it could be reportable to OSFI).** Record in the [incident report](../../../templates/data-incident-report.md): Is it reportable to OSFI under the technology and cyber incident reporting advisory (24 hours)? Is personal information involved (run [PB-PRV-01](PB-PRV-01-privacy-breach.md) for real risk of significant harm)? Is law enforcement to be told (Legal decides)? Has a report gone, or will one go, to the RCMP, CSIS or another authority about undue influence, foreign interference or malicious activity? If yes, tell OSFI at once (Integrity and Security Guideline s.4.6). Corporate Security and Compliance decide together.

## 2. Contain
- Revoke or suspend the access: accounts, tokens, keys, AI agent credentials, third-party connections. Preserve logs first.
- Block further transfer (email, cloud sharing, removable media, network egress) as Information Security directs.
- Where data was sent to a known recipient, ask for return or deletion with written confirmation (Legal drafts).

## 3. Diagnose
Root cause categories: excessive or stale access (access review missed it) · privileged misuse · compromised credentials · AI agent beyond scope · missing data loss prevention control · misclassified data (see [PB-CLS-02](PB-CLS-02-misclassification.md)) · third-party access · deliberate insider action.

## 4. Resolve
- Fix the access model: recertify access to the affected data stores (CTL-CLS-005), tighten agent scopes (CTL-CLS-002), apply missing protection rules (CTL-CLS-004).
- The data owner decides, with the Privacy Office and the business, what customers or counterparties need to be told and what remediation (for example credit monitoring, account changes) is offered.
- Insider cases follow HR and Legal processes; the DGO records only what the data governance file needs.

## 5. Close and learn
Post-incident review within 30 days of closure for S1 and S2 (STD-GOV-03 §3 and §7; DGOS default). Feed lessons into classification, access recertification and screening (Integrity and Security principles 6 and 8; recertification is a DGOS control). Log actions in the issue log (PRC-GOV-02).

## Closure criteria
Access removed and exposure stopped; notifications made or ruled out with reasons; affected people and data identified; access and protection gaps fixed or under approved exception; lessons recorded.
