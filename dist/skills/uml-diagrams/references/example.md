# UML Diagram — Worked Example (reference only)

````markdown
# UML Diagram — FNOL Submission Sequence (Happy Path + Fraud-Hold Branch)

## 1. Metadata
| Field | Value |
|---|---|
| Diagram type | Sequence |
| Scenario or structure | Policyholder submits FNOL; system validates, scores, and persists claim |
| Decision being supported | Resolve responsibility split between portal, policy admin, fraud vendor, and ops |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | FNOL walkthrough, fraud vendor contract, ARB SSO brief |
| Confidentiality | Internal |

## 2. Participants and Elements
| ID | Element | Kind | Responsibility |
|---|---|---|---|
| P-01 | Policyholder | Actor | Initiates FNOL |
| P-02 | Claims Portal | Service | Orchestrates validation, scoring, persistence |
| P-03 | Policy Admin | Service | Validates policy and coverage |
| P-04 | Fraud Vendor | External service | Returns fraud score |
| P-05 | Claims Store | Data store | Persists claim |
| P-06 | Ops Queue | Service | Receives claims flagged for manual review |

## 3. Interactions or Transitions
| ID | From | To | Message / transition | Trigger | Outcome |
|---|---|---|---|---|---|
| I-01 | P-01 | P-02 | submitFNOL(policy#, details) | Policyholder action | FNOL received |
| I-02 | P-02 | P-03 | validatePolicy(policy#, lossDate) | After I-01 | Coverage snapshot returned |
| I-03 | P-02 | P-04 | scoreClaim(minimizedPayload) | After I-02 ok | Score returned |
| I-04 | P-02 | P-05 | persistClaim(claim) | After I-03 | Claim stored |
| I-05 | P-02 | P-01 | ack(claimId) | After I-04 | User receives confirmation |
| I-06 | P-02 | P-06 | enqueueForReview(claimId) | Score ≥ 70 | Ops receives review task |

## 4. Exceptions and Alternatives
| ID | Branch | Condition | Behavior | Testable outcome |
|---|---|---|---|---|
| X-01 | Invalid policy | Policy Admin returns "no active policy" | Return user-friendly error; log audit event | User sees "policy not found"; no claim persisted |
| X-02 | Fraud vendor timeout | No response within 3s | Degraded flow: persist claim, flag for manual review | Claim persisted with `pending-score` status |
| X-03 | High fraud score | Score ≥ 70 | Route to Ops Queue (I-06) before auto-approval | Claim status = `triage`; ops task created |
| X-04 | Persistence failure | Claims Store write error | Return retry-safe error; do not ack user | User sees retry message; no partial data |

## 5. Diagram
```mermaid
sequenceDiagram
    autonumber
    actor PH as Policyholder
    participant CP as Claims Portal
    participant PA as Policy Admin
    participant FV as Fraud Vendor
    participant CS as Claims Store
    participant OQ as Ops Queue

    PH->>CP: I-01 submitFNOL(policy#, details)
    CP->>PA: I-02 validatePolicy(policy#, lossDate)
    PA-->>CP: coverage snapshot
    CP->>FV: I-03 scoreClaim(minimized payload)
    alt Vendor responds in time
        FV-->>CP: score, reasons
    else Timeout (X-02)
        CP->>CP: mark pending-score
    end
    CP->>CS: I-04 persistClaim(claim)
    CS-->>CP: ok
    CP-->>PH: I-05 ack(claimId)
    opt Score >= 70 (X-03)
        CP->>OQ: I-06 enqueueForReview(claimId)
    end
```

## 6. Requirements and AC Updates
| ID | Element triggering change | Requirement / AC delta | Owner |
|---|---|---|---|
| RA-01 | X-02 | Add AC: if fraud vendor times out in 3s, claim is persisted with `pending-score` status and routed to triage | S. Weber |
| RA-02 | X-03 | Add AC: claims with score ≥ 70 are auto-routed to Ops Queue with `triage` status | S. Weber |
| RA-03 | I-03 | Update fraud vendor interface contract to minimized payload field list | R. Chen |
| RA-04 | X-04 | Add NFR: FNOL submission must be idempotent by request ID | R. Chen |

## 7. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Confirm threshold for fraud-triage routing (70 vs 75) | L. Ortiz | 2026-04-29 |
| Q-02 | Does Policy Admin return partial data on stale policies? | Policy IT SME | 2026-05-02 |

## 8. Review and Sign-off
- **Reviewers:** S. Weber (PO), R. Chen (Eng Lead), QA Lead, L. Ortiz (Ops)
- **Review deadline:** 2026-04-28
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on UML review thread.
````
