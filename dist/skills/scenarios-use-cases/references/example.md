# Use Case Specification — Worked Example (reference only)

````markdown
# Use Case Specification — Claims Portal FNOL Module

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | UCS-0023 |
| Version | 1.0 |
| Status | In review |
| Date issued | 2026-04-22 |
| System / module | Claims Portal — FNOL |
| Author | M. Kurilenko, Lead BA |
| Reviewers | QA Lead, L. Ortiz (Claims Ops), R. Chen (Eng Lead), N. Abade (Compliance) |
| Linked artifacts | BRD-0042, FRS-0077, BRC-0019, SCR-0031, TP-0077 |

## 2. Actors and Goals
| ID | Actor | Type | Goal(s) | Interaction mode |
|---|---|---|---|---|
| ACT-01 | Policyholder | Primary | Submit FNOL, view claim status, upload evidence | UI (web) |
| ACT-02 | Claims Adjuster | Secondary | Receive and process FNOL | Internal UI |
| ACT-03 | SIU Investigator | Secondary | Receive flagged claims | Internal UI |
| ACT-04 | Enterprise IdP | System | Authenticate users | OAuth2 |
| ACT-05 | ClaimCenter | System | Persist and route claims | REST API |
| ACT-06 | Virus Scanner | System | Screen uploaded documents | REST API |

## 3. Use Case Index
| UC ID | Use case name | Primary actor | Stakeholders & interests | Level | Scope | Priority |
|---|---|---|---|---|---|---|
| UC-01 | Submit FNOL | ACT-01 Policyholder | Policyholder: reports loss quickly; Insurer: compliant intake; Regulator: fair treatment | User goal | System | Must |
| UC-02 | Authenticate policyholder | ACT-01 | Policyholder: secure access; Security: no account takeover | Subfunction | System | Must |
| UC-03 | Upload supporting document | ACT-01 | Policyholder: evidence captured; Security: no malware | Subfunction | System | Must |
| UC-04 | View claim status | ACT-01 | Policyholder: transparency; Ops: fewer calls | User goal | System | Must |
| UC-05 | Auto-withdraw stale draft | ACT-05 Portal (scheduled) | Ops: clean pipeline; Policyholder: clear communication | Subfunction | System | Should |

## 4. Use Case Specifications (repeat block per UC)

### UC-01 — Submit FNOL
| Field | Value |
|---|---|
| ID | UC-01 |
| Level | User goal |
| Primary actor | ACT-01 Policyholder |
| Secondary actors | ACT-04 IdP, ACT-05 ClaimCenter, ACT-06 Virus Scanner |
| Stakeholders & interests | Policyholder: fast, reliable reporting; Claims Ops: accurate intake; Compliance: GDPR + FCA conformance |
| Preconditions | Policyholder authenticated (UC-02 completed); at least one ACTIVE policy; privacy notice v2026-03 accepted (BR-106) |
| Trigger | User clicks *Report a claim* |
| Minimal guarantees | Draft is preserved if submission fails |
| Success guarantees | Claim exists in ClaimCenter; policyholder has claim number; audit event `fnol.submitted` written |

**Main Success Scenario (MSS)**
| Step | Actor | Action |
|---|---|---|
| 1 | ACT-01 | Selects *Report a claim* and chooses an ACTIVE policy |
| 2 | ACT-01 | Enters incidentDate, incidentType, description |
| 3 | ACT-01 | Uploads supporting documents (see UC-03) |
| 4 | ACT-01 | Reviews and clicks *Submit* |
| 5 | ACT-05 ClaimCenter | Accepts claim, returns claimNumber within 5s p95 |
| 6 | ACT-01 | Sees confirmation page with claimNumber |

**Extensions / Alternate flows**
| Extension ID | Trigger at step | Condition | Flow steps | Rejoin / End | Linked BR |
|---|---|---|---|---|---|
| UC-01.1a | 1 | Policy is LAPSED ≤ 30d | 1a1. System offers reinstatement path. 1a2. User selects reinstate → redirects to reinstatement flow (out of scope for FNOL) | End | BR-101 exception |
| UC-01.4a | 4 | estimatedValue > £25,000 | 4a1. ClaimCenter routes claim to Complex Claims queue | Return to step 5 | BR-104 |
| UC-01.4b | 4 | fraudScore ≥ 0.7 | 4b1. ClaimCenter routes claim to SIU queue, flags `investigation=true` | Return to step 5 | BR-103 |

**Exception flows**
| Exception ID | Trigger at step | Condition | Flow steps | End state | Linked BR / ERR |
|---|---|---|---|---|---|
| UC-01.4e | 4 | incidentDate outside policy period | 4e1. System rejects with ERR E-1005. 4e2. User may edit and retry | MSS abandoned | BR-102, ERR-03 |
| UC-01.5e | 5 | ClaimCenter unavailable (IF-02 retries exhausted) | 5e1. System saves draft as `PENDING_SUBMIT`. 5e2. Shows message *"We saved your claim as a draft but could not submit it. We'll try again automatically."*. 5e3. Async worker retries every 5 min for 24h | Claim eventually submitted and user emailed | ERR-05 |
| UC-01.5f | 5 | Policy is EXPIRED | 5f1. System rejects with ERR E-2001 | MSS abandoned | BR-101, ERR-03 |

| Special requirements / NFR | Business rules referenced | Frequency | Open issues |
|---|---|---|---|
| MSS step 5 must complete within 5s p95; TLS 1.2+; GDPR PII masking in logs | BR-101..BR-106, BR-108 | ~1,200 per day at GA | GAP-01 |

### UC-02 — Authenticate policyholder
| Field | Value |
|---|---|
| ID | UC-02 |
| Level | Subfunction |
| Primary actor | ACT-01 Policyholder |
| Secondary actors | ACT-04 Enterprise IdP |
| Stakeholders & interests | Policyholder: access; Security: no account takeover; Compliance: audit trail |
| Preconditions | Policyholder has an enterprise IdP account linked to their policy |
| Trigger | User clicks *Sign in* or accesses a protected URL |
| Minimal guarantees | No session on failure |
| Success guarantees | Active session; audit event `auth.success` written |

**Main Success Scenario (MSS)**
| Step | Actor | Action |
|---|---|---|
| 1 | ACT-01 | Submits credentials through IdP |
| 2 | ACT-04 IdP | Validates and returns signed token |
| 3 | System | Establishes session; writes `auth.success` |

**Exception flows**
| Exception ID | Trigger at step | Condition | Flow steps | End state | Linked BR / ERR |
|---|---|---|---|---|---|
| UC-02.2e | 2 | Invalid / expired token | 2e1. System returns 401; user redirected to *Sign in*; shows *"Your session has expired. Please sign in again."* | No session | ERR-01 |
| UC-02.2f | 2 | IdP unavailable > 3s | 2f1. Show *"We could not sign you in right now. Please try again in a few minutes."* | No session | ERR-02 |

| Special requirements / NFR | Business rules referenced | Frequency | Open issues |
|---|---|---|---|
| Token lifetime 30 min; session cookie httpOnly, secure | BR-106 | — | None |

## 5. Use Case Diagram (textual notation)
```
ACT-01 Policyholder ──uses──> (UC-01 Submit FNOL)
ACT-01 Policyholder ──uses──> (UC-02 Authenticate policyholder)
ACT-01 Policyholder ──uses──> (UC-04 View claim status)
(UC-01 Submit FNOL) ──includes──> (UC-02 Authenticate policyholder)
(UC-01 Submit FNOL) ──includes──> (UC-03 Upload supporting document)
(UC-04 View claim status) ──includes──> (UC-02 Authenticate policyholder)
(UC-05 Auto-withdraw stale draft) ──extends──> (UC-01 Submit FNOL)  [at inactivity ≥ 30d]
ACT-05 ClaimCenter ──participates──> (UC-01, UC-04)
ACT-06 Virus Scanner ──participates──> (UC-03)
```

## 6. Traceability and Gaps
| UC ID | Linked FR / BR | Test case ID | Validation method | Gap / open question |
|---|---|---|---|---|
| UC-01 | FR-002, FR-003, FR-004, BR-101..BR-106 | TC-130, TC-135, TC-136 | E2E | GAP-01 |
| UC-02 | FR-001 | TC-101, TC-102 | Integration + UAT | None |
| UC-03 | FR-003 | TC-120, TC-121, TC-122 | Integration | None |
| UC-04 | FR-005 | TC-140 | Performance | GAP-02 |
| UC-05 | FR-006, BR-107 | TC-150 | Integration | GAP-03 |

| GAP ID | Type | Description | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| GAP-01 | Unresolved rule | Behavior when fraud service is slow (not merely unavailable) | R. Chen | Arch Review | 2026-05-06 |
| GAP-02 | Actor ambiguity | Is `handler` field surfaced to policyholder in UC-04? | S. Weber | Product Council | 2026-05-06 |
| GAP-03 | Missing flow | Attachment retention rule for WITHDRAWN drafts | N. Abade | Compliance review | 2026-05-13 |

## 7. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| L. Ortiz | Claims Ops | Approved | 2026-04-22 | — |
| R. Chen | Eng Lead | Approved with conditions | 2026-04-22 | Conditional on GAP-01 resolution |
| N. Abade | Compliance | Pending | TBC — compliance review 2026-05-13 | Awaiting GAP-03 |
| QA Lead | QA | Approved | 2026-04-22 | — |
````
