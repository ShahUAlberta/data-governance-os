# Data incident severity matrix

This matrix forms part of [STD-GOV-03](../02-define/standards/STD-GOV-03-data-incident-management.md), which adds logging, containment and review timelines (§3) and the external notification register (§5).

Rate on each impact dimension and take the **highest** rating.

The S1 to S4 levels, the descriptions in each cell, the financial cut-offs (25% and 100% of materiality) and the update cadences are DGOS starting points to calibrate to the institution's own incident scales. Starting severities and escalation triggers are DGOS defaults to calibrate. Legal and regulatory reporting duties are not: they apply as written, and a low rating never removes them. For OSFI, a high or critical rating (S1 or S2) can by itself make a technology or cyber incident reportable.

| Dimension | S1 Critical | S2 High | S3 Medium | S4 Low |
|---|---|---|---|---|
| Regulatory | Inaccurate filing already submitted affecting capital/liquidity; or a reportable privacy breach affecting many individuals, or exposing highly sensitive information (financial account, government identifier, credentials) to an unknown party (INC-PRV-01) | Filing at risk of being late or wrong; regulator inquiry likely; any other reportable privacy breach | Internal regulatory report affected, caught before filing | No regulatory impact |
| Customer | Many customers harmed (financial loss, wrongful decision, exposure of personal information) | Some customers affected; remediation needed | Potential customer impact, caught in time | None |
| Financial | Above materiality threshold | 25–100% of materiality | < 25% of materiality | Negligible |
| Decision-making | Board or regulator relied on wrong data | Executive or credit or model decision relied on wrong data | Operational decision affected | Cosmetic |
| Scope | Enterprise-wide or multiple domains | One domain, multiple CDEs | One CDE | Non-critical data |
| Operational resilience | Data loss or corruption disrupts a critical operation or puts its disruption tolerance at risk (OSFI Guideline E-21) | Critical operation degraded but within tolerance | Non-critical operation disrupted | No operational impact |

## Response expectations

| Severity | Notify | Incident lead | Update cadence |
|---|---|---|---|
| S1 | CDO, CRO, Chief Compliance Officer, CPO (if personal info), operational resilience lead (if a critical operation is affected), within 2 hours (DGOS default; calibrate) | Data owner, with CDO oversight | Every 4 hours |
| S2 | Data owner, DGO, Operational Risk, within 1 business day (DGOS default; calibrate) | Data owner | Daily |
| S3 | Steward, DGO | Steward | Weekly |
| S4 | Steward | Steward | At closure |

If the incident is also a cyber incident, Information Security is the incident lead and the data owner runs the data part (STD-GOV-03 §4).

All S1–S2 incidents are logged in the operational risk event system and reviewed at the next Data Owner Council, or at an extra meeting if an owner decision is needed (STD-GOV-03 §4).

External notification clocks can start before severity is final: run the notification check in the playbook (OSFI technology and cyber incident reporting, PIPEDA breach reporting, third-party contract terms) as soon as the incident is confirmed, or earlier if it could be reportable to OSFI (STD-GOV-03 §1 and §5).
