# BCBS 239 pack: risk data aggregation and risk reporting

| Field | Value |
|---|---|
| Framework | Basel Committee on Banking Supervision, *Principles for effective risk data aggregation and risk reporting* (2013) |
| Register entry | `BCBS-239` in [catalogue/frameworks.yaml](../catalogue/frameworks.yaml) |
| DGOS release | v0.5 (2026-12-17) |
| Status checked | 2027-01-01 |

This pack is a paraphrased guide, not the Basel text. Read the source before relying on it.

## 1. What it is and who it applies to
Fourteen principles in four groups: governance and infrastructure (1 and 2), risk data aggregation capabilities (3 to 6), risk reporting practices (7 to 11), and supervisory review (12 to 14, which are for supervisors, so DGOS has no requirements for them). Global systemically important banks were expected to comply from 2016, or within three years of being named if that was in 2016 or later (SRP90.1). RBC was named in 2017 and TD in 2019. The latest formal Basel progress report is from November 2023; Newsletter 36 (January 2026) says governance, end-to-end lineage, ad hoc and crisis reporting and cross-border alignment remain hard, and suggests that banks consider compensating controls where gaps remain (information only, not new guidance). Principles 12 to 14 give banks no duties here, but be ready for short-notice data requests and for requests to see validation and audit reports. The Basel consolidated guidelines (RMA10, launched in 2026) say the principles are a minimum standard for systemically important banks and guidelines for other banks. The first part is not new: SRP36 has applied to systemically important banks since 2019-12-15.

**In Canada:** No OSFI guideline adopting BCBS 239 as a whole was found, for D-SIBs or for smaller banks (searched 2027-01-01). But OSFI has said, in its 2024 report with FCAC on AI, that it directs financial institutions to adopt the principles. The report does not say which institutions, or how. Also on the record:
- The Basel text strongly suggests that supervisors apply the principles to D-SIBs (SRP90.2), and both SRP36 and the Basel consolidated guidelines (RMA10) apply them to systemically important banks.
- OSFI's 2022 implementation note on operational risk capital data expects institutions using the standardized approach to apply the RDARR principles to that data. OSFI's Assessment Tool for that data is built on principles 1 to 11.
- OSFI Guideline E-21 §4.7 separately expects architecture that can aggregate and trace the lineage of critical data, so the governance, data quality, architecture and lineage controls in this pack also support E-21.

DGOS puts all principles (1 to 11) in the enhanced tier (D-SIBs and complex institutions). Principles 1 to 5 and 7 are also in the baseline, for critical reports. The rest is good practice for others. Confirm your institution's position with your Lead Supervisor.

## 2. Principle map
Run `python tools/dgos.py trace BCBS-239` for the live chain; this table is the reading guide.

| Principle | DGOS requirement | Controls | Where the rules are | Tier |
|---|---|---|---|---|
| 1 Governance | REQ-BCBS239-P1-01, P1-02 | CTL-GOV-001, CTL-GOV-002, CTL-RPT-004, CTL-ARC-001 | POL-01; STD-GOV-01; STD-RPT-01 §7; STD-ARC-01 | Baseline |
| 2 Data architecture and IT infrastructure | REQ-BCBS239-P2-01, P2-02 | CTL-ARC-001, CTL-MDL-003, CTL-RMD-001, CTL-OWN-001, CTL-RPT-003, CTL-OPS-001 | STD-ARC-01; STD-MDL-03; POL-10 | Baseline |
| 3 Accuracy and integrity | REQ-BCBS239-P3-01, P3-02 | CTL-DQ-001, CTL-DQ-002, CTL-DQ-003, CTL-MDL-003, CTL-RPT-002 | POL-03; STD-DQ-01; STD-MDL-03 §4, §5; STD-RPT-01 §3, §5 | Baseline |
| 4 Completeness | REQ-BCBS239-P4-01 | CTL-MDL-001, CTL-DQ-003, CTL-ARC-001 | STD-MDL-01; STD-DQ-01; STD-ARC-01 (A4); STD-RPT-01 §3 | Baseline in part (industry, region and asset type are in the enhanced tier) |
| 5 Timeliness | REQ-BCBS239-P5-01 | CTL-RPT-001, CTL-RPT-003 | STD-RPT-01 §2, §3, §6 | Baseline |
| 6 Adaptability | REQ-BCBS239-P6-01 | CTL-RPT-003 | STD-RPT-01 §6 | Enhanced (baseline: annual exercise) |
| 7 Accuracy (reporting) | REQ-BCBS239-P7-01 | CTL-RPT-001, CTL-DQ-001, CTL-DQ-003 | STD-RPT-01 §2, §3 | Baseline |
| 8 Comprehensiveness | REQ-BCBS239-P8-01 | CTL-RPT-004 | STD-RPT-01 §4 | Enhanced |
| 9 Clarity and usefulness | REQ-BCBS239-P9-01 | CTL-RPT-004 | STD-RPT-01 §4 | Enhanced |
| 10 Frequency | REQ-BCBS239-P10-01 | CTL-RPT-001, CTL-RPT-003 | STD-RPT-01 §2 | Enhanced |
| 11 Distribution | REQ-BCBS239-P11-01 | CTL-RPT-001 | STD-RPT-01 §2 | Enhanced |
| 12 to 14 Supervisory review | none (supervisors' principles) | n/a | n/a | n/a |

How to read the Controls column: a control covers all or part of the principle. Where several are listed, read their tests together. One passed control does not show that the principle is met.

Principle 6: DGOS tests ad hoc and crisis requests. It does not test how fast data and reports adapt to new business or new rules.

**Baseline** (any deposit-taking institution): governance, architecture, lineage, accuracy, completeness and timeliness for critical reports. **Enhanced** (D-SIBs and complex institutions): all of principles 1 to 11, enterprise-wide, with crisis exercises twice a year. Both tiers: independent validation every year (DGOS default; calibrate).

The baseline tier is a DGOS choice. Basel has none. Institutions using the standardized approach for operational risk apply all eleven principles to that capital data (OSFI, 2022).

## 3. Annual self-assessment
Use [templates/bcbs239-self-assessment.csv](../templates/bcbs239-self-assessment.csv) (CTL-RPT-004). For each principle, give a rating from 0 to 4 on the scale of the DGOS maturity self-check (0 not in place, 1 designed, 2 operating, 3 operating with evidence, 4 enhanced). This is a DGOS scale, not Basel's. Cite the evidence (control test results, MET-MDL-03, MET-RPT-01 to 04), and record gaps with owners and dates. Feed it with:
- the latest DGOS maturity self-check results for the controls above ([docs/generated/maturity-selfcheck.md](../docs/generated/maturity-selfcheck.md));
- recipient feedback on risk reports (STD-RPT-01 §4.3);
- the latest ad hoc and crisis exercise (STD-RPT-01 §6);
- open lineage gaps (STD-MDL-03 §4.3) and high-risk EUCs without full controls (MET-RPT-02).

## 4. Common findings to test first
From Basel and other supervisors' reviews: incomplete end-to-end lineage; heavy reliance on EUCs and manual adjustments; ad hoc and crisis reports that take too long, or rest on risk data that is hard to reconcile; fragmented accountability for risk data; and treating the work as finished, when Basel says adopting the principles "is not a static process" (2023 progress report, s.2.3).
