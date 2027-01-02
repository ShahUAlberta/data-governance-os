# Alberta jurisdiction pack (PIPA)

| Field | Value |
|---|---|
| Framework | Alberta Personal Information Protection Act (PIPA) and PIPA Regulation |
| Register entry | `AB-PIPA` (`applicable: false` by default) |
| Who it is for | Provincially regulated private-sector institutions in Alberta, chiefly Alberta credit unions. Also ATB Financial and its subsidiaries (PIPA Regulation s.2; an ATB record stays under Alberta's public-sector access and privacy laws only if it relates to a non-arm's length transaction between the Government of Alberta and another party: Access to Information Act s.4(1)(x), Protection of Privacy Act s.3(1)(u)). Not banks, including federal credit unions, which follow PIPEDA. Federally regulated insurers and trust companies: the Alberta Commissioner has applied PIPA to them for personal information collected in Alberta (for example decisions P2021-ND-283 and P2010-ND-008). PIPEDA applies when the information crosses the Alberta border. No court ruling on this point was found, so confirm with Legal |
| Status checked | 2027-01-02 (in force; reform consulted on in early 2026, no amending bill found) |

DGOS's core is written for federally regulated institutions under PIPEDA. This pack adds the points where Alberta's private-sector law asks for something different or more specific. The pack does not change core documents for you. Switch it on, then make the changes in section 3. The validator checks only that each PIPA requirement is linked to a control. Requirement summaries are paraphrased; read the Act and the Office of the Information and Privacy Commissioner of Alberta (OIPC) guidance before relying on them. This is not legal advice.

This pack covers eight points from Alberta's private-sector law. It is not a full list. Read the Act itself on consent, notice when collecting, employee information, refusing access, corrections and fees.

## 1. Switch it on
1. Confirm with Legal that the institution is an organization under PIPA (s.1 and s.4) and is not a federal work, undertaking or business, such as a bank. Ask which activities, if any, stay under PIPEDA (for example personal information that crosses the Alberta border).
2. In `catalogue/frameworks.yaml`, set `AB-PIPA` to `applicable: true`. Run `python tools/dgos.py validate`: it must show 0 errors, because every `REQ-ABPIPA-` requirement is already mapped to a control.
3. Make the document changes in §3, then run `python tools/dgos.py generate`. The regulatory horizon then shows PIPA as applicable. The crosswalk lists PIPA whether the pack is on or off.
4. If the institution is also a deposit-taking institution under Alberta's credit union legislation, ask whether its prudential regulator expects OSFI-style data risk practices; DGOS's OSFI content then serves as good practice rather than obligation. Check the regulator's own standards first (Credit Union Deposit Guarantee Corporation, Standards of Sound Business and Financial Practices).

## 2. Requirement map

| Requirement | PIPA reference | What is different from PIPEDA | DGOS controls |
|---|---|---|---|
| REQ-ABPIPA-5-01 | s.5(3), s.6 | Similar. Written information about the policies must be available on request (s.6(3)) | CTL-PRV-002 |
| REQ-ABPIPA-13.1-01 | s.6(2), s.13.1 | **Specific:** policies must name the countries and purposes for any service provider outside Canada. People whose information was collected with consent must be told, before or when it is collected by or transferred to that provider, how to get written information about this and whom to ask | CTL-PRV-002, CTL-PRV-006 |
| REQ-ABPIPA-28-01 | s.28 | **Longer clock:** 45 days to answer a written request for access or a correction (PIPEDA: 30 days). The 45 days start when the office named for requests receives the written request. If no office is named, they start when any office receives it (Regulation s.8). DGOS keeps the shorter internal target. **Own rules for more time:** see s.31, for access requests only | CTL-PRV-005 |
| REQ-ABPIPA-33-01 | s.33 | Similar | CTL-DQ-001, CTL-DQ-002, CTL-PRV-005 |
| REQ-ABPIPA-34-01 | s.34 | Similar ("reasonable security arrangements") | CTL-CLS-001, CTL-CLS-004, CTL-CLS-005, CTL-PRV-006, CTL-RET-002 |
| REQ-ABPIPA-34.1-01 | s.34.1; Reg. s.19 | **Different recipient and content:** notice goes to the Alberta Commissioner, in writing and without unreasonable delay, with the eight items in Regulation s.19. As under PIPEDA, one person at risk is enough, and failing to notify is an offence. Alberta's offence does not say "knowingly", and acting reasonably is a defence (s.59) | CTL-PRV-001 |
| REQ-ABPIPA-37.1-01 | s.37.1; Reg. s.19.1 | **Different trigger:** the Commissioner may require notice to individuals; notice is direct unless the Commissioner authorises otherwise; OIPC encourages notifying without waiting | CTL-PRV-001 |
| REQ-ABPIPA-35-01 | s.35 | Similar: keep only as long as reasonably needed, then destroy or anonymise | CTL-RET-001, CTL-RET-002 |

Section numbers were confirmed against the King's Printer consolidation of the Act on 2026-12-18, and read again in the CanLII copy of the Act on 2027-01-02. Some titles in the catalogue are short forms of the Act's headings.

## 3. Document changes when the pack is on
- **[PB-PRV-01](../docs/06-respond/playbooks/PB-PRV-01-privacy-breach.md) and [PRC-PRV-01](../docs/03-implement/PRC-PRV-01-rrosh-assessment.md):** in the notification check, add "Alberta PIPA: if a reasonable person would consider there is a real risk of significant harm, notify the OIPC Alberta (online form) without unreasonable delay. Do not wait for every detail." Prepare the Regulation s.19 content (circumstances, date or period, information involved, risk assessment, number of people at risk, steps to reduce harm, steps to notify individuals, contact person). Notify individuals directly with the s.19.1 content unless the Commissioner authorises otherwise.
- **[Privacy breach register](../templates/privacy-breach-register.csv):** add columns for "OIPC Alberta notified (date)" and "Commissioner direction on notice to individuals".
- **[STD-PRV-01](../docs/02-define/standards/STD-PRV-01-personal-information-handling.md):**
  - **Service providers outside Canada:** for each one, name the countries and the purposes in the privacy policy (s.6(2)). Where information was collected with consent, tell the person, before or when it is collected by or transferred to such a provider, how to get this written information and who can answer questions (s.13.1). A simple way: put these two lines in every notice at collection, and send them to existing customers before a first transfer.
  - **Requests for access or a correction:** set the access response clock to the shorter of the internal target and 45 days from receipt of the written request (s.28). Name one office for requests, publish its address and how to send a request, and have other offices forward requests to it as quickly as possible. The 45 days then start when that office receives the request. If no office is named, they start when any office receives it (Regulation s.8). For more time, follow s.31 of the Act, not PIPEDA.
- **[Third-party data register](../templates/third-party-data-register.csv):** before a provider gets personal information, look at `storage_locations`, `processing_and_access_locations`, `subcontractor_locations` and the provider's own country. If any of them is outside Canada, check in the personal information inventory if the information was collected with consent. If it was, give the s.13.1 notice first.
- **[Retention schedule](../templates/retention-schedule.csv):** confirm personal information classes follow s.35, alongside FINTRAC rules where they apply.

## 4. What to add to the control tests when the pack is on
- **CTL-PRV-001, reports:** confirm that each reportable breach went to the Information and Privacy Commissioner of Alberta, in writing and without unreasonable delay, with the eight items in Regulation s.19. Evidence: a copy of each notice.
- **CTL-PRV-001, notices to individuals:** where the Commissioner required notice, confirm that it was given in the time and on the terms set, directly, and with the five items in Regulation s.19.1, unless the Commissioner allowed another way.
- **CTL-PRV-002:** confirm that the privacy policy names the countries and purposes for each service provider outside Canada (s.6(2)). Confirm that people whose information was collected with consent were told, before or when it was collected by or transferred to such a provider, how to get that information and whom to ask (s.13.1).
- **CTL-PRV-005:** confirm that the 45 days were counted from the day the office named for requests got the written request, or from the first receipt by any office if none is named (Regulation s.8). Confirm that more time was taken only for the reasons in s.31, with a notice that gives the reason, the new time and the right to ask for a review. Confirm that written requests for a correction were answered within 45 days.

## 5. Reform watch
Alberta consulted in early 2026 on modernising PIPA, building on a 2025 legislative committee report. Proposals discussed include administrative penalties, rules for minors' information, contractual duties for service providers, treatment of de-identified data and notice of automated decision-making. No amending bill was found on 2027-01-02, in the text of all 64 public bills of the Legislature's current session. The next check is due by 2027-06-30, the register's `review_by` date ([PRC-GOV-01](../docs/07-improve/PRC-GOV-01-regulatory-change.md) §4).

## Sources
- Government of Alberta, PIPA overview and organisation responsibilities pages.
- OIPC Alberta, *Guidance for Notifying the OIPC about a Privacy Breach under PIPA* (April 2024).
- Government of Alberta, PIPA comparison document (2010) for s.5, s.6 and s.13.1.
- Alberta King's Printer, consolidated *Personal Information Protection Act*, SA 2003, c P-6.5 (table of contents, checked 2026-12-18).
