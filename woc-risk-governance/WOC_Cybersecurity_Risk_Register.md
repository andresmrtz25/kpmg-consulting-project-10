# WOC Financial Information System — Cybersecurity Risk Register

**KPMG Consulting Team 10 | IS 3060 | Track E — Finance**  
**Supplemental final consulting analysis | December 2026 | Slide 9 (B5)**

## Purpose and assessment method

We prepared this proposed risk register to apply the business-impact, evidence-verification and incident-response principles from Lab 9 (Operation Silent Shipment) to our recommended Financial Information System (FIS). The original lab examined a simulated ransomware incident at Harborview Home & Garden, not WOC. This register is a new WOC-specific assessment, not an original Lab 9 submission.

We assess qualitative inherent risk (before the proposed controls). High likelihood indicates a significant plausible exposure given the case or proposed design; Medium indicates a credible exposure without evidence of frequent occurrence. High impact indicates potentially material harm to financial integrity, confidentiality, or continuity. Ratings are preliminary consulting judgments, not measured probabilities, and require confirmation during implementation planning.

| ID | Risk | Likelihood | Impact | Business consequence | Proposed controls | Proposed owner |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | Unauthorized access | High | High | Former employees or unauthorized users could access or modify confidential financial records. | Role-based access, multifactor authentication (MFA), immediate access revocation on separation, periodic access reviews. | IT lead with HR and Finance Director |
| R02 | Financial data integrity | High | High | Incorrect or manipulated financial assumptions could distort investment evaluations. | Required-field validation, source reconciliation, separation of submission and approval, restricted edit permissions, audit trails. | Finance Director |
| R03 | Ransomware and system disruption | Medium | High | Loss of access to centralized financial records could interrupt reporting and investment approvals. | Automated protected backups, tested recovery procedures, documented incident response and escalation. | IT lead with Finance Director |
| R04 | Third-party and AI data exposure | Medium | High | External developers or AI services could expose confidential financial information. | Vendor assessments, least-privilege time-limited access, approved AI tools and data-sharing policies, contract confidentiality requirements. | IT lead and Finance Director |

## Prioritization and validation

We recommend addressing R01 and R02 before the initial pilot because WOC's case describes informal offboarding and inconsistent investment evaluation. R02's rating reflects the exposure created by inconsistent assumptions, not evidence that the historical Lab 2 dataset contains inaccurate or manipulated records. R03 and R04 are also high-impact exposures and should receive minimum safeguards before any live financial data is introduced. We recommend reviewing the register during the pilot and after major system or vendor changes.

Before deployment, verify access removal and permission boundaries; test financial input validation, reconciliation and approval separation; perform a backup restoration exercise; and verify vendor and AI data-handling requirements. Confirm actual owners, costs, likelihood and impact ratings with WOC leadership. Residual risk has not yet been assessed, and the controls are recommendations rather than implemented production safeguards.

## Supporting coursework and sources

- WOC Business Case and Team 10 Project Proposal: fragmented financial data, inconsistent investment evaluation, and informal offboarding.
- Lab 9 — Operation Silent Shipment: simulated ransomware disruption to Harborview's operations and accounting; business impact, evidence verification, incident response and recovery.
- Lab 7 — Business Process Improvement: validation, review and approval tracking.
- Lab 8 — AI Social Media Assistant, supplemental testing: limitations of AI-supported recommendations and human review.
- Lab 10 — AI Strategy and Outsourcing: third-party dependency, data security and internal oversight.
- Proposed FIS architecture (Slides 6–7) and supplemental WOC financial decision-support prototype: production control requirements; current demonstration does not enforce authenticated roles, durable audit logs or real approvals.
