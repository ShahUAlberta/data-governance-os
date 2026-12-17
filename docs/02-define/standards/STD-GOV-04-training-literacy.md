# STD-GOV-04 Data Training and Literacy Standard

| Field | Value |
|---|---|
| Parent policy | POL-01 §5.11 |
| Approver | Data Owner Council, with Human Resources (learning) consulted |
| Status | Draft v0.2 (revised 2026-12-17) |
| Review cycle | Annual, and after any post-incident review that finds a training gap |
| Controls | CTL-GOV-008; CTL-OWN-002 (stewards) |
| Supports | REQ-OSFI-E21-4.7-07, REQ-OSFI-E21-4.7-02, REQ-NISTCSF2-GVRR-01, REQ-OSFI-E23-B.1-01 |

This standard sets who must be trained on data governance and data risk, what they learn, and by when. It gives E-21 §4.7's expectation of training for people who manage or oversee data a concrete shape. Steward training timing is set in STD-OWN-01 and repeated here so there is one view.

## 1. Curriculum by role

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
4. **Enhanced:** the steward and custodian courses include an assessment; the DGO runs a literacy survey every 2 years and reports results against charter objectives.

## 3. Testing and metrics
- CTL-GOV-008 tests completion for owners, custodians, model and AI roles, executives and staff in §1, and follow-up of overdue role holders (MET-GOV-10).
- CTL-OWN-002 tests steward training (MET-OWN-02).
