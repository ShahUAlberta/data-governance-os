# Bill C-36 delta: what would change for DGOS

| Field | Value |
|---|---|
| Bill | C-36 (45th Parliament, 1st session), *Protecting Privacy and Consumer Data Act* (PPCDA) |
| Register entry | `BILL-C36` (tracked, `applicable: false`) |
| Status checked | 2026-12-17: second reading in the House of Commons, last debated 2026-11-30; not yet referred to committee; no royal assent ([LEGISinfo](https://www.parl.ca/legisinfo/en/bill/45-1/c-36)) |
| Next check | `review_by` 2027-03-31, or on committee referral |

This is a short tracking table, not an analysis of the bill. It lists the main changes reported in commentary on the bill as introduced, and what DGOS would need. The bill may be amended, and no coming-into-force date is set. Do not build to it yet; use it to see which v0.6 practices already point the right way.

| Topic | PIPEDA today | Bill C-36 as introduced (reported) | DGOS today | Change if enacted |
|---|---|---|---|---|
| Privacy management programme | Accountability principle | Must implement and maintain a programme the regulator can review | POL-05, STD-PRV-01, CTL-PRV-002 | Document the programme as one artefact for review |
| Consent | Meaningful consent; s.6.1 | Express consent the default unless implied is appropriate; stated consent requirements | STD-PRV-01 §3 (express for sensitive and unexpected uses) | Re-check consent forms against the final wording |
| Legitimate interest | No general exception | New exception for business activities and legitimate interests, with a documented balancing assessment provided on request | None | Add a legitimate interest assessment template and inventory field |
| De-identified and anonymised data | Not defined | De-identified stays in scope; anonymised out; use without consent to de-identify or anonymise, following accepted practice | STD-AIM-01 §6.2 (synthetic data) | Add a de-identification standard |
| Automated decision systems | No specific rule | More transparency about automated decision systems, including AI | Inventory flag; enhanced automated decision inventory (POL-05 §6) | Move the automated decision inventory to baseline; add explanation on request |
| Deletion | Disposal when no longer needed | Right to request deletion or disposal in some circumstances | Retention rule per activity (STD-PRV-01 §4.3) | Add deletion request handling to STD-PRV-01 §5 |
| Mobility | None | Right to request transfer to another organisation in some circumstances | Consumer-driven banking tracked (`CDBA`) | Align with consumer-driven banking ([tracking note](consumer-driven-banking.md)) |
| Cross-border transfers | Accountability for transfers | Assess and mitigate risks, using PIAs, before transfers outside Canada | PIA trigger for cross-border (STD-PRV-01 §4.1) | Make the cross-border assessment a distinct PIA section with sign-off |
| Sensitive information | Context-based | Children's information named as sensitive; higher standards | Sensitivity rules (STD-PRV-01 §1) | Confirm minors' rules |
| Enforcement | OPC investigations and recommendations; court | New Digital Safety and Data Protection Commission with order-making powers; penalties up to the greater of $10M or 3% of global revenue, fines up to $25M or 5%; private right of action | n/a | Raise privacy KRIs to board reporting; review POL-02 appetite for category 5 |

Sources: [LEGISinfo](https://www.parl.ca/legisinfo/en/bill/45-1/c-36) for status; MLT Aikins commentary on the bill as introduced (2026-06-18) for content. Confirm against the bill text before relying on any row.
