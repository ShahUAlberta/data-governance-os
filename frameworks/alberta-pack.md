# Alberta jurisdiction pack (PIPA)

| Field | Value |
|---|---|
| Framework | Alberta Personal Information Protection Act (PIPA) and PIPA Regulation |
| Register entry | `AB-PIPA` (`applicable: false` by default) |
| Who it is for | Provincially regulated private-sector institutions in Alberta, chiefly Alberta credit unions. Not ATB Financial (a provincial Crown corporation under Alberta's public-sector access and privacy law) and not federally regulated institutions, which follow PIPEDA |
| Status checked | 2026-12-18 (in force; reform consulted on in early 2026, no amending bill found) |

DGOS's core is written for federally regulated institutions under PIPEDA. This pack adds the points where Alberta's private-sector law asks for something different or more specific. It changes no core document: the institution switches the pack on, and the validator then holds it to the extra requirements. Requirement summaries are paraphrased; read the Act and the Office of the Information and Privacy Commissioner of Alberta (OIPC) guidance before relying on them. This is not legal advice.

## 1. Switch it on
1. Confirm with Legal that the institution's activity is under PIPA (provincially incorporated, collecting and using personal information in Alberta) and which activities, if any, stay under PIPEDA (for example cross-border disclosures for consideration).
2. In `catalogue/frameworks.yaml`, set `AB-PIPA` to `applicable: true`. Run `python tools/dgos.py validate`: it must show 0 errors, because every `REQ-ABPIPA-` requirement is already mapped to a control.
3. Make the document changes in §3, then run `python tools/dgos.py generate` so the crosswalk shows PIPA.
4. If the institution is also a deposit-taking institution under Alberta's credit union legislation, ask whether its prudential regulator expects OSFI-style data risk practices; DGOS's OSFI content then serves as good practice rather than obligation.

## 2. Requirement map

| Requirement | PIPA reference | What is different from PIPEDA | DGOS controls |
|---|---|---|---|
| REQ-ABPIPA-5-01 | s.5(3), s.6 | Similar accountability; policies must be written and available on request | CTL-PRV-002 |
| REQ-ABPIPA-13.1-01 | s.6(2), s.13.1 | **Specific:** policies must name the countries and purposes for any service provider outside Canada, and individuals must be told how to get that information and whom to ask | CTL-PRV-006 |
| REQ-ABPIPA-28-01 | s.28 | **Longer clock:** 45 days to answer an access request (PIPEDA: 30 days). DGOS keeps the shorter internal target | CTL-PRV-005 |
| REQ-ABPIPA-33-01 | s.33 | Similar | CTL-DQ-001 |
| REQ-ABPIPA-34-01 | s.34 | Similar ("reasonable security arrangements") | CTL-CLS-004, CTL-CLS-005 |
| REQ-ABPIPA-34.1-01 | s.34.1; Reg. s.19 | **Different recipient and content:** notice goes to the Alberta Commissioner, without unreasonable delay, even if one person is affected; failing to notify is an offence | CTL-PRV-001 |
| REQ-ABPIPA-37.1-01 | s.37.1; Reg. s.19.1 | **Different trigger:** the Commissioner may require notice to individuals; notice is direct unless the Commissioner authorises otherwise; OIPC encourages notifying without waiting | CTL-PRV-001 |
| REQ-ABPIPA-35-01 | s.35 | Similar: keep only as long as reasonably needed, then destroy or anonymise | CTL-RET-001 |

Section numbers and headings were confirmed against the King's Printer consolidation of the Act on 2026-12-18.

## 3. Document changes when the pack is on
- **[PB-PRV-01](../docs/06-respond/playbooks/PB-PRV-01-privacy-breach.md) and [PRC-PRV-01](../docs/03-implement/PRC-PRV-01-rrosh-assessment.md):** in the notification check, add "Alberta PIPA: notify the OIPC Alberta (online form) if a reasonable person would consider there is a real risk of significant harm". Prepare the Regulation s.19 content (circumstances, date or period, information involved, risk assessment, number of people at risk, steps to reduce harm, steps to notify individuals, contact person). Notify individuals directly with the s.19.1 content unless the Commissioner authorises otherwise.
- **[Privacy breach register](../templates/privacy-breach-register.csv):** add columns for "OIPC Alberta notified (date)" and "Commissioner direction on notice to individuals".
- **[STD-PRV-01](../docs/02-define/standards/STD-PRV-01-personal-information-handling.md):** record the service-provider-outside-Canada notice (countries, purposes, contact) in the published privacy policy; set the access response clock to the shorter of the internal target and 45 days.
- **[Third-party data register](../templates/third-party-data-register.csv):** use the data location column to drive the s.13.1 notice.
- **[Retention schedule](../templates/retention-schedule.csv):** confirm personal information classes follow s.35, alongside FINTRAC rules where they apply.

## 4. Reform watch
Alberta consulted in early 2026 on modernising PIPA, building on a 2025 legislative committee report. Proposals discussed include administrative penalties, rules for minors' information, contractual duties for service providers, treatment of de-identified data and notice of automated decision-making. No amending bill had been introduced when this pack was checked. The register's `review_by` date (2027-06-30) prompts the next check under [PRC-GOV-01](../docs/07-improve/PRC-GOV-01-regulatory-change.md).

## Sources
- Government of Alberta, PIPA overview and organisation responsibilities pages.
- OIPC Alberta, *Guidance for Notifying the OIPC about a Privacy Breach under PIPA* (April 2024).
- Government of Alberta, PIPA comparison document (2010) for s.5, s.6 and s.13.1.
- Alberta King's Printer, consolidated *Personal Information Protection Act*, SA 2003, c P-6.5 (table of contents, checked 2026-12-18).
