# BPMN Model — Worked Example (reference only)

````markdown
# BPMN Model — Invoice Approval and Payment Release

## 1. Metadata
| Field | Value |
|---|---|
| Process name | Invoice Approval and Payment Release |
| Scope | Invoice received → Payment released |
| Model variant | To-be |
| Abstraction level | L3 activity |
| Process owner | L. Ortiz (AP Manager) |
| Modeler | M. Kurilenko (BA) |
| Source evidence | 4 AP interviews, SAP logs Q1-2026, SOP AP-014 |
| Version | v1.2 |
| Status | Reviewed |

## 2. Pools and Lanes
| ID | Pool / Lane | Participant type | Role | Responsibility |
|---|---|---|---|---|
| LANE-01 | Accounts Payable — Clerk | Internal | AP Clerk | Intake, match, code invoices |
| LANE-02 | Accounts Payable — Approver | Internal | Cost Center Manager | Approve over threshold |
| LANE-03 | Finance Systems | System | SAP AP module | 3-way match, post, pay |
| LANE-04 | Supplier | External | Vendor | Submits invoice, receives payment |

## 3. Activities, Events, and Gateways
| ID | Type | Name | Lane | Trigger / condition | Data / rule reference |
|---|---|---|---|---|---|
| NODE-01 | Start event | Invoice received | LANE-01 | Email or EDI arrival | Form AP-IN-01 |
| NODE-02 | User task | Validate and code invoice | LANE-01 | New invoice | SOP AP-014 §3 |
| NODE-03 | Service task | Run 3-way match | LANE-03 | Coded invoice | SAP rule MM-3W |
| NODE-04 | Gateway (XOR) | Match result | LANE-03 | PO + GR + invoice equal? | DR-02 |
| NODE-05 | User task | Resolve discrepancy | LANE-01 | Mismatch | SOP AP-014 §5 |
| NODE-06 | Gateway (XOR) | Amount threshold | LANE-03 | > 10,000 EUR? | DR-03 |
| NODE-07 | User task | Approve invoice | LANE-02 | Over threshold | Policy FIN-2024-07 |
| NODE-08 | Service task | Post and schedule payment | LANE-03 | Approved or under threshold | SAP F-53 |
| NODE-09 | End event | Payment released | LANE-03 | Payment run complete | — |

## 4. Message Flows and Exceptions
| ID | From node | To node | Type | Payload / signal | Exception path |
|---|---|---|---|---|---|
| MSG-01 | LANE-04 | NODE-01 | Message | Invoice document (PDF / EDI 810) | None |
| MSG-02 | NODE-05 | LANE-04 | Message | Discrepancy request | Vendor response timer |
| MSG-03 | NODE-09 | LANE-04 | Message | Payment remittance advice | None |
| MSG-04 | NODE-02 | — | Error | Invalid tax ID | Route to NODE-05 |

## 5. Derived Requirements, Controls, and Tests
| ID | Source node | Type | Statement | Owner |
|---|---|---|---|---|
| DR-01 | NODE-02 | Requirement | System must auto-extract header fields from PDF invoices with ≥95% accuracy | R. Chen |
| DR-02 | NODE-04 | Control | 3-way match tolerance ±2% price, ±5% quantity; exceptions logged | N. Abade |
| DR-03 | NODE-06 | Control | Invoices > 10,000 EUR require second approver distinct from coder | N. Abade |
| DR-04 | NODE-07 | Test | Approver cannot approve own-coded invoices (SoD) | QA |

## 6. Diagram
```mermaid
flowchart TD
    subgraph Pool_AP[Pool: Accounts Payable]
        direction TB
        subgraph Lane_Clerk[Lane: AP Clerk]
            S1((Invoice received)) --> T1[Validate and code invoice]
            T1 --> T5[Resolve discrepancy]
        end
        subgraph Lane_Approver[Lane: Cost Center Manager]
            T7[Approve invoice]
        end
    end
    subgraph Pool_Sys[Pool: Finance Systems]
        direction TB
        T3[Run 3-way match] --> G4{Match result}
        G4 -->|Mismatch| T5
        G4 -->|Match| G6{Amount > 10k EUR?}
        G6 -->|Yes| T7
        G6 -->|No| T8[Post and schedule payment]
        T7 --> T8
        T8 --> E1(((Payment released)))
    end
    subgraph Pool_Supplier[Pool: Supplier]
        direction TB
        V1[Vendor]
    end
    T1 --> T3
    T5 --> T3
    V1 -. MSG-01 invoice .-> S1
    T5 -. MSG-02 discrepancy .-> V1
    E1 -. MSG-03 remittance .-> V1
```

## 7. Automation Candidates and Open Questions
| ID | Node | Automation verdict | Rationale | Open question | Owner |
|---|---|---|---|---|---|
| AC-01 | NODE-02 | Partial | OCR extraction feasible; human review retained for tax codes | Which OCR vendor? | R. Chen |
| AC-02 | NODE-03 | Candidate | Already systemized; extend tolerance rules | None | R. Chen |
| AC-03 | NODE-05 | Manual | Requires vendor negotiation judgment | Could chatbot triage non-price issues? | L. Ortiz |

## 8. Review and Sign-off
- **Reviewers:** L. Ortiz (AP Manager), N. Abade (Compliance), R. Chen (Eng Lead)
- **Validation evidence:** Walkthrough 2026-04-18; SAP log sample matched modeled flow for 47 of 50 invoices
- **Sign-off status:** Approved — 2026-04-21
- **Change control:** Signavio repository /finance/ap/ap-approval-v1.2.bpmn
````
