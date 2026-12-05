# Data incident severity matrix

Rate on each impact dimension and take the **highest** rating.

| Dimension | S1 Critical | S2 High | S3 Medium | S4 Low |
|---|---|---|---|---|
| Regulatory | Inaccurate filing already submitted affecting capital/liquidity, or reportable privacy breach | Filing at risk of being late or wrong; regulator inquiry likely | Internal regulatory report affected, caught before filing | No regulatory impact |
| Customer | Many customers harmed (financial loss, wrongful decision, exposure of personal information) | Some customers affected; remediation needed | Potential customer impact, caught in time | None |
| Financial | Above materiality threshold | 25–100% of materiality | < 25% of materiality | Negligible |
| Decision-making | Board or regulator relied on wrong data | Executive or credit or model decision relied on wrong data | Operational decision affected | Cosmetic |
| Scope | Enterprise-wide or multiple domains | One domain, multiple CDEs | One CDE | Non-critical data |

## Response expectations

| Severity | Notify | Incident lead | Update cadence |
|---|---|---|---|
| S1 | CDO, CRO, Chief Compliance Officer, CPO (if personal info), within 2 hours | Data owner, with CDO oversight | Every 4 hours |
| S2 | Data owner, DGO, Operational Risk, within 1 business day | Data owner | Daily |
| S3 | Steward, DGO | Steward | Weekly |
| S4 | Steward | Steward | At closure |

All S1–S2 incidents are logged in the operational risk event system and reviewed at the next Data Owner Council.
