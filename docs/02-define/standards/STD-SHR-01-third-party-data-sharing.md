# STD-SHR-01 Third-Party Data and Data Sharing Standard

| Field | Value |
|---|---|
| Parent policy | POL-08 |
| Approver | Data Owner Council (endorsed), with Third-Party Risk Management and Legal |
| Status | Draft v0.1 (2026-12-17) |
| Review cycle | Annual |
| Controls | CTL-SHR-002, CTL-SHR-003, CTL-SHR-004, CTL-SHR-005, CTL-SHR-006, CTL-SHR-007 |
| Supports | OSFI Guideline B-10 §1.2.2, §2.2.1 to §2.2.4, §2.3.2, §2.3.3, §2.3.5, §2.4.2, §4.4; Integrity and Security principle 9; PIPEDA principles 4.1.3 and 4.3; DAMA-DMBOK data sharing |

This standard sets the data-specific steps of the third-party lifecycle. The enterprise third-party risk management framework still covers financial, operational and other risks.

## 1. Data access tiers
Set the tier when the arrangement is proposed, from the data the third party will be able to store, process, access or receive (classification per STD-CLS-01):

| Tier | Data access | Due diligence | Reassess | Contract |
|---|---|---|---|---|
| 1 | Restricted data; critical data (CDEs) or data for a critical operation; large volumes of Confidential data or sensitive personal information; or a critical service under B-10 | Full (§3, all items) | Annually | All data provisions |
| 2 | Other Confidential data or personal information | Standard (§3 items 1 to 6) | Every 2 years | All data provisions |
| 3 | Internal or Public data only | Light (§3 items 1 and 2) | At renewal | Confidentiality and return or deletion |

Re-tier on material change: new data classes, new locations, new subcontractors, a change of control, or an incident.

## 2. Third-party data register
Kept by Third-Party Risk Management, as part of the third-party inventory ([template](../../../templates/third-party-data-register.csv)). For each arrangement: ID, third party, service, business owner, data access tier, B-10 criticality, data classes and classification, CDEs or critical operations supported, personal information (Y/N), storage and processing locations, material subcontractors and their locations, records [Institution] must keep that the third party holds, contract date and data provisions status, last due diligence date, next reassessment date, exit plan status. Reconcile the register to accounts payable, the data store register (STD-CLS-01 §4) and the personal information inventory at least semi-annually.

## 3. Data due diligence
Before contract and on the tier's cycle, Third-Party Risk Management collects evidence on:
1. **Data in scope** and its classification, and whether the third party really needs it (minimise or de-identify where possible).
2. **Security safeguards** matched to the classification: encryption in transit and at rest, access control and logging, separation from other clients' data, vulnerability management, independent assurance reports (for example SOC 2 Type II or ISO 27001), consistent with OSFI Guideline B-13 and STD-CLS-01.
3. **Locations** where data is stored, processed and accessed, including remote support and backups.
4. **Subcontractors** that touch the data, their locations, and how the third party oversees them.
5. **Incident handling**: how fast the third party will notify [Institution], and its own breach record.
6. **Privacy** for personal information: STD-PRV-01 §6.
7. **Integrity and foreign interference** (tier 1): the third party's ownership and control, ties to foreign governments, headquarters and operating locations (its own and its subcontractors'), its background checks for staff with data access, and its ability to resist undue influence and malicious activity (Integrity and Security principle 9).
8. **Resilience and portability** (tier 1): backup and recovery for [Institution]'s data, export formats, dependence on proprietary formats (lock-in), the effect of the provider failing (lock-out), and how data would be returned and deleted at exit.

The OPC's consultation guidance on assessing third-party service providers (September 2026, comments closed 2026-12-04) covers similar steps for personal information, including data flows, purposes such as model training, cross-border risk, lock-in and lock-out, and ongoing monitoring. Revisit this section when the OPC publishes the final version.

Record gaps, the residual risk and the business owner's acceptance. Tier 1 residual risk above appetite goes to the Chief Risk Officer.

## 4. Contract data provisions
Tier 1 and 2 contracts secure the outcomes in the [third-party data clause checklist](../../../templates/third-party-data-clause.md). Legal turns them into contract language. Where a provider uses standard terms that cannot be negotiated (B-10 §3.1), record the missing outcomes, compensating controls and the business owner's acceptance. Existing contracts are brought up to standard at renewal or on a dated remediation plan.

## 5. Subcontractors
5.1 Material subcontractors that touch [Institution] data are named before contract and recorded on the register.
5.2 The contract requires notice before a new material subcontractor gets data access, gives [Institution] the right to object or exit, and flows the data provisions down.
5.3 For tier 1, the third party shows how it monitors its subcontractors' data handling.

## 6. Records location and regulator access
6.1 Compliance keeps the list of records [Institution] must keep at its head office or elsewhere in Canada under its governing statute, and the conditions under which copies may be held abroad (for example whether the institution is exempt and must give OSFI immediate access).
6.2 A third party holding such records stores them only in the permitted locations, keeps them current to each business day where the statute requires, and can produce them to [Institution] and OSFI on request.
6.3 Records held by third parties are included in the retrieval test (STD-RET-01 §6). Target: the same as for records held in-house.

## 7. Oversight and incidents
7.1 The business owner monitors the third party's data handling against the contract at least annually for tier 1 (assurance reports, attestations, incidents, location changes, subcontractor changes).
7.2 Contracts set a notice time for incidents affecting [Institution] data short enough for [Institution] to meet the OSFI 24-hour advisory and its PIPEDA duties. Baseline: within 24 hours of the third party becoming aware; Restricted data and critical services: as soon as possible and no later than the time agreed with the CISO.
7.3 Third-party incidents are handled under PB-SHR-01, with PB-PRV-01 for personal information.

## 8. Exit and data return
8.1 Each tier 1 arrangement has an exit plan for planned exit (end of term, better provider) and stressed exit (provider failure, sudden termination, sanctions). The plan names: the data and records to come back, the format, the target time, who receives and reconciles them, how deletion at the provider and its subcontractors is confirmed, and the trigger events.
8.2 For cloud services, the plan addresses portability: export formats, dependence on proprietary services, and the ability to run in another region or provider.
8.3 Test tier 1 exit plans at least every 2 years (DGOS default; calibrate): baseline a desktop walk-through; enhanced a full data export loaded and reconciled.
8.4 At exit, the business owner gets written confirmation of return and deletion, records it on the register, and keeps it with the retention evidence (STD-RET-01 §5).

## 9. Data sharing agreements
9.1 Use a [data sharing agreement](../../../templates/data-sharing-agreement.md) for external data flows not covered by a service contract: outbound to partners, affiliates, industry bodies, researchers or buyers; inbound from data vendors or partners.
9.2 The data owner approves; Privacy reviews any personal information (consent or another lawful basis under PIPEDA principle 4.3, and de-identification where it fits); Legal reviews terms; the CISO reviews transfer security for Confidential or Restricted data.
9.3 Each agreement states the purpose, the data list (minimum needed), classification, permitted use and onward sharing, security, quality and timeliness expectations, retention and deletion, audit and breach notice, and an expiry date (no more than 3 years before review; DGOS default, calibrate).
9.4 The DGO keeps a data sharing log. Outbound transfers and APIs are mapped to an agreement or a service contract; unmapped flows are investigated.
9.5 Inbound data: confirm the provider's right to share it and any licence limits on use (including use in models, STD-AIM-01), and record its provenance (STD-MDL-02).

## 10. Consumer-driven banking
The Consumer-Driven Banking Act received royal assent on 2026-03-26, but most of its operative provisions are not yet in force and its regulations are not final, so the start dates for participating are not yet set (see [the tracking note](../../../frameworks/consumer-driven-banking.md)). OSFI's November 2026 amendment to B-10 already applies: for sharing under the framework, institutions rely on federal accreditation of the receiving participant instead of their own due diligence and contract, but still manage residual risks such as data integrity and cyber risk. When [Institution] starts participating:
10.1 Share only with participants that appear on the Bank of Canada's registry of accredited participants, checked at the time of sharing.
10.2 Keep the records the final regulations require (the proposed regulations included consent and authentication records and a five-year retention of compliance records); add them to the retention schedule.
10.3 Assess and monitor residual risks: integrity of data sent, API security and availability, customer authentication, and fraud.
10.4 Treat sharing to an unaccredited recipient, or without valid customer consent, as INC-SHR-01 (and INC-PRV-01 where personal information is involved).
CTL-SHR-007 stays dormant until then.

## 11. Concentration (enhanced)
Report each year the tier 1 critical data held by each provider and cloud region, including fourth parties where known. Where one provider or region holds critical data for several critical operations, the Chief Risk Officer agrees a tolerance and exit options.

## 12. Baseline and enhanced
See POL-08 §7.
