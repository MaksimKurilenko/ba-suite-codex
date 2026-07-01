# Requirements Traceability Matrix — Output Template (customize per project)

Every RTM deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Requirements Traceability Matrix — <Release / Baseline Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RTM-<NNNN> |
| Version | <x.y> |
| Status | <Draft / Provisional / Baselined / Superseded> |
| Date issued | <YYYY-MM-DD> |
| Baseline scope | <release / audit scope + snapshot date> |
| Baseline version label | <vR1.0 / audit-2026-Q2> |
| RTM owner | <name, role> |
| Update SLA | <e.g., within 24h of approved scope change> |
| Linked artifacts | <BRD, FRS, backlog, test plan, decision log, CR register> |

## 2. Trace Depth Model by Risk Tier
| Risk tier | Definition | Minimum trace depth | Evidence standard |
|---|---|---|---|
| R1 Regulatory / safety / financial control | Non-negotiable compliance impact | Source → Requirement → Design → Build → Test → Audit evidence → Control owner | Signed audit evidence, not placeholder tests |
| R2 High value / customer-critical | Material revenue, NPS, or SLA impact | Source → Requirement → Story → Test → Evidence | Executable test case + run report |
| R3 Medium | Supporting functionality | Requirement → Story → Test | Executable test case |
| R4 Low / cosmetic | Hygiene, UI polish | Requirement → Story | Reviewed — no dedicated test required |

## 3. Requirements Inventory (scope set)
| REQ ID | Source (BR / regulation / policy) | Requirement statement (brief) | Owner | Risk tier | Priority | Release inclusion | Status |
|---|---|---|---|---|---|---|---|
| REQ-001 | BR-<NN> / BRD-<NNNN> | … | <name> | <R1..R4> | <M/S/C/W> | <Yes / No / Deferred> | <Approved / In progress / Retired> |

## 4. Forward Traceability (Requirement → Delivery → Validation)
| REQ ID | Design artifact | Backlog item(s) | Build ref (commit / PR) | Test case ID(s) | Test status | Evidence link | Defects / CRs |
|---|---|---|---|---|---|---|---|
| REQ-001 | <FRS-NNNN §3 / ADR-NN> | <JIRA-NNN> | <repo@sha / PR #> | TC-<NNN>, TC-<NNN> | <Pass / Fail / Not run> | <URL> | <DEF-NN / CR-NN or None> |

## 5. Backward Traceability (Test / Defect → Requirement)
| Test / defect ID | Linked REQ ID(s) | Last run / opened | Result / severity | Resolution reference |
|---|---|---|---|---|
| TC-<NNN> | REQ-<NNN> | <YYYY-MM-DD> | <Pass / Fail / Blocked> | <report URL> |
| DEF-<NNN> | REQ-<NNN> | <YYYY-MM-DD> | <S1/S2/S3/S4> | <JIRA-NNN / CR-NN> |

## 6. Gap and Orphan Report
| Gap ID | Classification | Description | Affected REQ / artifact | Owner | Due date | Status |
|---|---|---|---|---|---|---|
| GAP-01 | <not started / implemented-unlinked / untestable / out-of-scope / duplicate ID / broken link> | … | REQ-<NNN> / TC-<NNN> | <name> | <YYYY-MM-DD> | <Open / Resolved> |

## 7. Coverage Summary
| Dimension | Target | Actual | Breakdown | Owner |
|---|---|---|---|---|
| Requirements with ≥1 test | 100% | <%> | <count covered / total> | <name> |
| R1 requirements with audit evidence | 100% | <%> | <count / total> | <name> |
| Tests with evidence link | 100% | <%> | <count / total> | <name> |
| Orphan tests (no REQ link) | 0 | <count> | — | <name> |
| Retired / superseded rows clearly marked | 100% | <%> | — | <name> |

## 8. Change Log and Baseline History
| Version | Date | Change summary | REQ IDs affected | Author |
|---|---|---|---|---|
| v<x.y> | <YYYY-MM-DD> | <added / removed / retired / re-linked> | REQ-<NNN>… | <name> |

## 9. Sign-off and Maintenance Ownership
| Role | Owner | Responsibility | Cadence |
|---|---|---|---|
| RTM owner | <name> | Overall baseline | Per release |
| Scope change liaison | <name> | Apply CRs within SLA | Per CR |
| Audit evidence liaison | <name> | Ensure R1 evidence current | Monthly |

| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
