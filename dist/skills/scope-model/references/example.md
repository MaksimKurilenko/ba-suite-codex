# Scope Model — Worked Example (reference only)

````markdown
# Scope Model — Claims Portal MVP (Q3 Release)

## 1. Metadata
| Field | Value |
|---|---|
| Initiative / release | Claims Portal MVP — Q3 2026 |
| Primary objective | Enable policyholders to submit FNOL and check claim status digitally, with ops triage |
| Target users | Policyholders, Claims Ops Agents |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Business case CP-2026-Q3, ARB brief, sponsor interview |
| Baseline status | Proposed |

## 2. Scope Items by Dimension
| ID | Dimension | Item | Classification | Rationale |
|---|---|---|---|---|
| SC-01 | Business process | FNOL submission | In scope | Core MVP outcome |
| SC-02 | Business process | Claim status inquiry | In scope | Core MVP outcome |
| SC-03 | Business process | Triage and decision (ops) | In scope | Required to close the loop |
| SC-04 | Business process | Broker self-service | Out of scope | Deferred per D-01 (ops workload risk) |
| SC-05 | System | Claims Portal web app | In scope | Primary channel |
| SC-06 | System | Mobile native app | Future phase | Roadmap Q4 review |
| SC-07 | Data | Claim and event records | In scope | Needed for MVP |
| SC-08 | Data | Historical claim migration | Out of scope | Migration complexity not justified for MVP |
| SC-09 | Integration | SSO via Enterprise IdP | In scope | Mandatory; ARB ratifies |
| SC-10 | Integration | Policy Admin lookup | In scope | Required for validation |
| SC-11 | Integration | Payments Gateway payout | In scope | Needed for closure |
| SC-12 | Integration | Fraud scoring vendor | In scope | Risk-based triage |
| SC-13 | Integration | Document retention archive | Unresolved | Retention policy pending (Q-01) |
| SC-14 | User group | English-speaking policyholders (US) | In scope | MVP audience |
| SC-15 | User group | Non-English localization | Future phase | Deferred; tracked on roadmap |
| SC-16 | Channel | Email notifications | In scope | Required for status communication |
| SC-17 | Channel | SMS notifications | Future phase | Cost and carrier setup deferred |
| SC-18 | Release | Pilot with 2 states, then GA | In scope | Risk containment |

## 3. Non-Goals (Explicit Exclusions)
| ID | Non-goal | Rationale | Risk if re-entered |
|---|---|---|---|
| NG-01 | Broker portal or broker APIs | Capacity constraint; <8% of claims | Adds ops workload and auth complexity |
| NG-02 | Agent commission workflows | Out of claim lifecycle | Scope creep into finance domain |
| NG-03 | Self-service policy changes | Not a claims outcome | Confuses product boundary |

## 4. Assumptions, Constraints, and Dependencies
| ID | Type | Statement | Owner | Impact if invalid |
|---|---|---|---|---|
| AC-01 | Assumption | Enterprise IdP token lifetime supports FNOL flow without re-auth | R. Chen | Re-design auth; risk R-01 |
| AC-02 | Constraint | Regulatory retention minimum 7 years | N. Abade | Data layer changes |
| AC-03 | Dependency | ARB ratification of SSO decision by 2026-05-06 | R. Chen | Build blocked |
| AC-04 | Dependency | Fraud vendor DPA signed before pilot | Legal | Integration paused |
| AC-05 | Constraint | Pilot limited to 2 states for regulatory reasons | Legal | Reduced pilot signal |

## 5. Boundary Options (if scope is contested)
| Option | Description | Pros | Cons | Recommended? |
|---|---|---|---|---|
| O-A | FNOL + status only (no ops triage) | Fastest to market | Does not close the loop; no operational value | N |
| O-B | FNOL + status + ops triage + payout (current proposal) | Delivers end-to-end MVP value | Requires payments integration | Y |
| O-C | O-B + broker self-service + mobile app | Broader reach | Exceeds capacity; delays date | N |

## 6. Diagram
```mermaid
flowchart TB
    subgraph IN["In Scope"]
        direction TB
        I1["FNOL submission (SC-01)"]
        I2["Claim status inquiry (SC-02)"]
        I3["Ops triage & decision (SC-03)"]
        I4["Web app channel (SC-05)"]
        I5["SSO integration (SC-09)"]
        I6["Policy lookup (SC-10)"]
        I7["Payout via Payments GW (SC-11)"]
        I8["Fraud scoring (SC-12)"]
        I9["Email notifications (SC-16)"]
        I10["Pilot 2 states then GA (SC-18)"]
    end

    subgraph FUT["Future Phase"]
        direction TB
        F1["Mobile native app (SC-06)"]
        F2["Non-English localization (SC-15)"]
        F3["SMS notifications (SC-17)"]
    end

    subgraph OUT["Out of Scope"]
        direction TB
        O1["Broker self-service (SC-04)"]
        O2["Historical migration (SC-08)"]
        O3["Policy self-service (NG-03)"]
    end

    subgraph UNR["Unresolved"]
        direction TB
        U1["Document retention archive (SC-13)"]
    end
```

## 7. Scope-Change Triggers
| ID | Trigger | Route | Owner |
|---|---|---|---|
| T-01 | Regulator adds state-level filing requirement | Compliance review + change board | N. Abade |
| T-02 | ARB rejects SSO approach | Architecture change board | R. Chen |
| T-03 | Retention policy locks in shorter/longer window | Scope change board | N. Abade |

## 8. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Confirm MVP retention window for claim documents | N. Abade | 2026-05-02 |
| Q-02 | Confirm pilot-state list | Legal | 2026-04-29 |

## 9. Review and Sign-off
- **Reviewers:** T. Novak (Sponsor), S. Weber (PO), L. Ortiz (Ops), R. Chen (Eng), N. Abade (Compliance)
- **Review deadline:** 2026-04-28
- **Sign-off status:** Proposed — awaiting sponsor sign-off
- **Channel for corrections:** Reply-all on scope-baseline review thread.
````
