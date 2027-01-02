# PRC-GOV-02 Data Issue Management Procedure

| Field | Value |
|---|---|
| Parent | STD-GOV-01; POL-01; POL-03 §3 (remediation times) |
| Owner | Head of Data Governance |
| Status | Draft v0.2 (revised 2027-01-02) |
| Used by | CTL-GOV-012 (MET-GOV-18, MET-GOV-19); also feeds CTL-DQ-002 (MET-DQ-03) |
| Supports | REQ-OSFI-E21-4.7-03, REQ-OSFI-E21-4.7-01, REQ-DMBOK-DQ-01 |
| Template | [Data issue log (CSV)](../../templates/data-issue-log.csv) |

A data issue is a known gap between how data or a data control should be and how it is, that needs a fix but is not (or is no longer) an incident. This procedure puts every data issue, whatever found it, in one log with one rating scale, one owner and one due date, so the Data Owner Council sees the whole picture and nothing is fixed twice or not at all.

Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, unless a law or guideline is named beside them.

## 1. Issue, incident or exception?
| It is... | When | Run |
|---|---|---|
| An **incident** | Something has gone wrong and is causing, or could soon cause, harm that needs containing now | STD-GOV-03 and the playbook. Follow-up actions from the post-incident review become issues here. |
| An **issue** | A gap needs a planned fix: a DQ rule failing on a trend, a control rated other than Effective, an audit or regulator finding, missing lineage, a definition dispute | This procedure |
| An **exception** | The institution decides, for a time, not to meet a policy or standard requirement, and accepts the risk | [PRC-GOV-03](PRC-GOV-03-policy-exceptions.md). An open issue may need an exception while it is fixed. |

## 2. Sources
All of these create entries in the one log: DQ rule breaches not cleared within their response time (STD-DQ-01 §4); control self-assessment and second-line testing results other than Effective (CTL-GOV-014); internal audit and regulator findings on data; post-incident review actions (STD-GOV-03 §7); steward and user reports; lineage, metadata and classification reviews; maturity assessment gaps that need a fix (as opposed to an improvement, which goes to the improvement backlog). Record the source on each entry: MET-GOV-17 uses it to measure how many issues the first line finds itself.

## 3. Steps
1. **Log (whoever finds it, within 5 business days).** Use the [issue log](../../templates/data-issue-log.csv): description, domain, CDEs or controls affected, source, date found.
2. **Rate and assign (steward or DGO, within the POL-03 §3 response time).** Rate as Critical, High, Medium or Low using the impact dimensions of the [severity matrix](../06-respond/severity-matrix.md) (S1 to S4 map to Critical to Low), considering the likelihood that the gap leads to harm. The data owner of the affected domain owns the issue; a cross-domain issue goes to the Council to assign.
3. **Plan (issue owner, within 10 business days of rating).** Root cause, action plan, action owner, due date within the POL-03 §3 fix time (or the date agreed with Internal Audit or the regulator for their findings), and any interim control. If the fix takes longer than the policy time, request an exception under PRC-GOV-03.
4. **Track (steward, weekly; DGO, monthly).** Update status. The DGO reports overdue High and Critical issues to the Data Owner Council every meeting (MET-GOV-18) and to the Executive Risk Committee when they are also overdue audit or regulator findings.
5. **Change a due date** only with approval: the data owner for Low and Medium; the Data Owner Council for High and Critical; and, for audit or regulator findings, the agreement of Internal Audit or the institution's regulatory relations lead. Record each change and its reason; the original date stays in the log.
6. **Close (action owner proposes; validator confirms).** Closure needs evidence that the fix works (for example the DQ rule passes for one full cycle, or the control test passes). Someone other than the action owner validates it: the steward for Low and Medium, the DGO for High and Critical (MET-GOV-19). Audit and regulator findings close only when Internal Audit agrees.

## 4. Links
- High or Critical issues that show a data risk outside appetite are recorded in the operational risk system against the domain's risk assessment (STD-GOV-02).
- Issues found repeatedly in one domain or control feed the improvement backlog and the next maturity assessment.

## 5. Records
The issue log is the record; keep closed entries with their evidence for at least 7 years (DGOS default; follow the retention schedule).
