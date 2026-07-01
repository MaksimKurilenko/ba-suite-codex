# Entity Relationship Diagram — Output Template (customize per project)

Every ERD deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Entity Relationship Diagram — <Domain or System>

## 1. Metadata
| Field | Value |
|---|---|
| Domain / system | <subject area> |
| Abstraction level | <conceptual / logical / physical> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <glossary / data dictionary / system of record> |
| Confidentiality | <public / internal / restricted / regulated> |

## 2. Entities
| ID | Entity | Owner | Scope | Description | Sensitivity |
|---|---|---|---|---|---|
| E-01 | <EntityName> | <team / steward> | <in-scope / referenced external> | <business meaning> | <public / internal / PII / regulated> |

## 3. Key Attributes
| ID | Entity | Attribute | Type | Key role | Required | Sensitivity |
|---|---|---|---|---|---|---|
| A-01 | E-01 | <name> | <string / int / date / enum / …> | <PK / FK-to-E-XX / natural key / none> | <Y/N> | <public / internal / PII / regulated> |

## 4. Relationships
| ID | Left entity | Relationship verb | Right entity | Cardinality | Optionality | Business rule |
|---|---|---|---|---|---|---|
| R-01 | E-01 | <verb> | E-02 | <1:1 / 1:N / N:M> | <mandatory / optional on either side> | <rule that justifies the relationship> |

## 5. Diagram
```mermaid
erDiagram
    ENTITY_ONE ||--o{ ENTITY_TWO : "verbs (R-01)"
    ENTITY_TWO }o--|| ENTITY_THREE : "verbs (R-02)"
    ENTITY_ONE ||--o{ ENTITY_FOUR : "verbs (R-03)"

    ENTITY_ONE {
        string id PK
        string name
        date created_at
    }
    ENTITY_TWO {
        string id PK
        string entity_one_id FK
        string status
    }
    ENTITY_THREE {
        string id PK
        string code
    }
    ENTITY_FOUR {
        string id PK
        string entity_one_id FK
        decimal amount
    }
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
