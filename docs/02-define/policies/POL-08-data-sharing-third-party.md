# POL-08 Data Sharing and Third-Party Data Policy

| Field | Value |
|---|---|
| Owner | Chief Data Officer, with the Head of Third-Party Risk Management |
| Approver | Executive Risk Committee |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Every 2 years, or on material change |
| Parent | POL-01 §3 principle 5 |
| Standards | STD-SHR-01 Third-Party Data and Data Sharing Standard |
| Controls | CTL-SHR-002, CTL-SHR-003, CTL-SHR-004, CTL-SHR-005, CTL-SHR-006, CTL-SHR-007 (also CTL-SHR-001 under POL-09 and CTL-PRV-006 under POL-05) |
| Supports (data side) | REQ-OSFI-B10-1.2.2-01, -2.2.1-01, -2.2.1-02, -2.2.2-01, -2.2.3-01, -2.2.4-01, -2.3.2-01, -2.3.2-02, -2.3.3-01, -2.3.5-01, -2.4.2-01; REQ-OSFI-IS-9-01; REQ-DMBOK-DII-01; REQ-PIPEDA-4.3-01 |

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Purpose
Make sure [Institution]'s data stays protected, available and under its control when a third party holds, processes or receives it, and when data is shared with or obtained from outside parties. OSFI Guideline B-10 holds the institution accountable for risks in third-party arrangements as if it performed the activity itself; the Integrity and Security Guideline (principle 9) expects equivalent and proportional measures for third parties; PIPEDA keeps the institution accountable for personal information it transfers for processing. This policy sets the data side of third-party risk management. It works inside the enterprise third-party risk management framework and does not replace it.

## 2. Scope
- **Third parties with data access:** service providers, cloud and technology providers, outsourcers, vendors of models and AI services, and their subcontractors, that store, process, access, transmit or receive [Institution] data.
- **External data sharing:** data shared with partners, affiliates outside the regulated entity, industry bodies, researchers or data buyers, and data obtained from external sources, where no service contract covers the flow.
- **Consumer-driven banking:** data shared at a customer's direction with other participating entities (banks listed in the schedule to the Act, and accredited entities), once [Institution] takes part in the federal framework.

Out of scope: regulatory submissions (covered by STD-RPT-01), and disclosures required by law, such as court orders and production orders. Legal approves and records each of those before data leaves.

## 3. Definitions
- **Data access tier:** the tier set for each third party by the data it can reach (STD-SHR-01 §1). Tier 1: Restricted data, critical data, or large volumes of Confidential data or personal information, or a high-risk or critical arrangement under OSFI Guideline B-10. Tier 2: other Confidential data or personal information. Tier 3: Internal or Public data only.
- **Data provisions:** the contract outcomes in the [third-party data clause checklist](../../../templates/third-party-data-clause.md).
- **Data sharing agreement:** an agreement for an external data flow that is not covered by a service contract ([template](../../../templates/data-sharing-agreement.md)).

## 4. Principles
1. **Accountability stays with us.** Outsourcing a process does not outsource accountability for the data.
2. **Know who has our data.** Every third party with data access is on the register with its tier, data, locations and subcontractors.
3. **Diligence matches access.** The deeper the data access, the deeper the due diligence and the stronger the contract, including foreign interference factors.
4. **Contract before data.** No tier 1 or tier 2 third party receives data before the data provisions are in contract or an approved remediation plan exists.
5. **We can always get our data back.** Records stay where the law allows, can be produced to us and OSFI, and come back in a usable form when the arrangement ends.
6. **Share with purpose.** External sharing has a stated purpose, the minimum data, an owner's approval and an expiry.

## 5. Requirements
5.1 The Head of Third-Party Risk Management keeps the third-party data register and tiers each arrangement before contract and on material change (CTL-SHR-002).
5.2 Data due diligence follows STD-SHR-01 §3, scaled to tier, and is repeated on the tier's cycle (CTL-SHR-002).
5.3 Tier 1 and 2 contracts contain the data provisions (CTL-SHR-003). Vendor model and AI contracts also use the model data clause (CTL-SHR-001). Contracts with providers that process personal information meet STD-PRV-01 §6 (CTL-PRV-006).
5.4 Records [Institution] must keep are held in Canada or as the governing statute allows, kept current, and producible to the institution and OSFI (CTL-SHR-004).
5.5 Tier 1 arrangements have a tested data exit plan (CTL-SHR-005).
5.6 External data sharing outside a service contract uses an approved data sharing agreement and is logged (CTL-SHR-006).
5.7 Consumer-driven banking data is shared only with participating entities whose status on the Bank of Canada registry allows them to receive the data, with residual risks identified, assessed and mitigated (CTL-SHR-007; STD-SHR-01 §10).
5.8 Third-party data incidents and unauthorised sharing are handled under INC-SHR-01 and [PB-SHR-01](../../06-respond/playbooks/PB-SHR-01-third-party-data-incident.md).

## 6. Accountabilities
| Role | Accountability |
|---|---|
| Executive Risk Committee | Approves this policy; receives tier 1 and concentration reporting |
| Chief Data Officer | Owns this policy and STD-SHR-01 |
| Head of Third-Party Risk Management | Register, tiering, due diligence process, contract checklist |
| Business owner of the arrangement | Day-to-day oversight of the third party; exit plan |
| Data owners | Approve the data a third party may access; approve data sharing agreements |
| Chief Information Security Officer | Security due diligence and residual cyber risk |
| Chief Privacy Officer | Privacy due diligence for personal information (STD-PRV-01 §6) |
| Chief Compliance Officer | Records location and regulator access |
| Legal | Contract language for the data provisions and agreements |
| Internal Audit | Independent assurance |

## 7. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Register | Tier 1 and 2 third parties with data classes and locations | All third parties, with subcontractors and data flows mapped to the data store register |
| Contracts | Data provisions in all new tier 1 and 2 contracts; existing ones at renewal | Remediation of existing contracts on a dated plan |
| Exit | Tier 1 exit plans, desktop test at least every 2 years (DGOS default; calibrate. OSFI Guideline B-10 asks for regular reviews and sets no test interval) | Full data export and reconcile test for tier 1 |
| Concentration | Check before a new tier 1 contract; report tier 1 critical data by provider each year | Map concentration by cloud region and fourth party, with tolerance limits |

## 8. Exceptions
Exceptions follow POL-01 §6. An exception to the data provisions for a tier 1 third party needs the Chief Data Officer's and the Chief Risk Officer's approval and a dated plan.
