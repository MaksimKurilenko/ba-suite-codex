# Database Design — Output Template (customize per project)

Every database-design deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Database Design — <Subject Area>

## 1. Metadata
| Field | Value |
|---|---|
| Subject area | <e.g., Order Management> |
| Scope | <new / enhancement / refactor> |
| Target engine | <PostgreSQL 16 / SQL Server 2022 / Oracle 19c / MySQL 8 / etc.> |
| Modeling level | <conceptual / logical / physical> |
| Normalization target | <3NF / BCNF / dimensional (star/snowflake)> |
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Author | <name> |
| Reviewer (DBA/architect) | <name> |

## 2. Entities
| Entity ID | Entity name | Business definition | Primary key | Natural key | Expected volume | Growth rate | Lifecycle |
|---|---|---|---|---|---|---|---|
| ENT-01 | … | … | <PK columns> | <business key> | <rows> | <rows/day> | <append / updatable / SCD-2> |

## 3. Attributes
| Attr ID | Entity ID | Column | Data type | Null | Default | Constraint | Business rule trace |
|---|---|---|---|---|---|---|---|
| ATT-01 | ENT-01 | … | <type(size)> | <Y/N> | <default or —> | <CHECK / UNIQUE / …> | <BR-XX / REQ-XX> |

## 4. Relationships
| Rel ID | Parent entity | Child entity | Cardinality | Optionality | FK column | On delete | On update | Business meaning |
|---|---|---|---|---|---|---|---|---|
| REL-01 | ENT-01 | ENT-02 | 1:N | mandatory on child | <child.fk_col> | <RESTRICT/CASCADE/SET NULL> | <RESTRICT/CASCADE> | … |

## 5. Keys & Indexes
| Key ID | Entity ID | Type | Columns | Rationale |
|---|---|---|---|---|
| KEY-01 | ENT-01 | PK / AK / FK / IDX-BTREE / IDX-UNIQUE / IDX-GIN | (col1, col2) | … |

## 6. Integrity Rules
| Rule ID | Scope | Rule type | DDL expression / expression | Enforced at | Justification |
|---|---|---|---|---|---|
| IR-01 | ENT-01 | CHECK / UNIQUE / FK / TRIGGER / APPLICATION | `CHECK (col > 0)` | <DB / App / Both> | … |

## 7. Normalization Decisions
| Decision ID | Area | Form achieved | Deliberate deviation | Reason | Compensating control |
|---|---|---|---|---|---|
| ND-01 | ENT-01 | 3NF | Denormalized total_amount on Order | reporting latency | nightly recon + trigger |

## 8. ERD (Mermaid)
```mermaid
erDiagram
  <ENTITY_A ||--o{ ENTITY_B : "verb phrase">
  <ENTITY_A> {
    <type> <col> PK
    <type> <col>
  }
```

## 9. Sample DDL
```sql
-- Representative DDL covering tables, PK/FK, CHECK, UNIQUE, and one index
```

## 10. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Data owner | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| DBA / data architect | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Privacy / security | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````
