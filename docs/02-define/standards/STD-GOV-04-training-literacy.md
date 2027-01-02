# STD-GOV-04 Data Training and Literacy Standard

| Field | Value |
|---|---|
| Parent policy | POL-01 §5.11 |
| Approver | Data Owner Council, with Human Resources (learning) consulted |
| Status | Draft v0.4 (revised 2027-01-02) |
| Review cycle | Annual, and after any post-incident review that finds a training gap |
| Controls | CTL-GOV-008; CTL-OWN-002 (stewards); CTL-GOV-011 (culture and literacy measures) |
| Supports | REQ-OSFI-E21-4.7-07, REQ-OSFI-E21-4.7-02, REQ-NISTCSF2-GVRR-01, REQ-OSFI-E23-B.1-01, REQ-OSFI-IS-2-01 |

This standard sets who must be trained on data governance and data risk, what they learn, and by when. It gives OSFI Guideline E-21 §4.7's expectation of training for people who manage or oversee data a concrete shape. Steward training timing is set in STD-OWN-01 and repeated here so there is one view.

## 1. Curriculum by role

All times and pass marks in this standard are DGOS defaults to calibrate to the institution's size and risk. We found no set deadline or refresh period in the OSFI, FINTRAC and PIPEDA texts we checked on 2026-12-31.

| Role | Module (minimum content) | Format | Complete within | Refresh: baseline | Refresh: enhanced |
|---|---|---|---|---|---|
| Board Risk Committee and executives | Data risk briefing: data risk appetite and KRIs, accountabilities under POL-01 and POL-02, OSFI expectations (E-21 §4.7, Corporate Governance), recent incidents and findings | Briefing (30 to 60 minutes) | 6 months of joining the committee or role | Every 2 years | Annually |
| Data owners | Owner accountabilities, risk acceptance and escalation, approving thresholds, data risk assessment (STD-GOV-02), incident duties (STD-GOV-03) | Briefing plus owner handbook | 90 days of appointment | Every 2 years | Annually |
| Data stewards | STD-OWN-01 role, CDE metadata (STD-MDL-01), DQ rules and issue management (STD-DQ-01), incident triage and the notification check | Course with assessment (pass mark 80%) | 90 days of appointment (STD-OWN-01) | Every 2 years | Annually |
| Data custodians | Controls they operate: access, backup and restore (PRC-OPS-01), DQ rule execution, change controls for CDEs (STD-ARC-01), incident escalation | Course with assessment | 90 days of appointment | Every 2 years | Annually |
| Staff in Data Governance Office, Operational Risk (data), Privacy Office | Full framework, the catalogue and `dgos.py`, testing controls, challenge | Course plus on-the-job | 90 days of joining | Annually | Annually |
| Model owners, developers and validators; AI use owners | Model and AI data: POL-09, the model data card and bias analysis (STD-AIM-01), lineage minimum (STD-MDL-02), AI tool data rules and agent access (STD-AIM-02), PB-AIM-01 | Course with assessment | 90 days of taking the role | Every 2 years | Annually |
| All employees and contractors with system access | Data literacy basics: classification and handling, personal information, which AI tools are approved and what data may go into them, how to report a suspected data incident or privacy breach | Part of mandatory annual compliance training | 30 days of joining | Annually | Annually |

## 2. Requirements
1. Human Resources or the learning system keeps completion records for every role in §1, linked to the role register or [accountability map](../../../templates/accountability-map.csv).
2. Role holders who miss a deadline by more than 30 days are reported to their executive and the Data Owner Council; owners or stewards who miss it by more than 90 days are treated as an ownership gap (INC-OWN-01).
3. Content is reviewed annually by the DGO and updated within 90 days of a material change to a policy, standard or regulation, or a post-incident review that found a training cause.

## 4. Culture and literacy measures
Training completion shows people attended, not that they understand or act. Three measures show whether the culture is moving (CTL-GOV-011):
1. **Literacy assessment (MET-GOV-15).** Staff in data roles take a short assessment (scenario questions on classification, quality, incidents, AI tool use and their role) every 2 years (baseline) or annually (enhanced); pass mark 80%. Results by role and business line guide training content.
2. **Culture survey (MET-GOV-16).** The [data culture survey](../../../templates/data-culture-survey.md) runs every 2 years (baseline) or annually (enhanced). The index is the average favourable share across the all-staff statements.
3. **Self-identified issues (MET-GOV-17).** The share of data issues and incidents first raised by the first line, from the issue log and incident register. A low share can mean problems are found late, by testing, audit or a regulator.
The DGO reports all three to the Data Owner Council with the training completion metrics, and statements or groups below target get actions in the [improvement backlog](../../../templates/improvement-backlog.csv). Results feed the CUL capability in the [maturity model](../../07-improve/maturity-model.md). These measures support, for data, the Integrity and Security Guideline's expectation (principle 2) that culture is shaped, evaluated and maintained. They do not meet it on their own.

## 5. Testing and metrics
- CTL-GOV-008 tests completion for owners, custodians, model and AI roles, executives and staff in §1, and follow-up of overdue role holders (MET-GOV-10).
- CTL-OWN-002 tests steward training (MET-OWN-02).
- CTL-GOV-011 tests that the literacy assessment, culture survey and self-identified issue ratio were measured, reported and acted on (MET-GOV-15 to MET-GOV-17).
