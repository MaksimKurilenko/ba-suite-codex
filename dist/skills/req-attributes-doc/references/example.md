# Requirements Attribute Application — Worked Example (reference only)

````markdown
# Requirements Attribute Application — Claims Portal FNOL FRS

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RAD-0021 |
| Version | 0.3 |
| Status | In review |
| Date issued | 2026-04-22 |
| Specification scope | FRS-0077 FR-001 through FR-005 (FNOL submission + status) |
| Attribute model reference | RAM-0014 v1.0 |
| Author | M. Kurilenko, Lead BA |
| Reviewers | R. Chen (Eng Lead), N. Abade (Compliance), QA Lead |
| Linked artifacts | FRS-0077, RTM-0009, Test Plan TP-0077 |

## 2. Attribute Dictionary Applied
| ID | Attribute | Allowed values | Mandatory in this spec? | Notes / deviations from RAM |
|---|---|---|---|---|
| ATT-01 | Priority | Must, Should, Could, Won't | Yes | — |
| ATT-02 | Status | Draft, Approved, Implemented, Verified, Retired | Yes | Spec-level lifecycle, different from Jira item lifecycle |
| ATT-03 | Owner (BA) | user ref | Yes | — |
| ATT-04 | Source | Workshop, Interview, Policy, Regulator, Support ticket | Yes | — |
| ATT-05 | Risk | High, Medium, Low | Yes | — |
| ATT-06 | Compliance tag | GDPR, FCA, PCI, None | Conditional (data touched) | — |
| ATT-07 | Data sensitivity | PII, PCI, Internal, Public | Conditional (data touched) | — |
| ATT-08 | Validation method | Unit, Integration, UAT, Audit review | Yes | Multi-select permitted |
| ATT-09 | Acceptance evidence | URL | Yes at Verified | — |
| ATT-10 | Dependencies | REQ/IF IDs | Conditional | — |

## 3. Requirements with Applied Attributes
| REQ ID | Requirement statement (brief) | Priority | Status | Owner | Source | Risk | Compliance tag | Validation method | Acceptance evidence | Dependencies |
|---|---|---|---|---|---|---|---|---|---|---|
| REQ-001 (FR-001) | Authenticate policyholder via enterprise SSO | Must | Approved | M. Kurilenko | Workshop 2026-03-18 | H | GDPR | Integration, UAT | TC-101 | IF-01 |
| REQ-002 (FR-002) | Create FNOL draft bound to active policy | Must | Approved | M. Kurilenko | Workshop 2026-03-18 | M | GDPR | Integration | TC-110 | IF-02 |
| REQ-003 (FR-003) | Upload supporting documents with virus scan | Must | Draft | M. Kurilenko | Compliance policy CP-118 | H | GDPR, FCA | Integration, Audit review | TBC — QA Lead 2026-05-06 | IF-03 |
| REQ-004 (FR-004) | Submit FNOL to ClaimCenter | Must | Approved | M. Kurilenko | Workshop 2026-03-18 | H | GDPR | Integration, UAT | TC-130 | IF-02 |
| REQ-005 (FR-005) | View live claim status | Must | Approved | M. Kurilenko | Complaint log 2025 | M | None | Integration, Performance | TC-140 | IF-02 |
| REQ-006 | Accessibility: WCAG 2.2 AA for all policyholder screens | Should | Draft | UX Lead | Policy CP-202 | M | None | Audit review | TBC — UX Lead 2026-05-09 | None |

## 4. Readiness Assessment per Item
| REQ ID | Ready for refinement? | Ready for sprint? | Ready for release? | Missing attributes | Blocker action |
|---|---|---|---|---|---|
| REQ-001 | Yes | Yes | No (not yet verified) | — | Await TC-101 pass |
| REQ-002 | Yes | Yes | No | — | Await TC-110 pass |
| REQ-003 | Yes | No | No | ATT-09 | QA Lead to link evidence by 2026-05-06 |
| REQ-004 | Yes | Yes | No | — | Await TC-130 pass |
| REQ-005 | Yes | Yes | No | — | Await TC-140 pass |
| REQ-006 | No | No | No | ATT-09, formal sign-off | UX Lead to publish accessibility evidence plan by 2026-05-09 |

## 5. Attribute Defect Log
| ID | REQ ID | Defect type | Description | Severity | Owner | Due date | Status |
|---|---|---|---|---|---|---|---|
| AD-01 | REQ-003 | missing | ATT-09 evidence link absent | M | QA Lead | 2026-05-06 | Open |
| AD-02 | REQ-006 | missing | No validation method confirmed, ATT-08 partial | M | UX Lead | 2026-05-09 | Open |
| AD-03 | REQ-002 | contradictory | ATT-06 set to `None` but REQ touches PII — should be GDPR | H | M. Kurilenko | 2026-04-24 | Fixed (v0.3) |

## 6. Aggregate Coverage View
| Attribute | Coverage % | Populated | Missing | Target | Trend vs last review |
|---|---|---|---|---|---|
| ATT-01 Priority | 100% | 6 | 0 | 100% | flat |
| ATT-05 Risk | 100% | 6 | 0 | 100% | up |
| ATT-06 Compliance tag | 83% | 5 | 1 | 100% | up |
| ATT-08 Validation method | 100% | 6 | 0 | 100% | flat |
| ATT-09 Acceptance evidence | 67% | 4 | 2 | 100% at Verified | up |

## 7. Sign-off and Next Review
| Reviewer | Role | Decision | Date | Next review date |
|---|---|---|---|---|
| S. Weber | Product Owner | Approved | 2026-04-22 | 2026-05-13 |
| R. Chen | Eng Lead | Approved | 2026-04-22 | 2026-05-13 |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | 2026-05-06 |
| QA Lead | QA | Pending | TBC — after AD-01 resolution | 2026-05-06 |
````
