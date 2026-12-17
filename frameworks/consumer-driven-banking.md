# Consumer-driven banking (tracking note)

Status at 2026-12-17. Register entry: `CDBA` (tracked, `applicable: false` until final regulations set start dates). This is a plain-language tracking note, not legal advice; read the sources before relying on it.

## Where things stand
| Item | Status | Date |
|---|---|---|
| Consumer-Driven Banking Act | Enacted | 2026 |
| Consumer-Driven Banking Regulations | Proposed (Canada Gazette Part I); 60-day comment period; no final regulations (Part II) found | Pre-published 2026-06-27 |
| Bank of Canada supervision | Draft supervisory guidelines on accreditation, the first of a planned series; consultation closed | Launched 2026-11-02, closed 2026-12-08 |
| OSFI Guideline B-10 | Targeted amendment in effect: rely on federal accreditation of participants instead of own due diligence and contract; still manage residual risks such as data integrity and cyber | 2026-11-19 |
| Start dates | Not set; read access is expected first, write (payment initiation) later | Pending |

## What the proposed regulations would ask of a data provider (as pre-published)
Paraphrased from the pre-published text and commentary; expect changes in the final version.
- Share customer-authorised data with accredited participants through the framework's secure interface, on request.
- Authenticate the customer, and keep records of authorisations and sharing.
- Provide a minimum history of data (24 months was proposed).
- Keep compliance records for five years and report breaches to the Bank of Canada.
- Meet service levels for the interface (availability targets were proposed).

## How DGOS handles it now
- **B-10 amendment:** mapped now as REQ-OSFI-B10-2.2.1-02, satisfied by CTL-SHR-007 (dormant until participation).
- **STD-SHR-01 §10:** sets what switches on at participation: registry check of the recipient, consent and sharing records, residual risk monitoring, incident handling (INC-SHR-01).
- **Retention:** the required records will be added to the retention schedule when the final regulations set them.
- **Privacy:** customer-directed sharing still needs PIPEDA-compliant consent and openness (POL-05); the Bill C-36 mobility right is tracked in [bill-c36-delta.md](bill-c36-delta.md).

## Switch-on checklist (when final regulations are published)
1. Re-check the final regulations and Bank of Canada guidelines; record dates in `catalogue/frameworks.yaml` (`CDBA`), set `applicable: true`.
2. Add `REQ-CDBA-` requirements for the provider duties that apply to [Institution] (sharing, authentication, records, history, breach reporting, service levels).
3. Map them to CTL-SHR-007 and new controls where needed (for example interface availability under B-13), with metrics.
4. Add the record classes and periods to the retention schedule.
5. Update this note, the CHANGELOG and the project log.

## Sources
- OSFI, backgrounder on the targeted amendment to Guideline B-10 for consumer-driven banking (November 2026).
- Bank of Canada, consultation on draft supervisory guidelines related to accreditation (November 2026).
- Canada Gazette, Part I, Vol. 160, No. 26: Consumer-Driven Banking Regulations (2026-06-27).
