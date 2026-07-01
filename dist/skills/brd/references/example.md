# Business Requirements Document — Worked Example (reference only)

````markdown
# Business Requirements Document — Claims Portal Self-Service Enablement

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | BRD-0042 |
| Version | 1.1 |
| Status | In review |
| Date issued | 2026-04-22 |
| Business owner | S. Weber, Head of Claims Product |
| Document author | M. Kurilenko, Lead BA |
| Approvers | T. Novak (COO), N. Abade (Compliance), R. Chen (Eng Director) |
| Classification | Internal |
| Linked artifacts | FRS-0077, Jira epic CLAIM-214, Business Case BC-2026-11 |

## 2. Problem Statement and Business Context
- **Problem:** Policyholders cannot file or track first-notice-of-loss (FNOL) claims outside business hours, forcing 38% of claims through the call center and adding 2.4 days to cycle time.
- **Context:** Post-merger insurance entity consolidating two legacy claim platforms; regulator has flagged customer-facing digital gaps in the 2026 market review.
- **Evidence:** 2025 NPS drop from 42 to 29; call center volume +18% YoY; 12 complaints logged with the ombudsman citing portal unavailability.
- **Cost of inaction:** Projected £2.1M/yr call handling cost; potential conduct finding at next regulatory review.
- **In scope of this document:** Business objectives and scope for a policyholder self-service Claims Portal (MVP).

## 3. Business Objectives and Success Measures
| ID | Objective | KPI / metric | Baseline | Target | Measurement owner | Data source | Measurement date |
|---|---|---|---|---|---|---|---|
| OBJ-01 | Reduce FNOL cycle time | Average days from FNOL to first reserve | 4.1 days | 2.0 days | L. Ortiz | Guidewire ClaimCenter report | 2026-12-31 |
| OBJ-02 | Shift FNOL volume to digital | % of FNOL via portal | 0% | 45% | S. Weber | Portal analytics | 2026-12-31 |
| OBJ-03 | Improve customer sentiment | Claims-journey NPS | 29 | 45 | S. Weber | Quarterly NPS survey | 2027-03-31 |

## 4. Business Requirements
| ID | Requirement statement | Priority (MoSCoW) | Rationale | Source | Linked objective | Acceptance evidence |
|---|---|---|---|---|---|---|
| BR-01 | The business shall enable policyholders to submit FNOL 24/7 via an authenticated self-service portal. | Must | Drives cycle-time and digital-shift objectives | Workshop 2026-03-18 | OBJ-01, OBJ-02 | Portal FNOL submissions > 0 for 30 consecutive days |
| BR-02 | The business shall allow policyholders to view live claim status without calling the contact center. | Must | Addresses ombudsman complaints | Complaint log 2025 | OBJ-03 | Status page hits with < 2s latency, p95 |
| BR-03 | The business shall defer broker self-service capability to a later phase. | Won't | Broker volume is <8% of claims | Decision D-01 (2026-04-22) | — | Phase-2 backlog tagged |
| BR-04 | The business should retain all FNOL evidence for 7 years in line with regulatory retention policy. | Should | Regulatory baseline | Compliance policy CP-118 | OBJ-03 | Retention audit report |

## 5. Scope, Exclusions, and Assumptions
| Type | ID | Statement | Owner | Notes |
|---|---|---|---|---|
| In scope | IS-01 | FNOL submission, claim status view, document upload for policyholders | S. Weber | MVP |
| In scope | IS-02 | SSO via existing enterprise IdP | R. Chen | Mandatory |
| Out of scope | OS-01 | Broker portal functionality | S. Weber | Deferred to phase 2 |
| Out of scope | OS-02 | Native mobile app | S. Weber | Web-responsive only in MVP |
| Assumption | AS-01 | Existing IdP can support policyholder persona without licence change | R. Chen | To validate by 2026-05-06 |
| Constraint | CN-01 | Must comply with GDPR and local data-residency rules (EU-only hosting) | N. Abade | Non-negotiable |

## 6. Stakeholders, Impact, and Governance
| Stakeholder / group | Role in initiative | Impact (H/M/L) | Engagement mode | Decision authority |
|---|---|---|---|---|
| T. Novak (COO) | Sponsor | H | Approve | Yes — Steering Committee |
| S. Weber (Product) | Business owner | H | Approve | Yes — scope/roadmap |
| N. Abade (Compliance) | Regulator-facing | H | Approve | Yes — compliance sign-off |
| R. Chen (Eng Director) | Delivery lead | H | Consult | No — advisory |
| Call Centre Ops | Impacted operations | M | Consult | No |
| External auditor (Q4) | Regulatory reviewer | M | Inform | No |

## 7. Options Considered and Recommendation
| ID | Option | Summary | Benefits | Costs / risks | Feasibility | Recommendation |
|---|---|---|---|---|---|---|
| OPT-01 | Build in-house on existing Guidewire stack | Native integration, full control | Reuse of enterprise IdP, no vendor lock-in | 9-month timeline, capacity risk | M | Selected — lowest integration risk |
| OPT-02 | Buy SaaS claims portal (Vendor X) | Rapid go-live | 3-month go-live, lower capex | Data residency gaps, £1.4M 5y TCO | M | Rejected — data-residency risk |
| OPT-03 | Extend mobile app first | Digital-first optics | Appeals to younger segment | Ignores 71% web-primary user base | L | Rejected — poor fit to objectives |

## 8. Risks, Dependencies, and Open Decisions
| ID | Description | Type | Owner | Impact | Likelihood | Mitigation / due date |
|---|---|---|---|---|---|---|
| R-01 | IdP licensing may not cover policyholder persona | Risk | R. Chen | H | M | Confirm with IAM team by 2026-05-06 |
| R-02 | GDPR data-residency controls unconfirmed for document upload | Risk | N. Abade | H | L | Legal review by 2026-05-12 |
| D-01 | Document retention scope inside MVP | Open decision | N. Abade | M | — | Decide by 2026-05-02 |

## 9. Benefits Realization and Review Schedule
| Benefit ID | Description | Metric | Baseline | Target | Review checkpoint | Accountable owner |
|---|---|---|---|---|---|---|
| BEN-01 | Call-center cost reduction | £ cost per claim | £17.40 | £11.00 | 2027-03-31 | L. Ortiz |
| BEN-02 | Digital channel share | % FNOL via portal | 0% | 45% | 2026-12-31 | S. Weber |
| BEN-03 | Customer sentiment | Claims NPS | 29 | 45 | 2027-03-31 | S. Weber |

## 10. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| T. Novak | COO (Sponsor) | Pending | TBC — Steering Committee 2026-05-06 | — |
| S. Weber | Head of Claims Product | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | Conditional on R-02 resolution |
| R. Chen | Eng Director | Approved | 2026-04-22 | — |
````
