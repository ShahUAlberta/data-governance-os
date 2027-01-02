# STD-PRV-01 Personal Information Handling Standard

| Field | Value |
|---|---|
| Parent policy | POL-05 |
| Approver | Data Owner Council, after the Chief Privacy Officer agrees |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual, or when privacy law or OPC guidance changes materially |
| Controls | CTL-PRV-002, CTL-PRV-003, CTL-PRV-004, CTL-PRV-005, CTL-PRV-006 |
| Supports | REQ-PIPEDA-4.1-01, -4.1.3-01, -4.2-01, -4.3-01, -4.4-01, -4.5-01, -4.6-01, -4.7-01, -4.8-01, -4.9-01, -4.10-01 |

## 1. Sensitivity
Personal information is treated as **sensitive** if it is financial (account numbers, balances, transactions, credit information), a government identifier, health, biometric, genetic or neural data, about ethnic or racial origin, political opinions, religious or philosophical beliefs, sex life or sexual orientation, about a minor, or about precise location; or if the context makes it sensitive. Sensitive personal information is at least Confidential under STD-CLS-01 (Restricted for government identifiers, credentials and biometric data). Sensitivity drives the consent form (§3), the PIA trigger (§4) and safeguards.

## 2. Personal information inventory and openness
2.1 The Privacy Office keeps a [personal information inventory](../../../templates/personal-information-inventory.csv) of processing activities. Each entry has: activity, data owner, categories of individuals and information, sensitivity, purposes, the appropriateness check (would a reasonable person consider the purpose appropriate, PIPEDA s.5(3)), consent form or the PIPEDA exception relied on, systems and CDEs, service providers, cross-border flows, retention rule, automated decisions, and last review date.
2.2 Entries are created before collection starts and reviewed at least annually (DGOS default; calibrate) and on any change. At the yearly review, the data owner confirms that the data collected, its uses and its disclosures still match the entry.
2.3 The public privacy policy and point-of-collection notices describe the purposes, categories, disclosures to third parties and related organisations, cross-border processing, retention approach, the name or title and address of the person accountable for privacy, and how to access information, withdraw consent (and what that means) or complain. They are updated, and fresh consent is obtained where PIPEDA requires it, before a new purpose starts.

## 3. Consent
3.1 Unless PIPEDA allows it without consent (s.7 to s.7.4), express consent is generally required for sensitive information, for uses or disclosures individuals would not reasonably expect, and where a meaningful residual risk of significant harm remains. Implied consent is generally suitable only for less sensitive information, used as individuals would reasonably expect, with no meaningful residual risk of significant harm.
3.2 Consent requests say, in plain language, what is collected, for what purposes, to whom it is disclosed, and the risks of harm and other consequences, so the individual understands (PIPEDA s.6.1; Office of the Privacy Commissioner guidelines for obtaining meaningful consent).
3.3 A consent record keeps the individual, purpose, form, date, channel and notice version.
3.4 Withdrawals are applied in all systems within 10 business days, and 5 for marketing (DGOS defaults; calibrate. For requests to unsubscribe from commercial electronic messages, Canada's anti-spam law s.11(3) allows no more than 10 business days. That limit does not cover other withdrawals of consent), and the individual is told the consequences.

## 4. Collection, use, retention and privacy impact assessment
4.1 A **privacy impact assessment** ([template](../../../templates/privacy-impact-assessment.md)) is completed and signed off by the Privacy Office before go-live when a change: collects a new category of personal information or for a new purpose; uses existing information for a new purpose; discloses personal information to a new recipient; involves sensitive information at scale; introduces a new technology (including AI, biometrics or tracking); creates or changes an automated decision about individuals; moves personal information outside Canada or to a new service provider; or combines data sets about individuals. These triggers are DGOS rules based on guidance from the Office of the Privacy Commissioner.
4.2 The PIA shows that each data element is necessary for the purpose (collection limited to need) and that it is collected by fair and lawful means, that uses and disclosures stay within the identified purposes, the retention rule and disposal method, safeguards matched to sensitivity, and risks with treatments.
4.3 Personal information is disposed of (destroyed, erased or anonymised) when its retention rule ends, under POL-06 and the STD-RET-01 retention schedule, unless it is under a legal hold or an open access or correction request (PIPEDA s.8(8)).

## 5. Access, correction and complaints
5.1 Access requests are logged on receipt and answered within 30 days of receiving them (PIPEDA s.8(3)), unless extended. An extension of up to 30 more days is allowed only for the reasons in PIPEDA s.8(4) (longer where needed to convert the information to an alternative format). Within 30 days of the date of the request, send the individual a written notice with the new time limit, the reasons and their right to complain to the Privacy Commissioner.
5.2 A written request for a correction is logged on receipt and answered within 30 days of receiving it, with the same rules for more time as in 5.1 (PIPEDA s.8(1), (3) and (4); a request under clause 4.9 includes a correction). Where information is shown to be inaccurate or incomplete it is corrected. Where a challenge is not resolved, its substance is recorded. The correction, or the fact that the challenge is unresolved, is sent to third parties that have access to the information, where appropriate.
5.3 Privacy complaints are acknowledged within 5 business days (DGOS default; calibrate) and closed within 30 days (DGOS default; calibrate), or the complainant is told why it is taking longer. Banks: if the complaint is also about a product or service, or how it was offered, sold or provided, treat it as a Bank Act complaint too. Deal with it within 56 days of receiving it (Financial Consumer Protection Framework Regulations s.14) and keep the complaint record for at least 7 years (Bank Act s.627.44). Justified complaints lead to appropriate measures for the individual and, where needed, a change to policies or practices, logged in the improvement backlog.
5.4 Access is refused or limited only for a reason in PIPEDA s.9. The individual is told in writing, with the reasons and the recourse they have (s.8(7)). When someone asks about information given to a government institution, Legal checks first whether that institution must be told and given time to object (s.9(2.1) to (2.4)).

## 6. Service providers
Before a provider receives personal information, Third-Party Risk Management and the Privacy Office assess: the information and its sensitivity; data flows and storage locations, including outside Canada; every purpose the provider will use it for, including training its own models; subcontractors; safeguards; consent for any use of its own; how access and correction requests are handled; the source of its training data; breach notification to [Institution]; monitoring after go-live; and retention, return and destruction at exit. The contract limits use to [Institution]'s purposes and secures each of those terms. Reassess annually for providers handling sensitive information (DGOS default; calibrate). Tier, register, contract and exit steps follow STD-SHR-01. (The Office of the Privacy Commissioner published guidance on assessing service providers for comment in September 2026; comments closed 2026-12-04. STD-SHR-01 §3 and this section reflect its main steps; revisit when final.)

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Inventory | Activity level | Linked to CDEs and discovery scans |
| Consent | Records for consent-based purposes | Central consent service with real-time withdrawal |
| PIA | Triggers in §4.1 | Plus periodic PIAs of high-risk processing |
| Automated decisions | Flag in the inventory | Separate inventory with explanation approach and human review path |
