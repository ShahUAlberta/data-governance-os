# Consumer-driven banking (tracking note)

Status at 2026-12-18. Register entry: `CDBA` (tracked, `applicable: false` until final regulations set start dates). This is a plain-language tracking note, not legal advice; read the sources before relying on it.

## Where things stand
| Item | Status | Date |
|---|---|---|
| Consumer-Driven Banking Act (S.C. 2026, c. 3, s. 224) | Royal assent; most operative provisions not yet in force. Once in force, the Act itself requires immediate breach reports to the Bank of Canada, notice to consumers as soon as feasible where there is a real risk of significant harm, and complaint records kept at least five years | Royal assent 2026-03-26 |
| Consumer-Driven Banking Regulations | Proposed (Canada Gazette Part I); 60-day comment period; no final regulations (Part II) found | Pre-published 2026-06-27 |
| Bank of Canada supervision | Draft supervisory guidelines on accreditation, the first of a planned series; consultation closed | Launched 2026-11-02, closed 2026-12-08 |
| Bank of Canada supervision | Draft supervisory guidelines on complaint-handling procedures and data sharing; consultation open | Published 2026-12-14, comments to 2027-01-31 |
| OSFI Guideline B-10 | Targeted amendment in effect: rely on federal accreditation of participants instead of own due diligence and contract; still manage residual risks such as data integrity and cyber | 2026-11-19 |
| Start dates | Not set; read access is expected first, write (payment initiation) later | Pending |

## What the proposed regulations would ask of a data provider (as pre-published)
Paraphrased from the pre-published text and commentary; expect changes in the final version.
- Share customer-authorised data with accredited participants through the framework's secure interface, on request.
- Authenticate the customer, and keep records of authorisations and sharing.
- Provide a minimum history of data (24 months was proposed).
- Keep express consent records and compliance records for five years; report breaches to the Bank of Canada as soon as feasible (the Act already requires the report immediately after the breach is determined).
- Meet service levels for the interface (99.5% monthly availability was proposed).

## How DGOS handles it now
- **B-10 amendment:** mapped now as REQ-OSFI-B10-2.2.1-02, satisfied by CTL-SHR-007 (dormant until participation).
- **STD-SHR-01 §10:** sets what switches on at participation: registry check of the recipient, consent and sharing records, residual risk monitoring, incident handling (INC-SHR-01).
- **Retention:** the required records will be added to the retention schedule when the final regulations set them.
- **Privacy:** customer-directed sharing still needs PIPEDA-compliant consent and openness (POL-05); the Bill C-36 mobility right is tracked in [bill-c36-delta.md](bill-c36-delta.md).

## Switch-on checklist (when final regulations are published)
1. Re-check the final regulations and Bank of Canada guidelines; record dates in `catalogue/frameworks.yaml` (`CDBA`), set `applicable: true`.
2. Add `REQ-CDBA-` requirements for the provider duties that apply to [Institution] (sharing, authentication, records, history, breach reporting, service levels).
3. Map them to CTL-SHR-007 and new controls where needed (for example interface availability under OSFI Guideline B-13), with metrics.
4. Add the record classes and periods to the retention schedule, and check RC-CUS-001 (consent records, now 2 years after the relationship ends) against the five-year consent record duty.
5. Update this note, the CHANGELOG and the project log.

## Sources
- OSFI, backgrounder on the targeted amendment to Guideline B-10 for consumer-driven banking (November 2026).
- Bank of Canada, consultation on draft supervisory guidelines related to accreditation (November 2026).
- Bank of Canada, consultation on guidelines related to complaint-handling procedures and data sharing for consumer-driven banking (2026-12-14).
- Consumer-Driven Banking Act, S.C. 2026, c. 3, s. 224 (Justice Laws).
- Canada Gazette, Part I, Vol. 160, No. 26: Consumer-Driven Banking Regulations (2026-06-27).
