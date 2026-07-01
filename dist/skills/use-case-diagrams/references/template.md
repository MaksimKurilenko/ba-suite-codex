# Use Case Diagram — Output Template (customize per project)

Every use case diagram deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Use Case Diagram — <System Boundary>

## 1. Metadata
| Field | Value |
|---|---|
| System boundary | <system under analysis> |
| Audience | <business / delivery / mixed> |
| Purpose | <context model / pre-story decomposition / interaction summary> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <interviews / process docs / prior use cases> |
| Confidentiality | <public / internal / restricted> |

## 2. Actors
| ID | Actor | Type | External to system? | Goal summary |
|---|---|---|---|---|
| A-01 | <name> | <human / org / external system> | <Y/N> | <why they use the system> |

## 3. Use Cases
| ID | Use case | Primary actor | Supporting actors | Goal level | Preconditions | Success outcome |
|---|---|---|---|---|---|---|
| UC-01 | <verb-noun name> | A-XX | <A-IDs or None> | <user goal / subfunction / summary> | <state required> | <observable result> |

## 4. Include / Extend Relationships
| ID | From UC | Type | To UC | Justification |
|---|---|---|---|---|
| REL-01 | UC-XX | <include / extend> | UC-YY | <why the relationship clarifies shared or conditional behavior> |

## 5. Diagram
```mermaid
flowchart LR
    A1(("Actor 1"))
    A2(("Actor 2"))
    A3(("External System"))

    subgraph SYS["System Boundary — <System Name>"]
        UC1(["UC-01 Use case 1"])
        UC2(["UC-02 Use case 2"])
        UC3(["UC-03 Use case 3"])
        UC4(["UC-04 Use case 4"])
    end

    A1 --> UC1
    A1 --> UC2
    A2 --> UC3
    UC3 -. include .-> UC4
    UC2 -. extend .-> UC1
    UC3 --> A3
```

## 6. Downstream Derivation (Stories / Scenarios)
| ID | Use case | Derived artefact | Owner |
|---|---|---|---|
| D-01 | UC-01 | <story / scenario / interface note> | <name> |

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
