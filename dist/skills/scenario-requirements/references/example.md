# Scenario-Based Requirements — Worked Example (reference only)

````markdown
# Scenario-Based Requirements — Claims Portal FNOL Submission

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | SCR-0031 |
| Version | 1.0 |
| Status | In review |
| Date issued | 2026-04-22 |
| Feature / flow | FNOL submission end-to-end |
| Scope | FRS-0077 FR-001..FR-005 for Release 1 |
| Author | M. Kurilenko, Lead BA |
| Reviewers | QA Lead, L. Ortiz (Claims Ops), R. Chen (Eng Lead), N. Abade (Compliance) |
| Linked artifacts | FRS-0077, BRC-0019, DT-0014, TP-0077, Jira epic CLAIM-214 |

## 2. Actors, Triggers, and Preconditions
| ID | Actor / persona | Role in scope | Typical trigger | Preconditions |
|---|---|---|---|---|
| ACT-01 | Policyholder | Primary | Incident occurs, user wants to report | Authenticated via SSO; at least one active or recently lapsed policy |
| ACT-02 | Claims Adjuster | Secondary | FNOL appears in their queue | Member of Standard or Complex Claims team |
| ACT-03 | SIU Investigator | Secondary | FLAGGED claim appears in SIU queue | Member of SIU |
| ACT-04 | Portal System | System | Various | Application running |
| ACT-05 | ClaimCenter | System | API call from portal | Operational |

## 3. Scenario Risk Tiering
(Standard tiering as above; applied to the scenarios in Section 4.)

## 4. Scenario Inventory
| SC ID | Scenario name | Path type | Tier | Actor(s) | Linked FR / BR | Priority (MoSCoW) |
|---|---|---|---|---|---|---|
| SC-01 | Submit FNOL on active policy — standard queue | Happy | T1 | ACT-01 | FR-001..004, BR-101, BR-102, BR-104 | Must |
| SC-02 | Submit FNOL on active policy — complex claims routing | Alt | T1 | ACT-01, ACT-02 | FR-004, BR-104 | Must |
| SC-03 | Submit FNOL flagged by fraud — SIU routing | Alt | T1 | ACT-01, ACT-03 | FR-004, BR-103 | Must |
| SC-04 | Lapsed policy ≤ 30 days — reinstatement offer | Alt | T1 | ACT-01 | FR-002, BR-101 exception | Must |
| SC-05 | Expired policy — rejection | Exception | T1 | ACT-01 | FR-002, BR-101 | Must |
| SC-06 | incidentDate outside policy period — rejection | Exception | T2 | ACT-01 | FR-002, BR-102 | Must |
| SC-07 | ClaimCenter outage during submit — async retry | Exception + Recovery | T1 | ACT-01, ACT-05 | FR-004, IF-02 | Must |
| SC-08 | Virus scanner unavailable during upload | Exception | T2 | ACT-01 | FR-003, IF-03 | Must |
| SC-09 | File over 20MB — rejection | Exception | T3 | ACT-01 | FR-003, BR-108 | Must |
| SC-10 | Draft auto-withdraw after 30 days of inactivity | Operational | T2 | ACT-01, ACT-04 | FR-006, BR-107 | Should |
| SC-11 | Fraud service slow / unavailable — standard queue with manual review flag | Recovery | T1 | ACT-01, ACT-02 | FR-004, BR-103 fallback (R-08 in DT-0014) | Must |

## 5. Scenario Details (repeat block per SC)

### SC-01 — Submit FNOL on active policy — standard queue
| Field | Value |
|---|---|
| Tier | T1 |
| Path type | Happy |
| Actors | ACT-01 Policyholder, ACT-04 Portal System, ACT-05 ClaimCenter |
| Preconditions | Policyholder signed in via SSO; ACTIVE policy on file; privacy notice accepted (BR-106) |
| Trigger | User clicks *Report a claim* on the portal home screen |
| Main steps | 1. User opens FNOL form. 2. Enters incidentDate, incidentType, description. 3. Uploads 2 photos (each ≤ 20MB, PDF/JPG). 4. Confirms details. 5. Clicks *Submit*. 6. Portal calls ClaimCenter via IF-02. 7. Claim number returned and displayed. |
| Branches / variations | SC-02 (value > £25k), SC-03 (fraud flag), SC-07 (ClaimCenter outage) |
| Expected outcome | Claim exists in ClaimCenter STANDARD queue; policyholder sees claim number and confirmation; audit event `fnol.submitted` written |
| Observability / evidence | Confirmation page with claim number; audit log; ClaimCenter queue `STANDARD` contains new claim |
| Recovery (for exceptions) | n/a |
| Data conditions | ACTIVE policy, incidentDate within policy period, fraudScore < 0.7, estimatedValue ≤ £25,000 |
| Linked rules | BR-101, BR-102, BR-104; DT-0014 R-07 |
| Acceptance criteria | Given an authenticated policyholder with an active policy, When they submit a valid FNOL with estimatedValue ≤ £25,000 and fraudScore < 0.7, Then a claim is created in ClaimCenter STANDARD queue within 5s p95 and the confirmation page shows the claim number. |

### SC-07 — ClaimCenter outage during submit — async retry
| Field | Value |
|---|---|
| Tier | T1 |
| Path type | Exception + Recovery |
| Actors | ACT-01 Policyholder, ACT-05 ClaimCenter |
| Preconditions | Policyholder completing SC-01 main steps 1-5; ClaimCenter IF-02 returns 503 for > 30s |
| Trigger | User clicks *Submit* during ClaimCenter outage |
| Main steps | 1. Portal retries IF-02 three times with exponential backoff. 2. Retries fail. 3. Portal saves draft as `PENDING_SUBMIT` and queues for async retry. 4. User sees message *"We saved your claim as a draft but could not submit it. We'll try again automatically."* 5. Async worker retries every 5 min for 24h. 6. On success, claim number is emailed to user and draft promotes to `SUBMITTED`. |
| Branches / variations | If async retries still fail after 24h → SC-12 (Ops escalation, not in MVP) |
| Expected outcome | No data loss; user receives claim number by email once ClaimCenter recovers; audit event `fnol.retry.success` or `fnol.retry.failed` written |
| Observability / evidence | Ops alert fires on first retry failure; SLA dashboard shows time-to-submit; email log |
| Recovery | Async worker retries; Ops notified; manual escalation path documented in runbook RUN-014 |
| Data conditions | ClaimCenter health check failing for > 30s |
| Linked rules | IF-02 retry policy (IRD-0032); FR-004 ERR-05 |
| Acceptance criteria | Given ClaimCenter is unavailable, When user submits FNOL, Then portal stores draft in `PENDING_SUBMIT`, displays ERR-05 message, and async worker successfully submits within 24h of ClaimCenter recovery, notifying user by email. |

### SC-11 — Fraud service slow / unavailable — standard queue with manual review flag
| Field | Value |
|---|---|
| Tier | T1 |
| Path type | Recovery |
| Actors | ACT-01 Policyholder, ACT-02 Adjuster |
| Preconditions | ACTIVE policy; incidentDate valid; fraud service returns timeout > 500ms p95 (violates AS-01) |
| Trigger | User submits FNOL during fraud service degradation |
| Main steps | 1. Portal attempts fraud scoring. 2. Timeout. 3. Portal applies DT-0014 R-08 fallback. 4. Claim routed to STANDARD_QUEUE with `manualReview=true` flag. 5. Adjuster sees flag on claim detail page and performs offline fraud check. |
| Branches / variations | If fraud service is down > 15 min, SIU-on-call is paged (runbook RUN-015) |
| Expected outcome | Claim accepted without blocking user; adjuster has visible manual-review flag; audit log records fallback invocation |
| Observability / evidence | `fraud.fallback.invoked` metric; adjuster UI shows badge *"Manual review required"* |
| Recovery | Fraud check re-runs nightly via batch on pending-review claims |
| Data conditions | Fraud service timeout / error > threshold |
| Linked rules | BR-103 fallback; DT-0014 R-08 |
| Acceptance criteria | Given the fraud service is unavailable, When a policyholder submits a valid FNOL, Then the claim is accepted, routed to STANDARD queue with a manual-review flag, and the adjuster UI highlights the flag. |

## 6. Scenario-to-Requirement-to-Test Traceability
| SC ID | Linked FR / BR | Test case ID | Validation method | Evidence target |
|---|---|---|---|---|
| SC-01 | FR-001..004, BR-101, BR-102, BR-104 | TC-130 | E2E | Xray |
| SC-02 | FR-004, BR-104 | TC-136 | E2E | ClaimCenter queue report |
| SC-03 | FR-004, BR-103 | TC-135 | E2E | SIU queue log |
| SC-04 | FR-002, BR-101 exception | TC-115 | Integration | Xray |
| SC-05 | FR-002, BR-101 | TC-116 | Integration | Xray |
| SC-06 | FR-002, BR-102 | TC-111 | Integration | Xray |
| SC-07 | FR-004, IF-02 | TC-131 | Chaos test | Chaos test report |
| SC-08 | FR-003, IF-03 | TC-121 | Integration | Ops alert log |
| SC-09 | FR-003, BR-108 | TC-122 | Integration | Xray |
| SC-10 | FR-006, BR-107 | TC-150 | Integration | Notification log |
| SC-11 | FR-004, BR-103 fallback | TC-137 | Chaos test + UI | Fraud fallback metric |

## 7. Gaps, Assumptions, and Open Questions
| ID | Type | Description | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| GAP-01 | Missing scenario | Broker-submitted FNOL — deferred, confirm not required in R1 | M. Kurilenko | Product Council | 2026-05-06 |
| GAP-02 | Unknown rule | Scenario for long-lived drafts under active regulatory hold (per BR-107 pause) | N. Abade | Compliance review | 2026-05-09 |
| GAP-03 | Validation gap | SC-10 behavior for drafts with uploads — do attachments persist during WITHDRAWN state? | L. Ortiz | Claims Ops working group | 2026-05-13 |

## 8. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| QA Lead | QA | Approved with conditions | 2026-04-22 | GAP-03 must close before TC-150 baselines |
| L. Ortiz | Claims Ops | Approved | 2026-04-22 | — |
| R. Chen | Eng Lead | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | GAP-02 must close by 2026-05-09 |
````
