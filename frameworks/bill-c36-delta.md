# Bill C-36 delta: what would change for DGOS

| Field | Value |
|---|---|
| Bill | C-36 (45th Parliament, 1st session), *Protecting Privacy and Consumer Data Act* (PPCDA) |
| Register entry | `BILL-C36` (tracked, `applicable: false`) |
| Status checked | 2026-12-17: second reading in the House of Commons, last debated 2026-11-30; not yet referred to committee; no royal assent ([LEGISinfo](https://www.parl.ca/legisinfo/en/bill/45-1/c-36)) |
| Next check | `review_by` 2027-03-31, or on committee referral |

This is a short tracking table, not an analysis of the bill. It lists the main changes in the bill as introduced (first reading), with the clause numbers checked against the bill text on 2026-12-17, and what DGOS would need. The bill, sponsored by the Minister of Artificial Intelligence and Digital Innovation, would repeal PIPEDA Part 1 and rename what remains of PIPEDA the *Electronic Documents Act*. It may be amended, and no coming-into-force date is set. Do not build to it yet; use it to see which v0.6 practices already point the right way.

| Topic | PIPEDA today | Bill C-36 as introduced | Bill clause | DGOS today | Change if enacted |
|---|---|---|---|---|---|
| Privacy management programme | Accountability principle | Must implement and maintain a programme the regulator can review | s.9 | POL-05, STD-PRV-01, CTL-PRV-002 | Document the programme as one artefact for review |
| Consent | Meaningful consent; s.6.1 | Express consent the default unless implied is appropriate; stated consent requirements | s.15(5) | STD-PRV-01 §3 (express for sensitive and unexpected uses) | Re-check consent forms against the final wording |
| Legitimate interest | No general exception | New exception for business activities and legitimate interests, with a privacy impact assessment done beforehand and a record provided on request | s.18(3) to (5) | None | Add a legitimate interest assessment template and inventory field |
| De-identified and anonymised data | Not defined | De-identified information stays personal information; anonymised information is out of scope | s.2(2), s.6(5) | STD-AIM-01 §6.2 (synthetic data) | Add a de-identification standard |
| Automated decision systems | No specific rule | General account of automated decision systems in use, and an explanation of a decision on request | s.62(2)(c), s.63(4) to (5) | Inventory flag; enhanced automated decision inventory (POL-05 §6) | Move the automated decision inventory to baseline; add explanation on request |
| Deletion | Disposal when no longer needed | Right to request disposal in some circumstances | s.54 | Retention rule per activity (STD-PRV-01 §4.3) | Add disposal request handling to STD-PRV-01 §5 |
| Mobility | None | Right to have data moved, only between organisations in a data mobility framework set by regulation | s.72 | Consumer-driven banking tracked (`CDBA`) | Align with consumer-driven banking ([tracking note](consumer-driven-banking.md)) |
| Cross-border transfers | Accountability for transfers | Privacy impact assessment and mitigation before disclosing or transferring outside Canada | s.57 | PIA trigger for cross-border (STD-PRV-01 §4.1) | Make the cross-border assessment a distinct PIA section with sign-off |
| Sensitive information | Context-based | A child's information named as sensitive; higher standards | s.2(1) | Sensitivity rules (STD-PRV-01 §1) | Confirm minors' rules |
| Enforcement | OPC investigations and recommendations; court | New Digital Safety and Data Protection Commission of Canada, with a Privacy and Consumer Data Commissioner and order-making powers. Reported (confirm against the bill): penalties up to the greater of $10M or 3% of global revenue, fines up to $25M or 5%, and a private right of action | s.2(1), s.85; reported s.113 to 114, s.132, s.145 (not yet checked) | n/a | Raise privacy KRIs to board reporting; review POL-02 appetite for category 5 |

Sources: [LEGISinfo](https://www.parl.ca/legisinfo/en/bill/45-1/c-36) for status and the bill text (first reading) for the clauses above; MLT Aikins commentary on the bill as introduced (2026-06-18) for the penalty and private right of action figures, which could not be checked against the bill text. Confirm against the bill text before relying on any row.
