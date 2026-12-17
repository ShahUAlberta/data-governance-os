# BCBS 239 pack: risk data aggregation and risk reporting

| Field | Value |
|---|---|
| Framework | Basel Committee on Banking Supervision, *Principles for effective risk data aggregation and risk reporting* (2013) |
| Register entry | `BCBS-239` in [catalogue/frameworks.yaml](../catalogue/frameworks.yaml) |
| DGOS release | v0.5 (2026-12-17) |
| Status checked | 2026-12-17 |

This pack is a paraphrased guide, not the Basel text. Read the source before relying on it.

## 1. What it is and who it applies to
Fourteen principles in four groups: governance and infrastructure (1 and 2), risk data aggregation capabilities (3 to 6), risk reporting practices (7 to 11), and supervisory review (12 to 14, which are for supervisors, so DGOS has no requirements for them). Global systemically important banks were expected to comply from 2016. The latest formal Basel progress report is from November 2023; Newsletter 36 (January 2026) says governance, end-to-end lineage, ad hoc and crisis reporting and cross-border alignment remain hard, and that risk-based compensating controls are acceptable where gaps remain.

**In Canada:** the register treats BCBS 239 as expected of D-SIBs and good practice for other deposit-taking institutions. That wording is **unverified**: no current OSFI primary source setting out how OSFI applies the principles was found (searched 2026-12-06 and 2026-12-17). OSFI E-21 §4.7 independently expects architecture that can aggregate and trace the lineage of critical data, so most of this pack also supports E-21. Confirm the position with your Lead Supervisor.

## 2. Principle map
Run `python tools/dgos.py trace BCBS-239` for the live chain; this table is the reading guide.

| Principle | DGOS requirement | Controls | Where the rules are | Tier |
|---|---|---|---|---|
| 1 Governance | REQ-BCBS239-P1-01, P1-02 | CTL-GOV-001, CTL-GOV-002, CTL-RPT-004 | POL-01; STD-GOV-01; STD-RPT-01 §7 | Baseline |
| 2 Data architecture and IT infrastructure | REQ-BCBS239-P2-01, P2-02 | CTL-ARC-001, CTL-MDL-003, CTL-RMD-001 | STD-ARC-01; STD-MDL-03; POL-10 | Baseline |
| 3 Accuracy and integrity | REQ-BCBS239-P3-01, P3-02 | CTL-DQ-001, CTL-DQ-002, CTL-DQ-003, CTL-MDL-003, CTL-RPT-002 | POL-03; STD-DQ-01; STD-MDL-03 §4, §5; STD-RPT-01 §3, §5 | Baseline |
| 4 Completeness | REQ-BCBS239-P4-01 | CTL-MDL-001, CTL-DQ-003, CTL-ARC-001 | STD-MDL-01; STD-DQ-01 | Baseline |
| 5 Timeliness | REQ-BCBS239-P5-01 | CTL-RPT-001, CTL-RPT-003 | STD-RPT-01 §2, §3, §6 | Baseline |
| 6 Adaptability | REQ-BCBS239-P6-01 | CTL-RPT-003 | STD-RPT-01 §6 | Enhanced (baseline: annual exercise) |
| 7 Accuracy (reporting) | REQ-BCBS239-P7-01 | CTL-RPT-001 | STD-RPT-01 §2, §3 | Baseline |
| 8 Comprehensiveness | REQ-BCBS239-P8-01 | CTL-RPT-004 | STD-RPT-01 §4 | Enhanced |
| 9 Clarity and usefulness | REQ-BCBS239-P9-01 | CTL-RPT-004 | STD-RPT-01 §4 | Enhanced |
| 10 Frequency | REQ-BCBS239-P10-01 | CTL-RPT-001 | STD-RPT-01 §2 | Enhanced |
| 11 Distribution | REQ-BCBS239-P11-01 | CTL-RPT-001 | STD-RPT-01 §2 | Enhanced |
| 12 to 14 Supervisory review | none (supervisors' principles) | n/a | n/a | n/a |

**Baseline** (any deposit-taking institution): governance, architecture, lineage, accuracy, completeness and timeliness for critical reports. **Enhanced** (D-SIBs and complex institutions): all of principles 1 to 11, enterprise-wide, with crisis exercises and annual independent validation.

## 3. Annual self-assessment
Use [templates/bcbs239-self-assessment.csv](../templates/bcbs239-self-assessment.csv) (CTL-RPT-004). For each principle rate 0 (not in place) to 4 (operating and evidenced), cite the evidence (control test results, MET-MDL-03, MET-RPT-01 to 03), and record gaps with owners and dates. Feed it with:
- the latest DGOS maturity self-check results for the controls above ([docs/generated/maturity-selfcheck.md](../docs/generated/maturity-selfcheck.md));
- recipient feedback on risk reports (STD-RPT-01 §4.3);
- the latest ad hoc and crisis exercise (STD-RPT-01 §6);
- open lineage gaps (STD-MDL-03 §4.3) and high-risk EUCs without full controls (MET-RPT-02).

## 4. Common findings to test first
From Basel and other supervisors' reviews: incomplete end-to-end lineage; heavy reliance on EUCs and manual adjustments; ad hoc and crisis reports that take too long or cannot be reconciled; fragmented accountability for risk data; and data practices that are projects rather than business as usual.
