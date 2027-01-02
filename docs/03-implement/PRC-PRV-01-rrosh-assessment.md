# PRC-PRV-01 Real Risk of Significant Harm Assessment Procedure

| Field | Value |
|---|---|
| Parent | STD-GOV-03; POL-05 |
| Owner | Chief Privacy Officer |
| Status | Draft v0.2 (revised 2027-01-02) |
| Used by | PB-PRV-01 §3; CTL-PRV-001 |

This procedure sets how the Privacy Office decides whether a privacy breach creates a real risk of significant harm (RROSH) under PIPEDA s.10.1, and how the decision is recorded. It makes the step in [PB-PRV-01](../06-respond/playbooks/PB-PRV-01-privacy-breach.md) §3 repeatable. PIPEDA names two factors to include, the sensitivity of the information and the probability of misuse, and lets regulations add others. The scoring below is a decision aid, not a substitute for judgement: the Chief Privacy Officer (or delegate) decides, and Legal is consulted when the result is borderline or the breach is S1.

## 1. Inputs
From the incident record: what information, about how many people, how it was exposed (lost, stolen, accessed, disclosed), to whom if known, for how long, what containment has achieved, and whether a third party was involved.

## 2. Is there significant harm?
Ask whether the breach could lead to any of the harms PIPEDA lists: bodily harm, humiliation, damage to reputation or relationships, loss of employment, business or professional opportunities, financial loss, identity theft, negative effects on credit records, or damage to or loss of property. The list is not closed. Other significant harms count too. If no significant harm is plausible, record that there is no real risk of significant harm, with the reasons, who decided and when (section 5), and end the assessment. The breach stays in the register (section 6).

## 3. Score sensitivity
| Score | Sensitivity of the information involved |
|---|---|
| 3 High | Financial account details with identity, government identifiers, credentials, health, biometric, genetic or neural data, information about ethnic or racial origin, political opinions, religious or philosophical beliefs, sex life or sexual orientation, information about minors, or a combination that enables identity theft |
| 2 Medium | Financial information without identifiers, contact details combined with product or balance information, employment information |
| 1 Low | Contact details alone, or information already public through the individual's own action |

Context can raise the score (for example a customer's address where the customer is at risk from the recipient).

## 4. Score probability of misuse
| Score | Probability of misuse |
|---|---|
| 3 High | Malicious act (theft, cyber attack, insider misuse); recipient unknown or untrusted; information already misused or published; not recovered |
| 2 Medium | Accidental disclosure to an unknown party; exposure for a long period; recovery unconfirmed |
| 1 Low | Accidental disclosure to a known, trusted recipient who confirmed deletion; information encrypted with keys not compromised; exposure brief and contained |

## 5. Decide
| Sensitivity × probability | Guidance |
|---|---|
| 6 to 9 | RROSH: report and notify unless the CPO records strong reasons otherwise |
| 3 to 4 | Borderline: CPO decides with Legal; lean towards notifying when individuals could act to protect themselves |
| 1 to 2 | Usually no RROSH; record reasons |

The scores and bands are a DGOS aid to calibrate. PIPEDA sets the test and the factors, not scores.

Record the decision (yes or no), the scores, the reasons, who decided and when in the [privacy breach register](../../templates/privacy-breach-register.csv) (`rrosh_decision`, `rrosh_reasons`, `rrosh_decided_by`, `rrosh_decision_date`). Target: within 72 hours of confirmation (MET-PRV-01; DGOS default; calibrate). Decide on known facts; reassess as facts arrive and record each reassessment.

## 6. Then
- RROSH yes: report to the Privacy Commissioner, notify individuals (unless another law prohibits it), and notify organisations that can reduce harm, as soon as feasible after determining that the breach occurred (PB-PRV-01 §4).
- RROSH no: no report or notice under PIPEDA, but the breach stays in the register. Other reporting duties follow the notification check in PB-PRV-01 §1.
- Either way, the entry is kept for at least 24 months from the date the breach was determined (`retain_until`), and is available to the Commissioner on request.
