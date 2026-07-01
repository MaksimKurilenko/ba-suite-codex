# Functional Requirements Specification — Output Template (customize per project)

Every FRS must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Functional Requirements Specification — <System / Module Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | FRS-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined / Superseded> |
| Date issued | <YYYY-MM-DD> |
| System / module | <name> |
| Upstream BRD | BRD-<NNNN> v<x.y> |
| Author | <name, role> |
| Reviewers | <name (role), …> |
| Approvers | <name (role), …> |
| Linked artifacts | <backlog epics, test plan, interface specs, data dictionary> |

## 2. Scope and Functional Decomposition
- **System purpose:** <1-2 sentences>
- **Organizing model:** <module / feature / use case / process step / interface>
- **In scope functions:** <bullet list>
- **Out of scope / deferred functions:** <bullet list>
- **Assumptions about environment, data, and interfaces:** <bullet list>

## 3. Functional Requirements
| ID | Function | Trigger | Inputs | Processing rules / references | Outputs | Exception behavior | Priority | Linked BR |
|---|---|---|---|---|---|---|---|---|
| FR-001 | <name> | <event / API call / schedule> | <fields, types> | <rule IDs, calc logic> | <fields, UI, events> | <exception IDs> | <Must/Should/Could> | BR-<NN> |

## 4. Validation Rules
| ID | Applies to FR | Field / input | Rule | Error code / message | Severity |
|---|---|---|---|---|---|
| VAL-01 | FR-001 | <field> | <condition / regex / range> | <code — "<message>"> | <Block / Warn> |

## 5. State Model and Transitions
| ID | Entity / object | From state | To state | Triggering FR | Condition | Side effect |
|---|---|---|---|---|---|---|
| ST-01 | <entity> | <state> | <state> | FR-001 | <condition> | <event / notification / audit record> |

## 6. Interfaces and Dependencies
| ID | Interface / dependency | Type | Provider | Consumer | Payload / reference | Failure mode | SLA / timeout | Owner |
|---|---|---|---|---|---|---|---|---|
| IF-01 | <name> | <sync API / async event / file / batch> | <system> | <system> | <schema ref or IRD ID> | <retry / fallback / fail-fast> | <ms / %> | <name> |

## 7. Error and Exception Catalog
| ID | Code | Message (user-facing) | Triggering condition | Linked FR / VAL | Recovery action | Logged? |
|---|---|---|---|---|---|---|
| ERR-01 | E-<NNNN> | "<message>" | <when raised> | FR-001, VAL-01 | <retry / escalate / manual> | <Yes / No — target system> |

## 8. Acceptance Evidence and Traceability
| FR ID | Acceptance evidence | Test case ID | Validation method | Backlog item | Decision / CR reference |
|---|---|---|---|---|---|
| FR-001 | <observable signal> | TC-<NNN> | <unit / integration / UAT / audit review> | <JIRA-123> | <D-NN / CR-NN or None> |

## 9. Open Questions and Change Log
| Type | ID | Description | Owner | Due date / version introduced |
|---|---|---|---|---|
| Open question | OQ-01 | … | <name> | <YYYY-MM-DD> |
| Change | CH-01 | <what changed in this version> | <author> | v<x.y> |

## 10. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
