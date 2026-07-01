# Context Diagram — Worked Example (reference only)

````markdown
# Context Diagram — Claims Portal

## 1. Metadata
| Field | Value |
|---|---|
| System of interest | Claims Portal |
| View type | System context |
| Abstraction level | Solution |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Architecture brief, integration catalog, FNOL process walkthrough |
| Confidentiality | Internal |

## 2. External Entities
| ID | Entity | Type | Owner | Role in interaction |
|---|---|---|---|---|
| E-01 | Policyholder | Human actor | Claims Ops | Initiates FNOL and checks status |
| E-02 | Claims Ops Agent | Human actor | Claims Ops | Reviews, triages, and decisions claims |
| E-03 | Enterprise IdP | Upstream system | Platform | Authenticates users via SSO |
| E-04 | Policy Admin System | Upstream system | Policy IT | Source of policy and coverage data |
| E-05 | Payments Gateway | Downstream system | Finance IT | Disburses claim payouts |
| E-06 | Document Service | Enabling service | Content Platform | Stores and retrieves claim documents |
| E-07 | Fraud Scoring Vendor | External service | Fraud vendor | Returns risk score for new claims |

## 3. Interactions
| ID | From | To | Interaction (business term) | Data/control exchanged | Direction | Mode |
|---|---|---|---|---|---|---|
| I-01 | E-01 | Claims Portal | Submit FNOL / check status | Claim details, policy number | Inbound | Real-time |
| I-02 | E-02 | Claims Portal | Triage and decision claim | Decision, notes | Inbound | Real-time |
| I-03 | Claims Portal | E-03 | Authenticate user | SSO token request/response | Bidirectional | Real-time |
| I-04 | Claims Portal | E-04 | Look up policy/coverage | Policy ID, coverage snapshot | Bidirectional | Real-time |
| I-05 | Claims Portal | E-05 | Instruct payout | Payment instruction, amount | Outbound | Event |
| I-06 | Claims Portal | E-06 | Upload/retrieve documents | Claim documents (PII) | Bidirectional | Real-time |
| I-07 | Claims Portal | E-07 | Request fraud score | Claim summary, score result | Bidirectional | Real-time |

## 4. Trust Boundaries and Risk Annotations
| ID | Boundary or interaction | Concern type | Detail | Control or follow-up |
|---|---|---|---|---|
| T-01 | I-06 | Sensitivity | Documents contain PII and medical info | Mask in logs; encrypt at rest; retention policy review (N. Abade) |
| T-02 | I-07 | Trust / dependency | Third-party vendor crosses org trust boundary | Contract review and data processing agreement required |
| T-03 | I-03 | Change-control | SSO token lifetime governed by enterprise IdP team | Confirm at ARB 2026-05-06 |
| T-04 | I-05 | Latency / availability | Payout SLA tied to Payments Gateway uptime | Add circuit breaker; define fallback queue |

## 5. Diagram
```mermaid
flowchart LR
    E1["Policyholder"]
    E2["Claims Ops Agent"]
    E3["Enterprise IdP"]
    E4["Policy Admin System"]
    E5["Payments Gateway"]
    E6["Document Service"]
    E7["Fraud Scoring Vendor"]

    subgraph SOI["System of Interest"]
        SYS(("Claims Portal"))
    end

    E1 -- "I-01: Submit FNOL / status" --> SYS
    E2 -- "I-02: Triage & decision" --> SYS
    SYS <-- "I-03: SSO auth" --> E3
    SYS <-- "I-04: Policy lookup" --> E4
    SYS -- "I-05: Payout instruction" --> E5
    SYS <-- "I-06: Docs (PII)" --> E6
    SYS <-- "I-07: Fraud score" --> E7
```

## 6. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Is regulated document retention in scope for MVP? | N. Abade | 2026-05-02 |
| Q-02 | Does Payments Gateway support idempotent payout instructions? | R. Chen | 2026-04-29 |
| Q-03 | Fraud vendor DPA status and data minimization options? | Legal | 2026-05-06 |

## 7. Review and Sign-off
- **Reviewers:** S. Weber (PO), R. Chen (Eng Lead), N. Abade (Compliance), J. Patel (Security)
- **Review deadline:** 2026-04-26
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on the context-diagram review thread.
````
