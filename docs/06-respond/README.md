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
| INC-OPS-01 Critical operation disrupted by data loss or corruption | [PB-OPS-01](playbooks/PB-OPS-01-critical-operation-data-loss.md) |
| INC-CLS-01 Unauthorised access to or exfiltration of sensitive data | [PB-CLS-01](playbooks/PB-CLS-01-unauthorised-access-exfiltration.md) |
| INC-CLS-02 Data misclassified or handled below its classification | [PB-CLS-02](playbooks/PB-CLS-02-misclassification.md) |
| INC-MDL-01 Lineage break or undocumented change on a critical data path | [PB-MDL-01](playbooks/PB-MDL-01-lineage-break.md) |
| INC-RMD-01 Master or reference data duplication or corruption with customer impact | [PB-RMD-01](playbooks/PB-RMD-01-master-data-customer-impact.md) |

Follow-up actions from incidents go to the [data issue log](../04-operate/PRC-GOV-02-data-issue-management.md); improvements go to the improvement backlog.
