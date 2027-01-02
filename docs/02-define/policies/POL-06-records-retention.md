# POL-06 Records and Data Retention Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer, with the General Counsel for legal holds |
| Approver | Executive Risk Committee |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material change; the retention schedule annually |
| Parent | POL-01 §3 principle 5 |
| Standards | STD-RET-01 Retention Schedule and Disposal |
| Controls | CTL-RET-001, CTL-RET-002, CTL-RET-003 |
| Satisfies | REQ-FINTRAC-REC-01, REQ-FINTRAC-REC-02, REQ-PIPEDA-4.5-01, REQ-OSFI-B13-2.2-02 |
| Supports | REQ-NISTCSF2-IDAM-08 (data at the end of its life) |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Keep [Institution]'s records for as long as the law and the business need them, be able to produce them on time, and then dispose of them securely. Keeping records too short a time breaks legal duties such as FINTRAC record keeping; keeping them longer than the purposes or the law need breaks PIPEDA's limit on retention and enlarges the harm of any breach.

## 2. Scope
All records and data, in any form or location, including backups, archives, email, collaboration tools, AI prompts and outputs (STD-AIM-02 §4.4), and records held by third parties for [Institution].

## 3. Definitions
- **Record class:** a group of records with the same retention rule (for example "account opening records", "large cash transaction records", "board minutes").
- **Retention period and trigger:** how long a record class is kept, counted from a trigger event (record created, account closed, last business transaction, report submitted, contract ended).
- **Legal hold:** a direction from Legal to preserve records for litigation, investigation, a regulatory request, or an open access or correction request, overriding the schedule.
- **Disposal:** secure destruction, deletion, or anonymisation at the end of retention.

## 4. Principles
1. **One schedule.** Every record class is in the [retention schedule](../../../templates/retention-schedule.csv), with a legal or business basis.
2. **The longest legal duty sets the minimum; purpose sets the maximum.** Retention meets every applicable law (for example FINTRAC's minimum of five years). Personal information is kept no longer than its purpose needs (PIPEDA principle 4.5), unless a law requires it. Other records are kept longer only with a documented reason.
3. **Holds come first.** Nothing under legal hold is disposed of.
4. **Retrievable while kept.** Records can be produced in readable form, on paper if asked, within the time regulators require (FINTRAC: 30 days, or the time in its notice).
5. **Disposal is secure and evidenced.**

## 5. Requirements
5.1 Data owners map every record class in their data stores to the schedule, and retention is applied automatically where the system allows, otherwise by documented periodic review (CTL-RET-001).
5.2 Legal issues and lifts legal holds; the DGO records them and custodians suspend disposal for affected stores.
5.3 Disposal follows STD-RET-01 §5 for the record's classification and is evidenced (CTL-RET-002). Devices and media that hold the institution's data are disposed of the same way when they reach end of life, or when they are given to another user or sent for repair.
5.4 A retrieval test of regulatory records runs at least annually (CTL-RET-003).
5.5 Premature destruction, failure to produce records, and material over-retention are incidents (INC-RET-01, [PB-RET-01](../../06-respond/playbooks/PB-RET-01-records-retention.md)).

## 6. Accountabilities
| Role | Accountability |
|---|---|
| Executive Risk Committee | Approves this policy |
| Chief Data Officer | Owns this policy, STD-RET-01 and the schedule |
| General Counsel | Legal holds; legal basis for retention periods |
| Chief Compliance Officer and Chief Anti-Money Laundering Officer | Confirm regulatory retention, including FINTRAC record types |
| Data owners | Map record classes; approve disposal |
| Custodians | Apply retention and disposal in systems; keep disposal evidence |
| Internal Audit | Independent assurance |

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Application | Documented review and disposal runs at least annually | Automated retention in systems, email and collaboration tools |
| Coverage | Structured systems of record and file shares | All stores including backups, archives and AI logs |
| Retrieval test | Annual, FINTRAC record types | Semi-annual, all regulatory record types |
