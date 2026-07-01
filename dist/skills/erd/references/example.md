# Entity Relationship Diagram — Worked Example (reference only)

````markdown
# Entity Relationship Diagram — Claims Portal Core Domain

## 1. Metadata
| Field | Value |
|---|---|
| Domain / system | Claims Portal — core claim domain |
| Abstraction level | Logical |
| Prepared by | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Version | v1.0 |
| Source material | Claims glossary v3.2, Policy Admin data dictionary, FNOL walkthrough |
| Confidentiality | Internal |

## 2. Entities
| ID | Entity | Owner | Scope | Description | Sensitivity |
|---|---|---|---|---|---|
| E-01 | Policyholder | Policy IT (referenced) | Referenced external | Insured person or org; authoritative in Policy Admin | PII |
| E-02 | Policy | Policy IT (referenced) | Referenced external | Contract that defines coverage | Internal |
| E-03 | Claim | Claims Ops | In-scope | FNOL-initiated claim record | PII |
| E-04 | ClaimEvent | Claims Ops | In-scope | State transitions and notes on a claim | Internal |
| E-05 | Document | Content Platform | In-scope | Uploaded evidence (photos, reports) | PII |
| E-06 | Payout | Finance IT | In-scope | Disbursement tied to a claim | Regulated |

## 3. Key Attributes
| ID | Entity | Attribute | Type | Key role | Required | Sensitivity |
|---|---|---|---|---|---|---|
| A-01 | E-01 | policyholder_id | string(UUID) | PK | Y | Internal |
| A-02 | E-01 | full_name | string | none | Y | PII |
| A-03 | E-02 | policy_number | string | PK | Y | Internal |
| A-04 | E-02 | policyholder_id | string | FK-to-E-01 | Y | Internal |
| A-05 | E-03 | claim_id | string(UUID) | PK | Y | Internal |
| A-06 | E-03 | policy_number | string | FK-to-E-02 | Y | Internal |
| A-07 | E-03 | status | enum(new/triage/approved/rejected/paid/closed) | none | Y | Internal |
| A-08 | E-04 | event_id | string(UUID) | PK | Y | Internal |
| A-09 | E-04 | claim_id | string | FK-to-E-03 | Y | Internal |
| A-10 | E-05 | document_id | string(UUID) | PK | Y | Internal |
| A-11 | E-05 | claim_id | string | FK-to-E-03 | Y | Internal |
| A-12 | E-06 | payout_id | string(UUID) | PK | Y | Internal |
| A-13 | E-06 | claim_id | string | FK-to-E-03 | Y | Internal |
| A-14 | E-06 | amount | decimal(12,2) | none | Y | Regulated |

## 4. Relationships
| ID | Left entity | Relationship verb | Right entity | Cardinality | Optionality | Business rule |
|---|---|---|---|---|---|---|
| R-01 | E-01 | holds | E-02 | 1:N | Mandatory both sides | Every policy must have a policyholder; a policyholder may hold many policies |
| R-02 | E-02 | backs | E-03 | 1:N | Claim mandatory to policy; policy may have zero claims | Every claim references exactly one active policy at date of loss |
| R-03 | E-03 | records | E-04 | 1:N | Mandatory on event side | Each claim has at least one event (creation) |
| R-04 | E-03 | includes | E-05 | 1:N | Optional | Documents are optional at submit but required before approval |
| R-05 | E-03 | results in | E-06 | 1:0..1 | Optional | Only approved claims produce a payout; at most one per claim |

## 5. Diagram
```mermaid
erDiagram
    POLICYHOLDER ||--o{ POLICY : "holds (R-01)"
    POLICY ||--o{ CLAIM : "backs (R-02)"
    CLAIM ||--|{ CLAIM_EVENT : "records (R-03)"
    CLAIM ||--o{ DOCUMENT : "includes (R-04)"
    CLAIM ||--o| PAYOUT : "results in (R-05)"

    POLICYHOLDER {
        string policyholder_id PK
        string full_name
    }
    POLICY {
        string policy_number PK
        string policyholder_id FK
    }
    CLAIM {
        string claim_id PK
        string policy_number FK
        string status
        date loss_date
    }
    CLAIM_EVENT {
        string event_id PK
        string claim_id FK
        string event_type
        datetime occurred_at
    }
    DOCUMENT {
        string document_id PK
        string claim_id FK
        string doc_type
    }
    PAYOUT {
        string payout_id PK
        string claim_id FK
        decimal amount
        date paid_on
    }
```

## 6. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | Can a claim span multiple policies (umbrella + primary)? | S. Weber | 2026-05-02 |
| Q-02 | Retention policy on Document entity after claim closure | N. Abade | 2026-05-06 |

## 7. Review and Sign-off
- **Reviewers:** S. Weber (PO), R. Chen (Eng Lead), Data Steward — Claims, N. Abade (Compliance)
- **Review deadline:** 2026-04-29
- **Sign-off status:** Draft
- **Channel for corrections:** Reply-all on ERD review thread.
````
