# CRUD Matrix — Worked Example (reference only)

````markdown
# CRUD Matrix — Claims Portal FNOL Domain

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | CRUD-0011 |
| Version | 1.0 |
| Status | Approved |
| Date issued | 2026-04-22 |
| Scope | FNOL bounded context: portal + ClaimCenter intake + virus scan + notification |
| Matrix owner | M. Kurilenko, Lead BA |
| Contributors | L. Ortiz (Claims Ops), R. Chen (Eng Lead), N. Abade (Compliance), SIU Lead |
| Linked artifacts | ERD-2026-03, FRS-0077, BRC-0019, DD-2026-02, UCS-0023 |

## 2. Legend and Conventions
(Standard legend as above.)

- State-aware updates recorded in Section 5.
- Entity `FNOLDraft` is archived (`A`), not deleted, to preserve audit trail per BR-105.
- Multi-writer collisions appear in Section 7.

## 3. Entities and Processes in Scope
| ENT ID | Entity | Business owner | Authoritative system | Sensitivity | Lifecycle states |
|---|---|---|---|---|---|
| ENT-01 | FNOLDraft | L. Ortiz | Claims Portal DB | PII | DRAFT, PENDING_SUBMIT, WITHDRAWN |
| ENT-02 | Claim | L. Ortiz | ClaimCenter | PII | SUBMITTED, IN_REVIEW, FLAGGED, CLOSED |
| ENT-03 | ClaimDocument | L. Ortiz | Object storage + ClaimCenter metadata | PII | UPLOADED, SCANNED_OK, QUARANTINED, ARCHIVED |
| ENT-04 | Policy | Underwriting | Policy master | PII | ACTIVE, LAPSED_≤30d, LAPSED_>30d, EXPIRED |
| ENT-05 | AuditEvent | N. Abade (Compliance) | SIEM + audit store | Internal | WRITTEN (immutable) |
| ENT-06 | Notification | Platform team | Notification service | Internal | QUEUED, SENT, FAILED |
| ENT-07 | FraudScore | SIU Lead | Fraud service | Internal | COMPUTED, UNAVAILABLE |

| PRC ID | Process / use case | Primary actor | Trigger | Linked UC / FR |
|---|---|---|---|---|
| PRC-01 | Create FNOL draft | Policyholder | User clicks *Report a claim* | UC-01 / FR-002 |
| PRC-02 | Upload document | Policyholder | User uploads file | UC-03 / FR-003 |
| PRC-03 | Submit FNOL | Policyholder | User clicks *Submit* | UC-01 / FR-004 |
| PRC-04 | Async retry submit | Portal worker | Scheduled retry after outage | FR-004 ERR-05 |
| PRC-05 | View claim status | Policyholder | User opens *My claims* | UC-04 / FR-005 |
| PRC-06 | Auto-withdraw stale draft | Scheduled job | Nightly batch | UC-05 / FR-006 / BR-107 |
| PRC-07 | Route claim (Standard / Complex / SIU) | ClaimCenter | On submit | DT-0014 / FR-004 |
| PRC-08 | Virus-scan document | Virus scanner | On upload | FR-003 / IF-03 |
| PRC-09 | Retention / archive job | Compliance batch | Claim closed + N years | BR-105 |

## 4. CRUD Matrix
| Process \ Entity | ENT-01 FNOLDraft | ENT-02 Claim | ENT-03 ClaimDocument | ENT-04 Policy | ENT-05 AuditEvent | ENT-06 Notification | ENT-07 FraudScore |
|---|---|---|---|---|---|---|---|
| PRC-01 Create FNOL draft | C | — | — | R | C | — | — |
| PRC-02 Upload document | U | — | C | — | C | — | — |
| PRC-03 Submit FNOL | U, A | C | R, U | R | C | C | R |
| PRC-04 Async retry submit | U | C | R | R | C | C | — |
| PRC-05 View claim status | — | R | R | — | C (read-audit) | — | — |
| PRC-06 Auto-withdraw stale draft | U, A | — | — | — | C | C | — |
| PRC-07 Route claim | — | U | — | — | C | — | R |
| PRC-08 Virus-scan document | — | — | U | — | C | — | — |
| PRC-09 Retention / archive job | A | A | A | — | C | — | — |

## 5. State-Transition Detail (for U cells that change state)
| ID | Process | Entity | Update type | From state | To state | Condition / linked BR |
|---|---|---|---|---|---|---|
| STU-01 | PRC-02 | ENT-01 FNOLDraft | field update (attachments[]) | DRAFT | DRAFT | File metadata linked after successful scan (BR-108) |
| STU-02 | PRC-03 | ENT-01 FNOLDraft | state change | DRAFT | (archived via A) | On successful ClaimCenter ack; BR-105 retention applies |
| STU-03 | PRC-03 | ENT-01 FNOLDraft | state change | DRAFT | PENDING_SUBMIT | IF-02 retries exhausted (ERR-05) |
| STU-04 | PRC-04 | ENT-01 FNOLDraft | state change | PENDING_SUBMIT | (archived via A) | Async retry succeeds |
| STU-05 | PRC-07 | ENT-02 Claim | state change | SUBMITTED | FLAGGED | fraudScore ≥ 0.7 (BR-103) |
| STU-06 | PRC-07 | ENT-02 Claim | state change | SUBMITTED | IN_REVIEW | Queue assignment complete |
| STU-07 | PRC-08 | ENT-03 ClaimDocument | state change | UPLOADED | SCANNED_OK / QUARANTINED | Scanner result (IF-03) |
| STU-08 | PRC-06 | ENT-01 FNOLDraft | state change | DRAFT | WITHDRAWN | updatedAt > 30d (BR-107) |

## 6. Ownership, Retention, and Audit Derivation
| Entity | Create owner | Update owners | Archive/delete owner | Retention policy | Audit expectation |
|---|---|---|---|---|---|
| ENT-01 FNOLDraft | PRC-01 | PRC-02, PRC-03, PRC-04, PRC-06 | PRC-03 (on submit), PRC-06 (auto-withdraw), PRC-09 (retention) | 7 years from claim closure / draft withdrawal (BR-105) | `fnol.draft.created/updated/withdrawn` events |
| ENT-02 Claim | PRC-03 (via ClaimCenter) | PRC-04, PRC-07 | PRC-09 | 7 years from CLOSED (BR-105, FCA DISP 1.9) | `claim.*` events |
| ENT-03 ClaimDocument | PRC-02 | PRC-03, PRC-08 | PRC-09 | 7 years; quarantined docs retained 1 year then purged | `doc.upload.*`, `doc.scan.*` events |
| ENT-04 Policy | (external — Policy master) | (external) | (external) | (external) | Read-audit only |
| ENT-05 AuditEvent | All PRC (C only) | — | — | Immutable; 10 years WORM | — |
| ENT-06 Notification | PRC-03, PRC-04, PRC-06 | Platform team | Platform retention 90 days | 90 days | `notification.sent/failed` |
| ENT-07 FraudScore | Fraud service | Fraud service | Fraud service retention | 7 years | Score captured at intake + audit event |

## 7. Multi-Writer Collisions and Risks
| ID | Entity | Colliding processes | Nature of collision | Risk | Resolution |
|---|---|---|---|---|---|
| COL-01 | ENT-01 FNOLDraft | PRC-02, PRC-03, PRC-06 | All update draft.updatedAt; PRC-06 reads updatedAt to decide auto-withdraw | Medium — race condition if user edits within withdraw batch window | Add transactional update; PRC-06 uses read-committed snapshot + 15-min grace |
| COL-02 | ENT-02 Claim | PRC-04 (Create), PRC-07 (Update) | PRC-04 creates claim that PRC-07 immediately updates for routing | Low — expected sequence but must be atomic | Use ClaimCenter saga / outbox pattern |
| COL-03 | ENT-03 ClaimDocument | PRC-02 (Create) + PRC-08 (Update state) | Async scan runs after upload | Low — handled by state machine | Ensure UI shows UPLOADED before SCANNED_OK |

## 8. Derived Requirements (Permissions, Audit, Lifecycle)
| REQ ID | Requirement statement | Type | Linked entity / process | Source CRUD row / COL / STU | Owner |
|---|---|---|---|---|---|
| DRV-01 | Only authenticated policyholders may C/U their own FNOLDraft; never another policyholder's | Permission | ENT-01 / PRC-01, PRC-02, PRC-03 | Matrix row PRC-01 / ENT-01 | R. Chen |
| DRV-02 | Every C and U on ENT-01 and ENT-02 emits an AuditEvent | Audit | ENT-01, ENT-02, ENT-05 | Matrix column ENT-05 | N. Abade |
| DRV-03 | ENT-01 and ENT-02 must never be hard-deleted; use A (archive) per BR-105 | Lifecycle / Retention | ENT-01, ENT-02 | Legend + Section 6 | N. Abade |
| DRV-04 | PRC-07 writes to ENT-02 are restricted to ClaimCenter service principal | Permission | ENT-02 / PRC-07 | Matrix row PRC-07 / ENT-02 | R. Chen |
| DRV-05 | PRC-06 auto-withdraw must not race user edits | Lifecycle | ENT-01 / PRC-06 | COL-01 | R. Chen |
| DRV-06 | Retention job PRC-09 produces a signed evidence manifest per claim close | Audit / Retention | ENT-01..03 / PRC-09 | Section 6 | N. Abade |
| DRV-07 | Quarantined documents (STU-07 → QUARANTINED) trigger SecOps alert and 1-year retention | Audit / Lifecycle | ENT-03 / PRC-08 | STU-07 | SecOps |

## 9. Gaps and Open Questions
| ID | Type | Description | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| GAP-01 | Retention unclear | Does BR-105 7-year retention apply to WITHDRAWN drafts with no claim number? | N. Abade | Compliance review | 2026-05-02 |
| GAP-02 | Coupling | PRC-06 (auto-withdraw) vs PRC-04 (async retry) could collide if a draft enters PENDING_SUBMIT just before the withdraw batch | R. Chen | Arch Review | 2026-05-06 |
| GAP-03 | Missing owner | ENT-07 FraudScore is written by external service — who owns update semantics when service is offline? | SIU Lead | SIU working group | 2026-05-13 |

## 10. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| L. Ortiz | Claims Ops Lead | Approved | 2026-04-22 | — |
| R. Chen | Eng Lead | Approved with conditions | 2026-04-22 | GAP-02 must close by 2026-05-06 |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | GAP-01 must close by 2026-05-02 |
| SIU Lead | SIU | Pending | TBC — after GAP-03 | — |
````
