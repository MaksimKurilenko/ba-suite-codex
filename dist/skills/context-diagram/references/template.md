# Context Diagram — Output Template (customize per project)

Every context diagram deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Context Diagram — <System of Interest>

## 1. Metadata
| Field | Value |
|---|---|
| System of interest | <product / service / process name> |
| View type | <business context / system context / integration-focused> |
| Abstraction level | <enterprise / solution / component> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <interviews / architecture docs / integration catalog / prior diagrams> |
| Confidentiality | <public / internal / restricted / regulated> |

## 2. External Entities
| ID | Entity | Type | Owner | Role in interaction |
|---|---|---|---|---|
| E-01 | <name> | <human actor / org / upstream system / downstream system / enabling service> | <team or vendor> | <why this entity interacts with the system> |

## 3. Interactions
| ID | From | To | Interaction (business term) | Data/control exchanged | Direction | Mode |
|---|---|---|---|---|---|---|
| I-01 | <E-ID or system> | <E-ID or system> | <business-meaning label> | <payload / signal summary> | <inbound / outbound / bidirectional> | <real-time / batch / event / manual> |

## 4. Trust Boundaries and Risk Annotations
| ID | Boundary or interaction | Concern type | Detail | Control or follow-up |
|---|---|---|---|---|
| T-01 | <I-ID or boundary name> | <trust / sensitivity / dependency / latency / change-control> | <what makes it material> | <action, owner, or escalation route> |

## 5. Diagram
```mermaid
flowchart LR
    %% External entities on left and right of central system
    E1["<External Entity 1>"]
    E2["<External Entity 2>"]
    E3["<External Entity 3>"]
    E4["<External Entity 4>"]

    subgraph SOI["<System of Interest>"]
        SYS(("<System Name>"))
    end

    E1 -- "I-01: <label>" --> SYS
    SYS -- "I-02: <label>" --> E2
    E3 -- "I-03: <label>" --> SYS
    SYS -- "I-04: <label>" --> E4
```

## 6. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | <question> | <name> | <YYYY-MM-DD> |

## 7. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
