# 06 · Respond

**Question:** What happens when something breaks?

1. Identify the incident type in [catalogue/incidents.yaml](../../catalogue/incidents.yaml).
2. Rate severity with the [severity matrix](severity-matrix.md).
3. Run the playbook.
4. Close with root cause, fix verification and lessons learned, which feed [07 Improve](../07-improve/README.md).

| Incident type | Playbook |
|---|---|
| INC-OWN-01 Ownership gap on critical data | [PB-OWN-01](playbooks/PB-OWN-01-ownership-gap.md) |
| INC-DQ-01 Critical DQ threshold breach | [PB-DQ-01](playbooks/PB-DQ-01-dq-threshold-breach.md) |
| INC-DQ-02 Regulatory or risk report data error | [PB-DQ-02](playbooks/PB-DQ-02-regulatory-report-error.md) |

Planned incident types: critical operation disrupted by data loss or corruption, privacy breach (PIPEDA real risk of significant harm), unauthorised access or exfiltration, premature destruction or over-retention, lineage break, third-party data incident, model input drift, unapproved data sharing, master data duplication with customer impact, misclassification.
