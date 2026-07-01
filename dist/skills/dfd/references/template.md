# Data Flow Diagram — Output Template (customize per project)

Every DFD deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Data Flow Diagram — <System or Process>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <system / subsystem / business process> |
| Level | <Level 0 context / Level 1 / Level 2> |
| Notation | <Gane-Sarson / Yourdon-DeMarco / informal> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <architecture docs / interface catalog / process walkthroughs> |
| Confidentiality | <public / internal / restricted / regulated> |

## 2. External Entities, Processes, and Data Stores
| ID | Element | Type | Owner | Description |
|---|---|---|---|---|
| EE-01 | <name> | External entity | <team / vendor> | <role in the system> |
| P-01 | <name> | Process | <owning team> | <transformation it performs> |
| DS-01 | <name> | Data store | <data owner> | <what it persists> |

## 3. Data Flows
| ID | From | To | Data label (meaning) | Payload summary | Sensitivity | Mode |
|---|---|---|---|---|---|---|
| F-01 | <ID> | <ID> | <business-meaning label> | <fields / record type> | <public / internal / PII / regulated> | <real-time / batch / event> |

## 4. Trust Boundaries and Sensitivity Annotations
| ID | Boundary or flow | Concern | Detail | Control or follow-up |
|---|---|---|---|---|
| T-01 | <F-ID or boundary label> | <trust / retention / minimization / masking / residency> | <why material> | <action, owner, due date> |

## 5. Derived Requirements
| ID | Requirement type | Statement | Source flow(s) | Owner |
|---|---|---|---|---|
| DR-01 | <interface / security / privacy / retention / monitoring / NFR> | <specific requirement> | <F-IDs> | <name> |

## 6. Diagram
```mermaid
flowchart LR
    %% External entities as rectangles
    EE1["<External Entity 1>"]
    EE2["<External Entity 2>"]

    %% Processes as rounded nodes
    P1(("<Process 1>"))
    P2(("<Process 2>"))

    %% Data stores as cylinder-style nodes
    DS1[("<Data Store 1>")]
    DS2[("<Data Store 2>")]

    EE1 -- "F-01: <data label>" --> P1
    P1 -- "F-02: <data label>" --> DS1
    P1 -- "F-03: <data label>" --> P2
    DS1 -- "F-04: <data label>" --> P2
    P2 -- "F-05: <data label>" --> EE2
    P2 -- "F-06: <data label>" --> DS2
```

## 7. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | <question> | <name> | <YYYY-MM-DD> |

## 8. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
