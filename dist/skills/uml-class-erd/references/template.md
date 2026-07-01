# UML Class / ERD — Output Template (customize per project)

Every UML class / ERD deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# UML Class / ERD — <Domain or Module>

## 1. Metadata
| Field | Value |
|---|---|
| Domain / module | <subject area> |
| Model type | <conceptual class / logical ERD / hybrid domain> |
| Audience | <business / engineering / mixed> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <glossary / prior model / interviews> |
| Confidentiality | <public / internal / restricted> |

## 2. Classes / Entities
| ID | Name | Owner | Scope | Description | Sensitivity |
|---|---|---|---|---|---|
| C-01 | <ClassName> | <team / steward> | <in-scope / referenced> | <role in the domain> | <public / internal / PII / regulated> |

## 3. Attributes and Operations
| ID | Class | Member | Kind | Type / Signature | Visibility | Required | Notes |
|---|---|---|---|---|---|---|---|
| M-01 | C-01 | <name> | <attribute / operation> | <type or method signature> | <+ public / - private / # protected> | <Y/N> | <constraint / default> |

## 4. Relationships
| ID | Left class | Relationship | Right class | Cardinality | Business rule |
|---|---|---|---|---|---|
| R-01 | C-01 | <association / aggregation / composition / inheritance / dependency> | C-02 | <1..1 / 1..* / 0..*> | <rule> |

## 5. Diagram
```mermaid
classDiagram
    class ClassOne {
        +string id
        +string name
        +doSomething() bool
    }
    class ClassTwo {
        +string id
        +string classOneId
        +status status
    }
    class ClassThree {
        +string id
        +decimal amount
    }

    ClassOne "1" --> "0..*" ClassTwo : owns (R-01)
    ClassTwo "1" --> "0..1" ClassThree : produces (R-02)
    ClassOne <|-- ClassThree : extends (R-03)
```

## 6. Traceability
| ID | Model element | Linked requirement / story / interface | Artefact |
|---|---|---|---|
| TR-01 | C-01 / R-01 | <REQ-ID or story> | <backlog / interface doc> |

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
