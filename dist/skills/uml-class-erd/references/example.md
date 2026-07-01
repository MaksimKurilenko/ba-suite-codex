# UML Class / ERD — Worked Example (reference only)

````markdown
# UML Class / ERD — Claims Decision Module

## 1. Metadata
| Field | Value |
|---|---|
| Domain / module | Claims Decision — triage and approval |
| Model type | Hybrid domain (class semantics + data attributes) |
| Audience | Mixed (BA, Eng, QA) |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Claims glossary v3.2, triage workflow doc, fraud scoring contract |
| Confidentiality | Internal |

## 2. Classes / Entities
| ID | Name | Owner | Scope | Description | Sensitivity |
|---|---|---|---|---|---|
| C-01 | Claim | Claims Ops | In scope | Aggregate root for a single claim | PII |
| C-02 | ClaimEvent | Claims Ops | In scope | State transition event on a claim | Internal |
| C-03 | Decision | Claims Ops | In scope | Adjudication outcome on a claim | Regulated |
| C-04 | FraudScore | Claims Ops | In scope | Third-party risk score snapshot | Internal |
| C-05 | Adjuster | Claims Ops | Referenced | Internal user who makes decisions | Internal |

## 3. Attributes and Operations
| ID | Class | Member | Kind | Type / Signature | Visibility | Required | Notes |
|---|---|---|---|---|---|---|---|
| M-01 | C-01 | claimId | attribute | string(UUID) | + | Y | Immutable; PK |
| M-02 | C-01 | status | attribute | enum(new, triage, approved, rejected, paid, closed) | + | Y | State machine |
| M-03 | C-01 | transitionTo(status) | operation | (Status) bool | + | — | Enforces allowed transitions |
| M-04 | C-02 | eventType | attribute | enum(created, scored, decided, paid) | + | Y | |
| M-05 | C-03 | outcome | attribute | enum(approve, reject, pend) | + | Y | |
| M-06 | C-03 | adjudicatedBy | attribute | string(UUID) | + | Y | FK to C-05 |
| M-07 | C-03 | rationale | attribute | string | + | Y | Captured for audit |
| M-08 | C-04 | score | attribute | decimal(5,2) | + | Y | Range 0.00-100.00 |
| M-09 | C-04 | reasons | attribute | string[] | + | N | Vendor codes |
| M-10 | C-05 | adjusterId | attribute | string(UUID) | + | Y | PK |

## 4. Relationships
| ID | Left class | Relationship | Right class | Cardinality | Business rule |
|---|---|---|---|---|---|
| R-01 | C-01 | composition | C-02 | 1..1 → 1..* | Every claim has at least one event (creation) |
| R-02 | C-01 | association | C-03 | 1..1 → 0..1 | A claim has at most one active decision |
| R-03 | C-01 | association | C-04 | 1..1 → 0..* | A claim may accumulate multiple score snapshots |
| R-04 | C-03 | association | C-05 | 0..* → 1..1 | Every decision must name its adjudicator |

## 5. Diagram
```mermaid
classDiagram
    class Claim {
        +string claimId
        +status status
        +date lossDate
        +transitionTo(status) bool
    }
    class ClaimEvent {
        +string eventId
        +string claimId
        +eventType type
        +datetime occurredAt
    }
    class Decision {
        +string decisionId
        +string claimId
        +outcome outcome
        +string rationale
        +string adjudicatedBy
    }
    class FraudScore {
        +string scoreId
        +string claimId
        +decimal score
        +string[] reasons
    }
    class Adjuster {
        +string adjusterId
        +string name
    }

    Claim "1" *-- "1..*" ClaimEvent : records (R-01)
    Claim "1" --> "0..1" Decision : adjudicated by (R-02)
    Claim "1" --> "0..*" FraudScore : scored by (R-03)
    Decision "0..*" --> "1" Adjuster : made by (R-04)
```

## 6. Traceability
| ID | Model element | Linked requirement / story | Artefact |
|---|---|---|---|
| TR-01 | C-01 state machine (M-02, M-03) | Story 14 — Triage workflow | Claims backlog |
| TR-02 | C-03 rationale (M-07) | DR-Audit-02 — audit completeness | Compliance register |
| TR-03 | C-04 score range (M-08) | Fraud vendor interface contract v1.2 | Integration catalog |
| TR-04 | R-04 adjudicator rule | Story 17 — adjudicator identity | Claims backlog |

## 7. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Can a claim be re-opened and acquire a second Decision? | S. Weber | 2026-05-02 |
| Q-02 | Confirm retention of FraudScore snapshots after claim closure | N. Abade | 2026-05-06 |

## 8. Review and Sign-off
- **Reviewers:** S. Weber (PO), R. Chen (Eng Lead), QA Lead, Data Steward — Claims
- **Review deadline:** 2026-04-29
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on model review thread.
````
