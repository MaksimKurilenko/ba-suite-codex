# Conceptual Data Model — Worked Example (reference only)

````markdown
# Conceptual Data Model — Order Management Domain

## 1. Model Metadata
| Field | Value |
|---|---|
| Model date | 2026-06-26 |
| Author | M. Kurilenko, Senior BA |
| Version / status | v1.0 approved |
| Scope | Core order lifecycle — from customer placement through fulfilment; excludes payment processing and returns |
| Subject areas in scope | Customer, Order, Product, Fulfilment |
| Subject areas excluded | Payment processing, Returns & refunds, Inventory replenishment |
| Source glossary | Order Management Glossary v2.3 (Confluence: OM/Glossary) |
| Feeds / decision supported | A8b ERD for Order Management database; BRD Section 4 (Data Requirements) |
| Review date | 2026-07-03 — data architecture review board |

## 2. Entities
| ENT-ID | Entity | Definition | Glossary ref |
|---|---|---|---|
| ENT-01 | Customer | A person or organisation that has placed at least one Order with the business, or who holds an active account. Identified by a unique customer reference. | OM/Glossary §2.1 — "Customer" |
| ENT-02 | Order | A confirmed request from a Customer to purchase one or more Products, assigned a unique order number and a status reflecting its current lifecycle stage. | OM/Glossary §3.1 — "Order" |
| ENT-03 | OrderLine | A single line item within an Order, representing a quantity of a specific Product requested by the Customer. An Order must contain at least one OrderLine. | OM/Glossary §3.4 — "Order Line" |
| ENT-04 | Product | A distinct item or service offered for sale by the business, identified by a product code and described in the product catalogue. | OM/Glossary §4.1 — "Product" |
| ENT-05 | Fulfilment | The physical or digital dispatch event that satisfies one or more OrderLines, recorded when goods leave the warehouse or a digital delivery is triggered. | OM/Glossary §5.2 — "Fulfilment" |

## 3. Relationships
| From | To | Type | Cardinality (From → To) | Meaning |
|---|---|---|---|---|
| Customer | Order | association | 1 → 0..* | A Customer may have placed zero or many Orders; each Order belongs to exactly one Customer. |
| Order | OrderLine | composition | 1 → 1..* | An Order must contain at least one OrderLine; each OrderLine belongs to exactly one Order and cannot exist without it. |
| Product | OrderLine | association | 1 → 0..* | A Product may appear on zero or many OrderLines; each OrderLine references exactly one Product. |
| Fulfilment | OrderLine | association | 0..* → 1..* | A Fulfilment event covers one or many OrderLines; an OrderLine may be covered by zero or many Fulfilment events (e.g., split shipment). This is a many-to-many — flagged for associative entity resolution in ERD. |

_Note: The Fulfilment ↔ OrderLine relationship is many-to-many (`0..*` → `1..*`). An associative entity (e.g., FulfilmentLine) will be required at the ERD stage — see Section 5._

## 4. Assumptions & Unknowns
| Item | Description | Impact if wrong | Owner to confirm |
|---|---|---|---|
| A-01 | A Customer is defined as a person or organisation that has placed at least one Order; prospects (no orders yet) are excluded from this model. | If prospects must also be modelled, ENT-01 scope widens and a status attribute may be needed at the conceptual level. | J. Park (Product Owner) |
| A-02 | An Order belongs to exactly one Customer — orders cannot be shared across multiple customers (e.g., no split billing). | Cardinality on Customer → Order would change; additional entity (e.g., Account) may be needed. | L. Ortiz (Business Rules SME) |
| A-03 | A Product is a single catalogue entry; product variants (size, colour) are treated as separate Products in the current glossary definition. | If variants are modelled as sub-entities of Product, ENT-04 must be decomposed; new relationship needed. | P. Haas (Data Architect) |

## 5. Handoff Notes to A8b ERD
- **Many-to-many relationships for resolution:** ENT-05 (Fulfilment) ↔ ENT-03 (OrderLine) — `0..*` on both sides. Suggested associative entity: `FulfilmentLine`, capturing which OrderLine quantity was dispatched in which Fulfilment event.
- **Physical design hints:** During elicitation, stakeholders mentioned that Orders carry a timestamp, customer shipping address (at time of order), and a status code. These are physical attributes — not included here; passed to A8b for column-level design.
- **Glossary gaps discovered:** The concept of a "backorder" (an OrderLine that cannot be immediately fulfilled) was mentioned but has no glossary entry. Flagged to A1 for addition before ERD work begins.
- **Open questions:** Confirm whether a single OrderLine can be partially fulfilled across multiple Fulfilment events (assumed yes — drove the many-to-many above); if no, the Fulfilment → OrderLine relationship simplifies to `0..* → 1`.
````
