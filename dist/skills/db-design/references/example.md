# Database Design — Worked Example (reference only)

````markdown
# Database Design — Order Management (Checkout Service)

## 1. Metadata
| Field | Value |
|---|---|
| Subject area | Order Management |
| Scope | New schema for Checkout v2 |
| Target engine | PostgreSQL 16 |
| Modeling level | Logical + Physical |
| Normalization target | 3NF with deliberate denormalization on Order.total_amount |
| Version | 1.0.0 |
| Effective date | 2026-04-22 |
| Author | M. Kurilenko (BA) |
| Reviewer (DBA/architect) | T. Novak |

## 2. Entities
| Entity ID | Entity name | Business definition | Primary key | Natural key | Expected volume | Growth rate | Lifecycle |
|---|---|---|---|---|---|---|---|
| ENT-01 | Customer | Natural/legal person placing orders | customer_id (uuid) | email (unique) | 2M | 3k/day | updatable |
| ENT-02 | Order | Commercial agreement to fulfill items | order_id (uuid) | order_number (unique) | 10M | 30k/day | append + status updates |
| ENT-03 | OrderLine | One product entry within an order | order_line_id (uuid) | (order_id, line_no) | 35M | 100k/day | append |
| ENT-04 | Product | Sellable SKU snapshot | product_id (uuid) | sku (unique) | 50k | 100/day | SCD-2 |
| ENT-05 | Address | Shipping/billing postal address | address_id (uuid) | hash(normalized) | 2.5M | 4k/day | append |

## 3. Attributes
| Attr ID | Entity ID | Column | Data type | Null | Default | Constraint | Business rule trace |
|---|---|---|---|---|---|---|---|
| ATT-01 | ENT-02 | order_number | varchar(20) | N | — | UNIQUE, matches `^ORD-[0-9]{10}$` | BR-ORD-001 |
| ATT-02 | ENT-02 | status | varchar(16) | N | `'CREATED'` | CHECK IN ('CREATED','PAID','SHIPPED','CANCELLED') | BR-ORD-004 |
| ATT-03 | ENT-02 | total_amount | numeric(12,2) | N | 0.00 | CHECK >= 0 | BR-ORD-010 (denormalized) |
| ATT-04 | ENT-02 | currency | char(3) | N | — | CHECK matches ISO 4217 | BR-ORD-011 |
| ATT-05 | ENT-03 | quantity | integer | N | — | CHECK > 0 AND <= 1000 | BR-ORD-020 |
| ATT-06 | ENT-03 | unit_price | numeric(12,2) | N | — | CHECK >= 0 | BR-ORD-021 |
| ATT-07 | ENT-04 | effective_from | timestamptz | N | now() | — | SCD-2 audit |
| ATT-08 | ENT-04 | effective_to | timestamptz | Y | NULL | CHECK (effective_to IS NULL OR effective_to > effective_from) | SCD-2 audit |

## 4. Relationships
| Rel ID | Parent | Child | Cardinality | Optionality | FK column | On delete | On update | Business meaning |
|---|---|---|---|---|---|---|---|---|
| REL-01 | ENT-01 Customer | ENT-02 Order | 1:N | mandatory | order.customer_id | RESTRICT | CASCADE | A customer can have many orders; orders always belong to a customer. |
| REL-02 | ENT-02 Order | ENT-03 OrderLine | 1:N | mandatory | order_line.order_id | CASCADE | CASCADE | Lines are composite parts of their order. |
| REL-03 | ENT-04 Product | ENT-03 OrderLine | 1:N | mandatory | order_line.product_id | RESTRICT | RESTRICT | A line references a product snapshot at time of purchase. |
| REL-04 | ENT-01 Customer | ENT-05 Address | 1:N | optional | address.customer_id | SET NULL | CASCADE | Optional customer link for address reuse. |
| REL-05 | ENT-05 Address | ENT-02 Order | 1:N (ship + bill) | mandatory | order.ship_address_id, order.bill_address_id | RESTRICT | RESTRICT | Each order requires a ship and bill address. |

## 5. Keys & Indexes
| Key ID | Entity ID | Type | Columns | Rationale |
|---|---|---|---|---|
| KEY-01 | ENT-02 | PK | (order_id) | surrogate |
| KEY-02 | ENT-02 | AK (UNIQUE) | (order_number) | external reference |
| KEY-03 | ENT-02 | IDX-BTREE | (customer_id, created_at DESC) | my-orders page |
| KEY-04 | ENT-03 | AK (UNIQUE) | (order_id, line_no) | deterministic lines |
| KEY-05 | ENT-04 | IDX-BTREE | (sku, effective_to) | current-version lookup |
| KEY-06 | ENT-02 | IDX-BTREE | (status, created_at) | ops dashboards |

## 6. Integrity Rules
| Rule ID | Scope | Rule type | Expression | Enforced at | Justification |
|---|---|---|---|---|---|
| IR-01 | ENT-02 | CHECK | `status IN ('CREATED','PAID','SHIPPED','CANCELLED')` | DB | Prevent invalid state |
| IR-02 | ENT-02 | TRIGGER | On status change: must follow state diagram | DB + App | Enforce valid transitions |
| IR-03 | ENT-02/03 | APPLICATION | `sum(order_line.quantity * unit_price) == order.total_amount` | App + nightly recon | BR-ORD-010 |
| IR-04 | ENT-04 | UNIQUE | `(sku) WHERE effective_to IS NULL` | DB | Only one current SKU row |
| IR-05 | ENT-02 | FK | REL-01/05 with RESTRICT on customer/address delete | DB | Preserve audit trail |

## 7. Normalization Decisions
| Decision ID | Area | Form achieved | Deliberate deviation | Reason | Compensating control |
|---|---|---|---|---|---|
| ND-01 | ENT-02.total_amount | 3NF violation (derivable) | Store denormalized total | Reporting + receipts must be immutable snapshot | App recompute on line change + IR-03 nightly reconciliation |
| ND-02 | ENT-04 Product | SCD-2 | Product history retained in same table | Audit and reporting alignment | Unique constraint on current row (IR-04) |

## 8. ERD (Mermaid)
```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ ORDER_LINE : contains
  PRODUCT ||--o{ ORDER_LINE : "snapshotted in"
  CUSTOMER ||--o{ ADDRESS : "owns (optional)"
  ADDRESS ||--o{ ORDER : "ships/bills"
  CUSTOMER { uuid customer_id PK varchar email }
  ORDER { uuid order_id PK varchar order_number uuid customer_id FK varchar status numeric total_amount char currency }
  ORDER_LINE { uuid order_line_id PK uuid order_id FK uuid product_id FK int quantity numeric unit_price }
  PRODUCT { uuid product_id PK varchar sku timestamptz effective_from timestamptz effective_to }
  ADDRESS { uuid address_id PK uuid customer_id FK }
```

## 9. Sample DDL
```sql
CREATE TABLE customer (
  customer_id uuid PRIMARY KEY,
  email varchar(254) NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT uq_customer_email UNIQUE (email)
);

CREATE TABLE address (
  address_id uuid PRIMARY KEY,
  customer_id uuid NULL REFERENCES customer(customer_id) ON DELETE SET NULL ON UPDATE CASCADE,
  postal_code varchar(12) NOT NULL,
  country_code char(2) NOT NULL
);

CREATE TABLE "order" (
  order_id uuid PRIMARY KEY,
  order_number varchar(20) NOT NULL,
  customer_id uuid NOT NULL REFERENCES customer(customer_id) ON DELETE RESTRICT ON UPDATE CASCADE,
  ship_address_id uuid NOT NULL REFERENCES address(address_id) ON DELETE RESTRICT,
  bill_address_id uuid NOT NULL REFERENCES address(address_id) ON DELETE RESTRICT,
  status varchar(16) NOT NULL DEFAULT 'CREATED',
  total_amount numeric(12,2) NOT NULL DEFAULT 0.00,
  currency char(3) NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT uq_order_number UNIQUE (order_number),
  CONSTRAINT chk_order_status CHECK (status IN ('CREATED','PAID','SHIPPED','CANCELLED')),
  CONSTRAINT chk_order_total CHECK (total_amount >= 0),
  CONSTRAINT chk_order_currency CHECK (currency ~ '^[A-Z]{3}$')
);

CREATE INDEX idx_order_customer_created ON "order" (customer_id, created_at DESC);
CREATE INDEX idx_order_status_created ON "order" (status, created_at);

CREATE TABLE order_line (
  order_line_id uuid PRIMARY KEY,
  order_id uuid NOT NULL REFERENCES "order"(order_id) ON DELETE CASCADE ON UPDATE CASCADE,
  line_no smallint NOT NULL,
  product_id uuid NOT NULL REFERENCES product(product_id) ON DELETE RESTRICT,
  quantity integer NOT NULL,
  unit_price numeric(12,2) NOT NULL,
  CONSTRAINT uq_order_line UNIQUE (order_id, line_no),
  CONSTRAINT chk_qty CHECK (quantity > 0 AND quantity <= 1000),
  CONSTRAINT chk_unit_price CHECK (unit_price >= 0)
);

CREATE TABLE product (
  product_id uuid PRIMARY KEY,
  sku varchar(40) NOT NULL,
  effective_from timestamptz NOT NULL DEFAULT now(),
  effective_to timestamptz NULL,
  CONSTRAINT chk_effective CHECK (effective_to IS NULL OR effective_to > effective_from)
);
CREATE UNIQUE INDEX uq_product_current ON product (sku) WHERE effective_to IS NULL;
```

## 10. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Data owner | S. Weber | Approved | 2026-04-22 |
| DBA / data architect | T. Novak | Approved | 2026-04-22 |
| Privacy / security | N. Abade | Approved | 2026-04-22 |
````
