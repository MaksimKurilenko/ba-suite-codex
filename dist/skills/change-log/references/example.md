# Change Log — Worked Example (reference only)

````markdown
# Change Log — Insurance Claims Portal BASELINE-2026-R1

## 1. Metadata
| Field | Value |
|---|---|
| Governed baseline | Claims Portal BRD v2.0 / BASELINE-2026-R1 |
| Log owner | M. Kurilenko (Lead BA) |
| Log version | v3.2 |
| Coverage window | 2026-01-15 to 2026-04-22 |
| Historical backfill boundary | 2025-11-03 — earliest reliable entry reconstructed from steerco minutes |
| Review forum | Claims Change Control Board (CCB) |
| Update cadence | Within 1 business day of CCB decision |
| Storage location | Jira CR project CLMS-CR + Confluence / Claims / Change Log |

## 2. Change Index
| ID | Title | Type | Status | Raised | Decided | Effective version |
|---|---|---|---|---|---|---|
| CR-01 | Add fraud-flag review step to FNOL flow | Scope | Approved | 2026-02-03 | 2026-02-10 | BRD v1.7 |
| CR-02 | Reduce max attachment size from 50MB to 25MB | Rule | Approved | 2026-02-18 | 2026-02-24 | BRD v1.8 |
| CR-03 | Remove multi-claim merge from MVP | Scope | Approved | 2026-03-04 | 2026-03-11 | BRD v1.9 |
| CR-04 | Add SLA indicator to claim status page | Requirement | Approved | 2026-03-12 | 2026-03-21 | BRD v1.9 |
| CR-05 | Tighten NFR availability from 99.5% to 99.9% | NFR | Rejected | 2026-03-18 | 2026-03-25 | None |
| CR-06 | Change approval chain for > 5pt scope moves | Governance | Approved | 2026-04-02 | 2026-04-04 | BRD v2.0 |
| CR-07 | Defer broker portal widget | Scope | Approved | 2026-04-10 | 2026-04-18 | BRD v2.0 |
| CR-08 | Add mandatory GDPR consent banner | Rule | Pending | 2026-04-19 | Pending | None |

## 3. Change Records
| ID | Requester | Rationale | Alternatives considered | Decision owner | Decision date | Status |
|---|---|---|---|---|---|---|
| CR-01 | S. Weber (PO) | Fraud team identified pattern requiring manual review | Automated-only flag; no fraud step | A. Brandt (CPO) | 2026-02-10 | Approved |
| CR-02 | R. Chen (Arch) | Storage + latency constraints at peak | Keep 50MB + add CDN | S. Weber | 2026-02-24 | Approved |
| CR-03 | L. Ortiz (Ops) | Low MVP value; moves to Phase 2 | Include with reduced scope | A. Brandt | 2026-03-11 | Approved |
| CR-04 | Customer Experience team | Complaint volume about lack of SLA visibility | Call-centre script only | S. Weber | 2026-03-21 | Approved |
| CR-05 | N. Abade (Compliance) | Align with regulatory review recommendation | Stay at 99.5%; move to 99.95% | R. Chen | 2026-03-25 | Rejected — cost impact disproportionate at MVP stage |
| CR-06 | PMO | Previous uncontrolled scope drift | BA + PO only (status quo) | A. Brandt | 2026-04-04 | Approved |
| CR-07 | S. Weber | Vendor integration delay | Reduce widget scope | A. Brandt | 2026-04-18 | Approved |
| CR-08 | N. Abade | New DPA guidance issued 2026-04-17 | Banner in later release | Pending — CCB 2026-04-25 | Pending | Pending |

## 4. Impacted Artefacts and Traceability
| CR ID | Impacted artefact | Type | Action | Version before | Version after |
|---|---|---|---|---|---|
| CR-01 | REQ-031; US-114, US-115 (new) | Requirement + story | Add | BRD v1.6 | BRD v1.7 |
| CR-02 | REQ-048; NFR-STG-02 | Requirement + NFR | Modify | BRD v1.7 | BRD v1.8 |
| CR-03 | REQ-060, REQ-061; US-130, US-131 | Requirement + story | Remove from MVP (moved to Phase 2 epic) | BRD v1.8 | BRD v1.9 |
| CR-04 | REQ-072; US-140 (new) | Requirement + story | Add | BRD v1.8 | BRD v1.9 |
| CR-06 | BRD front matter; CR template | Governance | Modify | BRD v1.9 | BRD v2.0 |
| CR-07 | REQ-090; US-160 | Requirement + story | Remove from MVP | BRD v1.9 | BRD v2.0 |
| CR-08 | REQ-100 (new draft); US-170 (new draft) | Requirement + story | Add (pending) | BRD v2.0 | Pending |

## 5. Severity and Volatility Classification
| CR ID | Change type | Origin function | Release phase | Volatility severity | Effort impact |
|---|---|---|---|---|---|
| CR-01 | Scope | Business | Baseline | Medium | +8 SP |
| CR-02 | Rule | Tech | Baseline | Low | -2 SP |
| CR-03 | Scope | Business | Baseline | Medium | -13 SP |
| CR-04 | Requirement | Business | Build | Low | +5 SP |
| CR-05 | NFR | Compliance | Build | Low (rejected) | 0 SP |
| CR-06 | Governance | PMO | Build | Low | 0 SP |
| CR-07 | Scope | Vendor | Build | Medium | -8 SP |
| CR-08 | Rule | Compliance | Build | Medium (pending) | TBC — est. +3 SP |

## 6. Summary View (Since Last Review)
| Period | Approved | Deferred | Rejected | Pending | Net scope delta |
|---|---|---|---|---|---|
| 2026-04-01 to 2026-04-22 | 2 (CR-06, CR-07) | 0 | 0 | 1 (CR-08) | -8 SP |
| 2026-03-01 to 2026-03-31 | 2 (CR-03, CR-04) | 0 | 1 (CR-05) | 0 | -8 SP |
| 2026-02-01 to 2026-02-28 | 2 (CR-01, CR-02) | 0 | 0 | 0 | +6 SP |

## 7. Volatility Trends and Signals
| ID | Signal | Evidence | Threshold breached | Response action | Owner |
|---|---|---|---|---|---|
| TRD-01 | Repeated late clarifications in FNOL feature | CR-01, CR-02 both touch FNOL area | Yes — threshold was 1 per feature per month | Schedule targeted elicitation workshop; tighten DoR for FNOL stories | M. Kurilenko |
| TRD-02 | Vendor-origin scope reductions | CR-07 | No — first instance | Monitor; re-check at next release | S. Weber |
| TRD-03 | Cumulative scope delta | -10 SP net across window | No — threshold -20% | Continue monitoring | A. Brandt |

## 8. Historical Coverage and Gaps
| Period | Coverage status | Notes |
|---|---|---|
| 2025-11-03 to 2025-12-31 | Reconstructed | Based on steerco minutes; two pre-baseline changes assumed merged into BRD v1.0 |
| 2026-01-01 to 2026-01-14 | Partial | Jira CR project created 2026-01-15; earlier items reconstructed from email thread |
| 2026-01-15 to present | Complete | All entries raised in Jira CR project |

## 9. Approval, Distribution, and Next Review
- **Log approver:** A. Brandt (CPO)
- **Approval date:** 2026-04-22
- **Distribution list:** CCB members, PO team, Architecture, Compliance, PMO, Release Manager
- **Executive summary view audience:** Steering Committee (Section 6 + 7 extracted)
- **Next review:** 2026-04-25 (scheduled CCB for CR-08)
````
