# Functional Requirements Specification — Worked Example (reference only)

````markdown
# Functional Requirements Specification — Claims Portal FNOL Module

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | FRS-0077 |
| Version | 0.6 |
| Status | In review |
| Date issued | 2026-04-22 |
| System / module | Claims Portal — FNOL submission |
| Upstream BRD | BRD-0042 v1.1 |
| Author | M. Kurilenko, Lead BA |
| Reviewers | R. Chen (Eng Lead), L. Ortiz (Claims Ops), N. Abade (Compliance) |
| Approvers | S. Weber (Product Owner), R. Chen (Eng Lead) |
| Linked artifacts | Jira epic CLAIM-214, TP-0077 Test Plan, IRD-0031 IdP, Data Dictionary DD-2026-02 |

## 2. Scope and Functional Decomposition
- **System purpose:** Allow authenticated policyholders to submit and track FNOL claims via the web portal, feeding Guidewire ClaimCenter.
- **Organizing model:** Use case based — one FR group per policyholder use case.
- **In scope functions:** Authenticate, start FNOL, attach documents, submit FNOL, view claim status, withdraw draft.
- **Out of scope / deferred functions:** Broker self-service, payment status, mobile-native app.
- **Assumptions about environment, data, and interfaces:** IdP tokens valid for 30 min (see IRD-0031); ClaimCenter sync endpoint available p95 < 800 ms; documents <= 20 MB per file, up to 10 files per claim.

## 3. Functional Requirements
| ID | Function | Trigger | Inputs | Processing rules / references | Outputs | Exception behavior | Priority | Linked BR |
|---|---|---|---|---|---|---|---|---|
| FR-001 | Authenticate policyholder | User clicks *Sign in* | email, SSO token | Apply VAL-01, VAL-02; validate IdP token via IF-01 | Session cookie, audit event `auth.success` | ERR-01, ERR-02 | Must | BR-01 |
| FR-002 | Create FNOL draft | Authenticated user clicks *Report a claim* | policyNumber, incidentDate, incidentType | Verify active policy (rule BR-101 via IF-02); create draft state `DRAFT` | Draft ID, initial ST-01 transition | ERR-03 | Must | BR-01 |
| FR-003 | Attach supporting documents | User uploads file to draft | file (pdf/jpg/png ≤ 20MB) | VAL-03 file type, VAL-04 size; virus-scan via IF-03 | Attachment IDs, checksum | ERR-04 | Must | BR-04 |
| FR-004 | Submit FNOL | User clicks *Submit* on completed draft | full draft | Run BR-102 completeness, BR-103 fraud-score pre-check, transition ST-02 | Claim number, confirmation page, audit event `fnol.submitted` | ERR-05, ERR-06 | Must | BR-01 |
| FR-005 | View claim status | Authenticated user opens *My claims* | claimNumber | Read from ClaimCenter via IF-02 (cached 60s) | Status, reserve date, next action, SLA countdown | ERR-07 | Must | BR-02 |

## 4. Validation Rules
| ID | Applies to FR | Field / input | Rule | Error code / message | Severity |
|---|---|---|---|---|---|
| VAL-01 | FR-001 | email | RFC 5322 format | E-1001 — "Enter a valid email address." | Block |
| VAL-02 | FR-001 | SSO token | Signed, not expired, audience = claims-portal | E-1002 — "Your session has expired. Please sign in again." | Block |
| VAL-03 | FR-003 | file type | MIME in {application/pdf, image/jpeg, image/png} | E-1003 — "Only PDF, JPG, or PNG files are accepted." | Block |
| VAL-04 | FR-003 | file size | size ≤ 20 MB | E-1004 — "File exceeds the 20 MB limit." | Block |
| VAL-05 | FR-002 | incidentDate | ≤ today AND ≥ policy start date | E-1005 — "Incident date must fall within the policy period." | Block |

## 5. State Model and Transitions
| ID | Entity / object | From state | To state | Triggering FR | Condition | Side effect |
|---|---|---|---|---|---|---|
| ST-01 | FNOL claim | (none) | DRAFT | FR-002 | Draft created successfully | Emit `fnol.draft.created`; audit log row |
| ST-02 | FNOL claim | DRAFT | SUBMITTED | FR-004 | BR-102 passed | Assign claim number; push to ClaimCenter via IF-02 |
| ST-03 | FNOL claim | DRAFT | WITHDRAWN | FR-006 | User withdraws within 30 days | Retain for audit per BR-04 |
| ST-04 | FNOL claim | SUBMITTED | IN_REVIEW | External (ClaimCenter) | ClaimCenter acks claim | Update portal status via IF-02 webhook |

## 6. Interfaces and Dependencies
| ID | Interface / dependency | Type | Provider | Consumer | Payload / reference | Failure mode | SLA / timeout | Owner |
|---|---|---|---|---|---|---|---|---|
| IF-01 | Enterprise IdP token validation | Sync API | Enterprise IAM | Claims Portal | OIDC / IRD-0031 | Fail-fast, show ERR-02 | 400 ms p95 | R. Chen |
| IF-02 | Guidewire ClaimCenter sync | Sync API + webhook | Guidewire | Claims Portal | IRD-0032 | Retry 3x w/ backoff, then ERR-05 | 800 ms p95 | R. Chen |
| IF-03 | Document virus scanner | Sync API | Security Platform | Claims Portal | IRD-0033 | Block upload on scanner unavailability | 2 s p95 | Sec Ops |
| IF-04 | Notification service (email/SMS) | Async event | Platform Notifications | Claims Portal | IRD-0034 | Retry 24h, log to DLQ | n/a | Platform team |

## 7. Error and Exception Catalog
| ID | Code | Message (user-facing) | Triggering condition | Linked FR / VAL | Recovery action | Logged? |
|---|---|---|---|---|---|---|
| ERR-01 | E-1002 | "Your session has expired. Please sign in again." | VAL-02 fails | FR-001, VAL-02 | Redirect to sign-in | Yes — SIEM |
| ERR-02 | E-1010 | "We could not sign you in right now. Please try again in a few minutes." | IF-01 unavailable > 3s | FR-001 | Retry with backoff | Yes — SIEM + PagerDuty |
| ERR-03 | E-2001 | "We could not find an active policy matching your details." | IF-02 returns no active policy | FR-002 | Offer call-center contact | Yes — Audit |
| ERR-04 | E-3001 | "This file could not be uploaded. Please check format and size." | VAL-03 or VAL-04 fails | FR-003 | Re-prompt user | No |
| ERR-05 | E-4001 | "We saved your claim as a draft but could not submit it. We'll try again automatically." | IF-02 retries exhausted | FR-004 | Queue for async submit | Yes — Ops alert |
| ERR-06 | E-4002 | "Your claim is missing required details." | BR-102 failed | FR-004 | Highlight missing fields | No |
| ERR-07 | E-5001 | "We could not load the latest status. Showing cached details." | IF-02 read timeout | FR-005 | Serve cached snapshot | Yes — Ops alert |

## 8. Acceptance Evidence and Traceability
| FR ID | Acceptance evidence | Test case ID | Validation method | Backlog item | Decision / CR reference |
|---|---|---|---|---|---|
| FR-001 | Sign-in success rate ≥ 99.5% weekly; audit event `auth.success` present | TC-101 | Integration + UAT | CLAIM-215 | D-02 (SSO mandate) |
| FR-002 | Draft visible in portal; draft ID emitted | TC-110 | Integration | CLAIM-216 | None |
| FR-003 | Files stored encrypted, checksum matches | TC-120 | Integration + Security review | CLAIM-217 | D-04 (retention scope) |
| FR-004 | Claim visible in ClaimCenter within 5 s p95 | TC-130 | E2E | CLAIM-218 | None |
| FR-005 | Status latency < 2 s p95 | TC-140 | Performance | CLAIM-219 | None |

## 9. Open Questions and Change Log
| Type | ID | Description | Owner | Due date / version introduced |
|---|---|---|---|---|
| Open question | OQ-01 | Is 7-year retention binding on withdrawn drafts? | N. Abade | 2026-05-02 |
| Open question | OQ-02 | Do we need accessibility statement linked from every screen for WCAG 2.2 AA? | UX Lead | 2026-05-09 |
| Change | CH-01 | Added FR-006 (withdraw draft) following ops workshop 2026-04-18 | M. Kurilenko | v0.6 |
| Change | CH-02 | Tightened VAL-05 to include policy start boundary | M. Kurilenko | v0.5 |

## 10. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| S. Weber | Product Owner | Pending | TBC — review 2026-05-06 | — |
| R. Chen | Eng Lead | Approved with conditions | 2026-04-22 | Conditional on OQ-01 resolution |
````
