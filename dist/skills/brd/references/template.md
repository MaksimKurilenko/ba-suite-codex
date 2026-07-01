# Business Requirements Document — Output Template (customize per project)

Every BRD must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Business Requirements Document — <Initiative Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | BRD-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined / Superseded> |
| Date issued | <YYYY-MM-DD> |
| Business owner | <name, role> |
| Document author | <name, role> |
| Approvers | <name (role), …> |
| Classification | <public / internal / restricted / regulated> |
| Linked artifacts | <FRS, backlog epic, business case, decision log> |

## 2. Problem Statement and Business Context
- **Problem:** <1-3 sentences, no solution language>
- **Context:** <market, operational, regulatory triggers>
- **Evidence:** <data points, incidents, complaints, strategic mandates>
- **Cost of inaction:** <financial, compliance, reputational>
- **In scope of this document:** <what this BRD governs>

## 3. Business Objectives and Success Measures
| ID | Objective | KPI / metric | Baseline | Target | Measurement owner | Data source | Measurement date |
|---|---|---|---|---|---|---|---|
| OBJ-01 | … | … | … | … | <name> | <system / report> | <YYYY-MM-DD> |

## 4. Business Requirements
| ID | Requirement statement | Priority (MoSCoW) | Rationale | Source | Linked objective | Acceptance evidence |
|---|---|---|---|---|---|---|
| BR-01 | The business shall … | <Must / Should / Could / Won't> | … | <stakeholder / doc> | OBJ-01 | <measurable signal> |

## 5. Scope, Exclusions, and Assumptions
| Type | ID | Statement | Owner | Notes |
|---|---|---|---|---|
| In scope | IS-01 | … | <name> | … |
| Out of scope | OS-01 | … | <name> | reason for exclusion |
| Assumption | AS-01 | … | <name> | validation date |
| Constraint | CN-01 | … | <name> | source (policy / contract / tech) |

## 6. Stakeholders, Impact, and Governance
| Stakeholder / group | Role in initiative | Impact (H/M/L) | Engagement mode | Decision authority |
|---|---|---|---|---|
| <name / group> | <sponsor / consumer / regulator / supplier> | <H/M/L + note> | <approve / consult / inform> | <yes / no — forum> |

## 7. Options Considered and Recommendation
| ID | Option | Summary | Benefits | Costs / risks | Feasibility | Recommendation |
|---|---|---|---|---|---|---|
| OPT-01 | … | … | … | … | <H/M/L> | <Selected / Rejected — reason> |

## 8. Risks, Dependencies, and Open Decisions
| ID | Description | Type | Owner | Impact | Likelihood | Mitigation / due date |
|---|---|---|---|---|---|---|
| R-01 | … | <risk / dependency / open decision> | <name> | <H/M/L> | <H/M/L> | <plan + YYYY-MM-DD> |

## 9. Benefits Realization and Review Schedule
| Benefit ID | Description | Metric | Baseline | Target | Review checkpoint | Accountable owner |
|---|---|---|---|---|---|---|
| BEN-01 | … | … | … | … | <YYYY-MM-DD> | <name> |

## 10. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
