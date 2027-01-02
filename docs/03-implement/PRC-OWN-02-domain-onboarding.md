# PRC-OWN-02 Domain Onboarding Procedure

| Field | Value |
|---|---|
| Parent | STD-OWN-01; POL-01 |
| Owner | Head of Data Governance |
| Status | Draft v0.2 (revised 2027-01-02) |
| Used by | CTL-OWN-003 (MET-OWN-04) |
| Supports | REQ-OSFI-E21-4.7-02, REQ-OSFI-E21-4.7-04, REQ-DMBOK-DG-01 |
| Templates | [Domain onboarding checklist (CSV)](../../templates/domain-onboarding-checklist.csv), [domain register](../../templates/domain-register.csv), [CDE inventory](../../templates/cde-inventory.csv) |

This is the playbook for taking one data domain from "named in the register" to "governed in business as usual". It strings together standards that already exist, in the order that works in practice, so each domain is onboarded the same way. Use it for the pilot domains in the [phased plan](README.md#phased-plan-indicative) and for every critical domain after that.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Plan the wave
- The DGO proposes which critical domains to onboard and when, starting with those that feed regulatory reporting, material models or critical operations. The Data Owner Council approves the plan; it is the baseline for MET-OWN-04.
- Baseline: one or two domains at a time, about 12 weeks each. Enhanced: a standing onboarding team running several domains in parallel, with domain data councils where STD-GOV-01 requires them.

## 2. Steps
Each step has an exit check. Record the date and evidence for each one in the [onboarding checklist](../../templates/domain-onboarding-checklist.csv).

| # | Step | Who | Standard | Exit check | Typical week |
|---|---|---|---|---|---|
| 1 | **Kick-off.** Agree scope (systems, processes, reports, models fed), the onboarding team and dates | DGO, proposed owner | STD-OWN-01 | Scope note agreed | 1 |
| 2 | **Owner acceptance and stewards.** Appoint the owner under PRC-OWN-01; owner names stewards; stewards start training | Owner, DGO | STD-OWN-01, STD-GOV-04 | Signed acceptance; stewards in the register | 1–2 |
| 3 | **Identify CDEs.** Apply the CDE criteria; record each in the CDE inventory | Stewards | STD-MDL-01 | CDE list approved by the owner | 2–4 |
| 4 | **Define.** Business definitions, valid values and owner approval in the catalogue | Stewards | STD-MDL-03 | Definitions approved | 3–6 |
| 5 | **Classify.** Set the classification and handling for each CDE and data store | Owner, stewards | STD-CLS-01 | Classification recorded; access matches | 3–6 |
| 6 | **Trace.** Lineage to the minimum standard for CDEs that feed critical reports or models; map to critical operations | Stewards, custodians | STD-MDL-02, STD-MDL-03, PRC-OPS-01 | Lineage reviewed by the owner | 4–8 |
| 7 | **Quality rules and thresholds.** Build DQ rules for each CDE's required dimensions; agree thresholds; consider an ODCS data contract | Stewards, custodians | STD-DQ-01 | Rules run on schedule; thresholds approved | 5–9 |
| 8 | **Personal information, retention, sharing.** Update the personal information inventory, the retention schedule mapping and the third-party data register for the domain | Stewards, Privacy Office | STD-PRV-01, STD-RET-01, STD-SHR-01 | Registers updated | 6–10 |
| 9 | **Assess data risk.** Run the domain data risk assessment and record it in the operational risk system | Owner, Operational Risk | STD-GOV-02 | Assessment recorded with second-line challenge | 8–10 |
| 10 | **Dashboard.** Put the domain's DQ results and metrics on the steward and Council dashboards | DGO | STD-DQ-01 | Dashboard live | 9–11 |
| 11 | **Handover to BAU.** Open issues logged (PRC-GOV-02); exceptions approved (PRC-GOV-03); controls added to the self-assessment; owner and DGO sign the handover | Owner, DGO | STD-GOV-01 | Signed handover note | 11–12 |

## 3. Proportionality
- Non-critical domains: steps 1, 2, 3 (to confirm there are no CDEs), 5 and 11 only.
- A domain with no critical reports or models may record step 6 as "not applicable" with the owner's sign-off.
- Steps can overlap; only step 11 must come last.

## 4. Behind plan
A domain more than 4 weeks behind its planned handover goes on the Council agenda with the reason and a new date (CTL-OWN-003). An owner who will not engage is an ownership gap (INC-OWN-01).

## 5. After onboarding
The domain now follows the [governance calendar](../generated/governance-calendar.md): DQ rules run daily. Data issues are triaged weekly, and the controls on them run monthly. The ownership control is quarterly, CDE and steward attestation is semi-annual, and risk assessment and owner confirmation are annual. Each metric is reported at the cadence set in `catalogue/metrics.yaml`. Six months after handover, the DGO runs a short check of the domain's controls in the [control self-assessment](../generated/control-self-assessment.md) and adds lessons to this procedure.
