# Policy, standard and procedure shells

Starting structures for new DGOS documents, following [ARCHITECTURE.md](../ARCHITECTURE.md) §2 (artefact hierarchy) and §5 (conventions). Copy the shell you need into `docs/02-define/policies/`, `docs/02-define/standards/` or the stage folder for procedures, add the entry to `catalogue/policies.yaml`, and run `python tools/dgos.py validate`. Keep requirement text paraphrased, Canadian English and ISO dates.

## Policy shell

```markdown
# POL-nn [Title] Policy

| Field | Value |
|---|---|
| Owner | [Executive role] |
| Approver | [Board committee or Executive Risk Committee] |
| Status | Draft v0.1 ([YYYY-MM-DD]) |
| Review cycle | Every 2 years (DGOS default; calibrate), or on material change |
| Satisfies | [REQ- IDs] |

## 1. Purpose
Why the institution needs this policy, in two or three sentences, and the outcome it protects.

## 2. Scope
Entities, data, people and third parties covered; what is out of scope and where that is covered instead.

## 3. Principles
Numbered, mandatory outcomes ("[Institution] will..."). Each should be testable through a standard and a control.

## 4. Roles and accountabilities
Who is accountable (one role per outcome), who operates, who oversees (second line), who assures (third line).

## 5. Requirements
Numbered clauses (5.1, 5.2...) that standards make measurable. Name the standard for each.

## 6. Exceptions
Exceptions follow POL-01 §6 and PRC-GOV-03.

## 7. Controls and metrics
CTL- and MET- IDs that show the policy works.

## 8. Related documents
Standards, procedures, templates.
```

## Standard shell

```markdown
# STD-xxx-nn [Title] Standard

| Field | Value |
|---|---|
| Parent policy | POL-nn §[n] |
| Approver | Data Owner Council |
| Status | Draft v0.1 ([YYYY-MM-DD]) |
| Review cycle | Annual |
| Controls | [CTL- IDs] |
| Supports | [REQ- IDs] |

[One paragraph: what this standard makes measurable and for which data.]

## 1. Minimum requirements

| Requirement | Baseline (all institutions) | Enhanced (D-SIB / complex) |
|---|---|---|
| [ ] | [ ] | [ ] |

## 2. [Topic sections as needed]

## n. Testing and metrics
How each control tests this standard, and which metrics report it.
```

## Procedure shell

```markdown
# PRC-xxx-nn [Title] Procedure

| Field | Value |
|---|---|
| Parent | STD-xxx-nn §[n]; POL-nn |
| Owner | [Process owner role] |
| Status | Draft v0.1 ([YYYY-MM-DD]) |
| Used by | [CTL- IDs (MET- IDs)] |
| Supports | [REQ- IDs] |
| Templates | [links] |

[One paragraph: what the procedure achieves and when to use it.]

## 1. Triggers

## 2. Steps
1. **[Step] ([role], [time limit]).** What is done and what is recorded.

## 3. Timelines

## 4. Records
What is kept, where, and for how long.
```
