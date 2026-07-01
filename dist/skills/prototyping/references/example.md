# Prototyping Elicitation — Worked Example (reference only)

````markdown
# Prototyping Elicitation — FNOL Submission Walkthrough with Policyholders

## 1. Metadata
| Field | Value |
|---|---|
| Session / flow | Claims Portal — FNOL submission walkthrough |
| Elicitation objective | Confirm whether the proposed FNOL flow matches policyholder mental models and uncover blocking ambiguity before AC lock |
| Fidelity | Medium (clickable wireframe) |
| Binding status | Advisory for copy and layout; decision-forming for information sequence and required fields |
| Prepared by | M. Kurilenko (BA) |
| Session date(s) | 2026-04-21, 2026-04-22 |
| Version | v1.0 |
| Participants | 4 policyholders (P1-P4), S. Weber (PO), L. Ortiz (Ops), Design Lead |
| Source material | Story map S-03/S-05/S-06/S-08, prior paper prototype |
| Confidentiality | Internal |

## 2. Screens and Flow Coverage
| ID | Screen | Role in session | Assumptions exposed |
|---|---|---|---|
| SC-01 | Start Claim | Walkthrough | Single-policy vs multi-policy start |
| SC-02 | Loss Details | Test task | Required fields; date picker usability |
| SC-03 | Documents | Test task | Whether upload is understood as optional |
| SC-04 | Review | Walkthrough | Consent placement and visibility |
| SC-05 | Confirmation | Walkthrough | Expected next-step copy |
| SC-02e | Loss Details (error) | Exception | Inline validation behaviour |

## 3. Observations and Evidence Quality
| ID | Source | Observation | Evidence type | Link to requirement |
|---|---|---|---|---|
| OB-01 | P1, P3 | Assumed Documents step was mandatory and went looking for receipts they did not have | Direct | Story S-06 AC |
| OB-02 | P2 | Expected to enter third-party contact info at claim start | Direct | Story S-07 AC |
| OB-03 | P4 | Consent checkbox missed on first pass | Direct | Story S-08 AC |
| OB-04 | Design Lead | Date picker default should be today, not empty | Preference | Story S-05 AC |
| OB-05 | L. Ortiz | Ops needs `loss_type = vandalism` option | Direct | Story S-05 AC |
| OB-06 | P2 | "Submit" CTA was found ambiguous ("will I be charged?") | Interpretation | Copy — SC-04 |
| OB-07 | S. Weber | Would like progress indicator across screens | Preference | Story S-05 AC |

## 4. Constraints, Dependencies, and Control Concerns
| ID | Area | Concern | Impact | Owner |
|---|---|---|---|---|
| CN-01 | Policy | Consent wording must be approved by Legal/Compliance | H | N. Abade |
| CN-02 | Architecture | Document upload size ≤ 20MB determined by Document Service | M | R. Chen |
| CN-03 | Operations | Ops cannot operate a third-party-at-start flow in MVP timelines | M | L. Ortiz |
| CN-04 | Stakeholder | PO and Ops disagreement on third-party capture timing | M | S. Weber |

## 5. Diagram
```mermaid
flowchart LR
    SC1["SC-01 Start Claim"] --> SC2["SC-02 Loss Details"]
    SC2 -->|Continue| SC3["SC-03 Documents"]
    SC2 -->|validation fail| SC2E["SC-02e Inline errors"]
    SC3 -->|Continue| SC4["SC-04 Review"]
    SC4 -->|Submit| SC5["SC-05 Confirmation"]
```

## 6. Findings → Decisions and Actions
| ID | Observation ref | Decision or action | Type | Owner | Due date |
|---|---|---|---|---|---|
| DA-01 | OB-01 | Add explicit "Optional — add later" label on SC-03 upload step | Requirement delta | S. Weber | 2026-04-26 |
| DA-02 | OB-02 | Defer third-party capture to R2 via Story S-07; note in roadmap | Backlog update | S. Weber | 2026-04-29 |
| DA-03 | OB-03, CN-01 | Add consent checkbox on SC-04; Legal approves wording | Governance action | N. Abade | 2026-05-02 |
| DA-04 | OB-04 | Default date picker to today with editable value | Requirement delta | S. Weber | 2026-04-26 |
| DA-05 | OB-05 | Add `vandalism` to loss_type enum | Requirement delta | S. Weber | 2026-04-26 |
| DA-06 | OB-06 | Rename CTA to "Submit claim"; add subcopy "No charges will be made" | Requirement delta | S. Weber | 2026-04-26 |
| DA-07 | OB-07 | Add progress indicator across SC-02..SC-04 | Requirement delta | Design Lead | 2026-05-02 |
| DA-08 | CN-02 | Inline 20MB limit copy on SC-03 | Requirement delta | S. Weber | 2026-04-26 |

## 7. Open Questions and Unresolved Uncertainty
| ID | Question | Confidence | Owner | Due date |
|---|---|---|---|---|
| Q-01 | Will third-party capture be acceptable as post-submit follow-up email? | M | L. Ortiz | 2026-05-06 |
| Q-02 | Final consent wording approved by Legal | L | N. Abade | 2026-05-02 |
| Q-03 | Accessibility review on medium-fi prototype | M | Design Lead | 2026-05-09 |

## 8. Review and Sign-off
- **Reviewers:** S. Weber (PO), L. Ortiz (Ops), Design Lead, N. Abade (Compliance), 4 test participants
- **Review deadline:** 2026-04-28
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on prototyping session thread.
````
