# Requirements Traceability Matrix — Worked Example (reference only)

````markdown
# Requirements Traceability Matrix — Claims Portal Release 1

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RTM-0009 |
| Version | 1.0 |
| Status | Baselined |
| Date issued | 2026-04-22 |
| Baseline scope | Claims Portal Release 1 (target GA 2026-07-15); snapshot 2026-04-21 |
| Baseline version label | vR1.0 |
| RTM owner | M. Kurilenko, Lead BA |
| Update SLA | Within 24h of any approved scope change; full sweep weekly |
| Linked artifacts | BRD-0042 v1.1, FRS-0077 v0.6, Jira epic CLAIM-214, TP-0077, Decision log DLG-0077 |

## 2. Trace Depth Model by Risk Tier
(Standard tiering as above; applied below.)

## 3. Requirements Inventory (scope set)
| REQ ID | Source | Requirement statement (brief) | Owner | Risk tier | Priority | Release inclusion | Status |
|---|---|---|---|---|---|---|---|
| REQ-001 | BR-101, BR-106 / BRD-0042 | Authenticate policyholder via enterprise SSO | R. Chen | R1 | Must | Yes | Approved |
| REQ-002 | BR-101, BR-102 | Create FNOL draft on active policy | L. Ortiz | R2 | Must | Yes | Approved |
| REQ-003 | BR-105, BR-108 / FCA DISP 1.9 | Upload documents with virus scan and 7-year retention | N. Abade | R1 | Must | Yes | Approved |
| REQ-004 | BR-103, BR-104 | Submit FNOL with intake routing | L. Ortiz | R1 | Must | Yes | Approved |
| REQ-005 | BR-101 / BR-02 | View claim status | S. Weber | R2 | Must | Yes | Approved |
| REQ-006 | Policy CP-202 / WCAG 2.2 AA | Accessibility baseline | UX Lead | R1 | Should | Yes | In progress |
| REQ-007 | BR-107 | Auto-withdraw stale FNOL drafts | L. Ortiz | R3 | Should | Yes | In progress |
| REQ-008 | BRD-0042 BR-03 | Broker self-service portal | S. Weber | R3 | Won't | Deferred | Retired from R1 |

## 4. Forward Traceability (Requirement → Delivery → Validation)
| REQ ID | Design artifact | Backlog item(s) | Build ref (commit / PR) | Test case ID(s) | Test status | Evidence link | Defects / CRs |
|---|---|---|---|---|---|---|---|
| REQ-001 | FRS-0077 §3 FR-001, IRD-0031 | CLAIM-215 | claims-portal@a3f91c2 / PR #412 | TC-101, TC-102 | Pass | Xray run 2026-04-20 | None |
| REQ-002 | FRS-0077 §3 FR-002, DT-0014 R-07 | CLAIM-216 | claims-portal@b77d9e8 / PR #418 | TC-110, TC-111, TC-112, TC-115, TC-116 | Pass | Xray run 2026-04-20 | None |
| REQ-003 | FRS-0077 §3 FR-003, IRD-0033 | CLAIM-217 | claims-portal@c14aa51 / PR #421 | TC-120, TC-121, TC-122, TC-125 | Pass (TC-125 pending audit-evidence review) | Xray run 2026-04-21; Retention audit report pending | DEF-01 (resolved) |
| REQ-004 | FRS-0077 §3 FR-004, DT-0014, IRD-0032 | CLAIM-218, CLAIM-240 | claims-portal@d902fe0 / PR #430 | TC-130, TC-131, TC-135, TC-136, TC-137 | Pass (TC-131 pending chaos env) | Chaos test booked 2026-05-06 | DEF-04 (fixed) |
| REQ-005 | FRS-0077 §3 FR-005 | CLAIM-219 | claims-portal@e31b227 / PR #433 | TC-140 | Pass | APM dashboard `portal-cc` | DEF-01 linkage |
| REQ-006 | UX design UX-2026-07 | CLAIM-220 | — (design phase) | Accessibility audit (pending) | Not run | Audit booked 2026-06-10 | DEF-03 open |
| REQ-007 | FRS-0077 §5 ST-03 | CLAIM-221 | claims-portal@f0a7714 / PR #440 | TC-150 | Not run | — | GAP-03 open |
| REQ-008 | — | — | — | — | — | — | Retired — see CR-2026-04 |

## 5. Backward Traceability (Test / Defect → Requirement)
| Test / defect ID | Linked REQ ID(s) | Last run / opened | Result / severity | Resolution reference |
|---|---|---|---|---|
| TC-101 | REQ-001 | 2026-04-20 | Pass | Xray run #1411 |
| TC-111 | REQ-002 | 2026-04-20 | Pass | Xray run #1414 |
| TC-121 | REQ-003 | 2026-04-21 | Pass | Xray run #1418 |
| TC-131 | REQ-004 | — | Not run | Chaos env 2026-05-06 |
| TC-140 | REQ-005 | 2026-04-20 | Pass | Xray run #1420 |
| DEF-01 | REQ-005 | 2026-04-22 | S1 | Resolved in FRS v0.7 (DEF-01 fix) |
| DEF-03 | REQ-006 | 2026-04-22 | S2 | Open — owner UX Lead |
| DEF-04 | REQ-004 | 2026-04-22 | S3 | Fixed in FRS v0.7-draft |

## 6. Gap and Orphan Report
| Gap ID | Classification | Description | Affected REQ / artifact | Owner | Due date | Status |
|---|---|---|---|---|---|---|
| GAP-01 | Untestable | REQ-006 accessibility lacks measurable AC; audit not yet scheduled with auditor | REQ-006 | UX Lead | 2026-05-09 | Open |
| GAP-02 | Implemented-unlinked | 3 PRs on CLAIM-240 not linked to REQ-004 in Jira | REQ-004 / CLAIM-240 | M. Iqbal | 2026-04-25 | Open |
| GAP-03 | Broken link | FRS link from REQ-007 to §5 returns 404 after Confluence move | REQ-007 | M. Kurilenko | 2026-04-24 | Resolved |
| GAP-04 | Out-of-scope | REQ-008 retired from R1; must be clearly labelled and excluded from R1 coverage numbers | REQ-008 | M. Kurilenko | 2026-04-22 | Resolved |

## 7. Coverage Summary
| Dimension | Target | Actual | Breakdown | Owner |
|---|---|---|---|---|
| Requirements with ≥1 test | 100% | 100% | 7 of 7 in-scope (REQ-008 excluded as retired) | M. Kurilenko |
| R1 requirements with audit evidence | 100% | 75% | 3 of 4 (REQ-006 pending audit) | N. Abade |
| Tests with evidence link | 100% | 95% | 19 of 20 (TC-131 pending chaos env) | QA Lead |
| Orphan tests (no REQ link) | 0 | 0 | — | QA Lead |
| Retired / superseded rows marked | 100% | 100% | REQ-008 tagged Retired | M. Kurilenko |

## 8. Change Log and Baseline History
| Version | Date | Change summary | REQ IDs affected | Author |
|---|---|---|---|---|
| v0.9 | 2026-04-10 | Initial population after FRS v0.5 | REQ-001..REQ-007 | M. Kurilenko |
| v0.95 | 2026-04-18 | Retired REQ-008 per CR-2026-04 | REQ-008 | M. Kurilenko |
| v1.0 | 2026-04-22 | Baselined as vR1.0 | All | M. Kurilenko |

## 9. Sign-off and Maintenance Ownership
| Role | Owner | Responsibility | Cadence |
|---|---|---|---|
| RTM owner | M. Kurilenko | Overall baseline integrity | Per release + weekly sweep |
| Scope change liaison | M. Kurilenko | Apply CRs within 24h SLA | Per CR |
| Audit evidence liaison | N. Abade | Ensure R1 items have current audit evidence | Monthly |
| Test evidence liaison | QA Lead | Ensure test links resolve and run reports are current | Per sprint |

| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| S. Weber | Product Owner | Approved | 2026-04-22 | — |
| R. Chen | Eng Director | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | GAP-01 must close by 2026-05-09 |
| QA Lead | QA | Approved | 2026-04-22 | — |
````
