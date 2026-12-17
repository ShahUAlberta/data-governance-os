# STD-PRV-01 Personal Information Handling Standard

| Field | Value |
|---|---|
| Parent policy | POL-05 |
| Approver | Data Owner Council (endorsed), with the Chief Privacy Officer approving |
| Status | Draft v0.1 (2026-12-17) |
| Review cycle | Annual, or when privacy law or OPC guidance changes materially |
| Controls | CTL-PRV-002, CTL-PRV-003, CTL-PRV-004, CTL-PRV-005, CTL-PRV-006 |
| Supports | REQ-PIPEDA-4.1-01, -4.1.3-01, -4.2-01, -4.3-01, -4.4-01, -4.5-01, -4.6-01, -4.7-01, -4.8-01, -4.9-01, -4.10-01 |

## 1. Sensitivity
Personal information is treated as **sensitive** if it is financial (account numbers, balances, transactions, credit information), a government identifier, health, biometric, about a minor, or about precise location; or if the context makes it sensitive. Sensitive personal information is at least Confidential under STD-CLS-01 (Restricted for government identifiers, credentials and biometric data). Sensitivity drives the consent form (§3), the PIA trigger (§4) and safeguards.

## 2. Personal information inventory and openness
2.1 The Privacy Office keeps a [personal information inventory](../../../templates/personal-information-inventory.csv) of processing activities. Each entry has: activity, data owner, categories of individuals and information, sensitivity, purposes, the appropriateness check (would a reasonable person consider the purpose appropriate, PIPEDA s.5(3)), consent form or other legal basis, systems and CDEs, service providers, cross-border flows, retention rule, automated decisions, and last review date.
2.2 Entries are created before collection starts and reviewed at least annually and on any change.
2.3 The public privacy policy and point-of-collection notices describe the purposes, categories, disclosures to third parties, cross-border processing, retention approach, and how to access information, withdraw consent or complain. They are updated before a new purpose starts.

## 3. Consent
3.1 Express consent is required for sensitive information, for uses or disclosures individuals would not reasonably expect, and where there is meaningful risk of significant harm. Implied consent is allowed only for non-sensitive information used as individuals would reasonably expect.
3.2 Consent requests say, in plain language, what is collected, for what purposes, to whom it is disclosed, and the risks of harm, so the individual understands (PIPEDA s.6.1).
3.3 A consent record keeps the individual, purpose, form, date, channel and notice version.
3.4 Withdrawals are applied in all systems within 10 business days (5 for marketing), and the individual is told the consequences.

## 4. Collection, use, retention and privacy impact assessment
4.1 A **privacy impact assessment** ([template](../../../templates/privacy-impact-assessment.md)) is completed and signed off by the Privacy Office before go-live when a change: collects a new category of personal information or for a new purpose; uses existing information for a new purpose; involves sensitive information at scale; introduces a new technology (including AI, biometrics or tracking); creates or changes an automated decision about individuals; moves personal information outside Canada or to a new service provider; or combines data sets about individuals.
4.2 The PIA shows that each data element is necessary for the purpose (collection limited to need), that uses and disclosures stay within the identified purposes, the retention rule and disposal method, safeguards matched to sensitivity, and risks with treatments.
4.3 Personal information is disposed of (destroyed, erased or anonymised) when its retention rule ends, under POL-06 and the STD-RET-01 retention schedule.

## 5. Access, correction and complaints
5.1 Access requests are logged on receipt and answered within 30 days. An extension (up to 30 more days, as PIPEDA allows) needs a written notice to the individual before the first 30 days end.
5.2 Where information is shown to be inaccurate or incomplete it is corrected, or the disagreement is annotated, and the correction is sent to third parties that received it where appropriate.
5.3 Privacy complaints are acknowledged within 5 business days and closed within 30 days, or the complainant is told why it is taking longer. Justified complaints lead to a practice change, logged in the improvement backlog.

## 6. Service providers
Before a provider receives personal information, Third-Party Risk Management and the Privacy Office assess: the information and its sensitivity; data flows and storage locations, including outside Canada; every purpose the provider will use it for, including training its own models; subcontractors; safeguards; breach notification to [Institution]; and retention, return and destruction at exit. The contract limits use to [Institution]'s purposes and secures each of those terms. Reassess annually for providers handling sensitive information. Tier, register, contract and exit steps follow STD-SHR-01. (The OPC issued consultation guidance on assessing service providers in September 2026; STD-SHR-01 §3 reflects it; revisit when final.)

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Inventory | Activity level | Linked to CDEs and discovery scans |
| Consent | Records for consent-based purposes | Central consent service with real-time withdrawal |
| PIA | Triggers in §4.1 | Plus periodic PIAs of high-risk processing |
| Automated decisions | Flag in the inventory | Separate inventory with explanation approach and human review path |
