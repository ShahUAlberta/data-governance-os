# STD-CLS-01 Data Classification and Handling Standard

| Field | Value |
|---|---|
| Parent policy | POL-04 |
| Approver | Data Owner Council, after the Chief Information Security Officer agrees |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual |
| Controls | CTL-CLS-001, CTL-CLS-003, CTL-CLS-004, CTL-CLS-005 |
| Supports | REQ-OSFI-E21-4.7-09, REQ-OSFI-B13-3.1.4-01, REQ-OSFI-B13-3.2.2-01, REQ-OSFI-B13-3.2.5-01, REQ-OSFI-IS-8-01, REQ-OSFI-IS-8-02, REQ-PIPEDA-4.7-01, REQ-NISTCSF2-PRDS-01 |

This standard replaces the interim scheme in STD-MDL-01 §6. The four levels are unchanged, so classifications already recorded under the interim scheme stay valid.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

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
3. When classifying data, consider who might target it and why (malicious activity, undue influence, foreign interference). Restricted data gets a recorded threat review (Integrity and Security Guideline, principle 8).

## 3. Handling rules
| Rule | Public | Internal | Confidential | Restricted |
|---|---|---|---|---|
| Storage | Any approved store | Approved internal stores | Approved stores registered for Confidential | Approved stores registered for Restricted, in approved locations |
| Access | Anyone | Authenticated staff | Role-based, approved by the data owner, recertified annually | Named people and systems approved by the data owner, screened (§6), recertified semi-annually |
| Encryption at rest | n/a | Recommended | Required, with keys in the approved key management service | As Confidential, plus separated duties |
| Encryption in transit | Not needed for confidentiality. Use it where the content must not be altered, such as the public website | Required outside the internal network | Required | Required on every hop, inside and outside the network. Content is opened for inspection only in approved security tools |
| Sharing outside the institution | Allowed | With a business need, and under a contract or agreement when it is part of a third-party arrangement (STD-SHR-01 §1) | Under contract or data sharing agreement, approved by the data owner | As Confidential, plus the CISO's agreement, and only through approved channels |
| AI tools (STD-AIM-02) | Any | Approved tools, within the lower of the tool's and the use's ceiling (STD-AIM-02 §4.2) | Approved tools, within the lower of the tool's and the use's ceiling (STD-AIM-02 §4.2) | Approved tools, within the lower of the tool's and the use's ceiling (STD-AIM-02 §4.2), and with High-tier approval (§5) |
| Data loss prevention | n/a | n/a | Email and upload channels (enhanced: all) | All channels |
| Test and development use | Allowed | Allowed | Masked or synthetic. Real data only with the data owner's approval, and the Privacy Office's if it is personal information, and under the same controls as production | Masked or synthetic only |
| Disposal | By the method in STD-RET-01 §5 for this level | By the method in STD-RET-01 §5 for this level | By the method in STD-RET-01 §5 for this level | By the method in STD-RET-01 §5 for this level |

The sharing rule does not apply to disclosures the law requires, regulatory submissions, or giving customers their own information. Legal, Compliance and the Privacy Office decide those.

Channels are all the ways data can leave: email, web upload, file sharing and cloud sync, removable media, printing and AI tools. Discovery scans (§5) cover data at rest. For data in use, Information Security sets controls by risk, such as limits on copying, downloading and screen capture.

Information Security reviews cryptographic standards (algorithms, key lengths, key rotation) at least annually (DGOS default; calibrate. OSFI Guideline B-13 §3.2.2 says regularly) and plans for retiring weak algorithms.

## 4. Data store register
The DGO keeps a register of data stores (for example databases, file shares, collaboration sites, email archives, cloud storage, data platforms, backups, and stores held by third parties) with: owner, custodian, highest classification permitted, highest classification held, location (country, and site or cloud region), and the record classes it holds (STD-RET-01). It reconciles to the technology asset inventory (OSFI Guideline B-13 §2.2) at least quarterly (DGOS default; calibrate. B-13 sets no interval).

## 5. Discovery scans
5.1 Information Security runs discovery scans for Restricted and Confidential patterns (for example government identifiers, card numbers, account numbers with names, credentials) on file shares, collaboration tools, email archives and cloud storage at least quarterly (enhanced: continuously).
5.2 A finding is sensitive data in a store not permitted for its level, or a registered store whose controls no longer match its level. Findings are triaged within 5 business days; Restricted findings are fixed (moved, deleted or the store re-registered with matching controls) within 10 business days, others within 30 business days (DGOS defaults; calibrate).
5.3 Repeated findings in the same store or process become a DQ or control issue for the data owner.

## 6. Access to Restricted data
6.1 People with standing access to Restricted data hold roles that need it and meet the institution's screening level for that data (for example enhanced background checks for staff with access to bulk personal information or security configurations).
6.2 Systems and AI agents with access use their own identities (STD-AIM-02 §7).
6.3 Monitoring rules alert on unusual access (volume, time, location, unusual account). Alerts are triaged within 1 business day; confirmed unauthorised access becomes a data incident (STD-GOV-03). Suspected malicious activity, undue influence or foreign interference is escalated to Compliance and Information Security at once. If a report goes to the RCMP, CSIS or another authority, Compliance tells OSFI at once (STD-GOV-03 §5).

## 7. Baseline and enhanced
See POL-04 §6.
