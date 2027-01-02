# STD-RET-01 Retention Schedule and Disposal Standard

| Field | Value |
|---|---|
| Parent policy | POL-06 |
| Approver | Data Owner Council, after Legal and Compliance agree the schedule |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual |
| Controls | CTL-RET-001, CTL-RET-002, CTL-RET-003 |
| Supports | REQ-FINTRAC-REC-01, REQ-FINTRAC-REC-02, REQ-PIPEDA-4.5-01, REQ-OSFI-B13-2.2-02, REQ-NISTCSF2-IDAM-08 |

## 1. Retention schedule
The schedule ([template](../../../templates/retention-schedule.csv)) lists for each record class: ID, name, description, owner, legal or business basis, retention period, trigger event, the classification, the systems holding it, the disposal method, and whether legal holds commonly apply. Legal and Compliance agree the basis and period; then the Data Owner Council approves the schedule. Changes take effect only once approved.

## 2. Setting a period
1. List every legal duty for the record class (for example FINTRAC, tax, corporate, employment, limitation periods for claims) and take the longest as the minimum.
2. Add business need only with a written reason.
3. For personal information, keep no longer than the purpose needs (PIPEDA principle 4.5). Where a longer period is legally required, restrict access after the active use ends.
4. When no rule applies, the default is 7 years after the trigger (DGOS default; calibrate). This default does not extend the limit for personal information in step 3. Review each use of this default within 12 months of first applying it (DGOS default; calibrate).

## 3. FINTRAC record types
FINTRAC record types are kept for **at least five years**, counted from the trigger the Regulations set for each type: signature cards, account agreements, account and credit card applications and intended use records from the date the account is closed; beneficial ownership records, information records and records that prove an entity exists from the date of the last business transaction; transaction records (for example large cash, large virtual currency, electronic funds transfer and other prescribed transactions) and other account records (for example deposit slips and statements) from the date the record was created; copies of suspicious transaction and listed person or entity property reports from the date the report was submitted; copies of large cash, large virtual currency and electronic funds transfer reports from the date the record was created. Records may be electronic or machine-readable if a paper copy can easily be produced. The Chief Anti-Money Laundering Officer confirms the list of FINTRAC record classes in the schedule each year (DGOS default; calibrate). This summary is not a substitute for the regulations or FINTRAC's guidance.

## 4. Applying retention
4.1 Each data store in the register (STD-CLS-01 §4) records the record classes it holds.
4.2 Where the system can, retention is configured to flag or delete records at the end of their period. Otherwise the custodian runs a documented review at least annually (DGOS default; calibrate) and the data owner approves disposal.
4.3 Backups expire on a defined cycle no longer than the shortest retention period they contain plus the backup rotation (DGOS default: 90 days or less; calibrate); records are not kept alive only through backups.
4.4 Legal holds are recorded in the legal hold register with scope, stores and dates; custodians suspend disposal for those stores until Legal lifts the hold.

## 5. Disposal methods
| Classification | Electronic records | Devices and media | Paper |
|---|---|---|---|
| Public | Standard deletion | Standard reimaging | Recycling |
| Internal | Standard deletion | Secure wipe by the institution's standard method | Shredding or a locked disposal bin |
| Confidential | Secure deletion, or anonymisation where the data is still useful | Sanitisation to a recognised media sanitisation standard, with a log | Secure shredding |
| Restricted | Secure deletion with verification, or cryptographic erasure (destroying the keys) | Physical destruction or certified sanitisation, with a certificate | Cross-cut shredding or pulping, with a certificate |

Log each disposal. One entry for each run or batch is enough. Give a certificate where the table says so. Anonymisation counts as disposal of personal information only when the Privacy Office has agreed the method and checked that people cannot be identified again.

Third parties that dispose of Confidential or Restricted records for [Institution] give written proof of disposal for each batch: a certificate for Restricted records, a certificate or log for Confidential ones (DGOS default; calibrate).

## 6. Retrieval
6.1 Records are kept indexed so that a record for a named person, account or transaction can be found and produced in readable form.
6.2 Internal target for producing regulatory records: 10 business days (DGOS default; calibrate), leaving time inside FINTRAC's 30 days for review. If a FINTRAC notice sets a shorter time, follow the notice.
6.3 The annual retrieval test (DGOS default; calibrate) samples FINTRAC record types across business lines, including closed accounts near the end of retention and records held by third parties (CTL-RET-003).

## 7. Baseline and enhanced
See POL-06 §7.
