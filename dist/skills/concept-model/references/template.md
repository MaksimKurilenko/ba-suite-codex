# Conceptual Data Model — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Conceptual Data Model — <Domain / Initiative Name>

## 1. Model Metadata
| Field | Value |
|---|---|
| Model date | <YYYY-MM-DD> |
| Author | <name, role> |
| Version / status | <v0.1 draft / v1.0 approved> |
| Scope | <brief statement of what this model covers> |
| Subject areas in scope | <comma-separated list of subject areas> |
| Subject areas excluded | <explicitly out-of-scope areas, or "None recorded."> |
| Source glossary | <reference to glossary artifact / version / location> |
| Feeds / decision supported | <ERD, BRD section, architecture decision, data governance initiative> |
| Review date | <YYYY-MM-DD or TBC — <forum/date>> |

## 2. Entities
| ENT-ID | Entity | Definition | Glossary ref |
|---|---|---|---|
| ENT-01 | <Entity name — must match glossary term exactly> | <Business-level definition of what this entity represents> | <Glossary term / section / page> |

## 3. Relationships
| From | To | Type | Cardinality (From → To) | Meaning |
|---|---|---|---|---|
| <Entity name> | <Entity name> | <association / composition / aggregation> | <e.g. 1 → 0..*> | <Plain-English statement of what the relationship means in business terms> |

_Note: Relationships marked `[NEEDS INPUT]` on cardinality mean the business rule governing multiplicity has not been confirmed — see Section 4._

## 4. Assumptions & Unknowns
| Item | Description | Impact if wrong | Owner to confirm |
|---|---|---|---|
| <A-01 or [NEEDS INPUT] ref> | <What was assumed or what is unknown> | <What changes if this assumption is incorrect> | <Name or role> |

## 5. Handoff Notes to A8b ERD
- **Many-to-many relationships for resolution:** <list ENT pairs with `0..*` on both sides, suggest candidate associative entity names>
- **Physical design hints:** <any data type, key, or storage detail surfaced during elicitation — not included in this model, passed to A8b>
- **Glossary gaps discovered:** <entity concepts encountered that are missing from the glossary — flag to A1 for addition>
- **Open questions:** <anything that must be resolved before the ERD can be produced>
````
