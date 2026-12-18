# STD-CLS-01 Data Classification and Handling Standard

| Field | Value |
|---|---|
| Parent policy | POL-04 |
| Approver | Data Owner Council (endorsed), with the Chief Information Security Officer approving |
| Status | Draft v0.1 (2026-12-17) |
| Review cycle | Annual |
| Controls | CTL-CLS-001, CTL-CLS-003, CTL-CLS-004, CTL-CLS-005 |
| Supports | REQ-OSFI-E21-4.7-09, REQ-OSFI-B13-3.1.4-01, REQ-OSFI-B13-3.2.2-01, REQ-OSFI-B13-3.2.5-01, REQ-OSFI-IS-8-01, REQ-OSFI-IS-8-02, REQ-PIPEDA-4.7-01, REQ-NISTCSF2-PRDS-01 |

This standard replaces the interim scheme in STD-MDL-01 §6. The four levels are unchanged, so classifications already recorded under the interim scheme stay valid.

## 1. Who classifies
The data owner sets the level when a data set is created or acquired, and reviews it with the domain register (at least every 12 months). Stewards may propose changes. A disagreement goes to the Data Owner Council.

## 2. Levels
| Level | Meaning | Examples |
|---|---|---|
| Public | Approved for release outside the institution | Published rates, annual report, marketing material |
| Internal | For employees and contractors with a business need; limited harm if disclosed | Policies, internal directories, aggregated non-sensitive statistics |
| Confidential | Disclosure, change or loss would harm customers or the institution | Customer and account data, personal information, financial results before release, regulatory returns, most CDEs |
| Restricted | Serious harm to customers, markets or the institution, or attractive to sophisticated or state actors | Authentication data and credentials, full card or account credentials, government identifiers, bulk personal information, material non-public information, security configurations, critical operations recovery data, data a foreign state could use to exert undue influence |

Rules:
1. Personal information is at least Confidential; sensitive personal information in bulk, government identifiers, credentials and biometric data are Restricted.
2. Aggregation can raise the level: a combination of Confidential elements that identifies people and their finances in bulk is Restricted.
3. When classifying Restricted data, consider who might target it and why, including foreign interference and undue influence (Integrity and Security Guideline, principle 8).

## 3. Handling rules
| Rule | Public | Internal | Confidential | Restricted |
|---|---|---|---|---|
| Storage | Any approved store | Approved internal stores | Approved stores registered for Confidential | Approved stores registered for Restricted, in approved locations |
| Access | Anyone | Authenticated staff | Role-based, approved by the data owner, recertified annually | Named people and systems approved by the data owner, screened (§6), recertified semi-annually |
| Encryption at rest | n/a | Recommended | Required | Required, with keys in the approved key management service and separated duties |
| Encryption in transit | n/a | Required outside the internal network | Required | Required, end to end |
| Sharing outside the institution | Allowed | With a business need | Under contract or data sharing agreement, approved by the data owner | As Confidential, plus the CISO's agreement, and only through approved channels |
| AI tools (STD-AIM-02) | Any | Approved tools | Approved tools with a Confidential ceiling | Approved tools with a Restricted ceiling only |
| Data loss prevention | n/a | n/a | Email and upload channels (enhanced: all) | All channels |
| Test and development use | Allowed | Allowed | Masked or synthetic unless approved | Masked or synthetic only |
| Disposal | Normal | Normal | Secure deletion (STD-RET-01 §5) | Certified destruction or cryptographic erasure (STD-RET-01 §5) |

Information Security reviews cryptographic standards (algorithms, key lengths, key rotation) at least annually and plans for retiring weak algorithms.

## 4. Data store register
The DGO keeps a register of data stores (databases, file shares, collaboration sites, cloud storage buckets, data platforms) with: owner, custodian, highest classification permitted, highest classification held, location, and the record classes it holds (STD-RET-01). It reconciles to the technology asset inventory (OSFI Guideline B-13 §2.2) at least quarterly.

## 5. Discovery scans
5.1 Information Security runs discovery scans for Restricted and Confidential patterns (for example government identifiers, card numbers, account numbers with names, credentials) on file shares, collaboration tools, email archives and cloud storage at least quarterly (enhanced: continuously).
5.2 A finding is sensitive data in a store not permitted for its level. Findings are triaged within 5 business days; Restricted findings are fixed (moved, deleted or the store re-registered with matching controls) within 10 business days, others within 30.
5.3 Repeated findings in the same store or process become a DQ or control issue for the data owner.

## 6. Access to Restricted data
6.1 People with standing access to Restricted data hold roles that need it and meet the institution's screening level for that data (for example enhanced background checks for staff with access to bulk personal information or security configurations).
6.2 Systems and AI agents with access use their own identities (STD-AIM-02 §7).
6.3 Monitoring rules alert on unusual access (volume, time, location, unusual account). Alerts are triaged within 1 business day; confirmed unauthorised access becomes a data incident (STD-GOV-03), and suspected foreign interference is escalated to Compliance and Information Security at once so OSFI can be informed immediately.

## 7. Baseline and enhanced
See POL-04 §6.
