# PRC-OWN-01 Data Owner Appointment, Acceptance and Vacancy Procedure

| Field | Value |
|---|---|
| Parent | STD-OWN-01 §1 and §4; POL-01 §5.2 |
| Owner | Head of Data Governance |
| Status | Draft v0.2 (revised 2027-01-02) |
| Used by | CTL-OWN-001 (MET-OWN-01, MET-OWN-03) |
| Supports | REQ-OSFI-E21-4.7-02, REQ-OSFI-E21-1.2-01, REQ-NISTCSF2-GVRR-01, REQ-OSFI-CG-II-02 |
| Templates | [Data owner acceptance](../../templates/data-owner-acceptance.md), [domain register](../../templates/domain-register.csv), [accountability map](../../templates/accountability-map.csv) |

This procedure says how a data owner is chosen, how they accept the role, and what happens when an owner leaves or changes role, so that no critical data domain is ever without someone who answers for it. Role definitions and minimum requirements are in [STD-OWN-01](../02-define/standards/STD-OWN-01-ownership-stewardship.md); the ownership gap incident is [PB-OWN-01](../06-respond/playbooks/PB-OWN-01-ownership-gap.md).

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Triggers
- A new critical data domain is added to the domain register (for example from domain onboarding, PRC-OWN-02, or a new product or system).
- An owner leaves, changes role, goes on extended leave (more than 60 days) or no longer meets the seniority requirement.
- A reorganisation moves the process that creates the domain's data.
- Two executives dispute ownership, or no one will accept it.

## 2. Appointment
1. **Identify the candidate (DGO).** Apply the decision test in STD-OWN-01 §4: the executive accountable for the process that creates the data, or for the system of record process if several create it. Check seniority against STD-OWN-01 §1.
2. **Brief (DGO, within 10 business days of the trigger).** Walk the candidate through the domain: its CDEs, open issues and exceptions, data risk assessment, critical operations it supports, metrics and their RAG, and the time the role takes. Give them the acceptance form and the owner briefing (STD-GOV-04).
3. **Accept (candidate).** The candidate signs the [acceptance](../../templates/data-owner-acceptance.md) and names at least one steward. A refusal goes back to the DGO with reasons.
4. **Resolve disputes (Data Owner Council).** If the candidate refuses, or two executives dispute, the DGO takes it to the next Council meeting (or by written procedure if the domain feeds regulatory reporting). The Council decides and records it in the [decision log](../../templates/council-decision-log.csv). If the Council cannot agree, the CDO escalates to the Executive Risk Committee.
5. **Record (DGO, within 5 business days of acceptance).** Update the domain register and, in the enhanced tier, the accountability map; file the signed acceptance; tell HR so the role description and (enhanced) objectives include the data accountabilities.

## 3. Vacancy
1. **Detect.** The DGO reconciles the domain register to the HR directory monthly (MET-OWN-01). In the enhanced tier, an HR feed alerts the DGO automatically when an owner's status changes.
2. **Name an interim owner** within the STD-OWN-01 time (10 business days baseline, 5 enhanced; MET-OWN-03). The default interim owner is the departing owner's manager. The interim owner signs a short acceptance with an end date.
3. **Appoint a permanent owner** through §2. Target 45 days, and no later than 90 days. A vacancy on a critical domain is an ownership gap incident (INC-OWN-01) from the day it is found: run [PB-OWN-01](../06-respond/playbooks/PB-OWN-01-ownership-gap.md). It starts at S3 and moves to S2 after 30 days, or if the domain feeds regulatory reporting.
4. **Hand over.** The outgoing owner (or the DGO, if they have left) gives the new owner the open issues, exceptions, risk acceptances and decisions pending. Risk acceptances made by the previous owner stay valid until their expiry but must be confirmed by the new owner within 90 days.

## 4. Annual confirmation
Each year, before the Council's annual review of the domain register (CTL-OWN-001), the DGO asks every owner to confirm the domain's scope, stewards and CDE list. Enhanced tier: owners re-attest their acceptance.

## 5. Records
Domain register (current owner, interim flag, acceptance date), signed acceptances, Council decision log entries for disputes, and the HR reconciliation. Keep them for the life of the domain plus the retention period in the [retention schedule](../../templates/retention-schedule.csv).
