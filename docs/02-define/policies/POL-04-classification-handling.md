# POL-04 Data Classification and Handling Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer, with the Chief Information Security Officer for §5 |
| Approver | Executive Risk Committee |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material regulatory or threat change |
| Parent | POL-01 §5.9 |
| Standards | STD-CLS-01 Data Classification and Handling |
| Controls | CTL-CLS-001, CTL-CLS-002, CTL-CLS-003, CTL-CLS-004, CTL-CLS-005 |
| Satisfies | REQ-OSFI-E21-4.7-09, REQ-OSFI-B13-3.1.4-01, REQ-OSFI-B13-3.2.2-01, REQ-OSFI-B13-3.2.5-01, REQ-OSFI-IS-8-01, REQ-OSFI-IS-8-02, REQ-PIPEDA-4.7-01, REQ-NISTCSF2-PRDS-01 |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Make sure every piece of [Institution]'s data is protected in proportion to the harm its disclosure, change or loss would cause. OSFI Guideline E-21 §4.7 expects data to be classified and protected, OSFI Guideline B-13 §3.1.4 and §3.2.5 set the technology expectations, and the Integrity and Security Guideline (principle 8) adds that classification should consider exposure to malicious activity, undue influence and foreign interference. This policy replaces the interim scheme in STD-MDL-01 §6 with an enterprise one.

## 2. Scope
All data in scope of POL-01, structured and unstructured, in any form or location (systems, files, email, collaboration tools, cloud services, devices, paper), including data held by third parties and data entered into AI tools (STD-AIM-02).

## 3. Principles
1. **Every data set has a level.** Data is classified by its owner when it is created or acquired; unclassified data is treated as Confidential.
2. **Four levels, one scheme.** Public, Internal, Confidential, Restricted (STD-CLS-01 §2). Business-specific labels map to these.
3. **Handling follows the level.** Storage, access, transfer, encryption, AI use and disposal rules come from the level (STD-CLS-01 §3).
4. **Highest wins.** A data set, document or output takes the highest level of the data in it; aggregation can raise the level.
5. **Threat-aware.** Classification considers who might target the data and why: malicious activity, undue influence or foreign interference. Restricted data gets a recorded threat review.
6. **Verify, don't assume.** Discovery scans check that sensitive data is only where its level allows.

## 4. Requirements
4.1 Data owners classify their data sets and record the level in the data store register and, for CDEs, the CDE inventory (CTL-CLS-001, CTL-CLS-003).
4.2 Information Security applies the protection rules for each level, including encryption, key management and data loss prevention (CTL-CLS-004).
4.3 Access to Restricted data is limited to screened, approved people and systems, recertified on cycle, and monitored for unauthorised access. Confidential data is monitored in proportion to risk (CTL-CLS-005).
4.4 Data entered into AI tools stays within the tool's classification ceiling (STD-AIM-02, CTL-CLS-002).
4.5 Personal information is at least Confidential (POL-05).
4.6 Suspected unauthorised access, undue influence or foreign interference involving data is escalated under STD-GOV-03; OSFI is informed immediately where the Integrity and Security Guideline expects it.

## 5. Accountabilities
| Role | Accountability |
|---|---|
| Executive Risk Committee | Approves this policy |
| Chief Data Officer | Owns this policy and STD-CLS-01; owns the data store register and discovery programme |
| Chief Information Security Officer | Implements protection, key management, DLP and access monitoring |
| Data owners | Classify data; approve access to Restricted data; accept residual risk |
| Data stewards and custodians | Keep classifications current; fix scan findings |
| All staff | Label and handle data by its level; report suspected misuse |
| Internal Audit | Independent assurance |

## 6. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Labels | Classification recorded in the register and inventories | Labels applied in documents, email and files, enforced by tools |
| Discovery | Quarterly scans of the stores listed in STD-CLS-01 §5.1 (DGOS default; calibrate) | Continuous scanning of all stores including cloud and endpoints |
| DLP | Email and upload channels for Confidential data; all channels for Restricted data (STD-CLS-01 §3) | All channels, Confidential and Restricted |
| Foreign interference | Threats considered for all data; recorded threat review for Restricted data | Threat-informed classification for all critical domains |

## 7. Exceptions
As POL-01 §6. An exception that lowers protection for Restricted data needs the CISO's agreement and is reported to the ERC.
