# User Story Map — Worked Example (reference only)

````markdown
# User Story Map — Claims Portal: Policyholder Journey

## 1. Metadata
| Field | Value |
|---|---|
| Product / journey | Claims Portal — Policyholder FNOL → Payout journey |
| Primary persona | Individual auto-policyholder, US |
| Outcome being optimized | Policyholder can submit a claim and track it to payout without calling ops |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | 6 policyholder interviews, ops walkthrough, MVP scope |
| Confidentiality | Internal |

## 2. Backbone (Epics → Activities → Stories)
| Epic ID | Epic | Activity ID | Activity (backbone step) | Story ID | Story title | Slice |
|---|---|---|---|---|---|---|
| E-01 | Access | AC-01 | Sign in | S-01 | SSO sign-in via Enterprise IdP | MVP |
| E-01 | Access | AC-01 | Sign in | S-02 | Password-less fallback on device trust | R2 |
| E-02 | Submit FNOL | AC-02 | Start claim | S-03 | Start new claim with policy lookup | MVP |
| E-02 | Submit FNOL | AC-02 | Start claim | S-04 | Resume draft claim | R2 |
| E-02 | Submit FNOL | AC-03 | Provide details | S-05 | Capture loss details (happy path) | MVP |
| E-02 | Submit FNOL | AC-03 | Provide details | S-06 | Upload supporting documents | MVP |
| E-02 | Submit FNOL | AC-03 | Provide details | S-07 | Capture passenger/third-party details | R2 |
| E-02 | Submit FNOL | AC-04 | Submit | S-08 | Submit with idempotency and confirmation | MVP |
| E-02 | Submit FNOL | AC-04 | Submit | S-09 | Submission offline queue (mobile) | Deferred |
| E-03 | Track | AC-05 | View status | S-10 | View claim status and history | MVP |
| E-03 | Track | AC-05 | View status | S-11 | Email notifications on status change | MVP |
| E-03 | Track | AC-05 | View status | S-12 | SMS notifications on status change | Deferred |
| E-03 | Track | AC-06 | Respond to requests | S-13 | Respond to ops document requests | R2 |
| E-04 | Receive payout | AC-07 | Payout confirmation | S-14 | See payout confirmation and amount | MVP |
| E-04 | Receive payout | AC-07 | Payout confirmation | S-15 | Download claim summary PDF | R2 |

## 3. Release Slices
| Slice | Goal | Included story IDs | Deferred story IDs | Success measure |
|---|---|---|---|---|
| MVP | Thin end-to-end: authenticated submission + status + payout confirmation | S-01, S-03, S-05, S-06, S-08, S-10, S-11, S-14 | — | ≥70% of FNOL digital; time-to-first-decision < 48h |
| R2 | Lower friction and broaden cases | S-02, S-04, S-07, S-13, S-15 | — | +10 pts NPS vs MVP baseline |
| R3 | Channel expansion | — | S-09, S-12 | SMS opt-in rate; offline completion rate |
| Deferred | Explicit non-MVP | S-09, S-12 | — | — |

## 4. Dependencies and Risk Heat
| ID | Story or activity | Dependency / risk | Type | Owner |
|---|---|---|---|---|
| H-01 | S-01 | ARB ratification of SSO approach | Team / governance | R. Chen |
| H-02 | S-06 | Document Service retention policy unresolved | Policy / compliance | N. Abade |
| H-03 | S-08 | Idempotency requires request-ID contract with Policy Admin | Integration | R. Chen |
| H-04 | S-11 | Email provider procurement | Team / vendor | Procurement |
| H-05 | S-14 | Payments Gateway idempotent payout confirmation | Integration / NFR | R. Chen |

## 5. Diagram
```mermaid
flowchart LR
    A1["AC-01 Sign in"] --> A2["AC-02 Start claim"] --> A3["AC-03 Provide details"] --> A4["AC-04 Submit"] --> A5["AC-05 View status"] --> A6["AC-06 Respond to requests"] --> A7["AC-07 Payout confirmation"]

    A1 -.-> S1["S-01 SSO sign-in (MVP)"]
    A2 -.-> S3["S-03 Start claim (MVP)"]
    A3 -.-> S5["S-05 Capture details (MVP)"]
    A3 -.-> S6["S-06 Upload documents (MVP)"]
    A4 -.-> S8["S-08 Submit + idempotency (MVP)"]
    A5 -.-> S10["S-10 View status (MVP)"]
    A5 -.-> S11["S-11 Email notifications (MVP)"]
    A7 -.-> S14["S-14 Payout confirmation (MVP)"]
```

## 6. Gaps and Follow-up Discovery
| ID | Gap or question | Owner | Due date |
|---|---|---|---|
| Q-01 | Is AC-06 needed in MVP for high-document claims? | S. Weber | 2026-04-29 |
| Q-02 | Confirm email provider choice and SPF/DKIM readiness | Procurement | 2026-05-06 |
| Q-03 | Decide PDF summary vs web-only for MVP | S. Weber | 2026-05-02 |

## 7. Review and Sign-off
- **Reviewers:** S. Weber (PO), L. Ortiz (Ops), R. Chen (Eng), Design Lead
- **Review deadline:** 2026-04-28
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on story-map review thread.
````
