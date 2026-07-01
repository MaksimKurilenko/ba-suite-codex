# CRUD Matrix — Output Template (customize per project)

Every CRUD matrix deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# CRUD Matrix — <Domain / Process Scope>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | CRUD-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| Scope | <process area / bounded context> |
| Matrix owner | <name, role> |
| Contributors | <name (role), …> |
| Linked artifacts | <ERD, process model, data dictionary, business rules catalog> |

## 2. Legend and Conventions
| Symbol | Meaning |
|---|---|
| C | Creates the entity (new instance) |
| R | Reads (queries or displays) |
| U | Updates attributes or state |
| D | Deletes (hard delete) |
| A | Archives / soft-delete with retention |
| — | No interaction |

- **State-aware updates:** where an update changes entity state, record the target state in Section 5.
- **Retention over delete:** if business rule forbids hard delete, use `A` and document retention in Section 6.
- **Multi-writer collisions:** any entity with `C` or `U` from more than one process must appear in Section 7.

## 3. Entities and Processes in Scope
| ENT ID | Entity | Business owner | Authoritative system | Sensitivity | Lifecycle states |
|---|---|---|---|---|---|
| ENT-01 | <entity> | <name, role> | <system> | <PII / PCI / Internal / Public> | <list of states> |

| PRC ID | Process / use case | Primary actor | Trigger | Linked UC / FR |
|---|---|---|---|---|
| PRC-01 | <process> | <actor> | <event> | UC-<NN> / FR-<NN> |

## 4. CRUD Matrix
| Process \ Entity | ENT-01 <name> | ENT-02 <name> | ENT-03 <name> | ENT-04 <name> | … |
|---|---|---|---|---|---|
| PRC-01 <name> | C | R | — | U | … |
| PRC-02 <name> | — | R, U | A | — | … |
| PRC-03 <name> | — | — | — | R | … |

## 5. State-Transition Detail (for U cells that change state)
| ID | Process | Entity | Update type | From state | To state | Condition / linked BR |
|---|---|---|---|---|---|---|
| STU-01 | PRC-<NN> | ENT-<NN> | <state change / field update / both> | <state> | <state> | <condition + BR-<NN>> |

## 6. Ownership, Retention, and Audit Derivation
| Entity | Create owner | Update owners | Archive/delete owner | Retention policy | Audit expectation |
|---|---|---|---|---|---|
| ENT-<NN> | PRC-<NN> | PRC-<NN>, PRC-<NN> | PRC-<NN> | <N years, trigger> | <audit event / log / evidence> |

## 7. Multi-Writer Collisions and Risks
| ID | Entity | Colliding processes | Nature of collision | Risk | Resolution |
|---|---|---|---|---|---|
| COL-01 | ENT-<NN> | PRC-<NN>, PRC-<NN> | <both update same field / different update reasons> | <data-quality / governance / coupling> | <split update, add precedence, move owner> |

## 8. Derived Requirements (Permissions, Audit, Lifecycle)
| REQ ID | Requirement statement | Type | Linked entity / process | Source CRUD row / COL / STU | Owner |
|---|---|---|---|---|---|
| DRV-01 | … | <Permission / Audit / Lifecycle / Retention> | ENT-<NN> / PRC-<NN> | <matrix cell or ID> | <name> |

## 9. Gaps and Open Questions
| ID | Type | Description | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|
| GAP-01 | <missing owner / unowned update / retention unclear / coupling> | … | <name> | <forum> | <YYYY-MM-DD> |

## 10. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
