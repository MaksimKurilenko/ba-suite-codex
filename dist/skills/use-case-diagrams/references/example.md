# Use Case Diagram — Worked Example (reference only)

````markdown
# Use Case Diagram — Claims Portal

## 1. Metadata
| Field | Value |
|---|---|
| System boundary | Claims Portal (MVP) |
| Audience | Mixed (business + delivery) |
| Purpose | Context model supporting story decomposition |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Sponsor brief, FNOL walkthrough, ops interview |
| Confidentiality | Internal |

## 2. Actors
| ID | Actor | Type | External to system? | Goal summary |
|---|---|---|---|---|
| A-01 | Policyholder | Human | Y | Submit FNOL, check status |
| A-02 | Claims Ops Agent | Human | Y | Triage and decide claims |
| A-03 | Enterprise IdP | External system | Y | Authenticate users |
| A-04 | Policy Admin System | External system | Y | Provide policy data |
| A-05 | Payments Gateway | External system | Y | Disburse payouts |
| A-06 | Fraud Scoring Vendor | External system | Y | Provide fraud score |

## 3. Use Cases
| ID | Use case | Primary actor | Supporting actors | Goal level | Preconditions | Success outcome |
|---|---|---|---|---|---|---|
| UC-01 | Submit FNOL | A-01 | A-03, A-04, A-06 | User goal | User authenticated; policy active | Claim created with claimId |
| UC-02 | Check Claim Status | A-01 | A-03 | User goal | User authenticated; claim exists | Current status displayed |
| UC-03 | Triage Claim | A-02 | A-06 | User goal | Claim in `new` or `pending-score` | Claim moved to `triage` or `approved`/`rejected` |
| UC-04 | Decide Claim | A-02 | — | User goal | Claim in `triage` | Decision recorded with rationale |
| UC-05 | Issue Payout | A-02 | A-05 | User goal | Claim approved | Payout instruction sent; status `paid` |
| UC-06 | Authenticate User | A-01, A-02 | A-03 | Subfunction | Valid credentials | Session established |
| UC-07 | Upload Supporting Document | A-01 | — | Subfunction | Claim exists | Document attached |

## 4. Include / Extend Relationships
| ID | From UC | Type | To UC | Justification |
|---|---|---|---|---|
| REL-01 | UC-01 | include | UC-06 | Submission requires authentication |
| REL-02 | UC-02 | include | UC-06 | Status inquiry requires authentication |
| REL-03 | UC-03 | include | UC-06 | Ops action requires authentication |
| REL-04 | UC-01 | extend | UC-07 | Optional document upload at submit |
| REL-05 | UC-04 | include | UC-05 | Approval decision triggers payout issuance |

## 5. Diagram
```mermaid
flowchart LR
    A1(("Policyholder"))
    A2(("Claims Ops Agent"))
    A3(("Enterprise IdP"))
    A4(("Policy Admin"))
    A5(("Payments Gateway"))
    A6(("Fraud Vendor"))

    subgraph SYS["System Boundary — Claims Portal"]
        UC1(["UC-01 Submit FNOL"])
        UC2(["UC-02 Check Status"])
        UC3(["UC-03 Triage Claim"])
        UC4(["UC-04 Decide Claim"])
        UC5(["UC-05 Issue Payout"])
        UC6(["UC-06 Authenticate"])
        UC7(["UC-07 Upload Document"])
    end

    A1 --> UC1
    A1 --> UC2
    A1 --> UC7
    A2 --> UC3
    A2 --> UC4
    A2 --> UC5

    UC1 -. include .-> UC6
    UC2 -. include .-> UC6
    UC3 -. include .-> UC6
    UC1 -. extend .-> UC7
    UC4 -. include .-> UC5

    UC6 --> A3
    UC1 --> A4
    UC1 --> A6
    UC5 --> A5
```

## 6. Downstream Derivation (Stories / Scenarios)
| ID | Use case | Derived artefact | Owner |
|---|---|---|---|
| D-01 | UC-01 | Story 1 — FNOL submission; Story 7 — policy validation; Story 9 — fraud scoring | S. Weber |
| D-02 | UC-03 | Story 14 — triage workflow; Story 15 — fraud-triage routing | S. Weber |
| D-03 | UC-05 | Story 21 — payout instruction; Story 22 — idempotency | R. Chen |
| D-04 | UC-06 | Story 3 — SSO sign-in | R. Chen |

## 7. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Is UC-07 in scope for MVP or deferred? | S. Weber | 2026-04-29 |
| Q-02 | Does Ops also need a "reopen claim" use case for MVP? | L. Ortiz | 2026-05-02 |

## 8. Review and Sign-off
- **Reviewers:** S. Weber (PO), L. Ortiz (Ops), R. Chen (Eng), QA Lead
- **Review deadline:** 2026-04-28
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on use-case review thread.
````
