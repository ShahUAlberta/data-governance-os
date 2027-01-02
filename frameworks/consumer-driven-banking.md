# Consumer-driven banking (tracking note)

Status at 2027-01-02. Register entry: `CDBA` (tracked, `applicable: false` until an order brings s.76 of the Act into force and [Institution] is a participating entity). This is a plain-language tracking note, not legal advice; read the sources before relying on it.

## Where things stand
| Item | Status | Date |
|---|---|---|
| Consumer-Driven Banking Act (S.C. 2026, c. 3, s. 224) | Royal assent; most operative provisions not yet in force. Once in force, the Act itself requires immediate breach reports to the Bank of Canada, notice to consumers as soon as feasible where there is a real risk of significant harm, and complaint records kept at least five years | Royal assent 2026-03-26 |
| Consumer-Driven Banking Regulations | Proposed (Canada Gazette Part I); 60-day comment period; no final regulations (Part II) found | Pre-published 2026-06-27 |
| Bank of Canada supervision | Draft supervisory guidelines on accreditation, the first of a planned series; consultation closed | Launched 2026-11-02, closed 2026-12-08 |
| Bank of Canada supervision | Three draft policies published; a test of the registry is planned for mid-January 2027 | 2026-12-03 |
| Named bodies | Financial Data Exchange Inc. (FDX Canada Council) for the technical standards (s.125(1)), and OBSI for outside complaints (s.114(1)) | Named 2026-11-13; Canada Gazette Part I, 2026-11-21 |
| Changes to the Act | The schedule to the Act lists no bank yet. 2026, c. 22, s. 30 will repeal s.140 and 141 | Not in force |
| Bank of Canada supervision | Draft supervisory guidelines on complaint-handling procedures and data sharing; consultation open | Published 2026-12-14, comments to 2027-01-31 |
| OSFI Guideline B-10 | Targeted amendment in effect: institutions should rely on the federal accreditation of participating entities in place of the risk assessment and contracting they would otherwise do. They should still identify, assess and mitigate residual risks, such as data integrity and cyber risk | 2026-11-19 |
| Start dates | Not set. Orders in council set the dates (s.181). Read access is expected first, in stages by account type within one year of the final Regulations. Write access (payment initiation) comes later | Pending |

## What the proposed regulations would ask of a data provider (as pre-published)
Paraphrased from the pre-published text and commentary; expect changes in the final version.
- Share the customer's data with other participating entities as the customer directs, using the technical standard (Act s.76), after checking the registry (proposed Regulations s.34). The exceptions are in s.35(1) of the proposed Regulations.
- Use multi-factor authentication, get the customer's acknowledgement of who asked, for what data and from which accounts (proposed Regulations s.47(2)), and keep records that show compliance (s.51). The consent record is kept by the entity that gets the consent (Act s.85(8)).
- Share up to 24 months of history on request (proposed).
- Keep consent records until five years after the consent stops being valid, and compliance records until five years after they stop showing current compliance (proposed); report breaches to the Bank of Canada immediately after the breach is determined (Act s.82(2), not in force yet).
- Meet service levels for the interface (99.5% of each calendar month, planned outages apart, was proposed).

## How DGOS handles it now
- **B-10 amendment:** mapped now as REQ-OSFI-B10-2.2.1-02, satisfied by CTL-SHR-007 (dormant until participation).
- **STD-SHR-01 §10:** sets what switches on at participation: registry check of the recipient, consent and sharing records, residual risk monitoring, incident handling (INC-SHR-01).
- **Retention:** add the records to the retention schedule when the Act's sections are in force (complaint records, s.108, at least five years; consent records, s.85(8)) and the final Regulations set the rest.
- **Privacy:** customer-directed sharing still needs PIPEDA-compliant consent and openness (POL-05); the Bill C-36 mobility right is tracked in [bill-c36-delta.md](bill-c36-delta.md).

## Switch-on checklist (prepare when the final Regulations or an order in council for the Act are published, whichever is first)
1. Re-check the orders in council, the final Regulations and the Bank of Canada guidelines. Record each start date in `catalogue/frameworks.yaml` (`CDBA`). Set `applicable: true` only when an order brings s.76 of the Act into force and [Institution] is a participating entity.
2. Add `REQ-CDBA-` requirements for the provider duties that apply to [Institution] (for example sharing, authentication, records, history, service levels, safeguards, breach investigation and reporting, notice to consumers, complaints (56 days, records for five years), notice to the Bank when data is not shared (s.76(4)), designated officer (s.80), consent dashboard (s.95), annual report (s.100) and notices of change). A bank that receives data also has the consent duties.
3. Map them to CTL-SHR-007 and new controls where needed (for example interface availability under OSFI Guideline B-13), with metrics.
4. Add the record classes and periods to the retention schedule, and check RC-CUS-001 (consent records, now 2 years after the relationship ends) against the five-year consent record duty, which starts when the consent stops being valid.
5. Update this note and the CHANGELOG.

## Sources
- OSFI, backgrounder on the targeted amendment to Guideline B-10 for consumer-driven banking (November 2026).
- Bank of Canada, consultation on draft supervisory guidelines related to accreditation (November 2026).
- Bank of Canada, consultation on guidelines related to complaint-handling procedures and data sharing for consumer-driven banking (2026-12-14).
- Consumer-Driven Banking Act, S.C. 2026, c. 3, s. 224 (Justice Laws).
- Canada Gazette, Part I, Vol. 160, No. 26: Consumer-Driven Banking Regulations (2026-06-27).
