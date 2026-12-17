# 06 · Respond

**Question:** What happens when something breaks?

Data incidents are run under [STD-GOV-03](../02-define/standards/STD-GOV-03-data-incident-management.md), which sets timelines, escalation, the external notification register and post-incident review. Record each incident on the [incident report template](../../templates/data-incident-report.md).

1. Identify the incident type in [catalogue/incidents.yaml](../../catalogue/incidents.yaml).
2. Rate severity with the [severity matrix](severity-matrix.md).
3. Run the playbook.
4. Close with root cause, fix verification and lessons learned, which feed [07 Improve](../07-improve/README.md).

| Incident type | Playbook |
|---|---|
| INC-OWN-01 Ownership gap on critical data | [PB-OWN-01](playbooks/PB-OWN-01-ownership-gap.md) |
| INC-DQ-01 Critical DQ threshold breach | [PB-DQ-01](playbooks/PB-DQ-01-dq-threshold-breach.md) |
| INC-DQ-02 Regulatory or risk report data error | [PB-DQ-02](playbooks/PB-DQ-02-regulatory-report-error.md) |
| INC-PRV-01 Privacy breach | [PB-PRV-01](playbooks/PB-PRV-01-privacy-breach.md) |
| INC-AIM-01 AI or model data incident | [PB-AIM-01](playbooks/PB-AIM-01-ai-model-data-incident.md) |
| INC-RET-01 Premature destruction or over-retention | [PB-RET-01](playbooks/PB-RET-01-records-retention.md) |
| INC-SHR-01 Third-party data incident or unauthorised data sharing | [PB-SHR-01](playbooks/PB-SHR-01-third-party-data-incident.md) |

Planned incident types: critical operation disrupted by data loss or corruption, unauthorised access or exfiltration, lineage break, master data duplication with customer impact, misclassification.
