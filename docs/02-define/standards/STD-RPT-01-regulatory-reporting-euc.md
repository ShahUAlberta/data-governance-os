# STD-RPT-01 Regulatory Reporting and End-User Computing Standard

| Field | Value |
|---|---|
| Parent policy | POL-03 |
| Approver | Data Owner Council, after Finance (regulatory reporting) and the Chief Risk Officer agree |
| Status | Draft v0.2 (revised 2027-01-02) |
| Review cycle | Annual, after any restatement, or after a crisis reporting exercise that finds material gaps |
| Controls | CTL-RPT-001, CTL-RPT-002, CTL-RPT-003, CTL-RPT-004, CTL-RPT-005, CTL-DQ-003 |
| Supports | REQ-BCBS239-P1-01, -P1-02, -P3-01, -P3-02, -P5-01, -P6-01, -P7-01, -P8-01, -P9-01, -P10-01, -P11-01; REQ-OSFI-B15-1.3-01, -1.3-02, -2.4-01 (s.9) |

This standard sets how [Institution] governs the data behind regulatory returns and risk reports to the board and senior management, including the spreadsheets and other end-user computing (EUC) tools used to produce them. It turns BCBS 239 principles 1, 3 and 5 to 11 into checkable rules. Principle 4 (completeness) is in STD-MDL-01 and STD-DQ-01. The [BCBS 239 pack](../../../frameworks/bcbs-239.md) shows which section or document covers each of principles 1 to 11.

## 1. Scope
- **Critical reports:** every regulatory return filed with OSFI or another authority, and every risk report to the Board Risk Committee, the Executive Risk Committee or another senior management risk committee.
- **EUC:** any spreadsheet, database, script, notebook or low-code tool built or run outside controlled IT systems that transforms, aggregates or adjusts data for a critical report.

## 2. Report inventory
The report inventory (owned by Finance for regulatory returns and Risk for risk reports, consolidated by the DGO) lists for each critical report:
1. Report ID, name, recipient (regulator or committee) and report owner.
2. Frequency for normal times and for stress, approved by the receiving committee for risk reports, and the deadline. Frequency rises in stress, and the committee sets by how much (BCBS 239 principle 10).
3. Accuracy requirement: the tolerance for each key figure, and the approximations allowed (principle 7).
4. The CDEs behind it (STD-MDL-01) and the data dictionary (STD-MDL-03 §5).
5. EUCs on its path (§5).
6. Approved distribution list and classification (principle 11).

## 3. Production and attestation
3.1 Each run reconciles key figures to source and to the general ledger where applicable, with breaks explained before sign-off (CTL-DQ-003).
3.2 The report owner attests, before submission or distribution, that the report: meets its accuracy requirement, is complete for its scope, was produced on time, discloses any approximation or known data limitation, and used only inventoried EUCs (CTL-RPT-001).
3.3 Manual adjustments are logged with reason, approver and effect on the figure. Adjustments that repeat, and small ones that add up, get an owner and a step to reduce them. Each critical report lists its manual steps.
3.4 A late, inaccurate or restated report is handled as INC-DQ-02 ([PB-DQ-02](../../06-respond/playbooks/PB-DQ-02-regulatory-report-error.md)).

## 4. Content of risk reports
4.1 Board and senior management risk reports cover every material risk in the enterprise risk taxonomy, in proportion to the institution's size and risk profile, with a forward-looking view (principle 8).
4.2 Reports state what decision or oversight they support, lead with exceptions and trends, and separate data from commentary. Each report carries its data date, sources and any data-quality caveat (principle 9; naming the sources and caveats is a DGOS rule).
4.3 At least annually (DGOS default; calibrate), recipients are asked whether the reports give them what they need; the results feed the self-assessment (§7).

## 5. End-user computing
5.1 **Inventory.** Report owners list every EUC on a critical report's path, with owner, purpose, inputs, outputs and users.
5.2 **Risk rating.** Each EUC is rated high, medium or low by materiality of the figures it touches, complexity, and how often it changes. An EUC that produces or adjusts a figure in a regulatory return or a board risk report is high.
5.3 **Controls by rating.**

| Control | High | Medium | Low |
|---|---|---|---|
| Named owner and documented purpose | ● | ● | ● |
| Stored in a controlled location with backup | ● | ● | ● |
| Version control and change log | ● | ● | ○ |
| Change access restricted to named users | ● | ● | ○ |
| Logic documented (inputs, steps, outputs; a short form is enough for low) | ● | ● | ● |
| Independent review of each change before use | ● | ○ | |
| Input-to-output reconciliation each run | ● | ○ | |
| Replacement plan or accepted-risk decision | ● | | |
| Reason for the tool, how critical it is, and steps to reduce its impact | ● | ● | ● (one line is enough) |

● required · ○ recommended

5.4 High-risk EUCs are reviewed for replacement by a controlled system at least annually (DGOS default; calibrate); the data owner or report owner either funds replacement or accepts the risk for at most 12 months (DGOS default; calibrate).

## 6. Ad hoc and crisis reporting
6.1 The Chief Risk Officer keeps a list of likely ad hoc and crisis requests (for example exposure to a named counterparty, sector or country across the group; liquidity position intraday; concentration under a market shock) with a target production time and accuracy tolerance for each.
6.2 At least one exercise a year (DGOS default; calibrate. Basel SRP36.60 says routinely) asks for reports from that list, or a new request, and includes a stress or crisis request, without advance notice to the producers. Time, accuracy against later reconciled figures and manual steps are recorded; gaps get owners and dates. If a critical report misses its target time or tolerance, it is tested again (CTL-RPT-003).

## 7. Self-assessment and validation
Each year (DGOS default; calibrate) the Chief Risk Officer, with the CDO, completes the BCBS 239 self-assessment in the [pack](../../../frameworks/bcbs-239.md), including recipient feedback (§4.3), exercise results (§6) and lineage coverage (MET-MDL-03). The assessment compares the main risk reports with the risk taxonomy (§4.1), and every gap and every poor rating gets an action with an owner and date. An independent second-line function that did not prepare the self-assessment validates it, using people with IT, data and reporting skills, and separately from audit work. Internal Audit reviews that validation. Results and remediation go to the Board Risk Committee (CTL-RPT-004, MET-RPT-07). The Board Risk Committee and senior management approve this standard and the resources for it each year. The effect of acquisitions, new products and major system changes on risk data is assessed before the decision.

## 8. Baseline and enhanced
| Topic | Baseline | Enhanced |
|---|---|---|
| Principles in scope | Governance, architecture, lineage, accuracy, completeness and timeliness (principles 1 to 5, 7) for critical reports | All principles 1 to 11, enterprise-wide |
| Self-assessment | All principles 1 to 11, every year (DGOS default; calibrate). Principles 6 and 8 to 11 are rated, and have no target in this tier | Same, with targets for all principles |
| Crisis exercise | Annual (DGOS default; calibrate. Basel SRP36.60 asks for routine testing and sets no interval), from the request list | Semi-annual (DGOS default; calibrate), including an unannounced new request and stressed frequency |
| EUC | High-risk controls and annual replacement review (DGOS default; calibrate) | All EUCs on critical paths fully controlled; reduction target set by the ERC |
| Validation | Every year, by an independent second-line function (DGOS default; calibrate) | Same |

## 9. Climate risk and disclosure data (OSFI Guideline B-15)
Applies to every federally regulated financial institution in scope of B-15 (all except foreign bank branches), in both tiers: if B-15 covers you, this section is baseline. A smaller institution can apply it in a simpler form. DGOS assumes that the Chief Risk Officer and Finance own the response to B-15, its disclosure timetable and the climate risk framework. Under B-15, Senior Management is accountable overall. This section sets the data rules they rely on (CTL-RPT-005).

OSFI's expectations are in B-15 Chapter 1, items 7 to 10, and Chapter 2, items 13, 21, 24 and 28. The inventory, owners, approvals, replacement plans, target times, ledger reconciliation and thresholds here are DGOS defaults to calibrate. This section does not cover everything in B-15. See B-15 itself for scenario analysis, the 180-day limit for disclosure and the archive of past disclosures. OSFI's yearly Climate Risk Returns are regulatory returns, so list them in the report inventory (§2).

9.1 **Inventory.** Climate data is in the CDE inventory with owners and stewards: physical risk data (for example asset and collateral locations, hazard scores), transition risk data (for example counterparty emissions by scope, sector classifications) and the exposures they attach to.
9.2 **Sources and proxies.** Each climate CDE records its source: counterparty-reported, measured, vendor-estimated or proxy. Every proxy (for example sector-average emission factors) has a documented method, an owner's approval, the share of exposure it covers and a plan to replace it with reported data; the share on reported data is tracked each year (MET-RPT-05). The institution understands and records the data, method, assumptions and limits of external climate models and vendor data sets (for AI and other models, see also STD-AIM-01 §10).
9.3 **Aggregation.** Climate exposure can be aggregated by geography, sector, product and counterparty within a target time set by the Chief Risk Officer; this request is on the ad hoc and crisis list in §6.
9.4 **Disclosure data.** Disclosed climate figures use data consistent with the data used for risk and investment decisions, reconcile to the general ledger or risk system for exposure totals, can be traced to source (MET-RPT-06), and explain data limits and the changes between periods, with the reasons (change in risk, method, data or presentation) and the effect on comparison with earlier periods. Disclosure data goes through internal governance and controls that are the same as, or substantially like, those for financial reporting, and the controls are tested on the same basis; the disclosure is a critical report under §2.
9.5 **Quality rules.** The STD-DQ-01 dimensions for "regulatory reporting" apply to climate disclosure CDEs, with thresholds set by the owner given the known data limits (DGOS default; these replace the STD-DQ-01 level for regulatory reporting).
9.6 **Limits and targets.** The climate risk metrics, limits, indicators and targets the institution sets are monitored and reported internally, with the data behind them in the inventory.
