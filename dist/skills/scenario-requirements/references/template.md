# Scenario-Based Requirements — Output Template (customize per project)

Every scenario-requirements deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Scenario-Based Requirements — <Feature / Flow Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | SCR-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| Feature / flow | <name> |
| Scope | <module / journey / release> |
| Author | <name, role> |
| Reviewers | <name (role), …> |
| Linked artifacts | <FRS, backlog epics, business rules catalog, test plan> |

## 2. Actors, Triggers, and Preconditions
| ID | Actor / persona | Role in scope | Typical trigger | Preconditions |
|---|---|---|---|---|
| ACT-01 | <persona> | <primary / secondary / system> | <event> | <system / data state> |

## 3. Scenario Risk Tiering
| Tier | Definition | Coverage depth required |
|---|---|---|
| T1 Critical | Direct safety, regulatory, financial, or customer-trust exposure | Happy + all alt + all exception + recovery + operational |
| T2 High | High user volume or revenue impact, recoverable if fails | Happy + alt + key exceptions + recovery |
| T3 Medium | Moderate frequency, workaround available | Happy + alt + top exceptions |
| T4 Low | Low frequency or cosmetic | Happy + one exception |

## 4. Scenario Inventory
| SC ID | Scenario name | Path type | Tier | Actor(s) | Linked FR / BR | Priority (MoSCoW) |
|---|---|---|---|---|---|---|
| SC-01 | <name> | <Happy / Alt / Exception / Recovery / Operational> | <T1..T4> | ACT-<NN> | FR-<NN>, BR-<NN> | <Must/Should/Could> |

## 5. Scenario Details (repeat block per SC)

### SC-<NN> — <Name>
| Field | Value |
|---|---|
| Tier | <T1..T4> |
| Path type | <Happy / Alt / Exception / Recovery / Operational> |
| Actors | ACT-<NN> |
| Preconditions | <bullet list> |
| Trigger | <event> |
| Main steps | 1. … 2. … 3. … |
| Branches / variations | <list of alt paths, referencing other SC IDs> |
| Expected outcome | <observable end state> |
| Observability / evidence | <UI message / log / metric / audit record> |
| Recovery (for exceptions) | <steps to resume normal state or escalate> |
| Data conditions | <inputs, boundary values, state> |
| Linked rules | BR-<NN> |
| Acceptance criteria | Given <precondition>, When <trigger>, Then <expected>, And <observability> |

## 6. Scenario-to-Requirement-to-Test Traceability
| SC ID | Linked FR / BR | Test case ID | Validation method | Evidence target |
|---|---|---|---|---|
| SC-01 | FR-<NN>, BR-<NN> | TC-<NNN> | <Integration / UAT / Performance / Audit> | <Xray report / audit log> |

## 7. Gaps, Assumptions, and Open Questions
| ID | Type | Description | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| GAP-01 | <missing scenario / unknown rule / validation gap> | … | <name> | <forum> | <YYYY-MM-DD> |

## 8. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
