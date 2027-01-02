# PB-OWN-01 Ownership gap on critical data

**Incident type:** INC-OWN-01 · **Default severity:** S3 (S2 if > 30 days or regulatory data) · **Control:** CTL-OWN-001, CTL-OWN-002

## Triggers
- Monthly HR reconciliation (DGOS default; calibrate) shows an owner or steward has left or changed role.
- A reorganisation moves the creating process to a new executive.
- A new critical data set is identified with no owner.

## Steps
| # | Step | Who | Timing |
|---|---|---|---|
| 1 | Confirm the gap and the affected domains and CDEs. If the gap let data be wrong, lost or exposed, run the notification check (STD-GOV-03 §5) within 4 hours of confirming the incident, and at once if it could be reportable to OSFI | DGO | Day 1 |
| 2 | Name an interim owner (by default the departed owner's manager) or interim steward (named by the owner) | Sponsor executive | ≤ 10 business days (enhanced tier: ≤ 5) |
| 3 | Check open issues, risk acceptances and exceptions held by the departed owner or steward; reassign each | DGO | ≤ 10 business days |
| 4 | Nominate the permanent owner using the STD-OWN-01 §4 test, or the permanent steward | DGO + sponsor | ≤ 30 days |
| 5 | Onboard the owner or steward and obtain signed acceptance | DGO | Target 45 days, no later than 90 |
| 6 | Update the domain register, catalogue and accountability map (enhanced tier); close the incident | DGO | At acceptance |

Timings are DGOS defaults to calibrate.

## Closure criteria
Accepted owner or steward in role; all inherited items reassigned; MET-OWN-01 back to green.

## Lessons learned prompt
Was the gap caught by the control or by chance? If by chance, strengthen the HR feed trigger.
